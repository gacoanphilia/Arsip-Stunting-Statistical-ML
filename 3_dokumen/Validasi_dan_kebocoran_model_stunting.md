# Validasi menentukan arti prediksi stunting

Split acak dan leave-one-province-out (LOPO) menjawab dua pertanyaan yang berbeda, jadi paper sebaiknya melaporkan keduanya dan menjelaskan selisihnya. Split acak mengukur ketepatan untuk kabupaten/kota di provinsi yang sudah dikenal model. LOPO mengukur apakah hubungan yang dipelajari berlaku di provinsi yang belum pernah dilihat. Dari studi stunting Indonesia yang teks lengkapnya terbaca, tidak ada yang menjelaskan validasi per provinsi, dan satu studi SKI 2023 memakai wasting serta underweight sebagai prediktor. Residual negatif yang besar cukup untuk menyaring kandidat positive deviant, tetapi belum membuktikan praktik baik. Klaim yang aman adalah klaim prediktif dan eksploratif, bukan kausal, dan bukan "yang pertama".

**Batas bukti.** Pencarian dilakukan pada 27 Desember 2026, berskala kecil dan tidak sistematis: enam kueri di satu mesin pencari umum untuk studi terdahulu, ditambah penelusuran singkat untuk metode dan positive deviance. Google Scholar, Garuda, SINTA, dan Scopus tidak ditelusuri langsung. Isi paper dibaca lewat alat ekstraksi, sehingga **setiap kutipan, angka, dan sel tabel wajib dicek di PDF asli** sebelum masuk naskah. Sumber yang hanya terbaca abstraknya ditandai **[abstrak saja]**.

## Studi terdahulu jarang menguji provinsi yang belum dikenal

"TD" berarti tidak ditemukan pada teks yang terbaca. Itu tidak sama dengan "tidak dilakukan". Kolom "Prediktor bocor" hanya mencatat apakah wasting atau underweight dipakai sebagai prediktor.

**Tabel 1. Perbandingan studi terdahulu (draf, perlu diverifikasi)**

