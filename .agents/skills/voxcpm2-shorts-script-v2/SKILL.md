---
name: voxcpm2-shorts-script-v2
description: >-
  Default untuk naskah Shorts Indonesia dan voiceover VoxCPM2 AutoCut.
  Poles narasi santai dan susun MULTI_EMOTION_SCRIPT siap tempel ke Cell 6
  Multi-Emotion LoRA dengan satu header gaya per segmen, untuk satu atau banyak naskah.
---

# VoxCPM2 Shorts Script v2 — Multi-Emotion LoRA

Target utama adalah Cell 6 di `voice-clone/TxShd_MultiEmotion_LoRA_VoxCPM2.ipynb`.
Jika pengguna menyertakan kode, ikuti parser dan preset di kode tersebut.
Untuk permintaan eksplisit Cell 7 lama dengan SCRIPT_TEXT, gunakan v1.

## Prinsip Inti Gaya Kreator (v2)

1. **Grounded & anti-hiperbola:**
   - Biarkan **fakta dan angkanya sendiri** yang membuat penonton tertarik, bukan bumbu sensasional.
   - **Hindari** kata sifat atau frasa clickbait klise YouTube seperti *"penuh drama"* berulang di hook, *"gak tanggung-tanggung"*, *"hasilnya gila banget"*, *"langsung meledak"*, *"raksasa kayak..."*, *"cetak duit segede ini"*, atau filler seperti *"coyy"*.
2. **Transisi percakapan yang netral & organik:**
   - **Hapus** pola listicle kaku (`"pertama"`, `"kedua"`, `"ketiga"`, `"terakhir"`).
   - **Hindari** jembatan yang terlalu dramatis/dibuat-buat.
   - **Gunakan** jembatan sebab-akibat atau perbandingan yang wajar seperti ngobrol santai:
     `Menurut data...`, `Dari laporan...`, `Uniknya...`, `Beda banget sama...`, `Meskipun...`, `Waktu itu kebetulan...`, `Yang bikin kaget...`, `Alasannya simpel...`, `Jadi gampangnya...`, `Dan enaknya...`, `Selain itu...`, `Masalahnya...`.
   - Pastikan konektor cocok secara logika (kabar baik/bonus pakai `dan enaknya...`, bukan `tapi...`).
3. **Hook bersih & fokus ke satu kontras utama:**
   - Buka dengan 1 pertanyaan atau kontras faktual yang langsung bikin penasaran (`"Lu tau gak sih..."`, `"Masih sering ketuker gak sih..."`, `"Inget gak sih..."`, `"Kebayang gak sih..."`), tanpa melebih-lebihkan isi cerita.
4. **Bahasa lisan santai Indonesia:**
   - Pertahankan gaya akrab (`lu`, `gua`, `gak`, `pake`, `sampe`, `kalo`, `aja`).
   - Ubah istilah baku/terjemahan kaku menjadi bahasa gamer Indonesia yang wajar (`game hp` → `game mobile`, `game papan` → `game monopoli`, `paruh pertama` → `enam bulan pertama`, `konfirmasi` → `pencet oke`, `dokumen` → `catatan`, `main sendiri atau co-op` → `main solo atau mabar`).
5. **Outro jujur, simpel, & tidak melenceng:**
   - **Jangan mengubah ide outro user menjadi lelucon/topik baru yang lebay** saat outro asli user sudah simpel dan autentik.
   - Jika outro asli user **sudah berupa reaksi/opini umum yang autentik**, pertahankan kesederhanaannya dan rapikan sedikit alurnya saja.
   - Jika outro asli user **mengklaim pengalaman pribadi pernah memainkan game tertentu** (seperti game PS1, Candy Crush, dll.), **selalu sediakan 1–2 opsi outro alternatif yang jujur berbasis opini/fakta** (tanpa mengaku pernah main) agar user bisa memilih yang paling sesuai.
