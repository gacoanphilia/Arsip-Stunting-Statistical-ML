# Protokol: konsistensi kandidat positive deviance

Ditulis 28 Desember 2026, sebelum analisis konsistensi dijalankan. Tanda satu tahun untuk 2023 sudah pernah dilihat di Run 1 dan Notebook A/B, jadi tahun 2023 bukan data yang sepenuhnya baru.

## Sudah disetujui
1. Kandidat konsisten = stunting di bawah batas bawah interval pada 2022 **dan** 2023.
2. NTT dikeluarkan karena Y 2022-nya hasil prediksi. Tersisa 477 daerah dengan Y di kedua tahun.
3. 2024 hanya pelengkap, karena bukunya menyembunyikan daerah yang berubah lebih dari 10% dari tahun sebelumnya.
4. Kelompok efek provinsi (diputuskan 28 Desember 2026, sebelum hasil): `province_bps34` untuk analisis utama, `province` (38) untuk uji sensitivitas. Tanpa NTT, yang terpakai 33 dan 37 provinsi.
5. Batas keputusan (disetujui 28 Desember 2026, sebelum hasil): judul positive deviance dipertahankan hanya jika jumlah kandidat konsisten melebihi kebetulan dengan p permutasi < 0,05. Jika p >= 0,05, pindah ke Plan B ("Validasi dan Kebocoran") dan positive deviance menjadi analisis tambahan.
6. Semua 477 daerah tetap dipakai, termasuk 64 daerah yang berubah lebih dari 10 poin.

## Tambahan yang disepakati kelompok (28 Desember 2026, sebelum hasil)
- **a. Klaim judul.** Lolos p < 0,05 hanya menunjukkan tandanya berulang, bukan bukti positive deviance. Kalau lolos, judul memakai istilah "Kandidat Positive Deviance".
- **b. Data latih.** Model dan interval tahun 2022 dan 2023 sama-sama dibentuk dari 477 daerah yang sama.
- **c. Cakupan conformal** dicek pada daerah yang tidak ikut membentuk interval, secara keseluruhan dan per provinsi. Hasilnya dilaporkan apa pun nilainya dan tidak mengubah keputusan judul.

## Rincian teknis usulan Claude (berlaku saat run kecuali kelompok mengubahnya sebelum ada hasil)
7. Model sama dengan RQ4 di notebook: mixed-effects, 5 X kab/kota, satu daerah disembunyikan, interval conformal 90%, dijalankan terpisah untuk tiap tahun.
8. Uji permutasi: tanda 2023 diacak antar daerah di dalam provinsi yang sama (34 provinsi), 10.000 kali, satu sisi, seed 42. Statistiknya jumlah daerah yang bertanda di kedua tahun.
9. Pembanding kasar: 477 x (proporsi tertanda 2022) x (proporsi tertanda 2023). Kalau tiap tahun 5%, hasilnya sekitar 1,2 daerah, sehingga perlu kira-kira minimal 4 kandidat konsisten untuk mencapai p < 0,05.
10. X yang kosong (Lanny Jaya, Mamberamo Tengah) diisi median data latih. Uji sensitivitas: tanpa kedua daerah itu, dan dengan 38 provinsi. Keputusan judul mengikuti analisis utama.
11. Cek cakupan: 5 lipatan x 5 ulangan (seed 42). Di tiap lipatan, interval dibentuk dari galat satu-daerah-disembunyikan pada data latih, lalu diuji pada lipatan yang disembunyikan. Lipatan dibagi acak antar daerah.
12. p permutasi = (jumlah acakan >= hasil asli + 1) / (10.000 + 1). Peluang eksak (hipergeometrik per provinsi) dihitung sebagai pemeriksa kode; keputusan memakai p permutasi.
13. 2024 hanya ditampilkan sebagai kolom keterangan untuk kandidat konsisten.
14. Dijalankan di Notebook C (`Notebook_C_Konsistensi_Positive_Deviance.ipynb`). Kodenya diuji dengan Y simulasi, bukan Y asli.

## Batas klaim
Tanda berulang berarti stunting daerah itu berulang kali lebih rendah dari perkiraan model. Penyebabnya bisa faktor yang tidak ada di data, bukan praktik yang lebih baik.
