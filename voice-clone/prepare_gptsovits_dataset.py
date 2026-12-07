import glob
import json
import re
import shutil
import statistics
import subprocess
import tempfile
import zipfile
from pathlib import Path

SOURCE_ROOT = Path(r"D:\Videos\TxShd\Content\SHORTS")
OUT_ROOT = Path(r"d:\Dev\.Projects\AutoCut\voice-clone")
DATASET_DIR = OUT_ROOT / "gptsovits_dataset"
WAVS_DIR = DATASET_DIR / "wavs"
REF_DIR = DATASET_DIR / "ref_clips"
ZIP_PATH = OUT_ROOT / "txshd_gptsovits_dataset.zip"
SUMMARY_PATH = OUT_ROOT / "gptsovits_dataset_summary.json"

TARGET_SR = 32000
MIN_CLIP_SEC = 1.8
TARGET_MIN_SEC = 3.8
TARGET_MAX_SEC = 9.0
HARD_MAX_SEC = 11.5
PAD_SEC = 0.08


def probe_info(path: Path) -> dict:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "stream=sample_rate,channels:format=duration",
            "-of",
            "json",
            str(path),
        ],
        text=True,
    )
    info = json.loads(out)
    stream = info["streams"][0]
    return {
        "sample_rate": int(stream["sample_rate"]),
        "channels": int(stream["channels"]),
        "duration": float(info["format"]["duration"]),
    }


def measure_rms_db(path: Path) -> float:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "info",
            "-i",
            str(path),
            "-af",
            "volumedetect",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    )
    m = re.search(r"mean_volume:\s*(-?\d+(?:\.\d+)?)\s*dB", proc.stderr)
    return float(m.group(1)) if m else -30.0


def detect_silences(path: Path, noise_db: float = -38.0, min_dur: float = 0.22) -> list[tuple[float, float]]:
    proc = subprocess.run(
        [
            "ffmpeg",
            "-v",
            "info",
            "-i",
            str(path),
            "-af",
            f"silencedetect=noise={noise_db}dB:d={min_dur}",
            "-f",
            "null",
            "-",
        ],
        capture_output=True,
        text=True,
    )
    silences = []
    cur_start = None
    for line in proc.stderr.splitlines():
        ms = re.search(r"silence_start:\s*(\d+(?:\.\d+)?)", line)
        if ms:
            cur_start = float(ms.group(1))
            continue
        me = re.search(r"silence_end:\s*(\d+(?:\.\d+)?)", line)
        if me and cur_start is not None:
            silences.append((cur_start, float(me.group(1))))
            cur_start = None
    return silences


def build_speech_segments(duration: float, silences: list[tuple[float, float]]) -> list[tuple[float, float]]:
    if not silences:
        return [(0.0, duration)]
    segs = []
    cursor = 0.0
    for s_start, s_end in silences:
        if s_start - cursor > 0.15:
            segs.append((cursor, s_start))
        cursor = max(cursor, s_end)
    if duration - cursor > 0.15:
        segs.append((cursor, duration))
    return segs


def merge_short_segments(segs: list[tuple[float, float]]) -> list[tuple[float, float]]:
    if not segs:
        return []
    merged = [list(segs[0])]
    for start, end in segs[1:]:
        prev_start, prev_end = merged[-1]
        prev_dur = prev_end - prev_start
        combined_dur = end - prev_start
        gap = start - prev_end
        # Merge if previous clip is still short or if combined fits target window with reasonable pause
        if (prev_dur < TARGET_MIN_SEC and combined_dur <= HARD_MAX_SEC) or (
            combined_dur <= TARGET_MAX_SEC and gap <= 0.75
        ):
            merged[-1][1] = end
        else:
            merged.append([start, end])
    return [(a, b) for a, b in merged]


