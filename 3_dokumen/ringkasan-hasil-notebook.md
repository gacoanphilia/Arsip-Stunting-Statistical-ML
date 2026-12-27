# Ringkasan hasil notebook (per 27 Desember 2026)

Dataset: stunting_kabkota_final_2023.csv, 499 kab/kota, MD5 711907940de16bfaea3bfcfbc0aafce5.

## Notebook
- A (EDA): tanpa model. Hubungan X dengan Y masih terkunci.
- Notebook utama (teman): protokol tersimpan 27 Des 2026 18.49 WIB. Ini HASIL UTAMA.
- B (analisis tambahan): dirancang SETELAH hasil utama terlihat. Mengulang 8 model notebook utama; R2 sama sampai 3 desimal.

## Hasil utama
| Model | R2 split acak | R2 LOPO (34 provinsi) |
|---|---|---|
| Mean | -0,001 | -0,038 |
| Province mean | 0,400 | -0,033 |
| Ridge | 0,342 | 0,218 |
| Lasso | 0,343 | 0,231 |
| Mixed-effects | 0,469 | 0,197 |
| SVR | 0,353 | 0,254 |
| Random Forest | 0,453 | 0,235 |
| XGBoost | 0,446 | 0,178 |

- RQ2: keunggulan XGBoost atas Ridge menyusut 0,75 poin RMSE (CI 0,36 sampai 1,14). Di LOPO tidak ada pemenang yang jelas.
- RQ3: menambah wasting dan underweight menaikkan R2 LOPO Ridge dari 0,218 ke 0,654, XGBoost dari 0,178 ke 0,574.

## Hasil tambahan (B)
- Plasebo: XGBoost split acak 0,446 dengan X provinsi asli, 0,447 dengan angka acak per provinsi (20 ulangan), 0,266 tanpa keduanya. Di LOPO, X provinsi asli tidak menambah skor.
- Penyusutan jelas hanya untuk XGBoost (2 dari 6 pasangan setelah Holm). Random Forest searah tapi tidak jelas; SVR tidak.
- 10 dari 10 seed memberi arah yang sama. Label acak: R2 maksimum 0,012.
- Ridge LOPO meleset paling jauh di Bali (-18,4 poin) dan NTT (+9,5 poin).
- RQ4: 8 daerah lolos kriteria ketat, rata-rata 4,5 di simulasi tanpa daerah istimewa (p = 0,077). 12 kandidat stabil antarvariasi model, tapi jumlah ekstremnya tidak jelas melebihi kebetulan.

## Status keputusan
Rekomendasi Claude, BELUM diputuskan kelompok: fokus paper pada validasi dan kebocoran (RQ2, RQ3), RQ4 jadi eksploratif, positive deviance keluar dari judul. Slide 76 dosen: AI tidak boleh memilih analisis setelah hasil tes terlihat, jadi kelompok yang memutuskan dan mencatatnya.
