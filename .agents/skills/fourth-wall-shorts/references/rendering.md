# Aturan render

## Aset Xish

Sumber aset adalah `BRollEngine/src/lib/xish.tsx` di checkout BRollEngine. Registry timeline punya empat pose `netral`, `kaget`, `nunjuk`, dan `menghadap_kamera`. Setiap pose membutuhkan varian mulut `closed` dan `open` dengan viewport dan anchor yang identik agar swap tidak membuat karakter bergeser. Semua pose memakai viewport seragam. Lihat [audit aset Xish](../../autocut-fourth-wall-shorts/references/phase-0-audit.md) untuk preset yang sudah ada dan keputusan visual yang perlu dikonfirmasi sebelum mengubah atau mengekspor aset.

Gunakan SVG sumber untuk preview Vue. Untuk FFmpeg, gunakan `resvg` agar PNG memiliki alpha pada 2× dimensi tampilan untuk mode render yang dipilih. Jika ukuran pose berubah dalam beat, rasterisasi berdasarkan ukuran tampil terbesar. Pakai satu entri cache untuk kombinasi hash isi SVG, pose, varian mulut, dan ukuran raster. Turunkan ukuran ke dimensi tampil saat komposisi.

## Video dan audio

- Preview menghasilkan 540×960 dan final 1080×1920. Keduanya MP4 H.264 dengan AAC dan memakai FPS serta timing dari timeline. Scale dan crop klip dengan posisi tengah. Gunakan piksel persegi dan cadence CFR.
- Potong sumber sesuai trim. Pada segmen bergerak, gunakan video dan audio dari rentang sumber yang sama. Pada segmen freeze, tahan frame yang ditunjuk `Resolve` dan sisipkan audio hening sepanjang hold. Klip tanpa audio memakai jalur hening. Samakan parameter tiap segmen, gunakan audio 48 kHz, dan reset PTS tiap segmen ke nol sebelum `concat` video dan audio.
- Untuk `say`, ukur RMS dari satu jendela audio per frame output sebelum encode AAC. Ukur dari sampel setiap kanal dengan skala penuh 1. Gunakan `open` saat RMS setara atau lebih tinggi dari −35 dBFS, selain itu gunakan `closed`. Hening selama freeze menggunakan `closed`. Tampilkan `line` sebagai caption teks biasa selama interval `say`. Escape isi caption untuk format yang dipakai FFmpeg.
- Gunakan `-filter_complex_script` dengan filter graph yang ditulis ke file. Saat FFmpeg gagal, kembalikan baris terakhir stderr yang berisi teks. Verifikasi durasi, resolusi, serta stream output dengan `ffprobe`. Periksa potongan di sekitar freeze untuk memastikan audio bergerak kembali bersama frame sumber.

## Lapisan dan efek

1. Gambar latar, lalu klip dengan zoom hold jika ada. Zoom mempertahankan pusat gambar dan berhenti saat hold selesai.
2. Untuk `break_frame`, tampilkan klip pada 80% lebar dan tinggi kanvas, rata atas dan di tengah secara horizontal, dengan area sisanya berwarna gelap `#111111`. Pertahankan clip mask untuk gambar klip. Pusatkan viewport karakter di tengah batas bawah klip pada `(0.5, 0.8)`, dengan tinggi maksimal 40% kanvas selama aksi, sehingga karakter menimpa kedua sisi batas. Selesai aksi, pulihkan ukuran klip dan anchor biasa.
3. Gambar highlight `point` pada titik yang mengikuti zoom dan posisi klip. Sembunyikan highlight saat zoom menempatkan target di luar area klip yang terlihat. Gunakan arah pose tunjuk ke sisi target dengan pencerminan horizontal bila perlu.
4. Gambar karakter di atas klip dan highlight. Pada `enter` dan `exit`, geser dari atau ke luar sisi terdekat berdasarkan anchor normal. Untuk `look_camera`, naikkan skala dari 1 ke 1,06 hingga pertengahan aksi lalu kembali ke 1, dengan mempertahankan anchor aktif. Saat efek bertumpuk, tentukan posisi `break_frame` sebelum menerapkan skala `look_camera` dan translasi masuk atau keluar.
5. Gambar caption di atas komposisi dengan safe area Shorts. Pertahankan teks, target, dan posisi karakter dalam koordinat ternormalisasi pada kedua mode render.

## Preview editor

Gunakan `<video>` untuk klip dan overlay SVG untuk Xish. Pada segmen bergerak, petakan `currentTime` ke waktu output melalui rentang sumber dan offset segmen. Saat freeze, tahan video pada waktu sumber yang sama dan gunakan jam preview untuk melanjutkan overlay hingga hold selesai. Saat seek, pilih segmen dari posisi output agar dua hold pada frame sumber yang sama tetap bisa dipratinjau secara terpisah.
