# Timeline v1

[JSON Schema](timeline-v1.schema.json) mendefinisikan tipe, field wajib dan opsional, serta field yang diizinkan. Terapkan juga aturan waktu, pose, dan validasi antar-beat di bawah. `version: 1` berlaku untuk engine ini. Penyimpanan timeline mengikuti konvensi project AutoCut.

## Kanvas, klip, dan karakter

| Field | Arti |
| --- | --- |
| `canvas.width`, `canvas.height`, `canvas.fps` | Kanvas acuan 1080×1920. Isi 60 fps saat membuat timeline baru. Nilai eksplisit 30 atau 60 fps tetap berlaku saat membuka timeline. Preview memakai koordinat dan FPS yang sama. |
| `clip.asset_id`, `clip.start`, `clip.duration` | ID aset video yang diimpor ke project dan interval trim sumber `[start, start + duration)`. Probe media saat aset tersedia untuk memeriksa stream video dan memastikan trim tercakup. |
| `character.id`, `character.anchor`, `character.height` | Registry v1 menyediakan `xish`. `anchor` adalah posisi tengah bawah viewport pose saat diam. `height` adalah bagian dari tinggi kanvas yang dipakai viewport SVG, dengan rasio aspek SVG tetap. |

Koordinat `x` dan `y` ternormalisasi dari 0 sampai 1, dengan titik (0, 0) di kiri atas. `character.anchor` diukur pada kanvas. Layout `cover` berlaku ketika `clip.layout` tidak diisi. Untuk timeline baru dengan footage landscape, pilih `blur_landscape`. Pada `cover`, ukur `point.target` setelah crop 9:16 dan sebelum zoom. Pada `blur_landscape`, ukur target pada gambar landscape aktif sebelum zoom dan petakan ke lapisan tajam.

## Beat

Setiap beat punya `id` unik, `type`, dan `t`. `t` dihitung sejak awal trim sumber. Untuk beat berdurasi, `duration` dihitung pada waktu output. Seluruh interval aktif menggunakan batas awal inklusif dan akhir eksklusif.

| Tipe | Field tambahan | Perilaku |
| --- | --- | --- |
| `enter` | `duration`, opsional `pose`, `anchor`, `height`, `orientation` | Karakter muncul dari sisi kanvas dan bergerak ke anchor. Mulai siklus tampil dengan pose dasar `pose` atau `netral`. |
| `exit` | `duration` | Karakter bergerak keluar dan tersembunyi pada akhir interval. |
| `pose` | `pose`, opsional `anchor`, `height`, `orientation` | Ganti pose dasar seketika. Pose bertahan sampai beat `pose` atau siklus tampil berikutnya. |
| `say` | `duration`, `line`, opsional `logo_asset_id` | Tampilkan caption dari `line` dan pilih varian mulut dari RMS audio output. Pose aktif tetap mengikuti perubahan pose. |
| `point` | `duration`, `target` | Pakai pose `nunjuk` sementara dan tampilkan highlight di target. |
| `freeze` | `duration`, `zoom` opsional | Sisipkan waktu tahan frame dengan audio hening. `zoom` dari 1 sampai 2, dengan default 1. |
| `look_camera` | `duration` | Pakai pose `menghadap_kamera` sementara dengan penekanan skala. |
| `break_frame` | `duration` | Gerakkan Xish melintasi tepi layar dari atau ke luar kanvas dengan footage tetap penuh, lalu kembalikan ke penempatan aktif. |

Pada setiap `enter`, gunakan penempatan dari `character` dengan override `anchor` dan `height` dari beat. Beat `pose` dapat mengganti salah satu atau kedua nilai itu pada waktu beat, dan renderer melakukan interpolasi mulus (`~0,28–0,30 detik`) antar-penempatan agar perpindahan Xish menuju atau meninggalkan balon penjelasan tidak patah. Nilai yang tidak ditulis mengikuti penempatan aktif. Posisi dan ukuran baru bertahan sampai perubahan berikutnya. Pada `enter`, orientasi awal adalah `upright`. Untuk shot fokus footage, gunakan penempatan setengah badan pojok kiri bawah `anchor: {x: 0.08, y: 0.85}, height: 0.30, orientation: upright` (renderer memiringkan serong kanan `≈ −22°` dan memotong rapi di tepi bawah jendela footage `1,5×`). Untuk kembali ke presenter, tetapkan misalnya `anchor: {x: 0.21, y: 0.715}, height: 0.28, orientation: upright`. Orientasi `inverted` tetap didukung secara kontrak bila diminta eksplisit. Beat `pose` mewarisi orientasi aktif jika field tersebut kosong. Untuk ritme editorial standar, hindari `freeze` yang memutus tempo dan potong langsung antar-shot kecuali `freeze` memang dibutuhkan oleh naskah.

