---
name: voxcpm2-shorts-script-v1
description: >-
  Ubah dan poles naskah YouTube Shorts Bahasa Indonesia agar lebih engage tanpa
  pola listicle kaku ("pertama, kedua, terakhir"), lalu konversi menjadi format
  SCRIPT_TEXT siap pakai untuk Cell 7 VoxCPM2 (TxShd_Voice_Clone_VoxCPM2.ipynb)
  dengan tag emosi per baris yang natural, tempo stabil, dan bebas salah ucap
  atau gumaman di ujung kalimat. Gunakan saat user meminta menyesuaikan naskah
  Shorts untuk voiceover VoxCPM2 atau membuat naskah lebih engaging sebelum
  sintesis suara.
---

# VoxCPM2 Shorts Script v1

Ubah naskah mentah YouTube Shorts menjadi **cerita lisan yang mengalir dan engage**, lalu format menjadi `SCRIPT_TEXT` multi-emosi untuk **Cell 7** di `voice-clone/TxShd_Voice_Clone_VoxCPM2.ipynb`.

## Alur Kerja 2 Tahap

Kecuali user meminta langsung output final VoxCPM2, jalankan berurutan:

### Tahap 1 — Polish Storytelling (Sebelum Format VoxCPM2)

1. **Hapus struktur listicle kaku:**
   - Hilangkan kata penanda urutan seperti `"pertama"`, `"kedua"`, `"ketiga"`, `"terakhir"`.
   - Ganti dengan jembatan sebab-akibat alami: **`Normalnya...`**, **`Tapi...`**, **`Biar rasanya tetep...`**, **`Makanya...`**, **`Lucunya...`**, **`Masalahnya...`**.
2. **Perkuat hook (2 detik pertama):**
   - Langsung lempar kontradiksi, paradoks, atau rasa penasaran — hindari pernyataan datar atau filler berlebih (`"coyy"`, `"guys"` berlebihan).
3. **Jaga gaya bahasa lisan santai Indonesia:**
   - Pertahankan persona kreator yang santai dan akrab (`lu`, `gua`, `gak`, `pake`, `sampe`, `kalo`).
   - Ganti kata kaku ala berita/aplikasi (misal `konfirmasi` → `pencet oke`, `dokumen` → `catatan`, `di banyak negara lain` → `di luar Jepang, termasuk di kita`).
4. **Outro autentik & memancing komentar:**
   - Tutup dengan opini jujur atau pertanyaan debat dua kubu (misal *"tim remake apa tim remaster?"*, *"tim bulet apa tim silang?"*).
   - **Jangan memaksakan klaim pengalaman pribadi** (misal mengaku pernah main game jadul tertentu) jika belum pasti kreator memainkannya; bila ragu, tawarkan 2–3 opsi outro singkat agar user memilih yang paling autentik.
5. **Tampilkan draft storytelling dulu** beserta ringkasan singkat perubahan, lalu tunggu konfirmasi user sebelum lanjut ke Tahap 2.

---

### Tahap 2 — Format ke `SCRIPT_TEXT` VoxCPM2 Cell 7

Setelah isi naskah disetujui, ubah menjadi blok Python `SCRIPT_TEXT = """ ... """` yang siap paste ke Cell 7 dengan aturan wajib berikut:

#### 1. Aturan Tag Emosi `(...)`
- Letakkan tag **hanya di paling awal setiap baris**: `(deskripsi singkat) Teks kalimat.`
- **Dilarang** memakai tag kurung siku (`[excited]`) atau meletakkan `(...)` di tengah kalimat — VoxCPM2 akan membacakannya sebagai suara.
- Buat tag **singkat dan tenang (2–3 kata bahasa Inggris)** pada tempo normal.
- **Dilarang** memakai `faster`, `slightly faster`, `strong emphasis`, atau menumpuk 4–5 kata sifat sekaligus karena membuat VoxCPM2 bicara terlalu cepat, terdengar tidak natural, dan menelan kata.

**Bank tag aman yang sudah teruji:**
- Hook / pembuka: `(curious, moderate pace)`
- Konteks / info: `(casual, relaxed pace)`, `(conversational, clear voice)`
- Fakta mengejutkan: `(surprised, steady pace)`, `(impressed, moderate pace)`
- Penjelasan / detail: `(thoughtful, clear voice)`, `(friendly, steady pace)`
- Jembatan debat: `(casual, intrigued tone)`
- Opini penutup: `(confident, friendly tone)`, `(relaxed, cheerful tone)`
- Pertanyaan akhir: `(friendly, playful question)`