6. **Cek fakta jika diminta (atau jika ada tanggal/data yang berpotensi usang):**
   - Lakukan verifikasi web sebelum menyusun Tahap 1, lalu rangkum singkat data yang diperbarui agar skrip selalu akurat.

---

## Alur kerja

Jika pengguna masih menyusun cerita, tampilkan draf lisan dan ringkasan revisi untuk ditinjau.
Jika skrip sudah disetujui atau pengguna meminta format VoxCPM2, langsung berikan blok siap tempel.
Pertahankan hook, maksud, dan gaya bahasa yang sudah disepakati.

## Kontrak Cell 6

- Berikan satu blok Python per naskah. Ganti definisi MULTI_EMOTION_SCRIPT yang ada sebelum parser. Bila pengguna hanya meminta isi, berikan teks di dalam kutip tiga saja.
- Untuk beberapa naskah, jalankan satu per satu dengan OUTPUT_NAME berbeda. Jika dua assignment ditempel sekaligus, hanya yang terakhir diproses. Gunakan slug huruf kecil dengan underscore. Nama WAV juga memuat mode dan checkpoint.
- Jangan gunakan SCRIPTS, SCRIPT_TEXT, atau arahan dalam tanda kurung di teks narasi. Cell 6 sendiri menyisipkan deskripsi gaya saat sintesis dengan kontrol gaya.
- Setiap segmen dimulai dengan satu baris tersendiri berupa `[gaya]` atau `[gaya | petunjuk singkat]`. Tulis narasi di bawahnya. Jangan menaruh narasi di baris header.
- Parser hanya memisahkan segmen saat menemukan header baru. Baris kosong diabaikan. Ulangi header meski gaya sama. Jangan sisakan header kosong atau teks sebelum header pertama.
- Gunakan hanya kunci STYLE_PRESETS berikut untuk notebook ini.
  - `conversational` untuk obrolan, pertanyaan, dan penjelasan santai. Jadikan ini gaya utama.
  - `narration`, `informational`, `persuasive` untuk cerita, berita, dan ajakan.
  - `excited`, `surprised`, `amused`, `annoyed`, `sad`, `whisper` sesuai konteks.
- Untuk nuansa tambahan gunakan petunjuk Inggris pendek setelah pemisah, misalnya `[conversational | curious question]`. Jangan gunakan curious atau casual sebagai nama preset. Hindari arahan tempo ekstrem.
- Satu segmen idealnya satu kalimat utuh sekitar 9–22 kata. Pertahankan hook pendek yang natural. Pakai tanda baca jelas dan hindari elipsis, emoji, penomoran, serta arahan visual di narasi.

## Normalisasi Ejaan Anti-Salah-Ucap
- **Tahun, angka, & urutan:** eja dalam Bahasa Indonesia agar tidak terbaca bahasa Inggris:
  - `2026` → `dua ribu dua puluh enam`, `1996` → `sembilan belas sembilan enam`
  - `111 juta` → `seratus sebelas juta`, `52,6 juta` → `lima puluh dua koma enam juta`
  - `ke-4` → `keempat`, `1+2` → `satu dan dua`
  - `Unreal Engine 4` → `Unreal Engine empat`, `PS1` → `PS satu`, `PS5` → `PS lima`, `Xbox 360` → `Xbox tiga enam puluh`
- **Tanda baca di tengah judul/nama & simbol:**
  - Hapus tanda seru/titik di tengah judul yang bisa memutus kalimat (`Block Blast!` → `Block Blast`, `N. Sane Trilogy` → `N Sane Trilogy`, `Playtime Co.` → `Playtime Co`, `B.L.U.E. NOVA` → `Blue Nova`).
  - Ganti simbol operator (`&` → `and`).
