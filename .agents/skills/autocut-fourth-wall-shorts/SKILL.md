---
name: autocut-fourth-wall-shorts
description: Audit, implementasikan, atau lanjutkan MVP Engine Shorts Breaking the Fourth Wall di repo AutoCut. Gunakan untuk timeline dari naskah pengguna dan satu klip dengan karakter SVG, render FFmpeg, API Go, dan editor beat Vue 3.
---

# Engine Shorts Breaking the Fourth Wall di AutoCut

Bangun engine lokal untuk menghasilkan MP4 Shorts 9:16 berdasarkan naskah yang ditulis user. Petakan naskah ke timeline JSON v1 sesuai skill acuan. Engine menerima satu klip sumber dan timeline hasil pemetaan itu. Karakter SVG masuk, berkomentar, menunjuk, membekukan klip, menatap kamera, dan keluar.

## Cara menjalankan fase

- Mulai dari root repo AutoCut yang memuat `go.mod`, `cmd/server`, dan `web/src`. Baca [audit Fase 0](references/phase-0-audit.md) untuk melanjutkan pekerjaan awal. Periksa ulang temuan yang memengaruhi fase saat ini.
- Gunakan [skill acuan fourth-wall-shorts](../fourth-wall-shorts/SKILL.md) untuk skema JSON, aturan validasi, semantik waktu dan beat, aturan render, serta contoh `b1`–`b7`. Minta keputusan user untuk aturan yang masih ambigu sebelum mengimplementasikannya.
- Kerjakan satu fase sesuai urutan. Ikuti struktur repo dan pertahankan kompatibilitas editor, timeline, dan export AutoCut. Setelah memenuhi kriteria fase, laporkan hasil verifikasi, buat satu commit kecil yang hanya memuat perubahan fase itu, lalu tunggu review user sebelum lanjut.
- Tunda otomatisasi pemetaan naskah ke beat, TTS, render karakter sebagai lapisan transparan terpisah, dan rig animasi hingga MVP stabil. PNG transparan untuk pose tetap bagian dari MVP.

## Fase 0 — Audit

Petakan entry point, handler, service, config, dan titik pakai ulang render Go. Petakan halaman, komponen, composable, store, dan pemanggil API Vue. Periksa SVG untuk mengetahui pose yang tersedia, struktur grup atau layer, serta varian mulut. Temukan dan jalankan `ffmpeg`, `ffprobe`, dan `resvg` atau `rsvg-convert`. Catat asal aset, hasil cek, dan pertanyaan tentang pemisahan layer. Minta keputusan user sebelum mengubah SVG jika perlu dipisah.

Selesai ketika temuan dan prasyarat yang belum tersedia tercatat dan audit hanya mengubah dokumentasi.

## Fase 1 — Model timeline

Tambahkan model Go untuk timeline v1 dengan `canvas`, `clip`, `character`, dan `beats`. Dukung `enter`, `exit`, `pose`, `say`, `point`, `freeze`, `look_camera`, dan `break_frame`. Ikuti aturan validasi dari acuan dan sertakan `id` beat pada error terkait beat. Buat `Resolve(timeline)` untuk menghitung waktu output dan segmen sumber serta freeze.

Selesai ketika `go test` paket model lulus untuk timeline contoh, dua freeze berurutan, dan beat di luar rentang klip.

## Fase 2 — Pose karakter

Petakan nama pose ke file SVG atau grup yang ditampilkan. Gunakan `resvg` untuk merasterisasi pose menjadi PNG transparan pada 2× ukuran tampil. Buat cache berdasarkan hash isi SVG, nama pose, dan ukuran raster. Sediakan pose `netral`, `kaget`, `nunjuk`, dan `menghadap_kamera` dengan varian mulut buka dan tutup sesuai aset dan keputusan user.

Selesai ketika semua pose dan varian menghasilkan PNG transparan serta permintaan kedua untuk input yang sama memakai cache.

## Fase 3 — Renderer dasar

Bangun filter graph FFmpeg dari hasil `Resolve`, tulis ke file, lalu jalankan dengan `-filter_complex_script`. Bangun layout sesuai timeline, termasuk landscape tajam di atas latar blur 9:16. Gunakan waktu sumber yang sama pada kedua lapisan serta pertahankan satu jalur audio sumber. Terapkan `enter`, `exit`, `pose`, dan `say`. Pada `say`, gunakan RMS audio untuk menentukan pose mulut dan ambil caption dari `line`. Sediakan preview 540×960 dan final 1080×1920. Sertakan baris stderr terakhir saat FFmpeg gagal.

Selesai ketika contoh `enter` → `say` → `exit` menghasilkan MP4 yang bisa diputar pada kedua ukuran. Periksa sinkronisasi audio dan tepi karakter pada hasil render.

## Fase 4 — Primitif fourth wall

- `point` memakai pose tunjuk dan highlight sederhana pada titik target.
- `freeze` menahan frame dengan zoom opsional. Gabungkan segmen dengan `concat` dan jaga sinkronisasi audio ketika klip berjalan kembali.
- `look_camera` memakai pose `menghadap_kamera` dengan animasi skala ringan.
- `break_frame` mengomposisikan karakter melintasi tepi kanvas sementara footage tetap penuh.

Selesai ketika contoh `b1`–`b7` ter-render penuh dan audio tetap sinkron setelah freeze.

## Fase 5 — API Go

Sediakan endpoint simpan dan muat timeline, mulai job render dengan mode preview atau final, serta baca status dan hasil render. Gunakan konvensi API AutoCut agar hasil dapat diputar atau diunduh dari frontend.

Selesai ketika timeline dapat disimpan dan dimuat lagi, serta kedua mode render dapat dipicu, dipantau, dan diambil hasilnya lewat HTTP.

## Fase 6 — Editor dan preview Vue 3

Samakan tipe TypeScript dengan kontrak Go. Buat preview kasar dengan elemen `<video>` dan overlay SVG yang mengikuti `currentTime`. Hubungkan editor untuk menambah, menghapus, mengurutkan, dan mengubah `t`, pose, posisi dan ukuran Xish, serta `line`. Sediakan tombol render preview dan final dengan indikator status.

Selesai ketika user dapat membuka klip, menata beat, melihat preview kasar, dan merender MP4 dari editor tanpa menyunting JSON.

## Setelah MVP

Jika user meminta kelanjutan, urutan yang disarankan adalah bantuan pemetaan beat dari naskah user dengan transkrip whisper.cpp dan character bible, termasuk validasi serta retry, suara karakter lewat TTS atau rekaman dengan antarmuka yang dapat diganti, pemilihan momen dari volume, perubahan scene, atau kata kunci, lalu render karakter sebagai lapisan transparan terpisah.
