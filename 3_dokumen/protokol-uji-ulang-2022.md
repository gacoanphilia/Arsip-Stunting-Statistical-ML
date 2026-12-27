# Protokol: uji ulang RQ2 dan RQ3 pada data 2022

Ditulis 28 Desember 2026, sebelum uji ulang dijalankan. Hasil 2023 (Notebook A dan B) sudah terlihat. Y 2022 juga sudah dipakai di Notebook C untuk uji konsistensi, tetapi RQ2 dan RQ3 belum pernah dihitung pada 2022.

## Tujuan
Mengecek apakah pola RQ2 dan RQ3 pada 2023 muncul lagi di survei lain. Ini **tidak membuka kembali Plan A**: keputusan Notebook C tetap berlaku.

## Data
1. 2023 tetap analisis utama: 499 daerah, 34 provinsi.
2. 2022 menjadi uji ulang: 490 daerah, 33 provinsi. NTT dikeluarkan karena Y-nya hasil prediksi.
3. Tahun tidak pernah digabung dalam satu model, karena daerah yang sama muncul berulang.
4. 2024 tidak dipakai untuk uji ulang: tidak ada X provinsi dan datanya sudah disaring. Hanya tampil di EDA.

## Metode
5. Pasangan tetap Ridge dan XGBoost. X, tuning, lipatan, seed, dan bootstrap sama dengan 2023. Tidak ada model baru.
6. LOPO memakai `province_bps34`.

## Aturan membaca hasil 2022
| Uji | Disebut terulang jika |
|---|---|
| **RQ2 (utama)** | CI 95% perubahan selisih RMSE (acak - LOPO) seluruhnya di atas 0 |
| **RQ3 (utama)** | CI 95% penurunan RMSE LOPO setelah wasting dan underweight ditambahkan seluruhnya di atas 0, untuk Ridge **dan** XGBoost |
| Plasebo (tambahan) | R2 XGBoost dengan X provinsi asli tidak melebihi R2 tertinggi dari 20 plasebo, pada lipatan yang sama |

- Kalau tidak terulang, klaim dibatasi untuk 2023 dan hasil 2022 tetap dilaporkan.
- CI yang memuat 0 berarti "belum ada bukti jelas", bukan "terbukti tidak ada".
- Hasil per level prediktor dan sensitivitas 477 daerah yang sama di kedua tahun dilaporkan, tetapi tidak menentukan status terulang.

## Perubahan lain pada notebook
- RQ4 memakai 34 provinsi, mengikuti protokol konsistensi, dan berstatus eksploratif.
- Urutan baris 2023 dipertahankan supaya lipatan CV sama dengan run 27 Desember 2026.

## Batas klaim
2022 dan 2023 memuat daerah yang sama dan X yang hampir sama. Jadi 2022 adalah uji ulang pada survei lain, bukan sampel yang sepenuhnya independen. Naik-turunnya stunting antartahun tidak ditulis sebagai temuan.
