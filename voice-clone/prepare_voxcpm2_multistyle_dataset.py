import argparse
import array
import json
import math
import shutil
import statistics
import subprocess
import wave
import zipfile
from pathlib import Path

OUT_ROOT = Path(r"d:\Dev\.Projects\AutoCut\voice-clone")
RAW_DIR = OUT_ROOT / "multistyle_raw"
OLD_VOX_DIR = OUT_ROOT / "voxcpm2_dataset"
OLD_VOX_SUMMARY = OUT_ROOT / "voxcpm2_dataset_summary.json"

DATASET_DIR = OUT_ROOT / "voxcpm2_multistyle_dataset"
WAVS_DIR = DATASET_DIR / "wavs"
REF_DIR = DATASET_DIR / "ref_clips"
ZIP_PATH = OUT_ROOT / "txshd_voxcpm2_multistyle_dataset.zip"
SUMMARY_PATH = OUT_ROOT / "voxcpm2_multistyle_dataset_summary.json"

TARGET_SR = 16000  # AudioVAE V2 native encoder input -> 48kHz decoder output
AUDIO_EXTS = {".wav", ".mp3", ".m4a", ".flac", ".ogg", ".opus", ".aac"}

DEFAULT_STYLES = [
    "conversational",
    "narration",
    "persuasive",
    "informational",
    "excited",
    "whisper",
    "sad",
    "annoyed",
]

STYLE_PROMPT_BANK = {
    "conversational": [
        "conversational, warm, relaxed pace, natural breath",
        "casual friendly tone, natural Indonesian conversation, relaxed rhythm",
        "intimate conversational male voice, warm and natural",
    ],
    "narration": [
        "narration, slow, deep, atmospheric storytelling",
        "cinematic storytelling narration, calm deep voice, deliberate pace",
        "expressive narrative voice, resonant tone, slow steady rhythm",
    ],
    "persuasive": [
        "persuasive, energetic, punchy commercial voiceover",
        "confident advertising voiceover, engaging rhetorical emphasis, crisp articulation",
        "dynamic persuasive tone, clear confident projection",
    ],
    "informational": [
        "informational, formal news anchor, clear steady tone",
        "objective documentary narrator, crisp articulation, measured formal pace",
        "authoritative news broadcast voice, neutral clear delivery",
    ],
    "excited": [
        "excited, enthusiastic, energetic, fast upbeat pace",
        "amazed, hyped tone, high energy, joyful emphasis",
        "thrilled expressive voice, lively upbeat rhythm",
    ],
    "whisper": [
        "whisper, soft breathy voice, tense, mysterious, slow",
        "quiet suspenseful whisper, close mic, eerie secretive tone",
        "hushed tense voice, low volume, dramatic suspense",
    ],
    "sad": [
        "sad, soft, slow, melancholic, gentle emotional tone",
        "sorrowful quiet voice, heavy emotion, slow thoughtful pace",
        "heartfelt melancholic tone, tender soft delivery, subtle sigh",
    ],
    "annoyed": [
        "annoyed, firm, sharp articulation, frustrated sarcastic tone",
        "irritated stern voice, intense emphasis, sharp indignant delivery",
        "frustrated critical tone, assertive emphatic speech",
    ],
    "surprised": [
        "surprised, shocked, wide-eyed reactive tone, sharp breath",
        "astonished expressive voice, sudden disbelief, energetic reaction",
    ],
    "amused": [
        "amused, playful, light smiling tone, subtle chuckle",
        "cheerful witty voice, lighthearted sarcastic humor",
    ],
    "shorts_casual": [
        "casual Indonesian gaming YouTuber, grounded voice, natural Shorts pacing",
        "casual conversational commentary, steady engaging Shorts pace",
    ],
}


def get_style_prompts(style: str) -> list[str]:
    key = style.lower().strip()
    if key in STYLE_PROMPT_BANK:
        return STYLE_PROMPT_BANK[key]
    pretty = key.replace("_", " ").replace("-", " ")
    return [
        f"{pretty}, expressive Indonesian male voice",
        f"{pretty} tone, clear natural delivery",
    ]


def init_raw_folders():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for st in DEFAULT_STYLES:
        (RAW_DIR / st).mkdir(parents=True, exist_ok=True)
    print(f"Folder rekaman siap di: {RAW_DIR}")
    for st in DEFAULT_STYLES:
        print(f"  - {RAW_DIR / st}")


