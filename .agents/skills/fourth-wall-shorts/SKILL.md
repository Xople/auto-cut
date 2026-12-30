---
name: fourth-wall-shorts
description: Rujukan kontrak timeline v1 dan penyutradaraan beat untuk Shorts AutoCut berdasarkan naskah pengguna, satu klip, dan karakter SVG Xish. Gunakan saat membuat atau meninjau timeline, menghitung freeze, atau menyamakan perilaku editor Vue dan renderer FFmpeg.
---

# Konvensi Fourth Wall Shorts

Gunakan naskah yang ditulis user, satu klip sumber, dan karakter SVG Xish untuk membuat MP4 9:16. Setel timeline baru ke 60 fps dan sertakan cover JPG vertikal di folder ekspor bersama MP4 final. Naskah menjadi acuan utama untuk dialog, aksi, dan urutan beat.

Untuk klip landscape, buat timeline baru dengan `clip.layout` bernilai `blur_landscape`. Isi kanvas dengan salinan footage yang diperbesar dan diburamkan. Tampilkan footage tajam di tengah-atas (`y = 456..1368` pada `1080×1920`) dengan skala layer `1,5×` dan zoom internal `1×` (jendela tajam `1080×912`), sehingga menyisakan ruang aman di bawahnya untuk subtitle di atas area UI platform. Saat fokus beralih ke footage, posisikan Xish setengah badan ukuran presenter (`height ≈ 0.30`), tegak miring serong kanan (`≈ −22°`), menempel dalam di pojok kiri bawah jendela footage (`anchor.x ≈ 0.08`) dengan bagian pinggang ke bawah terpotong rapi pada garis bawah footage. Kembalikan ke pose presenter secara mulus (tween posisi, sudut, dan batas potong `≈ 0,28–0,30 detik`) saat ada interaksi atau balon penjelasan, tanpa patahan satu frame. Potong langsung ke shot berikutnya alih-alih menyisipkan `freeze` yang membuat jeda hening, kecuali bila naskah secara eksplisit meminta tahan frame dramatis. Gunakan caption naskah sebagai teks utama dengan font default `JetBrains Mono` di dalam batas safe zone TikTok, YouTube Shorts, dan Instagram Reels.

## Hook dan cover

Untuk membuat atau mengaudit cover, ikuti [skill cover-generation](../cover-generation/SKILL.md). Aturan berikut menjadi batas naratif dan identitas visual AutoCut.

Buka dari frame pertama dengan pertanyaan, konsekuensi, atau kejutan paling kuat yang benar-benar dijawab oleh naskah. Tunjukkan objeknya agar pembuka terbaca juga saat suara mati. Bila kalimat pertama sudah kuat, pakai langsung. Untuk pembuka dari bagian lain rekaman, pilih kutipan pendek yang utuh maknanya, lalu potong langsung ke awal cerita. Hitung ulang waktu subtitle dan aksi Xish dari sambungan itu.

Pilih satu detail visual yang menjawab hook. Pada cover Doom, perangkat kecil yang menjalankan game memberi arti konkret pada pertanyaan “semua benda?”. Untuk cerita tentang animasi Cuphead, satu pose yang beralih dari sketsa pensil ke tinta dan warna menjelaskan tekniknya. Pilih detail lain untuk cerita lain.

