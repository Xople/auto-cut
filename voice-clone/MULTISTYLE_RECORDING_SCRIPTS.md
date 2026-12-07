# Panduan & Naskah Rekaman Multi-Style + Multi-Emotion LoRA (VoxCPM2 Tahap B)

Dokumen ini berisi **8 kategori gaya & emosi** untuk melatih **Multi-Emotion LoRA VoxCPM2** agar suara kamu tetap stabil 100% dalam Bahasa Indonesia namun bisa berpindah emosi & gaya bicara secara kontras (seperti demo ElevenLabs + spektrum emosi penuh).

---

## Aturan Rekaman Wajib (Agar Realisme Maksimal)
1. **Mic & Ruangan Konsisten:** Gunakan mic, jarak (~15–20 cm, kecuali `whisper` agak lebih dekat ~8–10 cm), dan ruangan yang sama untuk semua 8 kategori.
2. **Jangan Hapus Napas & Jangan Denoiser Agresif:** Biarkan tarikan napas lembut, helaan napas sedih, tawa tipis, dan bunyi konsonan (`s`, `t`, `k`) tetap alami. Realisme ala ElevenLabs banyak datang dari detail napas & frekuensi tinggi ini.
3. **Beri Jeda Hening ~1 Detik Antar Nomor:** Rekam **1 file utuh per kategori** (sekitar 3–4 menit). Beri jeda diam sekitar **1 detik** setiap selesai 1 nomor agar script `prepare_voxcpm2_multistyle_dataset.py` memotong klip dengan presisi di batas kalimat.
4. **Akting ~20% Lebih Ekspresif:** Jangan malu melebihkan intonasi di kategori `excited`, `whisper`, `sad`, dan `annoyed` — saat di-train ke LoRA, kontras yang jelas membuat model jauh lebih pintar membedakan antar emosi.
5. **Lokasi Simpan File:** Taruh hasil rekaman (`.wav` / `.mp3` / `.m4a` / `.flac`) ke folder:
   - `d:\Dev\.Projects\AutoCut\voice-clone\multistyle_raw\conversational\`
   - `d:\Dev\.Projects\AutoCut\voice-clone\multistyle_raw\narration\`
   - `d:\Dev\.Projects\AutoCut\voice-clone\multistyle_raw\persuasive\`
   - `d:\Dev\.Projects\AutoCut\voice-clone\multistyle_raw\informational\`
   - `d:\Dev\.Projects\AutoCut\voice-clone\multistyle_raw\excited\`
   - `d:\Dev\.Projects\AutoCut\voice-clone\multistyle_raw\whisper\`
   - `d:\Dev\.Projects\AutoCut\voice-clone\multistyle_raw\sad\`
   - `d:\Dev\.Projects\AutoCut\voice-clone\multistyle_raw\annoyed\`

*(Kamu boleh mulai dari 4–6 kategori dulu atau langsung semua 8 kategori. Target ideal: **~3–4 menit / 25–30 klip per kategori**.)*

---

## 1. `conversational` — Santai, Akrab, Natural (Seperti Telepon / Ngobrol)
**Arahan akting:** Rileks, hangat, seolah benar-benar berbicara dengan teman dekat atau keluarga. Biarkan sedikit senyum di suara, jeda mikir ringan, dan akhir kalimat tanya naik lembut.

1. Halo, lagi di mana nih? Aku baru aja nyampe depan gang, tapi gerbangnya kayaknya masih dikunci deh.
2. Eh, kamu udah makan belum? Kalau belum, sekalian aja nitip nasi goreng di sebelah, mumpung aku lagi lewat.
3. Tadi tuh sebenernya aku mau berangkat lebih pagi, cuma hujannya deres banget, jadi ya udah nunggu reda dulu.
4. Seriusan kamu belum nonton film itu? Padahal kemarin semua orang di kantor ngomongin bagian akhirnya terus, lho.
5. Bentar ya, aku cari dulu kunci motornya. Perasaan barusan ditaruh di atas meja kerja, kok sekarang gak ada.
6. Menurut kamu, kalau kita ketemuannya digeser jadi Sabtu sore aja gimana? Biar gak terlalu buru-buru juga pulangnya.
7. Oh iya, makasih banget ya soal kemarin. Kalau gak dibantuin kamu, kayaknya kerjaanku gak bakal kelar sampai tengah malam.
8. Aku juga awalnya mikir tempatnya bakal sempit, eh ternyata pas masuk lumayan lega dan kopinya juga enak.
9. Kamu denger suara mesin air nyala gak sih? Soalnya dari tadi kayaknya keran belakang lupa dimatiin deh.
10. Ya gimana ya, kalau dipikir-pikir sih wajar juga dia milih pindah. Soalnya jarak dari rumah ke kantor lamanya jauh banget.
11. Coba deh kamu cek lagi pesannya, takutnya tadi aku salah kirim file yang versi lama, bukan yang udah direvisi.
12. Tunggu sebentar, ini sinyalku agak putus-putus ya? Aku pindah ke dekat jendela dulu biar suaramu lebih jelas.
13. Lucu juga ya, dulu kita sering banget nongkrong di warung itu sampai lupa waktu, sekarang lewat situ aja udah jarang.
14. Tenang aja, gak usah dipikirin terlalu berat dulu. Besok pagi kita duduk bareng lagi, pasti ketemu kok jalan keluarnya.
15. Eh, ngomong-ngomong, charger laptopku kemarin ketinggalan di tas kamu gak? Soalnya di kamar udah aku ubek-ubek gak ketemu.
16. Kayaknya minggu depan aku mau ambil cuti dua hari deh, badan udah mulai berasa capek banget butuh istirahat bentar.
17. Jangan lupa bawa jaket ya kalau mau keluar malam ini, anginnya lagi lumayan dingin dibanding kemarin-kemarin.
18. Nah, itu dia yang dari tadi pengen aku tanya! Kamu dapet ide desain warna kayak gitu awalnya dari mana sih?
19. Sebenernya aku gak terlalu paham urusan mesin, tapi kemarin pas dicoba nyalain, bunyinya emang beda dari biasanya.
20. Udah, kamu duluan aja masuk, nanti aku nyusul begitu beres markirin mobil di bagian belakang.
21. Wah, kalau harganya segitu sih masih masuk akal banget, apalagi garansinya juga jelas dan dapet bonus aksesoris.
22. Eh, nanti kalau udah sampai rumah kabarin ya, biar aku gak kepikiran, soalnya jalanan lagi lumayan licin habis hujan.
23. Aku sih terserah kamu aja mau pilih menu yang mana, yang penting jangan terlalu pedas soalnya perut lagi kurang enak.
24. Dulu aku sempet nyoba belajar gitar sendiri lewat YouTube, tapi baru seminggu ujung jarinya sakit semua, akhirnya berhenti.
25. Ya udah deh, aku tutup dulu teleponnya ya, mau lanjut mandi dulu. Nanti malam kita lanjut ngobrol lagi, oke?

---

## 2. `narration` — Storytelling, Lambat, Dalam, Atmosferik
**Arahan akting:** Tempo melambat, resonansi suara sedikit lebih dalam/dada, tenang, penuh imaji. Beri jeda sejenak di koma dan turunkan intonasi lembut di akhir kalimat.

1. Di ujung jalan yang nyaris tak pernah dilalui kendaraan, berdiri sebuah rumah kayu tua dengan jendela yang selalu tertutup rapat.
2. Malam itu kabut turun lebih cepat dari biasanya, menyelimuti pepohonan pinus hingga jarak pandang tinggal beberapa langkah saja.
3. Setiap kali angin utara berembus melewati lembah, lonceng besi di menara lama itu berdentang pelan, seolah memanggil sesuatu yang tertidur.
4. Tidak ada yang benar-benar tahu sejak kapan perpustakaan bawah tanah itu dibangun, atau siapa yang pertama kali meletakkan buku-buku di sana.
5. Di atas meja batu yang dingin, hanya tersisa sebuah kompas kuningan yang jarumnya terus berputar tanpa pernah menunjuk arah utara.
6. Perlahan, cahaya fajar menembus celah awan kelabu, memantulkan kilau keemasan di permukaan danau yang tenang bagaikan cermin.
7. Selama puluhan tahun, penduduk desa percaya bahwa hutan di balik bukit itu menyimpan jejak kerajaan yang lenyap dalam semalam.
8. Langkah kakinya menggema di sepanjang lorong marmer yang sepi, di antara bayangan pilar-pilar tinggi yang menjulang menuju langit-langit gelap.
9. Ia membuka lembaran catatan terakhir yang sudah menguning dimakan usia, menyadari bahwa seluruh perjalanan ini baru saja dimulai.
10. Di tengah samudra yang luas dan sunyi, sebuah mercusuar tua masih menyala setiap senja, menjaga kapal-kapal yang mencari jalan pulang.
11. Hujan rintik mulai membasahi atap genting, membawa aroma tanah basah dan kenangan tentang musim panas yang telah lama berlalu.
12. Kota pelabuhan itu tampak berbeda saat malam tiba; lentera-lentera redup menyala di sepanjang dermaga, memantul di riak air yang hitam.
13. Tak seorang pun berani menyentuh pintu perunggu tersebut, karena ukiran di permukaannya seakan menatap balik siapa saja yang mendekat.
14. Di balik tumpukan debu dan kain putih, sebuah jam dinding raksasa berhenti tepat pada pukul dua belas malam, sejak setengah abad yang lalu.
15. Angin gurun menyapu jejak kaki para pengelana dalam hitungan menit, menghapus bukti bahwa pernah ada kehidupan di hamparan pasir itu.
16. Suara ombak yang memecah karang terdengar teratur dan menenangkan, mengiringi kisah lama yang diceritakan turun-temurun di tepi pantai.
17. Ketika salju pertama jatuh di atas pegunungan batu, seluruh lembah berubah menjadi lautan putih yang sunyi dan tak tersentuh waktu.
18. Di dalam ruangan kecil yang hanya diterangi sebatang lilin, sang perajin memahat detail terakhir dengan kesabaran yang luar biasa.
19. Peta kuno itu tidak menunjukkan nama kota ataupun batas negara, melainkan garis-garis misterius yang bertemu di satu titik di tengah laut.
20. Langit malam perlahan dipenuhi ribuan bintang, mengingatkan setiap manusia betapa kecilnya segala kegelisahan yang mereka bawa di bumi.
21. Pohon beringin raksasa di tengah alun-alun telah menyaksikan pergantian generasi, menyimpan rahasia dari ribuan percakapan di bawah naungannya.
22. Begitu gerbang besi dibuka, udara dingin langsung menyeruak keluar, membawa bau kertas tua dan besi yang telah lama berkarat.
23. Tidak ada teriakan, tidak ada perlawanan; yang tersisa di ruang singgasana hanyalah mahkota perak yang tergeletak di atas lantai batu.
24. Perjalanan panjang melintasi tiga musim akhirnya berakhir di sebuah desa kecil, tempat waktu seolah berjalan jauh lebih lambat dari dunia luar.
25. Dan ketika fajar kembali menyingsing di ufuk timur, tak ada lagi yang mengingat bahwa malam tadi dunia nyaris berubah selamanya.

---

## 3. `persuasive` — Iklan, Komersial, Punchy, Meyakinkan
**Arahan akting:** Energi terangkat, artikulasi tegas dan bersih, proyeksi mantap, penekanan kuat pada pertanyaan retoris dan kalimat penutup (CTA).

1. Masih membuang waktu berjam-jam hanya untuk pekerjaan berulang yang seharusnya selesai dalam lima menit? Saatnya ubah cara kerjamu sekarang.
2. Bayangkan bangun setiap pagi dengan tubuh lebih segar, fokus lebih tajam, dan energi yang bertahan hingga malam hari.
3. Jangan tunggu sampai laptop kamu melambat di saat deadline paling penting. Upgrade performanya hari ini dan rasakan bedanya sejak klik pertama.
4. Kenapa harus bayar mahal untuk fitur yang rumit, kalau kamu bisa dapatkan hasil profesional dengan satu sistem yang simpel dan cepat?
5. Tiga bulan lagi, kamu akan berterima kasih pada dirimu hari ini karena berani mengambil langkah pertama.
6. Belajar skill baru tidak harus membingungkan. Dengan kurikulum terstruktur dan mentor berpengalaman, kamu mulai dari nol sampai siap kerja.
7. Berapa banyak peluang besar yang sudah lewat hanya karena kamu terus bilang, nanti saja? Mulai hari ini, tanpa perlu menunggu sempurna.
8. Desain elegan, baterai tahan seharian, dan bobot super ringan—semua dirancang khusus untuk menemani ritme kerjamu yang dinamis.
9. Ratusan kreator sudah memangkas waktu editing mereka hingga separuhnya. Sekarang giliran channel kamu yang melesat lebih cepat.
10. Bukan sekadar janji di atas kertas. Coba gratis selama tujuh hari, lihat sendiri hasilnya, baru putuskan setelah kamu benar-benar yakin.
11. Kualitas audio yang jernih membuat penonton betah sampai detik terakhir. Jangan biarkan konten bagusmu gagal hanya karena suara yang kurang maksimal.
12. Ingin hasil konsisten setiap minggu tanpa merasa kewalahan? Bangun alur kerja yang cerdas, bukan sekadar bekerja lebih keras.
13. Promo spesial minggu ini hanya tersedia untuk seratus pendaftar pertama. Amankan slot kamu sebelum kuotanya penuh.
14. Setiap detail kecil menentukan kesan pertama. Berikan presentasi terbaik untuk brand kamu mulai dari visual hingga pesan yang tepat sasaran.
15. Stop menebak-nebak strategi yang belum tentu berhasil. Gunakan data nyata untuk mengambil keputusan lebih cepat dan lebih akurat.
16. Lebih hemat waktu, lebih minim stres, dan hasil jauh lebih rapi. Itu alasan kenapa tim modern beralih ke solusi otomatisasi.
17. Kamu tidak perlu peralatan studio seharga puluhan juta untuk mulai berkarya. Yang kamu butuhkan adalah teknik yang tepat dan eksekusi konsisten.
18. Punya ide besar tapi bingung mulai dari mana? Pecah menjadi langkah kecil yang terukur, dan lihat progres nyata di minggu pertama.
19. Garansi resmi dua tahun dan layanan pelanggan responsif setiap hari, supaya kamu bisa fokus berkarya tanpa rasa khawatir.
20. Pilih kualitas yang tahan lama, bukan yang sekadar murah di awal lalu merepotkan di kemudian hari.
21. Dari pemula hingga profesional, semuanya bisa langsung beradaptasi dalam hitungan menit tanpa perlu membaca panduan yang berbelit-belit.
22. Jadikan setiap detik video kamu lebih memikat, lebih tajam, dan lebih sulit dilewatkan oleh penonton di linimasa.
23. Kesempatan tidak datang dua kali dengan kondisi yang sama. Ambil keputusan terbaikmu hari ini dan rasakan lonjakan produktivitasnya.
24. Ringkas, cepat, dan bisa diandalkan kapan saja dibutuhkan—teman kerja terbaik untuk proyek harian maupun skala besar.
25. Klik tautan di bawah sekarang, daftarkan akun kamu, dan mulai bangun karya terbaikmu hari ini juga!

---

## 4. `informational` — Berita TV, Dokumenter, Edukasi Formal
**Arahan akting:** Gaya *news anchor* / narator dokumenter profesional. Tempo stabil dan terukur, artikulasi sangat jelas, nada netral, objektif, dan berwibawa.

1. Selamat malam. Badan Meteorologi memprediksi curah hujan dengan intensitas sedang hingga tinggi masih akan melanda sebagian besar wilayah Jawa hingga akhir pekan.
2. Pemerintah resmi mengumumkan penyesuaian jadwal operasional transportasi publik guna mengantisipasi lonjakan penumpang pada musim libur mendatang.
3. Dalam laporan ekonomi kuartal ketiga, sektor industri kreatif mencatat pertumbuhan sebesar tujuh koma empat persen dibandingkan periode yang sama tahun lalu.
4. Penelitian terbaru dari tim ilmuwan kelautan menunjukkan bahwa suhu permukaan laut mengalami kenaikan signifikan selama satu dekade terakhir.
5. Mulai Senin besok, sistem pembayaran nontunai akan diterapkan secara penuh di seluruh gerbang tol lingkar luar untuk mengurangi antrean kendaraan.
6. Perlu diketahui bahwa kualitas tidur memiliki pengaruh langsung terhadap daya konsentrasi, metabolisme tubuh, serta kestabilan emosi sehari-hari.
7. Sejumlah ruas jalan protokol di pusat kota akan mengalami pengalihan arus lalu lintas mulai pukul enam pagi hingga pukul dua belas siang.
8. Teknologi kecerdasan buatan kini semakin banyak dimanfaatkan di bidang medis, khususnya untuk mempercepat analisis citra radiologi secara akurat.
9. Menurut data statistik nasional, tingkat literasi digital masyarakat meningkat pesat, namun kesadaran terhadap keamanan data pribadi masih perlu diperkuat.
10. Proses pemulihan jaringan listrik di tiga kecamatan terdampak angin kencang ditargetkan rampung sepenuhnya sebelum pukul sembilan malam ini.
11. Secara historis, jalur rempah nusantara memainkan peran penting dalam menghubungkan perdagangan maritim antara Asia Timur, India, dan Eropa.
12. Para ahli menyarankan pengguna internet untuk mengaktifkan autentikasi dua faktor serta mengganti kata sandi secara berkala guna mencegah peretasan.
13. Pembangkit listrik tenaga surya berkapasitas lima puluh megawatt tersebut diharapkan mampu memasok kebutuhan energi bagi lebih dari empat puluh ribu rumah tangga.
14. Dalam sidang terbuka hari ini, panel evaluasi memaparkan tiga rekomendasi utama untuk meningkatkan transparansi layanan publik di tingkat daerah.
15. Gempa bumi berkekuatan magnitudo lima koma dua tercatat terjadi di kedalaman sepuluh kilometer dan dipastikan tidak berpotensi menimbulkan tsunami.
16. Perbedaan utama antara penyimpanan SSD dan hard disk konvensional terletak pada ketiadaan komponen mekanis, sehingga kecepatan baca data jauh lebih tinggi.
17. Dinas pendidikan setempat menyatakan bahwa program pelatihan guru berbasis teknologi akan diperluas ke seluruh sekolah menengah pada semester berikutnya.
18. Pameran arsitektur tahunan ini menampilkan lebih dari delapan puluh karya desain berkelanjutan yang mengutamakan efisiensi energi dan material lokal.
19. Indeks kualitas udara di kawasan metropolitan pagi ini berada pada kategori sedang, dengan tingkat polutan tertinggi tercatat di sekitar jalur arteri utama.
20. Langkah pertama dalam pengolahan data adalah tahap pembersihan, di mana entri ganda dan nilai kosong diperiksa sebelum analisis dilakukan.
21. Otoritas penerbangan menegaskan seluruh jadwal keberangkatan internasional telah kembali normal setelah gangguan sistem navigasi berhasil diatasi.
22. Sebanyak dua belas tim peneliti dari berbagai universitas berkolaborasi mengembangkan sistem peringatan dini banjir berbasis sensor otomatis.
23. Pada prinsipnya, efisiensi mesin sangat dipengaruhi oleh keseimbangan antara pasokan bahan bakar, sistem pendingin, dan perawatan komponen secara rutin.
24. Hingga berita ini diturunkan, petugas gabungan masih melakukan pendataan terhadap fasilitas umum yang mengalami kerusakan ringan akibat cuaca ekstrem.
25. Demikian rangkuman informasi utama malam ini. Tetap simak pembaruan berikutnya hanya di saluran berita kami.

---

## 5. `excited` — Antusias, Hype, Kagum, Penuh Semangat
**Arahan akting:** Senyum lebar saat berbicara, tempo sedikit lebih cepat, nada naik penuh energi, tekan kata-kata kunci kagum (*"Gila!"*, *"Keren banget!"*, *"Akhirnya!"*).

1. Gila, seriusan ini baru saja kejadian?! Aku gak nyangka sama sekali mereka beneran rilis fitur sebesar ini tahun ini!
2. Akhirnya kesampaian juga! Setelah nunggu hampir tiga tahun, game yang paling kita tunggu-tunggu resmi keluar tanggal rilisnya!
3. Keren banget sih detailnya, lihat deh pencahayaannya halus parah, padahal ini masih dijalankan di perangkat standar!
4. Wah, ini sih gokil! Cuma butuh waktu sepuluh menit dari ide mentah, langsung jadi prototipe yang beneran bisa dimainin!
5. Tunggu, tunggu, kalian lihat barusan gak?! Detik terakhir sebelum waktu habis, dia langsung membalikkan keadaan dan menang telak!
6. Asli, ini salah satu pengalaman paling seru yang pernah aku coba tahun ini, rasanya bikin nagih banget dari awal sampai akhir!
7. Hah?! Seriusan harganya cuma segitu?! Dengan spesifikasi kayak gini, jelas banget ini bakal langsung ludes dalam hitungan menit!
8. Yes! Akhirnya berhasil juga! Setelah gagal berkali-kali dari kemarin malam, sekarang semuanya jalan mulus tanpa error satu pun!
9. Ini plot twist paling gila yang pernah aku tonton! Dari episode pertama gak ada satu pun petunjuk yang bikin kita curiga ke arah sana!
10. Wah, luar biasa banget animonya! Baru dibuka lima menit yang lalu, langsung tembus ribuan orang yang ikut nonton bareng!
11. Coba dengerin deh hasilnya sekarang! Jauh banget bedanya sama versi kemarin, suaranya jadi super jernih dan hidup banget!
12. Aku udah gak sabar banget pengen nunjukin proyek ini ke kalian semua, soalnya hasilnya jauh melampaui ekspektasi awal kita!
13. Gila sih tim developernya, cuma dikerjain sama dua orang tapi kualitas animasi dan musiknya bisa ngalahin studio besar!
14. Hei, tebak apa yang baru aja masuk ke kotak masuk hari ini?! Undangan resmi buat ikut uji coba eksklusif minggu depan!
15. Sumpah, bagian chorus lagu ini bikin merinding banget pas didengerin pakai headphone bagus, energinya langsung naik drastis!
16. Mantap banget! Semua target yang tadinya kita kira butuh waktu enam bulan ternyata bisa kita selesaikan cuma dalam enam minggu!
17. Eh, lihat deh pemandangan dari atas sini! Gila, capeknya naik tangga ratusan anak tangga langsung kebayar lunas begitu lihat matahari terbitnya!
18. Ini dia momen yang kita tunggu-tunggu dari tadi! Akhirnya rahasia terbesar di balik cerita ini kebongkar juga semuanya!
19. Wah, jujur aku terpukau banget sama trik yang mereka pakai—sederhana banget konsepnya, tapi dampaknya luar biasa besar!
20. Kalian wajib banget cobain fitur barunya hari ini, dijamin bakal langsung kepikiran banyak ide gila buat konten berikutnya!
21. Serius, ini rekor tercepat yang pernah kita capai! Baru mulai pagi tadi, sore ini semuanya udah beres dan siap tayang!
22. Whoa, lihat animasi transisinya! Mulus banget kayak film bioskop, gak kelihatan patah-patah sedikit pun!
23. Akhirnya penantian panjang itu kebayar juga! Selamat buat seluruh tim yang udah kerja keras tanpa kenal lelah!
24. Gak nyangka banget trik kecil kayak gini bisa bikin performa aplikasi naik sampai tiga kali lipat lebih kencang!
25. Ayo kita gas sekarang juga! Mumpung momentumnya lagi panas-panasnya, ini waktu paling tepat buat bikin sesuatu yang spektakuler!

---

## 6. `whisper` — Pelan, Berbisik, Dekat Mic, Tegang & Misterius
**Arahan akting:** Dekatkan mulut sedikit ke mic (~8–10 cm, jaga jangan sampai clipping/pop), turunkan volume suara menjadi setengah berbisik / *breathy soft voice*, tempo lambat, penuh ketegangan dan rasa rahasia.

1. Ssst... jangan berisik dulu. Dengar gak ada suara langkah kaki pelan di lantai atas barusan?
2. Jangan menoleh ke belakang sekarang... jalan terus pelan-pelan ke arah pintu keluar, pura-pura kamu tidak melihat apa pun.
3. Aku cuma mau kasih tahu kamu satu hal, tapi janji jangan pernah cerita ke siapa-siapa soal ruangan di ujung lorong itu.
4. Pelan-pelan buka pintunya... kalau engselnya berbunyi sedikit saja, seluruh penghuni rumah ini bakal langsung terbangun.
5. Matikan lampunya sekarang. Kita tunggu lima menit di balik tirai sampai bayangan di luar jendela itu benar-benar pergi.
6. Ada sesuatu yang aneh di foto ini... coba perhatikan sudut kiri atas, di balik kaca gelap itu ada sepasang mata yang menatap kita.
7. Jangan sentuh kotak kayu itu. Dari tadi malam, setiap kali jam menunjukkan pukul tiga, selalu terdengar ketukan pelan dari dalamnya.
8. Ssst, tahan napas sebentar... suara napas berat itu bukan datang dari luar ruangan, melainkan tepat dari balik lemari di sebelah kita.
9. Kamu yakin tadi pintunya sudah dikunci dua kali? Soalnya barusan aku melihat gagang pintunya bergerak turun perlahan.
10. Ini rahasia paling besar yang selama ini disembunyikan oleh pengelola gedung, dan tak ada satu pun arsip resmi yang mencatatnya.
11. Jangan nyalakan senter dulu... biarkan matamu terbiasa dengan gelap, lalu ikuti garis dinding ini sampai kita menemukan tangga darurat.
12. Tadi waktu semua orang sibuk berdiskusi, aku melihat seseorang menyelipkan amplop hitam ke bawah meja paling belakang.
13. Dengar baik-baik... kalau telepon di sudut ruangan itu tiba-tiba berdering lagi malam ini, jangan pernah kamu angkat.
14. Langkahnya berhenti tepat di depan pintu kamar kita... jangan bergerak sedikit pun, tunggu sampai suara itu menjauh lagi.
15. Di desa ini ada satu aturan tak tertulis: begitu matahari tenggelam, jangan pernah menjawab kalau ada suara yang memanggil namamu dari luar pagar.
16. Aneh sekali... catatan harian ini berhenti di tanggal yang sama persis dengan hari menghilangnya penjaga mercusuar itu.
17. Pelankan suaramu... dinding ruangan ini jauh lebih tipis dari yang kamu kira, dan kita tidak tahu siapa yang sedang mendengarkan.
18. Lihat lantai berdebu di depan kita. Jejak kaki basah ini baru saja terbentuk beberapa menit yang lalu, menuju ke arah ruang bawah tanah.
19. Aku punya firasat tempat ini tidak pernah benar-benar kosong. Ada sesuatu yang terus mengamati kita sejak pertama kali kita melangkah masuk.
20. Jangan panik... ambil kuncinya pelan-pelan dari atas meja, lalu kita keluar lewat pintu belakang tanpa menimbulkan suara sedikit pun.
21. Tunggu... kamu sadar gak kalau dari tadi tidak ada suara jangkrik ataupun angin di luar? Semuanya mendadak terlalu sunyi.
22. Ada sebuah pesan tersembunyi di balik lukisan tua itu, ditulis dengan tinta pudar oleh seseorang yang tidak pernah berhasil keluar dari sini.
23. Ssst... lihat bayangan di bawah celah pintu. Seseorang sedang berdiri diam di luar sana sejak tadi.
24. Percayalah padaku, malam ini bukan waktu yang tepat untuk mencari tahu jawabannya. Kita harus pergi sebelum tengah malam tiba.
25. Dan tepat sebelum lilin terakhir padam, terdengar bisikan halus tepat di samping telingaku, menyebut namaku dengan suara yang sangat kukenal.

---

## 7. `sad` — Lirih, Pelan, Berat, Haru & Melankolis
**Arahan akting:** Energi turun, tempo melambat, suara lebih lembut/berat, biarkan jeda agak panjang dan sesekali helaan napas halus di awal kalimat.

1. Sejujurnya, sampai hari ini aku masih sering membuka pesan lama itu, meski aku tahu tidak akan pernah ada balasan lagi di sana.
2. Rasanya aneh sekali pulang ke rumah yang dulu penuh suara tawa, lalu mendapati semuanya kini begitu sepi dan dingin.
3. Aku sudah berusaha sekuat tenaga mempertahankan semuanya, tapi kadang usaha saja memang tidak cukup kalau waktunya sudah habis.
4. Maaf ya... aku baru sadar betapa berharganya kehadiranmu justru setelah semuanya terlambat untuk diperbaiki.
5. Setiap kali hujan turun di sore hari seperti ini, semua kenangan itu kembali datang tanpa pernah diminta.
6. Dia pergi begitu saja tanpa sempat mengucapkan selamat tinggal, hanya meninggalkan kursi kosong dan secangkir teh yang sudah dingin.
7. Kadang bagian paling berat bukanlah saat harus melepaskan, melainkan saat harus pura-pura kuat di depan orang lain seolah semuanya baik-baik saja.
8. Di akhir suratnya, ia hanya menulis satu kalimat singkat: semoga suatu hari nanti, kamu tidak lagi menyalahkan dirimu sendiri.
9. Kami sudah menunggu kabar darinya selama berbulan-bulan, berharap pintu depan kembali terbuka, namun yang datang hanyalah keheningan.
10. Sayangnya, tidak semua cerita punya akhir yang bahagia. Beberapa orang memang hanya hadir sebentar, lalu pergi meninggalkan luka yang lama sembuhnya.
11. Aku ingin sekali memutar waktu kembali ke sore itu, sekadar untuk duduk lima menit lebih lama dan mendengarkan ceritamu sampai selesai.
12. Melihat mimpinya yang ia bangun selama bertahun-tahun runtuh dalam satu malam benar-benar membuat siapa pun tak sanggup berkata-kata.
13. Pelan-pelan aku mulai belajar menerima bahwa beberapa janji memang tidak ditakdirkan untuk ditepati, seberapa keras pun kita mempercayainya.
14. Di foto lama itu senyumnya masih begitu hangat, sangat kontras dengan suasana kamar rumah sakit yang sunyi malam itu.
15. Tidak ada yang benar-benar siap menghadapi perpisahan, bahkan ketika tanda-tandanya sudah terlihat jauh hari sebelumnya.
16. Aku cuma lelah... lelah terus berpura-pura tidak peduli, padahal setiap malam pikiran itu masih terus menghantui.
17. Tempat duduk di sudut kafe ini masih sama seperti dulu, hanya saja sekarang aku duduk sendirian menatap jalanan di luar jendela.
18. Andai saja waktu itu aku tidak terlalu egois dan mau menurunkan gengsi sedikit saja, mungkin akhir ceritanya tidak akan seperti ini.
19. Suaranya sempat bergetar saat mengembalikan kunci rumah, menyadari bahwa bab terpanjang dalam hidupnya akhirnya benar-benar ditutup.
20. Hari-hari setelah kepergiannya terasa berjalan begitu lambat, seolah dunia tetap berputar sementara hidupku berhenti di tanggal yang sama.
21. Yang paling menyakitkan bukanlah kehilangan barang berharga, melainkan kehilangan tempat di mana kita merasa paling aman untuk pulang.
22. Ia tersenyum tipis sambil menahan air mata, berusaha meyakinkan semua orang bahwa ia akan baik-baik saja sendirian di kota asing itu.
23. Mungkin benar kata orang, waktu tidak benar-benar menyembuhkan segalanya; ia hanya mengajarkan kita cara hidup berdampingan dengan rasa kehilangan.
24. Pada akhirnya, semua foto dan kenangan itu hanya bisa disimpan rapi di dalam kotak, terlalu berat untuk dibuka, terlalu berharga untuk dibuang.
25. Sampai jumpa di lain waktu... terima kasih pernah menjadi bagian terbaik dalam perjalananku, meski kita tidak bisa berjalan bersama sampai akhir.

---

## 8. `annoyed` — Kesal, Tegas, Geram, Sinis/Sarkastik
**Arahan akting:** Tekanan konsonan kuat, intonasi tajam dan tegas, sedikit geram/tidak habis pikir, tempo mantap (cocok untuk drama, kritik keras, momen absurd/frustrasi).

1. Seriusan nih?! Udah jelas-jelas dibilang jangan diubah bagian itu, eh masih aja diutak-atik sampai semuanya rusak lagi!
2. Aku benar-benar gak habis pikir, gimana ceritanya fitur sepenting ini bisa dirilis tanpa dites dulu sama sekali?!
3. Tolong deh, jangan buang-buang waktu dengan alasan yang sama terus-menerus. Dari minggu lalu janjinya besok, tapi hasilnya masih nol besar!
4. Hah, keren banget ya? Begitu ada masalah langsung lempar tanggung jawab ke orang lain, padahal jelas-jelas keputusan awalnya dari mereka sendiri!
5. Capek banget rasanya ngejelasin hal yang sama sampai lima kali, tapi ujung-ujungnya tetap aja dikerjain asal-asalan.
6. Jangan cuma bisa minta hasil cepat dan sempurna, kalau dari awal saja informasi yang dikasih gak pernah jelas dan selalu berubah-ubah!
7. Coba pakai logika sedikit aja deh: masa iya masalah sekecil ini harus nunggu persetujuan tiga minggu, sementara sistemnya udah mati dari kemarin?!
8. Sumpah, ini aturan paling gak masuk akal yang pernah aku baca. Bukannya mempermudah pengguna, malah bikin semua orang makin ribet!
9. Udah cukup ya, aku gak mau dengar pembelaan lagi. Sekarang fokus aja beresin kerusakannya sebelum makin melebar ke mana-mana!
10. Lucu banget sih, giliran butuh bantuan datangnya paling cepat, tapi begitu giliran tanggung jawab langsung menghilang tanpa kabar.
11. Gimana gak emosi coba? Antre hampir dua jam di depan loket, pas giliran kita malah dibilang sistemnya sedang gangguan dan disuruh balik besok!
12. Kalau memang dari awal gak sanggup ngerjain sesuai jadwal, bilang terus terang dong! Jangan mendadak batalin satu jam sebelum acara mulai!
13. Ini udah kesekian kalinya kejadian yang persis sama terulang, dan herannya gak ada satu pun evaluasi nyata yang pernah dijalankan.
14. Heran deh, harga dinaikkan terus tiap tahun, tapi kualitas layanannya malah makin hari makin parah dan penuh bug di mana-mana!
15. Jangan potong pembicaraanku dulu! Dengarkan sampai selesai biar kamu paham letak kesalahannya ada di bagian mana!
16. Jujur aja, aku udah hilang kesabaran sama cara kerja yang serba mendadak kayak gini. Semua rencana rapi langsung berantakan gara-gara satu orang!
17. Masa iya hal paling dasar kayak gini masih harus diingetin tiap hari? Kita kan bukan baru kerja bareng kemarin sore!
18. Enak banget ya ngomong tinggal ganti konsep, memangnya dia pikir bikin ulang semuanya dari nol itu cuma butuh lima menit?!
19. Aku gak peduli siapa yang mulai duluan, yang jelas standar kualitas kita gak boleh turun cuma gara-gara kelalaian konyol kayak gini!
20. Oh, bagus banget! Sekarang kita malah harus lembur sampai larut malam cuma buat nambal kesalahan yang sebenarnya gampang banget dicegah!
21. Berhenti bikin janji manis di depan publik kalau kenyataannya di lapangan pengguna masih terus dikecewakan setiap hari!
22. Aneh banget sih, kesalahan jelas-jelas ada di sistem mereka, tapi malah pelanggan yang disuruh repot ngurus bukti ke sana kemari!
23. Sekali lagi aku tekankan: jangan pernah langsung merilis perubahan ke pengguna sebelum semua pengujian dasar benar-benar lulus!
24. Rasanya percuma banget kita diskusi panjang lebar selama dua jam kalau pada akhirnya semua masukan tetap diabaikan begitu saja.
25. Sudah, tutup saja perdebatan gak penting ini. Ambil keputusan yang jelas sekarang, atau kita semua bakal terus jalan di tempat!
