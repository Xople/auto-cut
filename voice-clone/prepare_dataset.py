import glob
import json
import os
import re
import subprocess
import zipfile
from pathlib import Path

SOURCE_ROOT = Path(r"D:\Videos\TxShd\Content\SHORTS")
OUT_ROOT = Path(r"d:\Dev\.Projects\AutoCut\voice-clone")
DATASET_DIR = OUT_ROOT / "dataset_wavs"
ZIP_PATH = OUT_ROOT / "txshd_voice_dataset.zip"

def probe_duration(path: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(path),
    ], text=True).strip()
    return float(out)

def safe_name(path: Path) -> str:
    # Use parent folder name for clear readable filenames
    parent = path.parent.name
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", parent).strip("_").lower()
    return slug or "clip"

def main():
    files = sorted(glob.glob(str(SOURCE_ROOT / "**" / "*#audio.wav"), recursive=True))
    if not files:
        raise SystemExit("No #audio.wav files found.")

    DATASET_DIR.mkdir(parents=True, exist_ok=True)
    # Clean old files if re-run
    for old in DATASET_DIR.glob("*.wav"):
        old.unlink()

    total_raw = 0.0
    total_clean = 0.0
    manifest = []

    print(f"Processing {len(files)} recordings -> {DATASET_DIR}\n")

    for idx, src_str in enumerate(files, 1):
        src = Path(src_str)
        raw_dur = probe_duration(src)
        total_raw += raw_dur

        out_name = f"{idx:02d}_{safe_name(src)}.wav"
        dst = DATASET_DIR / out_name

        # Clean vocal pipeline for RVC v2 (40kHz mono PCM16):
        # 1. highpass=f=75 : remove low-end mic rumble/pops
        # 2. silenceremove : trim leading silence and long gaps > 0.45s below -42dB
        # 3. loudnorm      : normalize to -16 LUFS, -1.5 dBTP for consistent training volume
        af = (
            "highpass=f=75,"
            "silenceremove=start_periods=1:start_duration=0.05:start_threshold=-42dB:"
            "stop_periods=-1:stop_duration=0.45:stop_threshold=-42dB,"
            "loudnorm=I=-16:TP=-1.5:LRA=11"
        )

        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-i", str(src),
            "-af", af,
            "-ac", "1",
            "-ar", "40000",
            "-c:a", "pcm_s16le",
            str(dst),
        ], check=True)

        clean_dur = probe_duration(dst)
        total_clean += clean_dur
        manifest.append({
            "index": idx,
            "file": out_name,
            "source": str(src),
            "raw_sec": round(raw_dur, 2),
            "clean_sec": round(clean_dur, 2),
        })
        print(f"[{idx:02d}/{len(files)}] {raw_dur:5.1f}s -> {clean_dur:5.1f}s | {out_name}")

    # Create ZIP archive for easy upload to Google Drive / Colab
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for wav in sorted(DATASET_DIR.glob("*.wav")):
            zf.write(wav, arcname=wav.name)

    zip_mb = ZIP_PATH.stat().st_size / (1024 * 1024)
    summary = {
        "file_count": len(manifest),
        "raw_total_sec": round(total_raw, 2),
        "raw_total_min": round(total_raw / 60, 2),
        "clean_total_sec": round(total_clean, 2),
        "clean_total_min": round(total_clean / 60, 2),
        "sample_rate": 40000,
        "channels": 1,
        "zip_path": str(ZIP_PATH),
        "zip_size_mb": round(zip_mb, 2),
        "clips": manifest,
    }
    (OUT_ROOT / "dataset_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )

    print("\n=== SUMMARY ===")
    print(f"Files       : {len(manifest)}")
    print(f"Raw total   : {total_raw:.1f}s ({total_raw/60:.2f} min)")
    print(f"Clean total : {total_clean:.1f}s ({total_clean/60:.2f} min)")
    print(f"ZIP created : {ZIP_PATH} ({zip_mb:.1f} MB)")

if __name__ == "__main__":
    main()