| Studi | Data dan n | Metode | Desain validasi | Baseline naif | Prediktor bocor | Interval prediksi | Catatan |
|---|---|---|---|---|---|---|---|
| [Jaya dkk. (2026)](https://www.mdpi.com/2071-1050/18/12/5959) | Dashboard konvergensi Kemendagri (data administratif); 514 kab/kota, 2022-2024 | BYM2, SPDE-INLA, hybrid dengan XGBoost, RF, Elastic Net | Temporal: latih 2022-2023, uji 2024 | TD; pembandingnya model Bayesian | Tidak | Coverage TD | Target bukan prevalensi SKI, jadi RMSE tidak sebanding |
| [Pasaribu dkk. (2026)](https://journal.binus.ac.id/index.php/comtech/article/download/13732/5652) | SKI 2023 dan BPS; sekitar 8 provinsi; n tidak dinyatakan | Logistic, decision tree, RF, SVM, SHAP | TD | TD; logistic sebagai pembanding | **Ya, keduanya** | TD | Target biner (batas 14%); underweight teratas menurut SHAP |
| [Dewi dkk. (2026)](https://journal.unesa.ac.id/index.php/jram/article/view/52920/15835) | Statistik Potensi Desa 2024; 119 kab/kota di Jawa | CART, RF, XGBoost | 5-fold CV; pengelompokan tidak dijelaskan | TD | Tidak | TD | Subset fitur dipilih dengan error CV yang juga dilaporkan |
| [Yuniarsyih dkk. (2025)](https://ejurnal.ung.ac.id/index.php/Euler/article/download/31680/10964) | Kemenkes, BPS, Badan Pangan 2023; 119 kab/kota di Jawa | Logistic, RF | 10-fold CV; status out-of-fold belum jelas | TD | Tidak | TD | Target biner (batas 20%) |
| [Ramadanti dkk. (tahun perlu dicek)](https://proceedings.stis.ac.id/icdsos/article/download/394/140/3384) | SSGBI/e-PPGBM/SSGI dan BPS; 13 kab/kota x 4 tahun = 52 baris, Kalimantan Selatan | Linear, RF, SVR, regresi panel | Split tunggal; rasio tidak disebut | TD | Tidak jelas: "malnutrition" tanpa definisi | TD | Tidak jelas apakah satu daerah bisa ada di train dan test |
| [Kurniawan dkk. (2025)](https://journal.unnes.ac.id/journals/kemas/article/download/20978/6094/109279) | SKI 2023; 499 kab/kota (514 dikurangi 15) | Korelasi, regresi linear sederhana | Tidak ada; studi asosiasi | Tidak berlaku | Tidak | TD | Rujukan untuk data dan eksklusi yang sama |
| [Pratama dkk. (2024)](https://jurnal.atmaluhur.ac.id/index.php/sisfokom/article/download/2097/990) | BPS dan Kemenkes/SSGI 2021-2022; 34 provinsi; n total tidak dinyatakan | SVR, decision tree, RF, GAM | Split 80/20; acak atau tidak, tidak disebut | TD | Tidak | TD | Unit provinsi, bukan kab/kota |
| [Osgood-Zimmerman dkk. (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6346257/) | Lebih dari 1,15 juta anak, 51 negara Afrika; grid 5x5 km | Stacking GAM, boosted trees, lasso, lalu Gaussian process | Spatially stratified 5-fold CV | Mean TD; membandingkan lima formulasi | Tidak dinyatakan sebagai kovariat | Ya; coverage rata-rata 93,25% untuk nominal 95% | Interval Bayesian, bukan conformal |
| [LBD Collaborators (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7015855/) | 460 survei, sekitar 4,6 juta anak, 105 negara | Serumpun dengan studi 2018 | 5-fold CV dengan holdout per wilayah agregat | TD | Tidak | Ya; nilai coverage belum terbaca | Kovariat global, bukan indikator Indonesia |
| [Saufi (2026)](https://journal.unhas.ac.id/index.php/ESTIMASI/article/view/53544/15517) | 23 kab/kota di Kalimantan; **outcome PDRB per kapita, bukan stunting** | GWR dan machine learning | Latih di satu provinsi, uji di provinsi lain | Belum dicek | Tidak berlaku | Ya; jackknife+ 90% | Preseden metode terdekat |
| **Studi ini** | SKI 2023; 499 kab/kota | Ridge, Lasso, SVR, Random Forest, XGBoost, MLP, mixed-effects | Repeated 5-fold acak vs leave-one-province-out (34 provinsi) | Mean dan mean provinsi | Hanya dalam uji kebocoran | Conformal 90% | Angka hasil sengaja belum diisi |

Tabel ini menunjukkan tiga celah: baseline mean tidak ditemukan di satu pun studi stunting dalam tabel, desain validasi sering kurang jelas, dan interval prediksi jarang ada. Validasi spasial untuk stunting muncul pada dua paper *Nature*, bukan pada studi Indonesia yang terbaca penuh. Namun pasangan "uji lintas provinsi dan interval" **sudah pernah dipakai pada kab/kota Indonesia** oleh Saufi, walau untuk PDRB. Di sana R2 Random Forest turun dari 0,748 in-sample menjadi -0,795 di provinsi lain ([Saufi 2026](https://journal.unhas.ac.id/index.php/ESTIMASI/article/view/53544/15517)). Buktinya lemah karena n hanya 23, dan pembandingnya in-sample, bukan CV acak.

Satu studi penting belum terbaca penuh: Eryando dkk. (2022), model spatial autoregressive untuk 514 kab/kota dengan Riskesdas 2018 ([DOAJ](https://doaj.org/article/6315d149b75a4a149f6f9bab5da11485)) **[abstrak saja]**. Cari teks lengkapnya sebelum Tabel 1 dikunci.

## Split acak mengenali provinsi, LOPO menguji transfer

Roberts dkk. menyarankan split yang meniru pemakaian model: tahan satu kelompok utuh bila targetnya kelompok baru, sedangkan fold acak bisa memadai bila kelompok yang sama muncul saat model dipakai. Mereka juga mengingatkan bahwa random effect saja tidak menghapus optimisme CV acak ([Roberts dkk. 2017](https://www.biometrie.uni-freiburg.de/mitarbeiter/dormann/roberts-et-al-2017-ecography.pdf)).

Struktur data kalian memperbesar perbedaan itu. Sembilan indikator IKPS bernilai sama untuk semua kab/kota dalam satu provinsi, sehingga kombinasinya bisa bekerja seperti label provinsi. Menurut penalaran kami, model yang hanya memakai sembilan indikator itu paling jauh menebak mean provinsi, dan informasi efektifnya mendekati 34 titik, bukan 499. Literatur mendukung mekanisme ini lewat analogi. Pada data spasial, R2 satu kasus turun dari **0,87 dengan CV acak menjadi 0,07 per fold dengan CV spasial**, atau 0,58 bila dihitung gabungan ([Meyer dkk. 2019](https://arxiv.org/pdf/1908.07805), preprint). Pada data klinis, model dapat mengenali orangnya, lalu membaca labelnya ([Saeb dkk. 2017](https://academic.oup.com/gigascience/article/6/5/gix019/3071704)). Tidak ditemukan sumber yang menguji hal ini pada wilayah administratif.

Peringkat model juga bisa berubah. Dalam satu studi klasifikasi, AUROC Random Forest turun dari 0,912 ke 0,699, sedangkan GAM turun dari 0,874 ke 0,708 dan sedikit memimpin ([Schratz dkk. 2019](https://arxiv.org/pdf/1803.11266), preprint; header tabel hasil ekstraksi rusak, jadi cek ulang). Artinya keunggulan model fleksibel hilang, bukan bahwa model sederhana selalu lebih baik.

### Argumen tandingan: LOPO bisa terlalu pesimistis

Wadoux dkk. menolak CV spasial sebagai ukuran akurasi peta. Dalam simulasi mereka, CV acak hampir tidak bias bila sampelnya tidak mengelompok, sedangkan skema spasial melebih-lebihkan error ([Wadoux dkk. 2021](https://data.imas.utas.edu.au/attachments/a81f6b58-2942-451a-a563-321aea49545a/AAP4501_HIMI_Demersal_Fish_HMSC/Manuscript/Papers%20of%20interest/Wadaoux_2021.pdf)). Studi lanjutannya menemukan CV acak bermasalah ketika sampel mengelompok, dan tidak satu pun varian k-fold andal untuk mengukur error ekstrapolasi ([de Bruin dkk. 2022](https://edepot.wur.nl/569552)). Jalan tengahnya, kNNDM, menyamakan tingkat kesulitan fold dengan tugas prediksi ([Linnenbrink dkk. 2024](https://gmd.copernicus.org/articles/17/5897/2024/gmd-17-5897-2024.pdf)). Manfaatnya tampak kecil di sini karena 499 daerah itu hampir seluruh populasi kab/kota.

Kritik ini relevan karena semua daerah kalian berada di provinsi yang teramati. Karena itu, jangan menyebut LOPO "akurasi yang sebenarnya" atau CV acak "salah". Kalimat yang bisa diadaptasi: "CV acak memperkirakan akurasi untuk kab/kota di provinsi yang terwakili; LOPO memperkirakan transfer ke provinsi yang tidak terwakili."

Ada tiga konsekuensi praktis, semuanya penalaran kami kecuali yang bersumber. Pertama, saat LOPO, mean provinsi yang ditahan tidak tersedia, jadi baseline itu harus diganti mean data latih. Kedua, tuning di dalam LOPO sebaiknya memakai inner fold per provinsi, sejalan dengan saran memakai skema spasial yang sama di kedua loop ([Schratz dkk. 2019](https://arxiv.org/pdf/1803.11266)). Ketiga, bandingkan model dengan provinsi sebagai unit. Dalam simulasi dengan 30 kelompok, mengabaikan klaster membuat uji nominal 5% salah menolak sekitar 47% ([Cameron dkk., versi NBER](https://www.nber.org/papers/t0344.pdf)). Simulasi itu tentang koefisien regresi, jadi penerapannya pada selisih error LOPO hanya perkiraan.

## Kandidat positive deviant perlu lolos beberapa saringan

Handbook Data Powered Positive Deviance mendukung ide dasar kalian: bandingkan daerah dengan konteks serupa, lalu periksa residual ekstrem. Handbook itu juga meminta pengecekan antarwaktu, beberapa metode outlier, dan konfirmasi lapangan ([Albanna, Pawelke dkk. 2021](https://hummedia.manchester.ac.uk/institutes/gdi/publications/workingpapers/di/dppd_handbook_nov_2021-dd_wp92.pdf); baru sekitar dua pertiga yang terbaca). Aturan berbasis interval prediksi tidak ditemukan di bagian itu, jadi kalian harus membela pilihan conformal sendiri.

**Tetapkan arti "deviant" dulu.** Residual CV acak membandingkan daerah dengan harapan yang sudah menyerap level provinsinya. Residual LOPO membandingkannya dengan daerah berkondisi serupa di provinsi lain, sehingga satu provinsi yang baik bisa menandai banyak daerahnya sekaligus. Opsi paling ketat adalah mensyaratkan lolos di keduanya; harganya, daftar menjadi lebih pendek. Pisahkan juga faktor struktural dari indikator yang mungkin merupakan mekanisme keberhasilan, seperti layanan kesehatan. Mengontrol mekanisme bisa menghapus keberhasilan yang sedang dicari.

**Jangan membaca jumlah kandidat sebagai temuan.** Interval 90% dua sisi menyisakan sekitar 5% di ekor bawah. Dari 499 daerah, sekitar 25 akan tertandai hanya karena aturannya. Interval itu juga mencakup nilai survei yang teramati, bukan prevalensi sebenarnya.

**Sebut jenis conformal dengan tepat.** Leave-one-out biasa tidak punya jaminan umum, dan jackknife+ menjamin paling sedikit 80% untuk nominal 90%, dengan syarat data exchangeable ([Barber dkk.](https://arxiv.org/pdf/1905.02928)). Data berkelompok melanggar syarat itu bila provinsinya diabaikan. Untuk kelompok lama dengan kovariat, jaminannya masih masalah terbuka ([Dunn dkk.](https://arxiv.org/pdf/1809.07441)). Jadi laporkan **coverage empiris** per skema validasi, dan jangan memakai lebar interval dari satu skema untuk skema lain.

**Uji kestabilan dan persistensi.** Goldstein dan Spiegelhalter menunjukkan peringkat sangat peka terhadap sampling error, dan nilai ekstrem layak untuk penyaringan, bukan vonis ([Goldstein & Spiegelhalter 1996](https://www.bristol.ac.uk/media-library/sites/cmm/migrated/documents/limitations-of-league-tables.pdf)). Laporkan seberapa sering tiap daerah tertandai saat seed, model, dan nilai survei diacak sesuai standard error-nya. Setelah daftar 2023 dibekukan, cek dengan SSGI. Edisi 2024 menyediakan tabel kab/kota dengan CI, tetapi menahan sebagian daerah, antara lain yang berubah lebih dari 10 poin ([SSGI 2024](https://eprints.poltekkesadisutjipto.ac.id/id/eprint/1991/1/SSGI_DALAM_ANGKA_LAUNCHING_250526_signed.pdf)). Akibatnya persistensi bisa tampak terlalu bagus, jadi laporkan berapa kandidat yang hilang. Edisi 2022 memuat 486 kab/kota tanpa CI yang ditemukan ([SSGI 2022](https://www.badankebijakan.kemkes.go.id/repositori/id/eprint/4855/3/Buku%20Saku%20SSGI%202022%20rev%20270123%20OK.pdf)). Keterbandingan SKI dan SSGI belum terkonfirmasi.

## Klaim yang aman bersifat prediktif dan bersyarat

| Boleh, bila hasil mendukung | Jangan |
|---|---|
| "Model memprediksi lebih baik daripada baseline pada skema X" | "Model akurat" tanpa skema dan baseline |
| "Kinerja berubah saat provinsi ditahan" | "LOPO membuktikan CV acak salah" |
| "Prediktor ini membantu prediksi" | "Prediktor ini menyebabkan atau menurunkan stunting" |
| "Kandidat untuk ditelusuri lebih lanjut" | "Daerah ini terbukti punya praktik terbaik" |
| "Coverage empiris pada skema X sebesar ..." | "Dijamin mencakup 90% di setiap provinsi" |
| "Dalam pencarian non-sistematis pada 27 Desember 2026, kami tidak menemukan ..." | "Studi pertama" |
| "Wasting dan underweight berasal dari anak dan survei yang sama" | "Studi lain keliru karena memakainya" |

Baris terakhir perlu nada netral. Underweight ikut mencerminkan tinggi badan, jadi wajar bila menjadi prediktor kuat, seperti pada [Pasaribu dkk. 2026](https://journal.binus.ac.id/index.php/comtech/article/download/13732/5652). Itu masalah untuk tujuan "prediksi dari kondisi daerah", tetapi tidak selalu untuk deskripsi. Satu studi juga hanya contoh, bukan bukti bahwa praktik ini umum.

Klaim kebaruan harus sempit. Hanya satu kueri menyasar perbandingan CV acak dan validasi per provinsi, sedangkan conformal untuk stunting kab/kota tidak dicari secara khusus. Unit analisis kalian juga kab/kota, sehingga hasilnya tidak boleh diturunkan menjadi kesimpulan tentang rumah tangga atau anak.

## Kesimpulan

Kekuatan paper ini bukan pada model dengan R2 tertinggi, melainkan pada kejelasan pertanyaan yang dijawab setiap angka. Hasil "model kompleks tidak unggul saat provinsi ditahan" pun tetap berguna, asalkan selisih dan ketidakpastiannya dilaporkan.

Hasil utama (run 27 Desember 2026) sudah terlihat, jadi semua analisis yang dipilih sesudahnya harus dilabeli eksploratif atau tambahan. Sebelum membuka data SSGI 2022 atau 2024, kelompok perlu menuliskan dan memberi tanggal pada tiga hal: arti "deviant", daftar kandidat 2023 yang dibekukan, dan definisi "persisten". Lalu ulangi pencarian di Scopus, Garuda, dan Google Scholar, karena kalimat kebaruan hanya sekuat pencarian di belakangnya.
