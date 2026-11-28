---
name: fourth-wall-shorts
description: Rujukan kontrak timeline v1 dan penyutradaraan beat untuk Shorts AutoCut berdasarkan naskah pengguna, satu klip, dan karakter SVG Xish. Gunakan saat membuat atau meninjau timeline, menghitung freeze, atau menyamakan perilaku editor Vue dan renderer FFmpeg.
---

# Konvensi Fourth Wall Shorts

Gunakan naskah yang ditulis user, satu klip sumber, dan karakter SVG Xish untuk membuat MP4 9:16. Naskah menjadi acuan utama untuk dialog, aksi, dan urutan beat.

Untuk klip landscape, buat timeline baru dengan `clip.layout` bernilai `blur_landscape`. Isi kanvas dengan salinan footage yang diperbesar dan diburamkan. Tampilkan footage tajam di tengah dalam rasio landscape dengan zoom ringan. Saat fokus beralih ke footage, posisikan Xish kecil terbalik di sisi kiri, dengan tubuh terpusat pada pertengahan tinggi kanvas. Kembalikan ke pose presenter saat ada interaksi atau komentar. Sesuaikan posisi dan ukuran Xish dengan subjek di setiap adegan. Gunakan caption naskah sebagai teks utama.

## Dari naskah ke timeline

1. Baca naskah bersama klip sumber. Petakan dialog Xish ke `say.line` dengan kata-kata asli dari naskah, lalu terjemahkan arahan aksi dan jeda ke beat seperti `point`, `freeze`, atau `look_camera`.
2. Pertahankan urutan dialog dan aksi. Tempatkan `t` pada momen sumber yang dirujuk naskah dan periksa hasil timing di waktu output setelah freeze. Jika naskah memberi cue yang ambigu dan pilihan timing atau aksi bisa mengubah maksudnya, minta klarifikasi sebelum menetapkan beat.
3. Gunakan dialog tambahan atau revisi hanya ketika diminta user. Untuk proyek yang belum memiliki naskah, minta naskahnya sebelum menyusun timeline produksi.

Pilih penyebutan tim, game, turnamen, atau organisasi yang terbantu oleh logo. Utamakan perkenalan atau momen penting, seperti pengumuman juara. Jika logo sudah jelas di footage atau entitas baru saja dikenalkan, lanjutkan dengan footage dan caption. Gunakan identitas asli pada balon highlight bergaya Xish.

## Referensi teknis

- Baca [aturan timeline dan beat](references/timeline-v1.md) saat menulis atau memvalidasi beat, membuat fixture, atau mengimplementasikan Go dan TypeScript. [JSON Schema](references/timeline-v1.schema.json) menetapkan bentuk data. Validasi lintas beat, media, dan waktu mengikuti aturan timeline.
- Gunakan fixture untuk melihat bentuk beat dan memeriksa hasil `Resolve`. Untuk produksi, isi dialog dan aksi dari naskah user dan pakai `clip.asset_id` dari aset video yang sudah diimpor. [Contoh b1–b7](references/b1-b7.json)
- Baca [aturan render](references/rendering.md) saat menyiapkan aset pose, menyusun filter FFmpeg, atau memeriksa kesesuaian output.
- Untuk mengerjakan engine secara bertahap, gunakan [skill implementasi AutoCut](../autocut-fourth-wall-shorts/SKILL.md).