def decode_to_16k_mono(src: Path, dst: Path):
    # Linear streaming FFmpeg (tanpa areverse/silenceremove agar 0% risiko hang & menjaga napas alami)
    subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-y",
            "-v",
            "error",
            "-i",
            str(src),
            "-vn",
            "-sn",
            "-dn",
            "-af",
            "highpass=f=65,loudnorm=I=-18:TP=-1.5:LRA=11",
            "-ac",
            "1",
            "-ar",
            str(TARGET_SR),
            "-c:a",
            "pcm_s16le",
            str(dst),
        ],
        stdin=subprocess.DEVNULL,
        check=True,
    )


def read_wav_i16(path: Path) -> tuple[array.array, int]:
    with wave.open(str(path), "rb") as wf:
        sr = wf.getframerate()
        nch = wf.getnchannels()
        sw = wf.getsampwidth()
        raw = wf.readframes(wf.getnframes())
    if sw != 2 or nch != 1:
        raise ValueError(f"Expected 16-bit mono WAV, got ch={nch}, sw={sw}: {path}")
    arr = array.array("h")
    arr.frombytes(raw)
    return arr, sr


def write_wav_i16(path: Path, samples: array.array, sr: int = TARGET_SR):
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(samples.tobytes())


def calc_rms_db(samples: array.array) -> float:
    if not samples:
        return -96.0
    inv = 1.0 / 32768.0
    sq = sum((s * inv) * (s * inv) for s in samples)
    rms = math.sqrt(sq / len(samples) + 1e-12)
    return round(20.0 * math.log10(max(rms, 1e-9)), 2)