Jika `say.logo_asset_id` diisi, gunakan ID aset gambar logo yang sudah diimpor ke project. Saat media tersedia, validasi keberadaan dan tipe aset dengan menyertakan ID beat pada error. Tampilkan logo selama interval beat tersebut. Pilih hanya penggalan narasi yang memerlukan identifikasi visual.

## Validasi dan Resolve

1. Gunakan detik di JSON. Konversi `clip.start`, `clip.duration`, `t`, dan semua `duration` ke frame integer pada `canvas.fps`. Terima nilai jika selisih dari waktu frame terdekat paling banyak 0,000001 detik. Durasi minimal satu frame. Gunakan frame integer untuk hitungan berikutnya.
2. Tolak `t` di luar rentang trim `[0, clip.duration)`. Tolak ID duplikat dan `line` yang kosong setelah trim. Sertakan ID dalam error beat. Jika ID kosong atau hilang, sertakan indeks `beats[i]`. Untuk error bidang dokumen, sertakan jalurnya, misalnya `clip.duration`.
3. Urutkan beat berdasarkan frame sumber `t` secara stabil. Urutan array menentukan prioritas pada frame sumber yang sama. Untuk setiap beat, hitung `outStart = t + totalFreezeSebelumnya`. Untuk beat berdurasi, hitung `outEnd = outStart + duration`.
4. Pada `freeze`, keluarkan segmen klip bergerak dari cursor sumber ke `t`, lalu tahan frame sumber `t` selama `duration` frame output. Pindahkan cursor ke `t` dan tambah durasi freeze ke offset. Lewati segmen bergerak berdurasi nol. Dua freeze pada `t` yang sama menahan frame yang sama secara berurutan. Frame sumber `t` diputar bersama audionya saat klip bergerak kembali.
5. Tambahkan sisa klip dari cursor sampai akhir trim. `Resolve` menghasilkan waktu output tiap beat, daftar segmen berurutan, dan durasi output `clip.duration + jumlah durasi freeze`. Segmen harus memuat rentang output dan rentang sumber relatif trim. Segmen tahan memuat satu frame sumber. Tambahkan `clip.start` saat mengakses media asli.
6. Karakter mulai tersembunyi. `enter` memulai interval tampil pada awal beat dan `exit` menutupnya pada akhir beat. Karakter yang sudah masuk dapat tetap tampil sampai akhir output. Tolak `enter` saat karakter masih tampil, `exit` saat tersembunyi, serta transisi masuk dan keluar yang tumpang tindih. Jika `enter` dan aksi lain mulai pada waktu output yang sama, `enter` harus lebih dulu dalam urutan beat yang telah di-resolve.
7. `pose`, `say`, `point`, `look_camera`, dan `break_frame` memerlukan karakter tampil sepanjang aksi. `freeze` bisa terjadi saat karakter tersembunyi. Tolak beat berdurasi yang melampaui akhir output serta dua aksi sejenis yang tumpang tindih untuk `say`, `point`, `look_camera`, dan `break_frame`. Jika `point` dan `look_camera` beririsan, pose aksi yang dimulai belakangan tampil. Jika waktu mulai sama, urutan array menentukan aksi terakhir. Ketika override berakhir, kembali ke override lain yang masih aktif atau pose dasar. Highlight tetap tampil sepanjang `point`.

## Contoh b1–b7

Gunakan [fixture b1–b7](b1-b7.json) dengan aset yang panjangnya minimal 10 detik. Trim mengambil detik 2 sampai 10 pada aset. Durasi hasil 9,2 detik atau 552 frame pada 60 fps.

| Beat | Aksi | Interval output dalam detik |
| --- | --- | --- |
| b1 | Masuk | [0,2 – 0,6) |
| b2 | Komentar | [0,8 – 2,3) |
| b3 | Menunjuk | [2,4 – 3,6) |
| b4 | Freeze | [3,0 – 4,2) |
| b5 | Tatap kamera | [4,2 – 4,8) |
| b6 | Melewati bingkai | [5,6 – 6,4) |
| b7 | Keluar | [8,6 – 9,0) |

Segmen output dalam frame adalah `[0, 180)` dari frame trim `[0, 180)`, `[180, 252)` menahan frame trim 180, dan `[252, 552)` dari frame trim `[180, 480)`. Jika disisipi freeze tambahan 0,4 detik tepat setelah b4 pada `t=3`, kedua hold berdurasi 72 dan 24 frame, b5 mulai pada frame 276, dan panjang hasil menjadi 576 frame. Gunakan kasus kedua untuk menguji urutan pada timestamp yang sama. Uji beat `pose` secara terpisah, karena b1 di contoh ini menyetel pose dasar lewat field `pose`.
