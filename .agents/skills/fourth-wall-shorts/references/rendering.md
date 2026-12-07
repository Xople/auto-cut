# Aturan render

## Aset Xish

Sumber aset adalah `BRollEngine/src/lib/xish.tsx` di checkout BRollEngine. Registry timeline punya empat pose `netral`, `kaget`, `nunjuk`, dan `menghadap_kamera`. Setiap pose membutuhkan varian mulut `closed` dan `open` dengan viewport dan anchor yang identik agar swap tidak membuat karakter bergeser. Semua pose memakai viewport seragam. Lihat [audit aset Xish](../../autocut-fourth-wall-shorts/references/phase-0-audit.md) untuk preset yang sudah ada dan keputusan visual yang perlu dikonfirmasi sebelum mengubah atau mengekspor aset.

Untuk pose tunjuk, gunakan varian [mulut tertutup](../assets/xish/nunjuk-closed.svg) dan [mulut terbuka](../assets/xish/nunjuk-open.svg). Telunjuk mengarah ke kanan dan bisa dicerminkan bersama seluruh karakter. Tempatkan target di sepanjang arah jari.

Gunakan SVG sumber untuk preview Vue. Untuk FFmpeg, gunakan `resvg` agar PNG memiliki alpha pada 2× dimensi tampilan untuk mode render yang dipilih. Jika ukuran pose berubah dalam beat, rasterisasi berdasarkan ukuran tampil terbesar. Pakai satu entri cache untuk kombinasi hash isi SVG, pose, varian mulut, dan ukuran raster. Turunkan ukuran ke dimensi tampil saat komposisi.

## Video dan audio

- Preview menghasilkan 540×960 dan final 1080×1920. Keduanya MP4 H.264 dengan AAC dan memakai FPS serta timing dari timeline. Pada layout `cover`, scale dan crop klip di tengah. Pada `blur_landscape`, singkirkan bilah hitam bawaan jika ada (`cropdetect` / crop), lalu ambil kedua lapisan dari frame aktif yang sama. Lapisan bawah memenuhi 9:16 dengan blur dan sedikit peredupan. Lapisan atas memakai **skala layer `1,5×`** dari tinggi pas-lebar 16:9 (`1080×912` pada `1080×1920`, hasil `scale=1620:912, crop=1080:912`) dengan **zoom internal `1×`** (tanpa crop vertikal tambahan pada segmen bergerak), diposisikan di `y = 456..1368` agar tetap di bawah safe margin atas (`250 px`) sekaligus menyisakan ruang bersih untuk subtitle di atas area UI bawah (`y ≤ 1500 px`). Gabungkan narasi, BGM, dan SFX ke satu stream audio final. Sinkronkan cut, seek, dan freeze (bila ada) di kedua lapisan. Gunakan piksel persegi dan cadence CFR.
- Potong sumber sesuai trim. Utamakan potongan langsung antar-shot tanpa `freeze` bila jeda tahan akan terasa mematahkan ritme. Jika beat `freeze` memang digunakan, tahan frame yang ditunjuk `Resolve` dan sisipkan audio hening sepanjang hold. Pada segmen bergerak, gunakan video dan audio dari rentang sumber yang sama. Klip tanpa audio memakai jalur hening. Samakan parameter tiap segmen, gunakan audio 48 kHz, dan reset PTS tiap segmen ke nol sebelum `concat` video dan audio.
- Untuk `say`, ukur RMS narasi per frame output sebelum mencampur musik dan SFX, agar mulut mengikuti pembicara. Ukur dari sampel setiap kanal dengan skala penuh 1. Gunakan `open` saat RMS setara atau lebih tinggi dari −35 dBFS, selain itu gunakan `closed`. Hening selama freeze menggunakan `closed`. Tampilkan `line` sebagai subtitle dengan **font default `JetBrains Mono`** (`jetbrains-mono-700.ttf` dari bundle font AutoCut), ukuran `~35–36 px` pada 1080×1920, kontras tinggi (isi putih + stroke gelap + bayangan lembut). Escape isi caption untuk format yang dipakai FFmpeg.
- Gunakan `-filter_complex_script` dengan filter graph yang ditulis ke file. Saat FFmpeg gagal, kembalikan baris terakhir stderr yang berisi teks. Verifikasi durasi, resolusi, serta stream output dengan `ffprobe`.