Susun thumbnail mengikuti **gaya paten AutoCut** di [skill cover-generation](../cover-generation/SKILL.md#susun-komposisi-gaya-paten-autocut): latar solid bertema dunia subjek di atas dan bawah, blok tipografi rata kiri (`eyebrow` kapital + hook 2 baris kontras dalam satu keluarga font di `x = 72..920`, `y = 250..565`), pita bukti gameplay asli membentang penuh tepi-ke-tepi (`x = 0..1080`, `y ≈ 668..1555`) dalam mode tunggal atau split atas-bawah untuk perbandingan remake/before-after, serta Xish kecil (`nunjuk-closed`) di pojok kiri bawah pita gambar menunjuk ke detail bukti — tanpa mockup bezel HP, kartu statistik mengambang, atau ornamen tambahan.

Periksa hasil pada lebar 180–270 piksel. Tutupi judul sejenak: apakah gambar masih memberi petunjuk spesifik tentang cerita? Baca kembali setiap kata, periksa wajah, tangan, identitas Xish dan tepi crop. Jika bukti tenggelam, perbesar atau ganti gambar utama sebelum menambah ornamen. [Spesifikasi ekspor](references/rendering.md#ekspor-final-dan-cover)

## Musik dan perpindahan scene

Ikuti pilihan musik eksplisit dari user untuk ekspor tersebut. Gunakan [Night Light](assets/audio/night-light.ogg), instrumental lo-fi santai, sebagai BGM default. Untuk suasana ceria dan ringan, tersedia pilihan *Boba Date* oleh Stream Café. Ambil dari `D:/Videos/TxShd/Music/stream-cafe-boba-date.m4a` atau cache DropLoad `storage/downloads/materials/bgm/stream-cafe-boba-date.m4a`. Ukur level lagu yang dipilih dan sesuaikan gain dengan narasi. Jaga narasi di depan. Pada setiap cut editorial ke shot atau adegan baru, termasuk dari hook ke cerita, bunyikan [klik transisi](assets/audio/scene-click.flac) satu kali pada gain linear 0,5. Pergantian subtitle dan gerakan Xish dalam shot yang sama tetap mengalir tanpa klik tambahan. [Panduan mixing](references/rendering.md#mix-narasi-musik-dan-klik)

## Bersihkan rekaman sebelum menyusun timeline

Untuk video dari voice-over, tandai timecode yang terdengar kacau, berulang tanpa sengaja, atau menghasilkan transkripsi janggal. Periksa potongan rekaman bersama kalimat sebelum dan sesudahnya. Jika ucapannya jelas tetapi transkripsinya keliru (terutama nama atau istilah asing), koreksi teks dan pertahankan audio. Jika teks muncul sewaktu rekaman hening, hapus teks tersebut.

Langsung potong fragmen suara yang terbukti melantur atau artikulasinya tetap tidak dapat dipahami. Ambil batas terpendek yang menjaga kata tetangga dan makna kalimat. Dengarkan sambungannya, lalu gunakan audio hasil edit sebagai acuan hook, subtitle, gerak mulut Xish, cut footage, dan SFX. Catat bagian yang dipangkas beserta total durasinya saat menyerahkan video.

## Dari naskah ke timeline

Jadikan gameplay atau trailer bergerak sebagai visual utama untuk pembuka, contoh, dan penutup. Siapkan beberapa shot yang memperlihatkan aksi atau fitur yang disebut narator. Pakai gambar diam seperlunya untuk bukti spesifik seperti sampul edisi, potret, atau data, lalu kembali ke footage. Pan dan zoom pada gambar diam hanya membantu penekanan. Periksa beberapa titik di sepanjang ekspor untuk memastikan tiap contoh utama memperlihatkan gerakan dari sumber video.

1. Baca naskah bersama klip sumber. Petakan dialog Xish ke `say.line` dengan kata-kata asli dari naskah (pecah ke potongan pendek 1–2 baris agar selalu muat di safe zone), lalu terjemahkan arahan aksi ke beat seperti `point`, `look_camera`, atau `break_frame`. Hindari `freeze` yang memutus ritme kecuali diminta secara eksplisit; langsung potong antar-shot agar tempo tetap rapat.
2. Pertahankan urutan dialog dan aksi. Tempatkan `t` pada momen sumber yang dirujuk naskah dan periksa hasil timing di waktu output. Jika naskah memberi cue yang ambigu dan pilihan timing atau aksi bisa mengubah maksudnya, minta klarifikasi sebelum menetapkan beat.
3. Gunakan dialog tambahan atau revisi hanya ketika diminta user. Untuk proyek yang belum memiliki naskah, minta naskahnya sebelum menyusun timeline produksi.

Gunakan balon Xish saat penonton perlu mengenali subjek yang disebut narator. Untuk orang atau karakter, pilih potret terverifikasi atau cuplikan resmi dari versi game yang sedang dibahas. Untuk studio, tim, turnamen, atau game, gunakan logo aslinya. Tampilkan satu identitas pada penyebutan pertama yang penting. Bila subjek sudah jelas di footage, teruskan dengan caption. Jaga proporsi logo dan pilih crop wajah yang terbaca di ponsel. Tempatkan balon di ruang kosong agar wajah, HUD, dan aksi utama tetap terlihat.

## Referensi teknis

- Baca [aturan timeline dan beat](references/timeline-v1.md) saat menulis atau memvalidasi beat, membuat fixture, atau mengimplementasikan Go dan TypeScript. [JSON Schema](references/timeline-v1.schema.json) menetapkan bentuk data. Validasi lintas beat, media, dan waktu mengikuti aturan timeline.
- Gunakan fixture untuk melihat bentuk beat dan memeriksa hasil `Resolve`. Untuk produksi, isi dialog dan aksi dari naskah user dan pakai `clip.asset_id` dari aset video yang sudah diimpor. [Contoh b1–b7](references/b1-b7.json)
- Baca [aturan render](references/rendering.md) saat menyiapkan aset pose, menyusun filter FFmpeg, atau memeriksa kesesuaian output.
- Untuk mengerjakan engine secara bertahap, gunakan [skill implementasi AutoCut](../autocut-fourth-wall-shorts/SKILL.md).
