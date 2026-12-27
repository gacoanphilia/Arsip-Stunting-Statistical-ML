# Hasil Notebook C: uji konsistensi 2022-2023

Dijalankan kelompok di Kaggle, 28 Desember 2026. Kode sama dengan versi yang dikunci; yang berubah hanya lokasi file. Analisis utama diulang Claude dan hasilnya sama.

**Keputusan menurut protokol: Plan B ("Validasi dan Kebocoran").** p permutasi = 0,1174, tidak lolos batas 0,05. Positive deviance menjadi analisis tambahan.

**Keputusan pengguna (28 Desember 2026):** judul lama (positive deviance) dilepas. Judul baru belum ditetapkan.

| Analisis | n | Tanda 2022 | Tanda 2023 | Konsisten | Harapan kebetulan | p |
|---|---|---|---|---|---|---|
| **Utama, 34 provinsi** | 477 | 27 | 26 | 4 | 1,98 | **0,1174** |
| 38 provinsi | 477 | 26 | 27 | 4 | 2,14 | 0,1455 |
| Tanpa Lanny Jaya dan Mamberamo Tengah | 475 | 27 | 26 | 5 | 2,06 | 0,0409 |

- Kandidat konsisten: Cianjur, Sumbawa Barat, Kota Sibolga, Gunung Mas. Hanya Cianjur yang juga bertanda pada 2024.
- Korelasi selisih (stunting - prediksi) 2022 dan 2023: 0,19.
- Pada analisis utama, minimal 5 kandidat diperlukan untuk p < 0,05 (perkiraan awal di protokol: 4).

## Hasil sensitivitas yang wajib dilaporkan
Tanpa dua daerah, p menjadi 0,0409 karena Teluk Wondama ikut bertanda. Pada analisis utama, stunting 2023-nya (19,7) tepat di batas bawah (19,7), jadi tidak dihitung. Hasil ini rapuh: satu daerah di garis batas mengubah p. Keputusan tetap mengikuti analisis utama, sesuai protokol.

Tulis: "tidak ada bukti yang cukup bahwa tanda berulang melebihi kebetulan". Jangan tulis "terbukti tidak ada positive deviance".

## Cakupan conformal (target 90%)
- Keseluruhan: 90,1% (2022) dan 90,4% (2023).
- Per provinsi tidak merata. Terendah 2023: Kalimantan Selatan 62% (n=13), Nusa Tenggara Barat 66% (n=10), Sumatera Selatan 72% (n=17). Pada 2022 ketiganya 88%, 90%, 94%.
- n per provinsi kecil, jadi angkanya tidak stabil.
