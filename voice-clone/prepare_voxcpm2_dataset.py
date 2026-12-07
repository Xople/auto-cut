import json
import shutil
import statistics
import subprocess
import zipfile
from pathlib import Path

OUT_ROOT = Path(r"d:\Dev\.Projects\AutoCut\voice-clone")
GSV_DATASET_DIR = OUT_ROOT / "gptsovits_dataset"
GSV_SUMMARY_PATH = OUT_ROOT / "gptsovits_dataset_summary.json"

DATASET_DIR = OUT_ROOT / "voxcpm2_dataset"
WAVS_DIR = DATASET_DIR / "wavs"
REF_DIR = DATASET_DIR / "ref_clips"
ZIP_PATH = OUT_ROOT / "txshd_voxcpm2_dataset.zip"
SUMMARY_PATH = OUT_ROOT / "voxcpm2_dataset_summary.json"

TARGET_SR = 16000  # Native AudioVAE V2 encoder sample_rate for VoxCPM2 (decoder outputs 48kHz!)


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def convert_to_16k(src: Path, dst: Path):
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(src),
            "-ac",
            "1",
            "-ar",
            str(TARGET_SR),
            "-c:a",
            "pcm_s16le",
            str(dst),
        ],
        check=True,
    )


def main():
    if not GSV_SUMMARY_PATH.exists() or not (GSV_DATASET_DIR / "wavs").exists():
        raise SystemExit(
            f"Cleaned 32kHz slices not found in {GSV_DATASET_DIR}. Run prepare_gptsovits_dataset.py first."
        )

    gsv_summary = json.loads(GSV_SUMMARY_PATH.read_text(encoding="utf-8"))

    if DATASET_DIR.exists():
        shutil.rmtree(DATASET_DIR)
    WAVS_DIR.mkdir(parents=True, exist_ok=True)
    REF_DIR.mkdir(parents=True, exist_ok=True)

    clips_manifest = []
    total_sec = 0.0

    src_clips = gsv_summary["clips"]
    print(f"Converting {len(src_clips)} clean authentic clips -> 16kHz mono PCM16 (VoxCPM2 AudioVAE V2 native rate)...")

    for i, clip in enumerate(src_clips, 1):
        src_wav = GSV_DATASET_DIR / clip["file"]
        dst_wav = WAVS_DIR / clip["filename"]
        convert_to_16k(src_wav, dst_wav)
        dur = round(probe_duration(dst_wav), 3)
        total_sec += dur
        clips_manifest.append(
            {
                "id": clip["id"],
                "audio": f"wavs/{clip['filename']}",
                "filename": clip["filename"],
                "episode": clip["episode"],
                "duration": dur,
                "rms_db": clip["rms_db"],
            }
        )
        if i % 40 == 0 or i == len(src_clips):
            print(f"  [{i:03d}/{len(src_clips)}] converted...")

    # Convert curated reference clips to 16kHz mono PCM16
    selected_refs = []
    for ref in gsv_summary["reference_clips"]:
        src_ref = GSV_DATASET_DIR / ref["ref_file"]
        ref_name = Path(ref["ref_file"]).name
        dst_ref = REF_DIR / ref_name
        convert_to_16k(src_ref, dst_ref)
        selected_refs.append(
            {
                "ref_file": f"ref_clips/{ref_name}",
                "source_clip": ref["source_clip"],
                "episode": ref["episode"],
                "duration": round(probe_duration(dst_ref), 3),
                "rms_db": ref["rms_db"],
            }
        )

    durations = [c["duration"] for c in clips_manifest]
    summary = {
        "dataset_type": "VoxCPM2 (16kHz mono PCM16 AudioVAE V2 encoder input -> 48kHz studio decoder output)",
        "speaker": "txshd",
        "language": "id",
        "source_recordings_used": gsv_summary["source_recordings_used"],
        "synthetic_recordings_skipped": gsv_summary["synthetic_recordings_skipped"],
        "clip_count": len(clips_manifest),
        "total_sec": round(total_sec, 2),
        "total_min": round(total_sec / 60.0, 2),
        "duration_stats_sec": {
            "min": round(min(durations), 2),
            "median": round(statistics.median(durations), 2),
            "mean": round(statistics.mean(durations), 2),
            "max": round(max(durations), 2),
        },
        "sample_rate": TARGET_SR,
        "output_sample_rate": 48000,
        "channels": 1,
        "reference_clips": selected_refs,
        "zip_path": str(ZIP_PATH),
        "clips": clips_manifest,
    }

    readme_text = (
        "TxShd VoxCPM2 Training & Cloning Dataset\n"
        "========================================\n"
        "- Model        : OpenBMB/VoxCPM2 (Native Indonesian, 48kHz studio output)\n"
        "- Input Format : 16kHz Mono 16-bit PCM WAV (matches AudioVAE V2 encoder sample_rate=16000)\n"
        f"- Total Clips  : {len(clips_manifest)} authentic clips ({total_sec/60.0:.2f} min)\n"
        f"- Clip Length  : {min(durations):.2f}s - {max(durations):.2f}s (median {statistics.median(durations):.2f}s)\n"
        "- Folders:\n"
        "    wavs/      -> 16kHz training clips (auto-transcribed to train.jsonl / val.jsonl in Colab)\n"
        "    ref_clips/ -> 3 curated 5.8-7.0s reference clips for Zero-Shot & LoRA Cloning\n"
        "- Use with     : TxShd_Voice_Clone_VoxCPM2.ipynb on Google Colab (T4 / L4 / A100 GPU)\n"
    )
    (DATASET_DIR / "README.txt").write_text(readme_text, encoding="utf-8")
    (DATASET_DIR / "dataset_manifest.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(DATASET_DIR.rglob("*")):
            if file_path.is_file():
                zf.write(file_path, arcname=file_path.relative_to(DATASET_DIR).as_posix())

    zip_mb = ZIP_PATH.stat().st_size / (1024 * 1024)
    summary["zip_size_mb"] = round(zip_mb, 2)
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    (DATASET_DIR / "dataset_manifest.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print("\n=== VoxCPM2 DATASET SUMMARY ===")
    print(f"Clips           : {len(clips_manifest)} ({total_sec:.1f}s / {total_sec/60:.2f} min)")
    print(f"Sample Rate     : {TARGET_SR} Hz mono PCM16 (AudioVAE V2 native -> 48kHz output)")
    print(f"Clip length     : min={min(durations):.2f}s | median={statistics.median(durations):.2f}s | max={max(durations):.2f}s")
    print(f"Reference clips : {len(selected_refs)}")
    print(f"ZIP created     : {ZIP_PATH} ({zip_mb:.1f} MB)")


if __name__ == "__main__":
    main()
