---
name: cover-generation
description: Buat atau perbaiki cover Shorts AutoCut 1080x1920 yang spesifik, handcrafted, dan tidak terlihat slop AI. Gunakan saat membuat cover atau thumbnail, memilih arah visual, menulis prompt gambar, menyusun tipografi, maupun mengaudit cover Cuphead/Xish yang terlihat seperti poster AI generik.
---

# Cover Generation AutoCut

Buat cover yang menjelaskan cerita pada satu kejutan visual. Satu cover terdiri dari **satu hook, satu subjek, dan satu bukti**. Jangan membuat poster suasana yang hanya boleh cocok untuk topik tersebut.

## Input wajib

Kumpulkan sebelum menghasilkan gambar:

- Hook final, idealnya 3–7 kata.
- Naskah atau klip sumber yang menjadi acuan.
- Satu detail visual yang benar-benar menjawab hook.
- Referensi karakter, logo, atau frame sumber resmi.
- Path output `<nama>-Cover-vN.jpg`.

Bila bukti visual atau referensi subjek belum ada, tanyakan atau cari sumbernya. Jarang mengarang gameplay, proses animasi, logo, atau detail karakter.

## Pilih satu strategi visual

| Strategi | Pakai ketika | Cara membuat |
| --- | --- | --- |
| Bukti langsung | Ada frame atau objek nyata yang menjelaskan hook | Crop frame sumber, pertahankan detail asli, tambahkan satu anotasi |
| Perbandingan proses | Cerita membahas perubahan, teknik, before/after, atau transformasi | Samakan silhouette dan crop pada tiap tahap; bedakan hanya media atau tahap yang dimaksud |
| Ilustrasi editorial | Tidak ada footage yang cukup, tetapi ide dari naskah spesifik | Gambar satu momen konkret dari naskah; jangan mengembangkannya menjadi dunia baru |

Pilih satu strategi. Jangan mencampur frame gameplay, ilustrasi, dan ornamen tanpa alasan naratif. Saat mengambil bukti dari cover lama, crop ulang sampai judul, bingkai, dan elemen lama tidak tersisa.

## Kunci identitas visual

Sebelum prompting, tulis singkat:

- Silhouette, proporsi wajah, bentuk tubuh, kostum, dan warna yang tidak boleh berubah.
- Satu objek yang menjadi fokus cerita.
- Palet maksimal empat warna yang berasal dari subjek atau aset AutoCut.
- Teknik gambar yang konsisten: cel flat, tinta bersih, gouache, atau frame sumber asli.

Periksa hasil terhadap referensi. Jangan mencampur desain karakter lain, mengubah anatomi, menambah jari, atau mengganti prop khas. Jangan memakai gaya 3D mengilap untuk subjek yang identitasnya 2D.

## Susun komposisi

Gunakan kanvas `1080×1920` dan patuhi safe zone gabungan platform:

- Area penting: `x = 80..920`, `y = 250..1500`.
- Hook: maksimal dua baris, satu keluarga font, dua weight.
- Bukti visual: minimal sekitar 55% dari tinggi area aman.
- Xish: kecil sebagai reaksi, bukan stiker dekoratif; arahkan pandangan atau telunjuk ke bukti.
- Latar: satu bidang atau satu setting yang sederhana. Area kosong adalah bagian komposisi.

Susunan awal yang boleh dipakai:

1. Hook di `y = 280..560`.
2. Bukti visual di `y = 580..1270`.
3. Reaksi Xish di kiri bawah, seluruh bagian penting tetap di atas `y = 1500`.

Geser susunan bila karakter atau objek membutuhkan ruang. Jangan memaksa template bila hierarki cerita lebih jelas dengan crop rapat atau komposisi asimetris.

## Larangan anti-slop

Tolak hasil yang memakai satu atau lebih dari berikut tanpa fungsi naratif yang jelas:

- Bingkai poster vintage, kertas distressed, sepia, grunge, atau art-deco ornament.
- Sunburst, garis kecepatan acak, bintang, sparkle, confetti, atau panah dekoratif.
- Tipografi hasil AI, huruf yang dihasilkan di dalam gambar, atau teks miring yang sulit dibaca.
- Tumpukan outline, drop shadow tebal, glow, gradasi metalik, atau lebih dari dua font.
- Satu karakter dikelilingi terlalu banyak properti dan latar yang tidak disebut naskah.
- Sketsa longgar yang tidak menunjukkan tahap proses secara terbaca.
- Campuran vector mengilap, painterly background, dan coretan pensil tanpa alasan.
- Watermark, logo palsu, label kecil, atau teks mikro yang tidak terbaca pada lebar 240 px.

