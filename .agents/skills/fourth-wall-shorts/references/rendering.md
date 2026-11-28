# Aturan render

## Aset Xish

Sumber aset adalah `BRollEngine/src/lib/xish.tsx` di checkout BRollEngine. Registry timeline punya empat pose `netral`, `kaget`, `nunjuk`, dan `menghadap_kamera`. Setiap pose membutuhkan varian mulut `closed` dan `open` dengan viewport dan anchor yang identik agar swap tidak membuat karakter bergeser. Semua pose memakai viewport seragam. Lihat [audit aset Xish](../../autocut-fourth-wall-shorts/references/phase-0-audit.md) untuk preset yang sudah ada dan keputusan visual yang perlu dikonfirmasi sebelum mengubah atau mengekspor aset.

Untuk pose tunjuk, gunakan varian [mulut tertutup](../assets/xish/nunjuk-closed.svg) dan [mulut terbuka](../assets/xish/nunjuk-open.svg). Telunjuk mengarah ke kanan dan bisa dicerminkan bersama seluruh karakter. Tempatkan target di sepanjang arah jari.

Gunakan SVG sumber untuk preview Vue. Untuk FFmpeg, gunakan `resvg` agar PNG memiliki alpha pada 2× dimensi tampilan untuk mode render yang dipilih. Jika ukuran pose berubah dalam beat, rasterisasi berdasarkan ukuran tampil terbesar. Pakai satu entri cache untuk kombinasi hash isi SVG, pose, varian mulut, dan ukuran raster. Turunkan ukuran ke dimensi tampil saat komposisi.

## Video dan audio

- Preview menghasilkan 540×960 dan final 1080×1920. Keduanya MP4 H.264 dengan AAC dan memakai FPS serta timing dari timeline. Pada layout `cover`, scale dan crop klip di tengah. Pada `blur_landscape`, singkirkan bilah hitam bawaan jika ada, lalu ambil kedua lapisan dari frame aktif yang sama. Lapisan bawah memenuhi 9:16 dengan blur dan sedikit peredupan. Lapisan atas memakai rasio asli landscape, rata tengah, selebar kanvas dengan zoom 1,30× relatif terhadap lebar pas kanvas dan crop simetris dalam jendela landscape di tengah kanvas. Gunakan satu jalur audio. Sinkronkan cut, seek, dan freeze di kedua lapisan. Gunakan piksel persegi dan cadence CFR.
- Potong sumber sesuai trim. Pada segmen bergerak, gunakan video dan audio dari rentang sumber yang sama. Pada segmen freeze, tahan frame yang ditunjuk `Resolve` dan sisipkan audio hening sepanjang hold. Klip tanpa audio memakai jalur hening. Samakan parameter tiap segmen, gunakan audio 48 kHz, dan reset PTS tiap segmen ke nol sebelum `concat` video dan audio.
- Untuk `say`, ukur RMS dari satu jendela audio per frame output sebelum encode AAC. Ukur dari sampel setiap kanal dengan skala penuh 1. Gunakan `open` saat RMS setara atau lebih tinggi dari −35 dBFS, selain itu gunakan `closed`. Hening selama freeze menggunakan `closed`. Tampilkan `line` sebagai caption teks biasa selama interval `say`. Escape isi caption untuk format yang dipakai FFmpeg.
- Gunakan `-filter_complex_script` dengan filter graph yang ditulis ke file. Saat FFmpeg gagal, kembalikan baris terakhir stderr yang berisi teks. Verifikasi durasi, resolusi, serta stream output dengan `ffprobe`. Periksa potongan di sekitar freeze untuk memastikan audio bergerak kembali bersama frame sumber.

## Lapisan dan efek

1. Gambar latar, lalu klip dengan zoom hold jika ada. Zoom mempertahankan pusat gambar dan berhenti saat hold selesai.
2. Untuk `break_frame`, geser Xish melewati tepi kanvas terdekat hingga sebagian tubuh keluar layar, lalu kembali ke penempatan aktif. Footage mengisi kanvas sepanjang beat.
3. Gambar highlight `point` pada titik yang mengikuti zoom dan posisi klip. Sembunyikan highlight saat zoom menempatkan target di luar area klip yang terlihat. Gunakan arah pose tunjuk ke sisi target dengan pencerminan horizontal bila perlu.
4. Gambar karakter di atas klip dan highlight. Pada shot yang menonjolkan footage, gunakan pose kecil di sisi kiri pada pertengahan tinggi kanvas. Putar tubuh 180° terhadap titik kaki agar telinga mengarah ke bawah. Beri ayunan ringan bila cocok dengan tempo shot. Pada `enter` dan `exit`, geser dari atau ke luar sisi terdekat berdasarkan anchor normal. Untuk `look_camera`, naikkan skala dari 1 ke 1,06 hingga pertengahan aksi lalu kembali ke 1, dengan mempertahankan anchor aktif. Saat efek bertumpuk, tentukan posisi `break_frame` sebelum menerapkan skala `look_camera` dan translasi masuk atau keluar.
5. Letakkan caption naskah langsung di atas footage dengan kontras yang cukup. Saat narasi menyebut poin penting, munculkan aksen visual singkat yang menjelaskannya. Contohnya, isi satu dari empat bagian saat menyebut 25%, atau tandai objek asli saat frame ditahan. Sesuaikan anchor, ukuran, dan arah pandang Xish dengan subjek serta ruang kosong pada shot tersebut. Cek frame awal, tengah, dan akhir shot untuk menjaga wajah dan caption tetap terbaca.

## Highlight dan logo

Gunakan [balon SVG Xish](../assets/xish/highlight-bubble.svg) sebagai dasar anotasi. Bentuk telinga, kontur tinta plum, bidang putih, dan bayangan lavender mengikuti karakter. Sisipkan angka atau ilustrasi kecil pada badan balon. Contohnya, warnai satu dari empat tiket saat narasi menyebut 25%. Letakkan balon pada ruang yang ditunjuk Xish, lalu keluarkan saat perhatian kembali ke footage.

Saat identitas penting untuk mengenali subjek, pakai logo dari aset proyek atau sumber resmi. Pertahankan bentuk, proporsi, dan warna logo. Untuk wordmark berwarna terang, tambahkan alas gelap di dalam balon. Tampilkan satu logo pada satu momen. Utamakan penyebutan pertama atau perubahan konteks seperti kemenangan tim. Periksa keterbacaan di ukuran ponsel dan hindari menutupi wajah, objek yang ditunjuk, serta caption.

## Preview editor

Gunakan `<video>` untuk klip dan overlay SVG untuk Xish. Pada segmen bergerak, petakan `currentTime` ke waktu output melalui rentang sumber dan offset segmen. Saat freeze, tahan video pada waktu sumber yang sama dan gunakan jam preview untuk melanjutkan overlay hingga hold selesai. Saat seek, pilih segmen dari posisi output agar dua hold pada frame sumber yang sama tetap bisa dipratinjau secara terpisah.