- **Kata majemuk Inggris, awalan/akhiran Indonesia, & istilah mobile:**
  - Gunakan **`game mobile`** (bukan `game hp` / `game handphone`).
  - Pisahkan kata majemuk Inggris yang rawan digumamkan (`FromSoftware` → `From Software`, `MobileGamer` → `Mobile Gamer`, `AppMagic` → `App Magic`, `GameCube` → `Game Cube`, `Gameworks` → `Game Works`, `webstore` → `web store`, `hivemind` → `hive mind`, `burnout` → `burn out`, `takedown` → `take down`, `GungHo` → `Gung Ho`).
  - Beri tanda hubung pada awalan Indonesia + kata Inggris (`di-download`, `di-publish`, `di-remake`).
  - Hindari menempelkan akhiran `-nya` langsung pada kata Inggris (`Steam-nya` → `halaman resminya di Steam`, `hardware-nya` → `hardware konsolnya`, `download-nya` → `jumlah download`).
  - Gunakan ejaan Indonesia untuk negara yang rawan aksen campur (`China` → `Cina`).
  - Untuk singkatan tanpa huruf vokal (`CVC`, `DMCA`, `PSX`, `PvE`, `RE Engine`, `Attn`), eja dengan tanda hubung (`C-V-C`, `D-M-C-A`, `P-S-X`, `P-V-E`, `R-E Engine`) atau beri catatan singkat ejaan alternatif bila perlu.
- **Huruf memanjang & kata ulang:**
  - Hapus huruf berulang (`tapiiii` → `tapi`, `coyy` → `coy`, `Kiloo` → `Kilo`), dan `takhta` → `tahta`.
  - Beri tanda hubung pada kata ulang Indonesia (`lari-lari`, `emak-emak`, `dua-duanya`, `tembak-tembakan`, `kotak-kotak`, `tiba-tiba`, `rame-rame`).

---

## Contoh siap tempel

```python
OUTPUT_NAME = "snowball_moba"
MULTI_EMOTION_SCRIPT = """
[conversational | curious question]
Snowball di game moba tuh apa deh sebenernya?

[conversational]
Misalnya nih, lu main di gold lane dan berhasil nge-kill marksman lawan.

[conversational]
Lu bisa beli item lebih dulu, terus tiap dia mau ambil minion, lu cicil.

[amused]
Padahal lu baru nge-kill dia sekali, tapi selisih gold kalian makin jauh.

[conversational | clear emphasis]
Nah, pas lu pake keunggulan tadi buat makin unggul, itu yang namanya snowball.

[conversational | gentle warning]
Tapi kalo udah unggul, jangan malah maju sendirian lawan lima orang.

[conversational | friendly advice]
Mumpung musuh mundur, ajak tim lu buat ngambil turret atau Lord.
"""
```

## Pemeriksaan sebelum render

- Hitung header valid dan cocokkan dengan jumlah segmen yang diharapkan. Periksa setiap teks bebas tag, urutan preset sesuai, dan tiap blok punya narasi. Bila tersedia, uji dengan parser notebook tanpa menjalankan inference.
- Beri tahu pengguna jumlah blok yang seharusnya muncul pada log Segmen. Contoh di atas menghasilkan 7 blok. Bila seluruh naskah menjadi satu blok, periksa format header sebelum mengubah seed atau checkpoint.
- Untuk pengujian awal gunakan mode `Multi-Emotion LoRA + Controllable Style (Rekomendasi Tahap B)`, CFG_VALUE 1.8, NUM_TAKES 1, RETRY_BADCASE True. Untuk Shorts, coba SEGMENT_PAUSE_SEC 0.15 bila jeda bawaan 0.65 terasa terlalu panjang.
- Mode Ultimate dengan pasangan referensi dan transkrip memakai prompt kloning tanpa menyisipkan style_desc. Jangan menjanjikan petunjuk tambahan akan terdengar atau audio bebas gumaman. Jika satu segmen bermasalah, sederhanakan ejaan atau pecah kalimatnya lalu coba seed berbeda.