## Mix narasi, musik, dan klik

Bentangkan loop Night Light dari awal hook sampai akhir video. Turunkan musik di bawah dialog dengan ducking yang lembut dan akhiri dengan fade-out. Sebagai titik awal, tempatkan musik sekitar 12–18 dB di bawah narasi saat berbicara, lalu sesuaikan dengan rekaman. Loop bawaan berdurasi 48 detik pada 80 BPM.

Tempatkan awal sampel klik pada frame pertama shot baru di timeline output setelah memperhitungkan hook dan freeze. Terapkan gain linear 0,5 (sekitar −6,02 dB terhadap aset asli) pada jalur klik sebelum pencampuran. Ekspor AAC stereo 48 kHz, jaga true peak akhir di bawah −1 dBTP, dan periksa klik pada sambungan hook serta narasi yang paling pelan.

## Ekspor final dan cover

Render gerak Xish, teks, dan transisi pada cadence timeline sejak komposisi. Dengan default 60 fps CFR, hitung posisi per 1/60 detik dan pertahankan tempo asli rekaman serta footage arsip. Periksa frame rate stream video utama, durasi audio, dan sambungan hook ke narasi.

Ekspor pasangan `<nama>.mp4` dan `<nama>-Cover.jpg` (1080×1920, sRGB) dalam direktori yang sama. Jaga judul dan objek utama cover di bagian tengah agar tetap terbaca saat thumbnail diperkecil atau dipotong. Untuk cover, terapkan area aman `x = 80..920` dan `y = 250..1500`, periksa hasil pada lebar 180–270 px, lalu pastikan gambar masih menjelaskan cerita ketika hook ditutupi. Tambahkan teks setelah artwork selesai agar huruf tidak rusak; jangan memasukkan teks penting ke dalam hasil image generation. Untuk pemutar lokal yang mendukung poster MP4, JPEG yang sama dapat disematkan sebagai `attached_pic` dengan video utama sebagai stream default.

## Safe Zone Platform (TikTok, YouTube Shorts, Instagram Reels)

Pada kanvas acuan `1080×1920`, semua teks subtitle dan elemen informasi penting (termasuk balon highlight) wajib menghormati batas toleransi gabungan tiga platform:

| Tepi | Area terlarang (UI platform) | Batas aman wajib |
| --- | --- | --- |
| Atas | `0 – 250 px` (~13%) | `y ≥ 250 px` |
| Bawah | `1500 – 1920 px` (420 px / ~22% — deskripsi, tombol audio, navigasi) | `y ≤ 1500 px` |
| Kanan | `920 – 1080 px` (160 px / ~15% — tombol Like, Komentar, Share, Audio) | `x ≤ 920 px` |
| Kiri | `0 – 80 px` (~7,5% — tepi layar melengkung) | `x ≥ 80 px` |

- Tempatkan subtitle `JetBrains Mono` pada jalur `y = 1386..1498 px` dengan lebar maksimum `760 px` dan selalu terjepit dalam `x ∈ [84, 920]`, maksimal 2 baris per beat `say`.
- Tempatkan balon highlight di sisi kanan Xish dengan batas kanan balon `≤ 920 px` agar tidak tertutup kolom ikon kanan TikTok/Shorts/Reels.

## Lapisan dan efek

