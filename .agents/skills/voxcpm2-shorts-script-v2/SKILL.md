---
name: voxcpm2-shorts-script-v2
description: >-
  Poles satu atau banyak naskah YouTube Shorts Bahasa Indonesia sekaligus dengan
  gaya kalem, grounded, anti-hiperbola, dan tanpa pola listicle kaku ("pertama,
  kedua, terakhir"), lalu konversi ke format SCRIPTS siap paste untuk Cell 7
  VoxCPM2 (TxShd_Voice_Clone_VoxCPM2.ipynb) dengan tag emosi per baris yang
  natural, tempo stabil, bebas salah ucap/gumaman, serta nama file export
  otomatis sesuai judul masing-masing skrip. Gunakan saat user meminta
  menyesuaikan satu atau batch naskah Shorts untuk voiceover VoxCPM2.
---

# VoxCPM2 Shorts Script v2 (Satuan & Batch)

Ubah **satu atau beberapa naskah mentah YouTube Shorts sekaligus** menjadi cerita lisan yang **kalem, faktual, santai, dan mengalir**, lalu format menjadi blok `SCRIPTS = { ... }` multi-emosi untuk **Cell 7** di `voice-clone/TxShd_Voice_Clone_VoxCPM2.ipynb` dengan **nama file export WAV otomatis sesuai nama skrip**.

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

## Alur Kerja 2 Tahap (Mendukung Satuan & Batch Sekaligus)

Kecuali user meminta langsung output final VoxCPM2, jalankan berurutan:

### Tahap 1 — Polish Storytelling (1 Skrip atau Banyak Skrip Sekaligus)

- **Mode Satuan (1 skrip):** tampilkan **Draft Skrip Storytelling** + ringkasan perubahan utama (+ opsi outro alternatif bila outro asli mengklaim pengalaman main game tertentu).
- **Mode Batch (2+ skrip sekaligus):** proses **semua skrip dalam satu respons terstruktur**:
  - Beri label bernomor + saran nama file export (slug): `### Skrip 1 — <nama_slug>` , `### Skrip 2 — <nama_slug>`, dst.
  - Cantumkan draft storytelling bersih + catatan perubahan singkat (+ opsi outro alternatif bila perlu) untuk tiap skrip, supaya user bisa review/pilih outro semua skrip sekaligus dalam satu balasan (misal: *"skrip 1 oke, skrip 2 pakai outro alternatif, skrip 3 ganti..."*).
- Tunggu konfirmasi user sebelum lanjut ke Tahap 2.

---

### Tahap 2 — Format ke `SCRIPTS` VoxCPM2 Cell 7 (Export Nama Otomatis)

Setelah naskah disetujui, keluarkan **satu blok Python `SCRIPTS = { ... }`** yang siap langsung **copy-paste ke Cell 7** `TxShd_Voice_Clone_VoxCPM2.ipynb`:
- Setiap kunci dictionary menjadi **nama file export WAV otomatis** (contoh: `"gossip_harbor"` → `gossip_harbor.wav`, `"shared_custody"` → `shared_custody.wav`).
- Aturan penamaan kunci (slug): **huruf kecil, dipisah underscore (`_`), singkat & deskriptif** (tanpa spasi/simbol; untuk batch boleh ditambah prefix nomor bila user meminta urutan, misal `"01_gossip_harbor"` atau langsung `"gossip_harbor"`).
- Di Cell 7, model VoxCPM2 di-load **hanya 1 kali** ke GPU lalu memproses seluruh skrip di `SCRIPTS`, menyimpan semua `.wav` ke Google Drive sesuai nama kunci, dan otomatis mengemas menjadi 1 file `.zip` saat mengunduh jika jumlah skrip lebih dari 1.

#### 1. Aturan Tag Emosi `(...)`
- Letakkan tag **hanya di paling awal setiap baris**: `(deskripsi singkat) Teks kalimat.`
- **Dilarang** memakai tag kurung siku (`[excited]`) atau menaruh `(...)` di tengah kalimat karena VoxCPM2 akan membacakannya sebagai suara.
- Gunakan tag **singkat dan tenang (2–3 kata bahasa Inggris)** pada tempo normal.
- **Dilarang** memakai `faster`, `slightly faster`, `strong emphasis`, atau menumpuk 4–5 kata sifat sekaligus (membuat suara ngebut, tidak natural, dan menelan kata).

**Bank tag aman yang sudah teruji:**
- Hook / pembuka: `(curious, moderate pace)`
- Konteks / info: `(casual, relaxed pace)`, `(conversational, clear voice)`, `(casual, friendly tone)`
- Fakta mengejutkan: `(surprised, steady pace)`, `(impressed, moderate pace)`
- Penjelasan / detail: `(thoughtful, clear voice)`, `(friendly, steady pace)`
- Jembatan opini/debat: `(casual, intrigued tone)`, `(confident, friendly tone)`
- Penutup ringan: `(relaxed, cheerful tone)`, `(friendly, playful question)`

#### 2. Ritme & Panjang Baris
- **1 baris = 1 kalimat utuh** dengan panjang ideal **9–22 kata**.
- Pecah kalimat yang melebihi ~22 kata (terutama yang memuat banyak angka ejaan panjang) agar tidak kehabisan napas atau menelan suku kata.
- Hindari baris terlalu pendek (`< 8 kata`) agar tidak memicu *trailing hallucination* (gumaman di ujung kalimat).
- **Hindari ellipsis (`...`)** di tengah kalimat; gunakan koma `,`, titik `.`, atau tanda tanya `?` yang tegas.

#### 3. Normalisasi Ejaan Anti-Salah-Ucap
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

## Rekomendasi Setting Cell 7 & Troubleshooting

Sertakan pengingat singkat ini bersama output `SCRIPTS`:
- `INFER_MODE`: **`LoRA + Controllable Style`**
- `CFG_VALUE`: **`1.8` – `2.0`** (default Cell 7: `1.9`)
- `PARAGRAPH_PAUSE_SEC`: **`0.12` – `0.15`** (default Cell 7: `0.14`)
- `RETRY_BADCASE`: **`True`** (otomatis mengulang baris yang terdeteksi bergumam/kebablasan).
- `APPEND_TIMESTAMP`: **`False`** untuk nama file bersih persis sesuai kunci skrip (`nama_skrip.wav`), atau **`True`** jika ingin menyimpan banyak variasi take tanpa menimpa file lama.
- Jika masih ada 1 baris yang bergumam di akhir (*trailing hallucination*), cukup ganti angka **`SEED`** lalu Run ulang.

---

## Contoh Referensi Batch v2 (`SCRIPTS` Siap Paste ke Cell 7)

```python
SCRIPTS = {
    "gossip_harbor": """
(curious, moderate pace) Lu tau gak sih, ada game merge yang berhasil jadi game mobile paling cuan nomor dua di dunia?

(casual, relaxed pace) Game ini namanya Gossip Harbor, game merge dengan cerita drama buatan Microfun dari Cina.

(conversational, clear voice) Menurut Sensor Tower, di Agustus dua ribu dua puluh enam, Gossip Harbor jadi game mobile dengan pendapatan terbesar nomor dua di dunia.

(casual, friendly tone) Dan ini pertama kalinya Gossip Harbor berhasil nembus posisi setinggi itu.

(impressed, moderate pace) Dari laporan Attn Economy yang dikutip Mobile Gamer, pendapatannya di bulan itu sekitar seratus sebelas juta dolar, rekor bulanan tertingginya.

(thoughtful, clear voice) Waktu itu kebetulan lagi ada event ulang tahun keempat.

(surprised, steady pace) Yang bikin kaget, pencapaian ini bikin Gossip Harbor ngalahin Whiteout Survival sama Royal Match!

(confident, friendly tone) Jujur, gua gak nyangka game gabungin barang sambil baca drama bisa segede ini.

(friendly, playful question) Kalo lu sendiri, pernah nyobain main game merge gak?
""",
    "shared_custody": """
(curious, moderate pace) Kebayang gak sih, ada game co-op yang nyuruh lu sama temen jagain anak raja iblis?

(casual, relaxed pace) Game ini namanya Shared Custody, buatan Eat Pant, duo developer dari Selandia Baru yang sebelumnya bikin Teeto.

(conversational, clear voice) Tapi sampe sekarang, game ini memang belum punya tanggal rilis resmi.

(friendly, steady pace) Di sini lu bareng maksimal tiga temen jadi iblis yang dapet hak asuh sementara buat Sprog.

(casual, clear voice) Dia ini pewaris tahta neraka yang harus lu anterin sampe ke Unholy Gates.

(thoughtful, clear voice) Masalahnya, Sprog banyak maunya, mulai dari minta digendong pemain tertentu, minta dihibur, sampe minta tumbal.

(casual, friendly tone) Dan biasanya, nurutin semua maunya dia jadi pilihan yang paling aman.

(surprised, steady pace) Udah gitu, tiap kena damage atau kelamaan gendong Sprog, burn out lu naik, dan makin capek bakal makin susah gerak.

(confident, friendly tone) Kalo main bareng temen, kayaknya game ini bakal lebih cepet bikin ribut daripada kelar misinya.

(friendly, playful question) Lu ada temen gak yang cocok diajak mabar game rusuh kayak gini?
""",
}
```
