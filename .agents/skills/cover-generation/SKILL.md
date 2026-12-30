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

## Susun komposisi (Gaya Paten AutoCut)

Gunakan kanvas `1080×1920` dengan **template editorial paten AutoCut** yang bersih, konsisten, dan tanpa kartu/mockup tambahan (lihat acuan resmi [single band Barbie](references/house-cover-single-barbie.jpg) dan [split band Zelda](references/house-cover-split-zelda.jpg)):

- **Latar belakang solid bertema subjek**: satu warna polos di atas dan bawah pita gambar (`y = 0..668` dan `y = 1555..1920`), diambil langsung dari dunia game/subjek (misalnya plum gelap `#53254C`, hijau hutan `#243628`, charcoal gelap `#1E2228`, atau ivory hangat `#F1F2EC`). Jangan memakai tekstur grunge, gradasi ramai, atau pola dekoratif.
- **Blok judul kiri-atas (`x = 72..920`, `y = 250..565`)**:
  1. **Eyebrow** (`y ≈ 265`, huruf kapital, `36–40 px`, bold sans, warna aksen terang atau kontras): nama game/subjek singkat, mis. `ZELDA · OCARINA OF TIME` atau `BARBIE REWIND`.
  2. **Hook baris 1** (`y ≈ 395`, `96–108 px`, satu keluarga font bold seperti `DM Sans Bold` / `Inter Bold`, rata kiri, warna krem/putih hangat di latar gelap atau tinta gelap di latar terang).
  3. **Hook baris 2** (`y ≈ 515`, ukuran dan font identik dengan baris 1, warna aksen khas dunia subjek).
  - Total hook ideal 3–6 kata, maksimal 2 baris, selalu rata kiri, dan seluruh huruf berada di dalam `x = 72..920`.
- **Pita bukti visual penuh kiri-ke-kanan (`x = 0..1080`, `y ≈ 668..1555`)**:
  - **Mode tunggal (single band)**: satu frame gameplay/bukti asli yang tajam, terang, dan langsung menjawab hook, membentang penuh dari tepi kiri ke tepi kanan tanpa bingkai HP, tanpa kartu statistik melayang, dan tanpa border.
  - **Mode perbandingan (split band)**: khusus topik remake/remaster, evolusi, atau before/after — dua frame membentang penuh (`x = 0..1080`) bertumpuk atas-bawah di dalam pita `y ≈ 668..1570` dengan celah tipis horizontal `12–16 px` berwarna latar solid di tengahnya (versi baru/modern di atas, versi lama/asli di bawah, atau sebaliknya sesuai alur cerita).
- **Xish kecil di kiri bawah pita visual (`x ≈ 62..210`, tinggi `~210–240 px`)**:
  - Tempel aset asli Xish pose `nunjuk-closed` menghadap/menunjuk ke kanan ke arah detail bukti, kaki menapak rapi di dekat tepi bawah pita gambar (`y ≈ 1545..1565`).
  - Tanpa outline stiker putih tebal, tanpa drop shadow berat, dan tanpa balon/kartu tambahan di cover.
- **Area bawah (`y = 1565..1920`)**: biarkan polos berwarna latar solid agar sepenuhnya bebas dari UI TikTok, YouTube Shorts, dan Instagram Reels.

Jangan menambahkan mockup bezel smartphone, kartu statistik mengambang, badge angka, atau kotak teks tambahan di atas/bawah pita gameplay; biarkan hook 2 baris + pita bukti visual penuh + reaksi kecil Xish yang bekerja.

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