1. Gambar latar blur, lalu klip tajam `1,5×` (`y = 456..1368`) dengan zoom hold jika ada.
2. Untuk `break_frame`, geser Xish melewati tepi kanvas terdekat hingga sebagian tubuh keluar layar, lalu kembali ke penempatan aktif. Footage mengisi jendela kanvas sepanjang beat.
3. Gambar highlight `point` (balon Xish) pada area yang ditunjuk Xish di dalam safe zone kanan (`x ≤ 920 px`). Gunakan arah pose tunjuk ke sisi target dengan pencerminan horizontal bila perlu.
4. Gambar karakter di atas klip dan highlight:
   - **Fokus footage (setengah badan pojok kiri bawah)**: tampilkan Xish tegak (tidak terbalik) ukuran presenter (`height ≈ 0.30`), **miring serong kanan (`≈ −22°` + ayunan napas lembut ±2°)**, menempel dalam di pojok kiri bawah jendela footage (`anchor.x ≈ 0.08`), dengan pinggang ke bawah terpotong rapi di batas bawah jendela footage (`y ≤ 1368`). Saat `enter` pada mode ini, munculkan Xish naik halus dari balik batas bawah footage.
   - **Transisi mulus Xish ↔ balon penjelasan**: jangan pernah memindahkan Xish secara patah dalam 1 frame. Lakukan **tween halus `0,28–0,30 detik` (`easeInOutCubic`)** untuk posisi `x`/`y`, sudut rotasi (`−22° ↔ 0°`), ukuran, dan pelepasan batas potong bawah (`clip_bottom`), ditambah efek *squash-and-stretch* ringan (`0,20 detik`) saat ganti pose. Sinkronkan kemunculan balon highlight dengan stagger singkat (`~0,08 detik`) memakai **spring scale (`0,72 → 1,02 → 1,0`) + slide pendek searah jari telunjuk + fade-in**, serta ease-out halus saat keluar.
   - Pada `enter` dan `exit` mode presenter, geser dari atau ke luar sisi terdekat berdasarkan anchor normal. Untuk `look_camera`, naikkan skala dari 1 ke 1,06 hingga pertengahan aksi lalu kembali ke 1, dengan mempertahankan anchor aktif. Saat efek bertumpuk, tentukan posisi `break_frame` sebelum menerapkan skala `look_camera` dan translasi masuk atau keluar.
5. Letakkan subtitle naskah (`JetBrains Mono`) di jalur aman bawah (`y = 1386..1498 px`) dengan kontras tinggi. Cek frame awal, tengah, transisi Xish-ke-balon, dan safe zone overlay sebelum merilis output.

## Highlight dan logo

Gunakan [balon SVG Xish](../assets/xish/highlight-bubble.svg) sebagai dasar anotasi. Bentuk telinga, kontur tinta plum, bidang putih, dan bayangan lavender mengikuti karakter. **Minimalkan teks kecil-kecil di dalam balon**: hindari sub-judul panjang, badge mikro, atau label kecil di dalam grafik. Tampilkan hanya angka/judul besar yang langsung terbaca di ponsel, ikon/logo, atau ilustrasi sederhana (misalnya 4 kotak tiket polos dengan 1 terisi centang untuk 25%, atau bar proporsi polos tanpa teks kecil di dalamnya). Letakkan balon pada ruang yang ditunjuk Xish (`x ≤ 920 px`), lalu keluarkan secara halus saat perhatian kembali ke footage.

Saat identitas penting untuk mengenali subjek, pakai logo dari aset proyek atau sumber resmi. Pertahankan bentuk, proporsi, dan warna logo. Untuk wordmark berwarna terang, tambahkan alas gelap di dalam balon. Tampilkan satu logo pada satu momen. Utamakan penyebutan pertama atau perubahan konteks seperti kemenangan tim. Periksa keterbacaan di ukuran ponsel dan hindari menutupi wajah, objek yang ditunjuk, safe zone kanan, serta subtitle.

## Preview editor

Gunakan `<video>` untuk klip dan overlay SVG untuk Xish. Pada segmen bergerak, petakan `currentTime` ke waktu output melalui rentang sumber dan offset segmen. Saat freeze, tahan video pada waktu sumber yang sama dan gunakan jam preview untuk melanjutkan overlay hingga hold selesai. Saat seek, pilih segmen dari posisi output agar dua hold pada frame sumber yang sama tetap bisa dipratinjau secara terpisah.
