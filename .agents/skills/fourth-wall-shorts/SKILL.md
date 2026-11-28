---
name: fourth-wall-shorts
description: Rujukan kontrak timeline v1 dan penyutradaraan beat untuk Shorts AutoCut dengan satu klip dan karakter SVG Xish. Gunakan saat membuat atau meninjau timeline, menghitung freeze, atau menyamakan perilaku editor Vue dan renderer FFmpeg.
---

# Konvensi Fourth Wall Shorts

Gunakan satu klip sumber dan satu karakter SVG untuk membuat MP4 9:16. Susun beat berdasarkan momen di klip yang ingin ditanggapi Xish. Overlay, caption, dan efek berjalan mengikuti waktu output setelah freeze disisipkan.

- Baca [aturan timeline dan beat](references/timeline-v1.md) saat menulis atau memvalidasi beat, membuat fixture, atau mengimplementasikan Go dan TypeScript. [JSON Schema](references/timeline-v1.schema.json) menetapkan bentuk data. Validasi lintas beat, media, dan waktu mengikuti aturan timeline.
- Mulai dari [contoh b1–b7](references/b1-b7.json). Ganti `clip.asset_id` dengan aset video yang sudah diimpor dan sesuaikan trim serta timestamp. Pilih satu detail untuk ditunjuk dan satu frame yang cukup jelas untuk ditahan.
- Baca [aturan render](references/rendering.md) saat menyiapkan aset pose, menyusun filter FFmpeg, atau memeriksa kesesuaian output.
- Untuk mengerjakan engine secara bertahap, gunakan [skill implementasi AutoCut](../autocut-fourth-wall-shorts/SKILL.md).
