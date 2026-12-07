TxShd VoxCPM2 Training & Cloning Dataset
========================================
- Model        : OpenBMB/VoxCPM2 (Native Indonesian, 48kHz studio output)
- Input Format : 16kHz Mono 16-bit PCM WAV (matches AudioVAE V2 encoder sample_rate=16000)
- Total Clips  : 170 authentic clips (19.71 min)
- Clip Length  : 1.91s - 11.45s (median 7.07s)
- Folders:
    wavs/      -> 16kHz training clips (auto-transcribed to train.jsonl / val.jsonl in Colab)
    ref_clips/ -> 3 curated 5.8-7.0s reference clips for Zero-Shot & LoRA Cloning
- Use with     : TxShd_Voice_Clone_VoxCPM2.ipynb on Google Colab (T4 / L4 / A100 GPU)
