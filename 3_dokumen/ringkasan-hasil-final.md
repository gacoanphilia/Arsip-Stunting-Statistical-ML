# Ringkasan hasil final (run Kaggle 28 Desember 2026, waktu Indonesia)

Menggantikan `ringkasan-hasil-notebook.md` (27 Desember 2026). Data: `stunting_kabkota_gabungan_2022_2023_2024.csv`, MD5 32e51e696a4fc488fc3c0685a380d6c6. Library: numpy 2.1.3, scikit-learn 1.6.1, xgboost 3.4.1. Kode yang di-run sama persis dengan versi yang disiapkan, tanpa error.

## Status
- Judul lama (positive deviance) **dilepas**. Judul baru belum ditetapkan.
- Fokus paper: validasi dan kebocoran (RQ2 dan RQ3). RQ1 pendukung, RQ4 eksploratif.

## RQ1: kemampuan prediksi (2023, 499 daerah)
| Model | R2 acak | R2 LOPO |
|---|---|---|
| Mean | -0,001 | -0,038 |
| Province mean | 0,400 | -0,033 |
| Linear (MLR) | 0,343 | 0,201 |
| Mixed-effects | 0,469 | 0,197 |
| Ridge | 0,342 | 0,218 |
| Lasso | 0,343 | 0,231 |
| SVR | 0,353 | 0,254 |
| Random Forest | 0,453 | 0,235 |
| XGBoost | 0,446 | 0,178 |
| MLP (satu seed) | 0,400 | 0,221 |

Di LOPO, bootstrap menunjukkan semua model kecuali XGBoost mengalahkan Mean. Menurut Wilcoxon-Holm hanya Random Forest. Uji utama diganti dari Wilcoxon ke bootstrap setelah Run 1 (*post hoc*), jadi laporkan keduanya.

## RQ2: apakah selisih Ridge dan XGBoost berubah?
Selisih = RMSE Ridge - RMSE XGBoost. Positif berarti XGBoost lebih baik. Kurung = CI 95%.

| Data dan fitur | Acak | LOPO | Perubahan |
|---|---|---|---|
| **2023, gabungan** | 0,56 (0,10; 1,19) | -0,19 (-0,76; 0,44) | **0,75 (0,36; 1,15)** |
| **2022, gabungan** | 0,41 (0,09; 0,86) | -0,40 (-0,82; 0,08) | **0,81 (0,46; 1,14)** |
| 2023, kab/kota saja | 0,02 (-0,25; 0,37) | -0,22 (-0,56; 0,05) | 0,24 (-0,03; 0,57) |
| 2022, kab/kota saja | -0,03 (-0,17; 0,13) | -0,46 (-0,88; -0,12) | 0,43 (0,13; 0,81) |
| 2023, provinsi saja | 0,81 (0,25; 1,56) | -0,36 (-0,99; 0,41) | 1,16 (0,60; 1,72) |
| 2022, provinsi saja | 0,78 (0,36; 1,35) | -0,11 (-0,58; 0,37) | 0,89 (0,37; 1,51) |

- **Terulang pada 2022** menurut protokol. Pada 477 daerah yang sama: 2022 = 0,75 (0,33; 1,18), 2023 = 0,90 (0,49; 1,34).
- Arah sama di 10 dari 10 seed (2023).
- Dari 6 pasangan linear-nonlinear, hanya 2 yang jelas setelah Holm, dan keduanya melibatkan XGBoost.
- **Hati-hati soal penyebab.** XGBoost hanya unggul di split acak kalau ada X provinsi. Namun, pada 2022 perubahan juga muncul dengan X kab/kota saja. Jadi, X provinsi berperan, tetapi bukan satu-satunya penjelasan.

### Plasebo: R2 XGBoost, split acak
| Tahun | Kab/kota saja | + angka acak per provinsi (min; maks) | + X provinsi asli |
|---|---|---|---|
| 2023 | 0,274 | 0,447 (0,427; 0,460) | 0,453 |
| 2022 | 0,339 | 0,507 (0,486; 0,529) | 0,515 |

**Terulang pada 2022.** Tabel ini memakai satu ulangan split. Dengan tiga ulangan, 2023 = 0,266; 0,447; 0,446. Plasebo tidak membuktikan bahwa indikator kesehatan provinsi tidak penting.

## RQ3: kebocoran
| Tahun | Model | R2 LOPO bersih | R2 LOPO + wasting dan underweight | Penurunan RMSE LOPO (CI 95%) |
|---|---|---|---|---|
| 2023 | Ridge | 0,218 | 0,654 | 2,50 (1,47; 3,53) |
| 2023 | XGBoost | 0,178 | 0,574 | 2,14 (1,30; 2,92) |
| 2022 | Ridge | 0,341 | 0,650 | 1,84 (0,82; 2,80) |
| 2022 | XGBoost | 0,261 | 0,670 | 2,38 (1,58; 3,23) |

**Terulang pada 2022.** Label acak total: R2 maksimum 0,012, tidak ada tanda kebocoran lain.

## RQ4: positive deviance (eksploratif)
- Notebook C: 4 daerah konsisten, harapan kebetulan 1,98, p = 0,117.
- Notebook B: 6 daerah lolos kriteria ketat, rata-rata simulasi 4,6, p = 0,295. Versi lama dengan 38 provinsi: 8 daerah, p = 0,077.
- 12 daerah tahan terhadap variasi model, tetapi tidak dilaporkan sebagai temuan.

## Yang boleh ditulis
- "Keunggulan XGBoost atas Ridge menyusut ketika provinsi uji tidak ada di data latih, dan pola ini muncul pada 2023 dan 2022."
- "Pada split acak, X provinsi asli tidak terlihat lebih berguna daripada angka acak per provinsi."
- "Memasukkan wasting dan underweight menaikkan skor secara besar."

## Yang jangan ditulis
- "Model linear mengalahkan XGBoost di LOPO": CI analisis utama memuat 0 di kedua tahun.
- "Semua model nonlinear gagal di provinsi baru."
- "X provinsi adalah penyebab penyusutan" atau "LOPO adalah akurasi yang sebenarnya".
- "2022 adalah konfirmasi independen": daerahnya hampir sama dan X hampir tidak berubah.
- Naik-turunnya stunting antartahun sebagai temuan.

## Keterbatasan yang tersisa
- MLP memakai satu seed; materi dosen meminta minimal lima.
- Skor LOPO peka terhadap versi library: R2 Ridge 0,218 di Kaggle, 0,196 dengan scikit-learn 1.9.1. Pakai angka dari run ini saja.
- Interval bootstrap dengan 33-34 provinsi bisa terlalu sempit. Tanyakan ke dosen soal *wild cluster bootstrap*.
- Cakupan conformal belum diuji di LOPO.
- XGBoost dan rata-rata provinsi belum dibandingkan dengan uji langsung.
- Notebook B dan uji ulang 2022 dirancang setelah hasil 2023 terlihat.
