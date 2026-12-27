# Arsip proyek: prediksi stunting kabupaten/kota di Indonesia (SML)

Diperbarui 28 Desember 2026, setelah semua notebook selesai di-run.

## Status
- Judul lama (positive deviance) **dilepas**. Judul baru masih didiskusikan kelompok dan dosen.
- Fokus: validasi dan kebocoran (RQ2 dan RQ3). Polanya terulang pada data 2022.
- **Mulai dari `3_dokumen/ringkasan-hasil-final.md`.**

## 1_notebook
Semua notebook sudah di-run di Kaggle dan memuat output. Semuanya membaca `stunting_kabkota_gabungan_2022_2023_2024.csv`.

| File | Isi |
|---|---|
| `EDA_Stunting_v2_sudah_run.ipynb` | Eksplorasi 2023 dan perbandingan 2022-2024 |
| `A_Notebook_Utama_v3_sudah_run.ipynb` | Hasil utama RQ1-RQ4 (2023) dan uji ulang RQ2-RQ3 (2022) |
| `B_Analisis_Tambahan_v2_sudah_run.ipynb` | Plasebo, label acak, seed, galat per provinsi, kandidat |
| `C_Konsistensi_sudah_run.ipynb` | Uji konsistensi positive deviance 2022-2023 |

Kalau di-run ulang, sesuaikan lokasi file di Notebook C. Notebook versi lama tidak disertakan; angka 2023 untuk RQ1-RQ3 di versi terbaru sama dengan versi lama.

## 2_data_final
| File | Isi |
|---|---|
| `stunting_kabkota_gabungan_2022_2023_2024.csv` | **Dipakai semua notebook.** 1.423 baris, satu baris per daerah per tahun. MD5 32e51e696a4fc488fc3c0685a380d6c6 |
| `stunting_kabkota_final_2022.csv` | 512 daerah; 22 daerah NTT hasil prediksi (`y_prediksi` = 1) |
| `stunting_kabkota_final_2023.csv` | 499 daerah |
| `stunting_kabkota_final_2024.csv` | 412 daerah, estimasi langsung |
| `stunting_kabkota_sae_2024_terpisah.csv` | 102 daerah SAE, jangan digabung |
| `kamus_data_*.csv` | Arti dan sumber tiap kolom |
| `kabkota_dikeluarkan_tanpa_Y.csv` | 15 daerah tanpa Y 2023 |

## 3_dokumen
| File | Isi |
|---|---|
| `rangkuman-untuk-dosen-dan-kelompok.md` | **Versi singkat untuk dosen dan versi sederhana untuk anggota** |
| `ringkasan-hasil-final.md` | **Angka final, klaim yang boleh dan tidak boleh ditulis, keterbatasan** |
| `hasil-notebook-c.md` | Rincian uji konsistensi |
| `protokol-konsistensi-positive-deviance.md` | Aturan Notebook C, dikunci sebelum hasil |
| `protokol-uji-ulang-2022.md` | Aturan uji ulang 2022, dikunci sebelum hasil |
| `asal-dataset-2022-2023-2024.md` | Sumber data, hasil pengecekan, batasan |
| `Validasi_dan_kebocoran_model_stunting.md` | Catatan literatur per 27 Desember 2026. Kutipan wajib dicek di PDF asli |
| `Kesimpulan.md` | Catatan kelompok sebelum run final (arsip, sebagian sudah usang) |

## 4_data_mentah dan 5_skrip
CSV BPS per tahun, indikator provinsi IKPS, teks dari PDF sumber, serta skrip pembuat dan pemeriksa data. Lokasi file di skrip perlu disesuaikan sebelum dijalankan.

## 6_riwayat_chat
| File | Isi |
|---|---|
| `rekap-semua-chat.md` | Rekap lima chat di project lama (rekap, bukan transkrip) |
| `instruksi-project-baru.md` | Instruksi untuk project baru |
| `LOG-awal-project-baru.md` | Log awal: ringkasan proyek dan riwayat diskusi |
| `struktur-github-dari-gambar.md` | Struktur folder dari contoh, dalam bentuk teks |

## Tidak ada di arsip ini
- PDF SKI 2023 (44 MB): https://www.badankebijakan.kemkes.go.id/ski-2023-dalam-angka/
- Folder output Kaggle (`outputs_v3`, `eda_outputs`, `B_outputs`, `outputs_c`), berisi tabel CSV dan gambar resolusi tinggi. Unduh dari halaman notebook masing-masing.
- Delapan catatan lama di project Claude (yang masih berlaku dirangkum di `rekap-semua-chat.md`), materi kuliah, dan PDF Best Practices.

`MANIFEST_MD5.txt` memuat sidik jari tiap file.