def percentile(sorted_vals: list[float], pct: float) -> float:
    if not sorted_vals:
        return -96.0
    k = (len(sorted_vals) - 1) * (pct / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return sorted_vals[int(k)]
    return sorted_vals[f] * (c - k) + sorted_vals[c] * (k - f)


def split_audio_by_silence(
    samples: array.array,
    sr: int,
    min_sec: float = 2.5,
    max_sec: float = 11.5,
    silence_db: float = -42.0,
    min_silence_sec: float = 0.45,
    pad_sec: float = 0.14,
) -> list[array.array]:
    """Potong rekaman panjang menjadi klip 2.5-11.5s berdasarkan jeda hening tanpa memangkas napas tengah."""
    total_samples = len(samples)
    total_sec = total_samples / float(sr)
    win = int(sr * 0.02)  # 20ms frame
    n_frames = total_samples // win
    if n_frames < 5:
        return []

    inv = 1.0 / 32768.0
    rms_list: list[float] = []
    rms_db_list: list[float] = []
    for i in range(n_frames):
        base = i * win
        chunk = samples[base : base + win]
        sq = sum((s * inv) * (s * inv) for s in chunk)
        r = math.sqrt(sq / win + 1e-12)
        rms_list.append(r)
        rms_db_list.append(20.0 * math.log10(max(r, 1e-9)))

    # Adaptive floor agar kategori lembut (misal whisper) & keras sama-sama akurat
    p85 = percentile(sorted(rms_db_list), 85.0)
    eff_thresh = max(silence_db, min(-30.0, p85 - 24.0))
    is_speech = [db >= eff_thresh for db in rms_db_list]

    # Jika file sudah pendek (<= max_sec), cukup trim ujung hening dengan padding napas
    if total_sec <= max_sec:
        active = [i for i, sp in enumerate(is_speech) if sp]
        if not active:
            return []
        pad = int(sr * pad_sec)
        s = max(0, active[0] * win - pad)
        e = min(total_samples, (active[-1] + 1) * win + pad)
        seg = samples[s:e]
        return [seg] if len(seg) / float(sr) >= min_sec else []

    # Cari rentang speech yang dipisah oleh hening >= min_silence_sec
    min_sil_frames = max(1, int(round(min_silence_sec / 0.02)))
    raw_spans: list[tuple[int, int]] = []
    in_seg = False
    seg_start = 0
    sil_count = 0

    for i, sp in enumerate(is_speech):
        if sp:
            if not in_seg:
                in_seg = True
                seg_start = i
            sil_count = 0
        else:
            if in_seg:
                sil_count += 1
                if sil_count >= min_sil_frames:
                    seg_end = i - sil_count + 1
                    raw_spans.append((seg_start, seg_end))
                    in_seg = False
                    sil_count = 0
    if in_seg:
        raw_spans.append((seg_start, n_frames))

    if not raw_spans:
        return []

    # Gabungkan span terlalu pendek (< min_sec) dengan tetangga bila total masih <= max_sec
    merged: list[tuple[int, int]] = []
    for s_f, e_f in raw_spans:
        if not merged:
            merged.append((s_f, e_f))
            continue
        prev_s, prev_e = merged[-1]
        prev_dur = (prev_e - prev_s) * 0.02
        cur_dur = (e_f - s_f) * 0.02
        gap_dur = (s_f - prev_e) * 0.02
        combined_dur = (e_f - prev_s) * 0.02
        if (prev_dur < min_sec or cur_dur < min_sec) and gap_dur < 1.2 and combined_dur <= max_sec:
            merged[-1] = (prev_s, e_f)
        else:
            merged.append((s_f, e_f))

    # Pecah span yang masih > max_sec di frame energi terendah
    final_spans: list[tuple[int, int]] = []
    max_frames = int(max_sec / 0.02)
    min_frames = int(min_sec / 0.02)

    def _split_long(sf: int, ef: int):
        if ef - sf <= max_frames:
            final_spans.append((sf, ef))
            return
        lo = sf + max(min_frames, int((ef - sf) * 0.35))
        hi = min(ef - min_frames, sf + max_frames)
        if lo >= hi:
            mid = sf + max_frames
            final_spans.append((sf, mid))
            _split_long(mid, ef)
            return
        sub = rms_list[lo:hi]
        cut = lo + min(range(len(sub)), key=sub.__getitem__)
        final_spans.append((sf, cut))
        _split_long(cut, ef)

    for sf, ef in merged:
        _split_long(sf, ef)

    pad = int(sr * pad_sec)
    clips: list[array.array] = []
    for sf, ef in final_spans:
        s_idx = max(0, sf * win - pad)
        e_idx = min(total_samples, ef * win + pad)
        seg = samples[s_idx:e_idx]
        dur = len(seg) / float(sr)
        if min_sec <= dur <= max_sec + 1.0:
            clips.append(seg)
    return clips


def sanitize_name(s: str) -> str:
    return "".join(ch if (ch.isalnum() or ch in "-_") else "_" for ch in s.lower()).strip("_-") or "clip"


def main():
    parser = argparse.ArgumentParser(
        description="Bangun dataset Multi-Style & Multi-Emotion VoxCPM2 (16kHz mono PCM16 + label gaya/emosi)."
    )
    parser.add_argument("--init-folders", action="store_true", help="Buat 8 subfolder kosong di multistyle_raw/ lalu keluar.")
    parser.add_argument("--include-old-shorts", type=int, default=0, help="Campurkan maks N klip dari dataset Shorts lama (default: 0).")
    parser.add_argument("--balance-cap", type=int, default=80, help="Batas maks klip per kategori agar seimbang (default: 80).")
    parser.add_argument("--min-sec", type=float, default=2.5, help="Durasi klip minimal dalam detik (default: 2.5).")
    parser.add_argument("--max-sec", type=float, default=11.5, help="Durasi klip maksimal dalam detik (default: 11.5).")
    parser.add_argument("--silence-db", type=float, default=-42.0, help="Ambang dasar silence splitter dalam dBFS (default: -42).")
    parser.add_argument("--min-silence-sec", type=float, default=0.45, help="Jeda hening minimal untuk memotong klip (default: 0.45s).")
    parser.add_argument("--pad-sec", type=float, default=0.14, help="Padding awal/akhir agar napas tidak kepotong (default: 0.14s).")
    args = parser.parse_args()

    init_raw_folders()
    if args.init_folders:
        return

    style_dirs = sorted([p for p in RAW_DIR.iterdir() if p.is_dir()])
    discovered: dict[str, list[Path]] = {}
    for sdir in style_dirs:
        files = sorted([f for f in sdir.rglob("*") if f.is_file() and f.suffix.lower() in AUDIO_EXTS])
        if files:
            discovered[sanitize_name(sdir.name)] = files

    if not discovered:
        raise SystemExit(
            f"\nBelum ada file audio ditemukan di {RAW_DIR}\\<kategori>\\ !\n"
            f"Rekam audio mengikuti MULTISTYLE_RECORDING_SCRIPTS.md lalu taruh ke folder masing-masing gaya/emosi,\n"
            f"kemudian jalankan ulang script ini."
        )

    if DATASET_DIR.exists():
        shutil.rmtree(DATASET_DIR)
    WAVS_DIR.mkdir(parents=True, exist_ok=True)
    REF_DIR.mkdir(parents=True, exist_ok=True)

    tmp_dir = OUT_ROOT / "_tmp_multistyle_decode"
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True, exist_ok=True)

    clips_manifest = []
    per_style_clips: dict[str, list[dict]] = {}
    clip_id = 0

    try:
        for style, files in discovered.items():
            prompts = get_style_prompts(style)
            style_items = []
            print(f"\n[{style.upper()}] Memproses {len(files)} file sumber...")
            for src_idx, src_file in enumerate(files, 1):
                decoded = tmp_dir / f"{style}_{src_idx:03d}.wav"
                decode_to_16k_mono(src_file, decoded)
                arr, sr = read_wav_i16(decoded)
                segs = split_audio_by_silence(
                    arr,
                    sr,
                    min_sec=args.min_sec,
                    max_sec=args.max_sec,
                    silence_db=args.silence_db,
                    min_silence_sec=args.min_silence_sec,
                    pad_sec=args.pad_sec,
                )
                print(f"  - {src_file.name} ({len(arr)/sr:.1f}s) -> {len(segs)} klip")
                for seg_i, seg in enumerate(segs, 1):
                    if len(style_items) >= args.balance_cap:
                        break
                    clip_id += 1
                    fname = f"txshd_{style}_{len(style_items)+1:03d}.wav"
                    dst_wav = WAVS_DIR / fname
                    write_wav_i16(dst_wav, seg, TARGET_SR)
                    dur = round(len(seg) / float(TARGET_SR), 3)
                    rms_db = calc_rms_db(seg)
                    item = {
                        "id": clip_id,
                        "style": style,
                        "style_prompt": prompts[0],
                        "style_prompt_variants": prompts,
                        "audio": f"wavs/{fname}",
                        "filename": fname,
                        "source_file": src_file.name,
                        "duration": dur,
                        "rms_db": rms_db,
                    }
                    style_items.append(item)
                    clips_manifest.append(item)
                if len(style_items) >= args.balance_cap:
                    print(f"  [CAP] Mencapai batas {args.balance_cap} klip untuk '{style}'.")
                    break
            per_style_clips[style] = style_items

        # Opsional: campurkan sebagian kecil klip Shorts lama agar aksen kasual Shorts ikut terjaga tanpa mendominasi
        if args.include_old_shorts > 0 and OLD_VOX_SUMMARY.exists():
            old_sum = json.loads(OLD_VOX_SUMMARY.read_text(encoding="utf-8"))
            old_clips = old_sum.get("clips", [])
            # Ambil tersebar merata dari seluruh episode
            step = max(1, len(old_clips) // args.include_old_shorts)
            chosen = old_clips[::step][: args.include_old_shorts]
            prompts = get_style_prompts("shorts_casual")
            style_items = []
            print(f"\n[SHORTS_CASUAL] Mencampurkan {len(chosen)} klip dari dataset Shorts lama...")
            for oc in chosen:
                src_w = OLD_VOX_DIR / oc["audio"]
                if not src_w.exists():
                    continue
                clip_id += 1
                fname = f"txshd_shorts_casual_{len(style_items)+1:03d}.wav"
                dst_w = WAVS_DIR / fname
                shutil.copy2(src_w, dst_w)
                item = {
                    "id": clip_id,
                    "style": "shorts_casual",
                    "style_prompt": prompts[0],
                    "style_prompt_variants": prompts,
                    "audio": f"wavs/{fname}",
                    "filename": fname,
                    "source_file": oc["filename"],
                    "duration": float(oc["duration"]),
                    "rms_db": float(oc.get("rms_db", -19.0)),
                }
                style_items.append(item)
                clips_manifest.append(item)
            if style_items:
                per_style_clips["shorts_casual"] = style_items
    finally:
        if tmp_dir.exists():
            shutil.rmtree(tmp_dir)

    if not clips_manifest:
        raise SystemExit("Tidak ada klip valid yang berhasil dipotong! Cek durasi/volume file rekaman.")

    # Pilih 1 klip referensi terbaik per kategori (paling dekat ke 8.0s dan RMS paling dekat -18.5 dB)
    selected_refs = {}
    for style, items in per_style_clips.items():
        if not items:
            continue
        best = min(
            items,
            key=lambda c: abs(c["duration"] - 8.0) * 1.5 + abs(c["rms_db"] - (-18.5)) * 0.25,
        )
        ref_fname = f"ref_{style}.wav"
        shutil.copy2(WAVS_DIR / best["filename"], REF_DIR / ref_fname)
        selected_refs[style] = {
            "style": style,
            "ref_file": f"ref_clips/{ref_fname}",
            "source_clip": best["filename"],
            "duration": best["duration"],
            "rms_db": best["rms_db"],
            "style_prompt": best["style_prompt"],
        }

    durations = [c["duration"] for c in clips_manifest]
    total_sec = sum(durations)
    style_stats = {}
    for st, items in per_style_clips.items():
        st_sec = sum(c["duration"] for c in items)
        style_stats[st] = {
            "clip_count": len(items),
            "total_sec": round(st_sec, 2),
            "total_min": round(st_sec / 60.0, 2),
            "primary_prompt": get_style_prompts(st)[0],
            "prompt_variants": get_style_prompts(st),
        }

    summary = {
        "dataset_type": "VoxCPM2 Multi-Style & Multi-Emotion LoRA (16kHz mono PCM16 -> 48kHz output)",
        "speaker": "txshd",
        "language": "id",
        "styles_count": len(style_stats),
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
        "style_stats": style_stats,
        "reference_clips": selected_refs,
        "zip_path": str(ZIP_PATH),
        "clips": clips_manifest,
    }

    readme_lines = [
        "TxShd VoxCPM2 Multi-Style & Multi-Emotion LoRA Dataset (Tahap B)",
        "================================================================",
        f"- Total Clips  : {len(clips_manifest)} klip ({total_sec/60.0:.2f} menit)",
        f"- Total Styles : {len(style_stats)} kategori",
        "- Format       : 16kHz Mono PCM16 WAV (AudioVAE V2 native -> 48kHz studio output)",
        "- Distribusi per kategori:",
    ]
    for st, info in style_stats.items():
        readme_lines.append(f"    * {st:15s}: {info['clip_count']:3d} klip ({info['total_min']:4.2f} mnt) | tag: ({info['primary_prompt']})")
    readme_lines.append("- Gunakan bersama: TxShd_MultiEmotion_LoRA_VoxCPM2.ipynb (Colab) atau TxShd_MultiEmotion_LoRA_VoxCPM2_Kaggle.ipynb (Kaggle)")

    (DATASET_DIR / "README.txt").write_text("\n".join(readme_lines) + "\n", encoding="utf-8")
    (DATASET_DIR / "dataset_manifest.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in sorted(DATASET_DIR.rglob("*")):
            if file_path.is_file():
                zf.write(file_path, arcname=file_path.relative_to(DATASET_DIR).as_posix())

    zip_mb = ZIP_PATH.stat().st_size / (1024 * 1024)
    summary["zip_size_mb"] = round(zip_mb, 2)
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    (DATASET_DIR / "dataset_manifest.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\n=== RINGKASAN DATASET MULTI-STYLE & MULTI-EMOTION ===")
    print(f"Total Klip  : {len(clips_manifest)} ({total_sec/60:.2f} menit)")
    print(f"Panjang Klip: min={min(durations):.2f}s | median={statistics.median(durations):.2f}s | max={max(durations):.2f}s")
    for st, info in style_stats.items():
        warn = "  <-- [DISARANKAN >= 15 klip / ~2 mnt]" if info["clip_count"] < 15 else ""
        print(f"  - {st:15s}: {info['clip_count']:3d} klip ({info['total_min']:4.2f} mnt){warn}")
    print(f"Ref Clips   : {len(selected_refs)} (1 per kategori)")
    print(f"ZIP Output  : {ZIP_PATH} ({zip_mb:.1f} MB)")


if __name__ == "__main__":
    main()
