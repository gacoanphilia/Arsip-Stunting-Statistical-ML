# Rangkuman proyek judul lama

28 Desember 2026. Angka diambil dari `ringkasan-hasil-final.md` dan `hasil-notebook-c.md`.

---

# Bagian 1. Untuk dosen

**Judul lama:** Identifikasi Positive Deviance Stunting di Indonesia dengan Machine Learning melalui Validasi Spasial dan Conformal Prediction

**Yang kami minta:** persetujuan untuk mengganti fokus dan judul.

## Yang kami kerjakan
- **Data:** prevalensi stunting balita 499 kabupaten/kota tahun 2023 (SKI, Kemenkes), dengan 5 indikator kabupaten/kota dan 9 indikator provinsi (BPS). Data 2022 (SSGI) dipakai untuk menguji ulang.
- **Metode:** regresi dengan beberapa model. Performa dinilai dengan dua cara: validasi acak dan validasi antarprovinsi, yaitu satu provinsi disembunyikan seluruhnya dari data latih.

## Kenapa judul lama dilepas
Kami menguji apakah daerah yang stuntingnya lebih rendah dari prediksi pada 2022 muncul lagi pada 2023. Sebelum uji dijalankan, kami menetapkan bahwa judul dipertahankan hanya jika p < 0,05.

- Ada 4 daerah yang konsisten, sedangkan kebetulan saja menghasilkan sekitar 2. **p = 0,117, tidak lolos.**
- Satu uji sensitivitas, yaitu tanpa dua daerah dengan data tidak lengkap, menghasilkan p = 0,041. Hasil itu berubah karena satu daerah yang tepat di garis batas, jadi keputusan tetap memakai analisis utama.
- Kesimpulan kami: **buktinya belum cukup**, bukan terbukti tidak ada.

## Yang justru kuat, dan terulang pada data 2022
| Temuan | 2023 | 2022 |
|---|---|---|
| Keunggulan XGBoost atas Ridge menyusut saat diuji di provinsi baru (poin RMSE) | 0,75 (CI 95% 0,36-1,15) | 0,81 (CI 95% 0,46-1,14) |
| R2 Ridge antarprovinsi naik jika wasting dan underweight dimasukkan | 0,22 menjadi 0,65 | 0,34 menjadi 0,65 |
| Pada validasi acak, R2 XGBoost dengan angka acak per provinsi hampir sama dengan indikator provinsi asli | 0,447 dan 0,453 | 0,507 dan 0,515 |

## Usulan arah baru
Menguji bagaimana validasi antarprovinsi dan kebocoran data mengubah penilaian model prediksi stunting. Positive deviance menjadi analisis eksploratif. Data dan model tetap.

## Yang kami akui
- Fokus baru dipilih setelah hasil 2023 terlihat. Uji ulang 2022 aturannya ditetapkan sebelum dijalankan, tetapi daerahnya hampir sama, jadi bukan konfirmasi independen.
- Uji utama untuk baseline diganti dari Wilcoxon ke bootstrap setelah percobaan pertama.
- Kemampuan prediksi di provinsi baru masih rendah (R2 tertinggi 0,25).
- 13 dari 15 daerah tanpa data 2023 berada di Papua.
- Claude dipakai untuk membantu kode, pengecekan data, dan penyusunan dokumen. Kelompok bertanggung jawab memeriksa hasilnya.

## Pertanyaan untuk Bapak/Ibu
1. Apakah arah baru ini disetujui?
2. Semua provinsi sudah disurvei. Apakah uji ke provinsi baru cukup beralasan sebagai uji ketahanan model?
3. Dengan 33-34 provinsi, apakah perlu *wild cluster bootstrap*?

---

# Bagian 2. Untuk anggota kelompok (versi sederhana)

**Intinya:** judul lama kita lepas karena buktinya belum cukup. Kerjaan kita tidak terbuang, karena data dan modelnya tetap dipakai untuk judul baru.

**Kenapa dilepas?**
Kita mencari daerah yang stuntingnya lebih rendah dari perkiraan. Kalau memang istimewa, harusnya muncul lagi di tahun lain. Ternyata hanya 4 daerah yang muncul di 2022 dan 2023, padahal kebetulan saja bisa menghasilkan sekitar 2. Batas yang kita sepakati dari awal tidak tercapai.

**Apa yang malah kuat?**
1. **Cara menguji model itu berpengaruh.** XGBoost unggul saat provinsinya sudah pernah dilihat. Begitu diuji di provinsi baru, keunggulannya tidak jelas lagi. Ibarat jago kandang.
2. **Model bisa sekadar mengenali provinsi.** Indikator provinsi kita ganti dengan angka acak, dan skornya hampir sama.
3. **Skor bisa tinggi karena "bocoran".** Wasting dan underweight diukur dari balita yang sama dengan stunting. Kalau dimasukkan, skornya melonjak.

Ketiganya muncul di data 2023 dan 2022.

**Jangan sampai salah ngomong:**
| Jangan | Yang benar |
|---|---|
| "Positive deviance terbukti tidak ada" | "Buktinya belum cukup" |
| "Ridge mengalahkan XGBoost" | "Keunggulan XGBoost menyusut" |
| "Semua model canggih gagal" | "Yang jelas menyusut hanya XGBoost" |
| "X menyebabkan stunting" | "Model mengandalkan X" |

**Selanjutnya:** tentukan judul baru, konsultasi ke dosen, cek paper terdahulu di PDF aslinya, lalu pindahkan analisis final ke `scripts/`.