#### 2. Ritme & Panjang Baris
- **1 baris = 1 kalimat utuh** sekitar **9–22 kata**.
- Hindari kalimat terlalu panjang (`> 25 kata` → rawan kehabisan napas / kata ketelan) maupun potongan terlalu pendek (`< 6 kata` → rawan *trailing hallucination* / gumaman di akhir).
- **Hindari tanda ellipsis (`...`)** di tengah kalimat karena sering memicu glitch atau kata hilang di VoxCPM2; gunakan koma `,`, titik `.`, atau tanda tanya `?` yang tegas.

#### 3. Normalisasi Ejaan Anti-Salah-Ucap
- **Tahun & angka besar:** eja dalam Bahasa Indonesia agar tidak terbaca bahasa Inggris:
  - `2017` → `dua ribu tujuh belas`
  - `1 miliar` → `satu miliar`
  - `1996` → `seribu sembilan ratus sembilan puluh enam` (atau `sembilan belas sembilan enam`)
- **Titik di tengah nama / singkatan konsol:**
  - Hilangkan titik yang bisa disangka akhir kalimat (`N. Sane Trilogy` → `N Sane Trilogy`).
  - Eja angka pada nama konsol agar natural Indonesia (`PS1` → `PS satu`, `PS5` → `PS lima`).
  - Ganti singkatan rawan salah baca (`hp` → `handphone`).
- **Huruf memanjang & ejaan ganda:**
  - `tapiiii` → `tapi`, `coyy` → `coy`, `Kiloo` → `Kilo`.
- **Kata ulang Indonesia:** selalu pakai tanda hubung (`lari-lari`, `tembak-tembakan`, `orang-orang`, `ngutak-ngatik`).
- **Istilah Inggris yang tidak perlu:** pertahankan nama brand/game resmi (`Crash Bandicoot`, `Vicarious Visions`, `Ars Technica`, `Google Play`), tetapi pertimbangkan mengganti slang Inggris yang rawan bikin model keseleo (misal `grinding` → `rajin banget`) bila tidak esensial.

---

## Rekomendasi Setting Cell 7 & Troubleshooting

Sertakan pengingat singkat ini bersama output `SCRIPT_TEXT` bila relevan:
- `INFER_MODE`: **`LoRA + Controllable Style`** (di Cell 7 terbaru, baris dengan `(...)` juga otomatis memakai Controllable Style).
- `CFG_VALUE`: **`1.8` – `2.0`** (nilai terlalu tinggi rawan menelan kata).
- `PARAGRAPH_PAUSE_SEC`: **`0.12` – `0.15`** agar transisi antar-baris rapat dan alami.
- **Jika muncul gumaman tidak jelas di akhir satu baris** (*trailing hallucination / EOS delay*): ganti nilai **`SEED`** lalu Run ulang, gabungkan baris yang terlalu pendek, atau aktifkan `retry_badcase=True` di `model.generate(...)`.

---

## Contoh Referensi (Crash Bandicoot)

```python
SCRIPT_TEXT = """
(curious, moderate pace) Lu tau gak sih, Crash Bandicoot N Sane Trilogy itu sering disebut remaster, padahal aslinya dibikin ulang dari nol?

(casual, relaxed pace) Game ini rilis tahun dua ribu tujuh belas, isinya tiga game Crash pertama dari PS satu, dan digarap ulang sama Vicarious Visions.

(conversational, clear voice) Normalnya, yang namanya remaster tuh tinggal pake kode game lama, terus dipoles grafiknya biar cakep.

(surprised, steady pace) Tapi menurut Ars Technica, di Crash ini mereka hampir gak pake kode lama sama sekali!

(thoughtful, clear voice) Biar rasanya tetep persis kayak versi PS satu, mereka bangun ulang semua levelnya dari nol, cuma pake bentuk level aslinya sebagai patokan.

(casual, intrigued tone) Makanya sampe sekarang gamer masih sering debat, ini sebenernya remaster, atau udah termasuk remake?

(confident, friendly tone) Kalo udah dibikin ulang dari nol gini sih, menurut gua udah lebih cocok disebut remake.

(friendly, playful question) Kalo lu sendiri, tim remake apa tim remaster?
"""
```