def split_long_segment(wav_path: Path, start: float, end: float) -> list[tuple[float, float]]:
    dur = end - start
    if dur <= HARD_MAX_SEC:
        return [(start, end)]

    # Extract sub-segment and detect micro-pauses with relaxed thresholds
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        tmp_sub = Path(tf.name)
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-ss",
                f"{start:.3f}",
                "-to",
                f"{end:.3f}",
                "-i",
                str(wav_path),
                "-c",
                "copy",
                str(tmp_sub),
            ],
            check=True,
        )
        split_points = []
        for noise_db, min_dur in [(-34.0, 0.14), (-30.0, 0.10), (-26.0, 0.08)]:
            sils = detect_silences(tmp_sub, noise_db=noise_db, min_dur=min_dur)
            if sils:
                split_points = [start + (a + b) / 2.0 for a, b in sils]
                break

        if not split_points:
            # Fallback: evenly divide into chunks <= TARGET_MAX_SEC
            n_parts = max(2, int(dur // TARGET_MAX_SEC) + 1)
            step = dur / n_parts
            return [(start + i * step, start + (i + 1) * step) for i in range(n_parts)]

        # Pick split points greedily to keep chunks around TARGET_MAX_SEC
        chunks = []
        cur = start
        while end - cur > HARD_MAX_SEC:
            ideal = cur + TARGET_MAX_SEC * 0.85
            valid = [p for p in split_points if cur + MIN_CLIP_SEC <= p <= cur + HARD_MAX_SEC]
            if valid:
                chosen = min(valid, key=lambda p: abs(p - ideal))
            else:
                chosen = min(end - MIN_CLIP_SEC, cur + TARGET_MAX_SEC)
            chunks.append((cur, chosen))
            cur = chosen
        if end - cur >= MIN_CLIP_SEC:
            chunks.append((cur, end))
        elif chunks:
            chunks[-1] = (chunks[-1][0], end)
        return chunks
    finally:
        if tmp_sub.exists():
            tmp_sub.unlink()


def safe_slug(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]+", "_", name).strip("_").lower() or "clip"


def main():
    all_files = sorted(glob.glob(str(SOURCE_ROOT / "**" / "*#audio.wav"), recursive=True))
    if not all_files:
        raise SystemExit("No #audio.wav files found.")

    # Filter ONLY authentic human recordings (exclude 40kHz mono synthetic RVC exports without Audacity project)
    real_sources = []
    skipped_sources = []
    for f in all_files:
        p = Path(f)
        info = probe_info(p)
        has_aup = any(p.parent.glob("#audio.aup*"))
        if has_aup or info["sample_rate"] != 40000:
            real_sources.append((p, info))
        else:
            skipped_sources.append(str(p))

    if DATASET_DIR.exists():
        shutil.rmtree(DATASET_DIR)
    WAVS_DIR.mkdir(parents=True, exist_ok=True)
    REF_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Found {len(real_sources)} authentic human recordings (skipped {len(skipped_sources)} synthetic RVC audio files).")
    for s in skipped_sources:
        print(f"  [SKIP synthetic] {s}")
    print()

    clips_manifest = []
    clip_idx = 0
    total_raw_sec = 0.0
    total_sliced_sec = 0.0

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_root = Path(tmpdir)
        for src_i, (src_path, info) in enumerate(real_sources, 1):
            slug = safe_slug(src_path.parent.name)
            total_raw_sec += info["duration"]

            # 1. Clean full recording at 32kHz mono PCM16 (preserve natural speech pauses)
            cleaned_full = tmp_root / f"{src_i:02d}_{slug}_clean32k.wav"
            af_clean = "highpass=f=75,loudnorm=I=-16:TP=-1.5:LRA=11"
            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-v",
                    "error",
                    "-i",
                    str(src_path),
                    "-af",
                    af_clean,
                    "-ac",
                    "1",
                    "-ar",
                    str(TARGET_SR),
                    "-c:a",
                    "pcm_s16le",
                    str(cleaned_full),
                ],
                check=True,
            )

            full_dur = probe_info(cleaned_full)["duration"]
            silences = detect_silences(cleaned_full, noise_db=-38.0, min_dur=0.22)
            raw_segs = build_speech_segments(full_dur, silences)
            merged_segs = merge_short_segments(raw_segs)

            final_segs = []
            for a, b in merged_segs:
                for sa, sb in split_long_segment(cleaned_full, a, b):
                    pa = max(0.0, sa - PAD_SEC)
                    pb = min(full_dur, sb + PAD_SEC)
                    if pb - pa >= MIN_CLIP_SEC:
                        final_segs.append((pa, pb))

            ep_count = 0
            ep_dur = 0.0
            for seg_i, (sa, sb) in enumerate(final_segs, 1):
                clip_idx += 1
                ep_count += 1
                clip_name = f"txshd_{clip_idx:04d}_{slug}_{seg_i:02d}.wav"
                dst_wav = WAVS_DIR / clip_name
                seg_dur = sb - sa
                fade_out_start = max(0.0, seg_dur - 0.015)

                subprocess.run(
                    [
                        "ffmpeg",
                        "-y",
                        "-v",
                        "error",
                        "-ss",
                        f"{sa:.3f}",
                        "-to",
                        f"{sb:.3f}",
                        "-i",
                        str(cleaned_full),
                        "-af",
                        f"afade=t=in:st=0:d=0.015,afade=t=out:st={fade_out_start:.3f}:d=0.015",
                        "-ac",
                        "1",
                        "-ar",
                        str(TARGET_SR),
                        "-c:a",
                        "pcm_s16le",
                        str(dst_wav),
                    ],
                    check=True,
                )

                actual_dur = probe_info(dst_wav)["duration"]
                rms_db = measure_rms_db(dst_wav)
                # Drop silent/near-empty slices
                if rms_db < -40.0 or actual_dur < MIN_CLIP_SEC:
                    dst_wav.unlink()
                    clip_idx -= 1
                    ep_count -= 1
                    continue

                total_sliced_sec += actual_dur
                ep_dur += actual_dur
                clips_manifest.append(
                    {
                        "id": clip_idx,
                        "file": f"wavs/{clip_name}",
                        "filename": clip_name,
                        "episode": src_path.parent.name,
                        "source": str(src_path),
                        "start_sec": round(sa, 3),
                        "end_sec": round(sb, 3),
                        "duration_sec": round(actual_dur, 2),
                        "rms_db": round(rms_db, 2),
                    }
                )

            print(
                f"[{src_i:02d}/{len(real_sources)}] {src_path.parent.name:38s} | raw={info['duration']:5.1f}s -> {ep_count:2d} clips ({ep_dur:5.1f}s)"
            )

    # Select top 3 clean reference clips (4.8s - 7.5s, closest to median RMS loudness, from different episodes)
    median_rms = statistics.median(c["rms_db"] for c in clips_manifest)
    ref_candidates = [
        c for c in clips_manifest if 4.8 <= c["duration_sec"] <= 7.5
    ]
    ref_candidates.sort(key=lambda c: (abs(c["rms_db"] - median_rms), abs(c["duration_sec"] - 6.0)))

    selected_refs = []
    seen_episodes = set()
    for c in ref_candidates:
        if c["episode"] in seen_episodes:
            continue
        seen_episodes.add(c["episode"])
        ref_idx = len(selected_refs) + 1
        ref_name = f"ref_{ref_idx:02d}_{c['filename']}"
        shutil.copy2(WAVS_DIR / c["filename"], REF_DIR / ref_name)
        selected_refs.append(
            {
                "ref_file": f"ref_clips/{ref_name}",
                "source_clip": c["filename"],
                "episode": c["episode"],
                "duration_sec": c["duration_sec"],
                "rms_db": c["rms_db"],
            }
        )
        if len(selected_refs) >= 3:
            break

    durations = [c["duration_sec"] for c in clips_manifest]
    summary = {
        "dataset_type": "GPT-SoVITS v2Pro (32kHz mono PCM16 sliced utterances)",
        "speaker": "txshd",
        "language": "id",
        "source_recordings_used": len(real_sources),
        "synthetic_recordings_skipped": skipped_sources,
        "clip_count": len(clips_manifest),
        "raw_total_sec": round(total_raw_sec, 2),
        "raw_total_min": round(total_raw_sec / 60.0, 2),
        "sliced_total_sec": round(total_sliced_sec, 2),
        "sliced_total_min": round(total_sliced_sec / 60.0, 2),
        "duration_stats_sec": {
            "min": round(min(durations), 2),
            "median": round(statistics.median(durations), 2),
            "mean": round(statistics.mean(durations), 2),
            "max": round(max(durations), 2),
        },
        "sample_rate": TARGET_SR,
        "channels": 1,
        "reference_clips": selected_refs,
        "zip_path": str(ZIP_PATH),
        "clips": clips_manifest,
    }

    manifest_in_dir = DATASET_DIR / "dataset_manifest.json"
    manifest_in_dir.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    readme_text = (
        "TxShd GPT-SoVITS v2Pro Training Dataset\n"
        "=======================================\n"
        f"- Speaker      : txshd (Bahasa Indonesia)\n"
        f"- Sample Rate  : {TARGET_SR} Hz, Mono, 16-bit PCM WAV\n"
        f"- Total Clips  : {len(clips_manifest)} clips ({total_sliced_sec/60.0:.2f} min)\n"
        f"- Clip Length  : {min(durations):.2f}s - {max(durations):.2f}s (median {statistics.median(durations):.2f}s)\n"
        "- Folders:\n"
        "    wavs/       -> Sliced 32kHz training clips (auto-transcribed by Faster-Whisper in Colab)\n"
        "    ref_clips/  -> 3 curated 5-7s reference clips for GPT-SoVITS inference\n"
        "- Use with     : TxShd_Voice_Clone_GPT_SoVITS.ipynb on Google Colab (T4 GPU)\n"
    )
    (DATASET_DIR / "README.txt").write_text(readme_text, encoding="utf-8")

    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(DATASET_DIR.rglob("*")):
            if file_path.is_file():
                zf.write(file_path, arcname=file_path.relative_to(DATASET_DIR).as_posix())

    zip_mb = ZIP_PATH.stat().st_size / (1024 * 1024)
    summary["zip_size_mb"] = round(zip_mb, 2)
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    manifest_in_dir.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\n=== GPT-SoVITS DATASET SUMMARY ===")
    print(f"Real recordings : {len(real_sources)} (skipped {len(skipped_sources)} synthetic RVC files)")
    print(f"Sliced clips    : {len(clips_manifest)} clips")
    print(f"Total duration  : {total_sliced_sec:.1f}s ({total_sliced_sec/60:.2f} min)")
    print(
        f"Clip length     : min={min(durations):.2f}s | median={statistics.median(durations):.2f}s | max={max(durations):.2f}s"
    )
    print(f"Reference clips : {len(selected_refs)}")
    for r in selected_refs:
        print(f"  - {r['ref_file']} ({r['duration_sec']}s, {r['rms_db']} dB)")
    print(f"ZIP created     : {ZIP_PATH} ({zip_mb:.1f} MB)")


if __name__ == "__main__":
    main()
