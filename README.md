# Arsip proyek: prediksi stunting kabupaten/kota di Indonesia (SML)

Dikumpulkan 28 Desember 2026.

## Status saat diarsipkan
- Uji konsistensi positive deviance: p = 0,117, tidak lolos batas 0,05. Menurut protokol: **Plan B (Validasi dan Kebocoran)**.
- Judul baru **belum diputuskan** kelompok dan dosen.
- Notebook utama belum dirapikan untuk run final. RQ4 di dalamnya masih memakai 38 provinsi.

## 1_notebook
| File | Isi | Output |
|---|---|---|
| `EDA_Stunting_2023_tanpa_output.ipynb` | Eksplorasi data, tanpa model | **Tidak ada** |
| `A_Notebook_Utama_sudah_run.ipynb` | Hasil utama RQ1-RQ4 | Ada |
| `B_Analisis_Tambahan_tanpa_output.ipynb` | Plasebo, label acak, seed, galat per provinsi, kandidat | **Tidak ada**; angkanya di `3_dokumen/ringkasan-hasil-notebook.md` |
| `C_Konsistensi_sudah_run.ipynb` | Uji konsistensi 2022-2023 | Ada |
| `C_Konsistensi_versi_terkunci.ipynb` | Kode C sebelum run; hanya lokasi file yang berbeda | Tidak ada |

Catatan nama: di `ringkasan-hasil-notebook.md`, "A" berarti EDA. Di arsip ini, A = notebook utama.

Notebook utama, EDA, dan B membaca `stunting_kabkota_final_2023.csv`. Notebook C membaca `stunting_kabkota_gabungan_2022_2023_2024.csv`.

## 2_data_final
| File | Isi |
|---|---|
| `stunting_kabkota_final_2022.csv` | 512 daerah; 22 daerah NTT hasil prediksi (`y_prediksi` = 1) |
| `stunting_kabkota_final_2023.csv` | 499 daerah, data analisis utama. MD5 711907940de16bfaea3bfcfbc0aafce5 |
| `stunting_kabkota_final_2024.csv` | 412 daerah, estimasi langsung |
| `stunting_kabkota_sae_2024_terpisah.csv` | 102 daerah SAE, jangan digabung |
| `stunting_kabkota_gabungan_2022_2023_2024.csv` | 1.423 baris, satu baris per daerah per tahun |
| `kamus_data_*.csv` | Arti dan sumber tiap kolom |
| `kabkota_dikeluarkan_tanpa_Y.csv` | 15 daerah tanpa Y 2023 |

## 3_dokumen
| File | Isi |
|---|---|
| `asal-dataset-2022-2023-2024.md` | Sumber data, hasil pengecekan, batasan |
| `protokol-konsistensi-positive-deviance.md` | Aturan uji yang dikunci sebelum hasil |
| `hasil-notebook-c.md` | Hasil uji konsistensi |
| `ringkasan-hasil-notebook.md` | Ringkasan hasil notebook utama dan B |
| `Validasi_dan_kebocoran_model_stunting.md` | Catatan literatur; kutipan wajib dicek di PDF asli |
| `Kesimpulan.md` | Catatan keputusan kelompok, disalin dari project |

## 4_data_mentah
CSV BPS per tahun, indikator provinsi IKPS, dan teks hasil ekstraksi PDF sumber.

## 5_skrip
Skrip pembuat dan pemeriksa data. Ini arsip kerja: lokasi file di dalamnya perlu disesuaikan sebelum dijalankan.

## Tidak ada di arsip ini
- **PDF SKI 2023 (44 MB):** https://www.badankebijakan.kemkes.go.id/ski-2023-dalam-angka/
- **Folder output Kaggle** (`outputs_v2`, `eda_outputs`, `B_outputs`, `outputs_c`): unduh dari halaman notebook masing-masing.
- **Dokumen yang hanya ada di project Claude:** `paper-worthiness-review`, `paper-plan-v2`, `run1-results-review`, `dataset-final-2023`, `dataset-final-2023-sources`, `dataset-2022-and-panel`, `dataset-2024`, `data-sources-2022-2024`, materi kuliah, dan PDF Best Practices.

`MANIFEST_MD5.txt` memuat sidik jari tiap file untuk memastikan isinya tidak berubah.