Bila cerita memang tentang teknik campuran, jadikan perbedaannya sebagai bukti utama dan pertahankan bentuk karakter tetap sama di setiap tahap.

## Buat artwork tanpa teks

Gunakan ImageGen atau sumber gambar resmi. Minta gambar utama saja; tambahkan hook dan label belakangan agar huruf selalu benar.

Prompt dasar:

```text
Create one clean vertical editorial illustration for a Shorts cover.
Story proof: [satu detail yang menjawab hook].
Subject reference: [deskripsi karakter/prop dari aset resmi].
Composition: [crop, posisi subjek, arah pandangan, area kosong untuk hook].
Medium: [cel flat / tinta dan pensil / frame sumber asli].
Palette: [maksimal empat warna].
Keep the subject identity, proportions, and key props unchanged.
No text, no letters, no logo, no poster frame, no distressed paper,
no sepia, no grunge, no sunburst, no decorative sparks, no extra characters,
no glossy 3D shading, no random props, no watermark.
```

Untuk proses gambar, gunakan satu prompt yang eksplisit:

```text
Show the same character silhouette three times or in three clearly divided
stages: graphite construction, clean black ink, then flat cel color.
Keep the pose, face, crop, and proportions identical across all stages.
The transition from pencil to ink to color must be obvious at thumbnail size.
```

## Contoh arah Cuphead

Untuk hook `Kok kayak karton 1930-an?`:

- Pakai referensi karakter resmi, bukan improvisasi proporsi.
- Crop rapat pada kepala Cuphead, sedotan, dan satu tangan yang memegang pensil.
- Tunjukkan transisi pensil → tinta → warna pada bagian yang sama dari wajah atau silhouette.
- Gunakan background ivory polos dengan satu garis konstruksi biru pucat.
- Pakai merah Cuphead, ivory, hitam tinta, dan biru pensil.
- Jangan pakai pelabuhan, awan, bingkai sign, atau tulisan `CUPHEAD` raksasa.
- Tambahkan teks `Kok kayak` dan `Karton 1930-an?` belakangan dengan satu font lokal yang jelas.
- Tempel Xish asli di kiri bawah, menunjuk ke transisi, tanpa border stiker atau bayangan besar.

## Gate kualitas

Periksa urutan berikut sebelum ekspor:

1. **Uji cerita**: tutup hook. Apakah gambar masih memberi petunjuk spesifik tentang video?
2. **Uji ukuran kecil**: lihat pada lebar 180–270 px. Bukti dan ekspresi harus tetap terbaca.
3. **Uji spesifik**: tanya, “Bisakah cover ini dipakai untuk sepuluh video lain?” Bila ya, gambar terlalu generik.
4. **Uji hierarki**: pembaca harus melihat subjek/bukti, lalu hook, lalu reaksi. Jangan terbalik.
5. **Uji aman**: tidak ada teks, wajah, tangan, atau bukti penting di luar area aman.
6. **Uji identitas**: bandingkan silhouette, wajah, kostum, warna, dan prop dengan referensi.
7. **Uji konsisten**: semua elemen memakai teknik gambar yang sama atau perbedaan tekniknya memang menjadi bukti.
8. **Uji fungsi**: hapus elemen yang tidak menjawab hook. Bila cover tidak berubah, elemen itu tidak diperlukan.
9. **Uji teks**: ejaan, line break, kontras, dan ukuran dibaca ulang setelah tipografi ditambahkan.

Jangan menambah ornamen untuk menutupi komposisi yang lemah. Perbaiki crop, ukuran subjek, atau pilihan bukti.

## Ekspor

Simpan artwork sumber dan hasil akhir di folder ekspor AutoCut. Ekspor JPEG `1080×1920`, sRGB, kualitas 90–95 tanpa watermark. Verifikasi dimensi dengan `ffprobe` atau alat metadata yang tersedia, lalu buka ulang hasil JPEG untuk memeriksa warna dan crop.

Untuk aturan safe zone dan penamaan output, ikuti [rendering fourth-wall-shorts](../fourth-wall-shorts/references/rendering.md#ekspor-final-dan-cover).
