ini kesimpulan 1, simpan  dulu aja
===============================
yang aku baca dr chatroom
1. Perbedaan versi notebook (amew & gw): (a) Pasangan Ridge-xgboost masih usulan; (b) uji label hilang di notebook ku;
2. Sepakatan di notebook baru (punyaku tp diupdate lg); (a) pasangan provinsi 34, ridge-xgboost uji RQ2
3. Notebook EDA: (a) distribusi Y dan tiap X, stunting per provinsi serta Confidence Interval tiap survey, cek nilai ekstrem, variasi antarprov, 15 daerah tanpa data stunting

Update dari di atas
1. blm
2. blm
3. udah dibuat clot

Hasil run notebookku
1. lengkap; RQ1 lemah; RQ2 RQ3 kuat; RQ4 kandidat aja.
2. Temuan eda: (a) Provinsi menjelaskan 49% var stunting; (b) X provinsi hanya 34 nilai *poin terkuat untuk paper* (liat d klot lengkapnya); (c) Kota & kab berbeda; (d) CI survei lebar; (e) 13 dari 15 daerah tanpa ada data Papua (keterbatasan)
3. Hati2: (a) jangan membuat peringkat model di LOPO; (b) Interval 90% memang menandai 10% daerah; (C) SHAP kedua model tidak sepakat

Langkah Next
1. JGN MUDAH MODEL UTAMA
2. Diskusi judul dengan dosen: BUKTI LEBIH MENDUKUNG *FOKUS KE VALIDASI DAN KEBOCORAN* DARIPADA POSITIVE DEVIANCE
3. Buat ^Notebook B sebagai analisis tambahan: uji label acak, kestabilan tuning, dengan beberapa seed, serta gambar dan tabel final
^ Notebook sejauh ini: EDA dan Utama, dua.

*MEMPERDALAM NOTEBOOK?*
Bisa, *tapi bukan nambah model*
singkatnya XGBoost unggul di atas Ridge split
yang bisa diperdalam
- Uji Label Acak
- Ulangi tuning dengan beberapa seed
- Galat per provinsi
- XGBoost vs rata2 per provinsi
- *PENTING UNTUK MEMPERTAHANKAN JUDUL:* Cek kandidat di SSGI 2022 atau 2024

*Claude bikin Notebook B.*
1. *Uji Plasebo: temuan terkuat.*
2. RQ2 stabil *khusus XGbOost*
3. *TIdak ada tandas kebocoran*
4. *PENTING:* Positive deviance lemah. 

Keputusan paper
1. Saran claude (KALO AKU PLAN B): Validasi dan Kebocoran | Bukti Paling Kuat & Data Lengkap | Judul Harus ganti
2. tetap positive deviane (Aku plan A) | Judul Tetap & Menarik | Butuh Data 2022 & 2024
3. Semua RQ Setara | tidak ada dibuang | scope terlalu luas.

*INI PENTING BANGET*
1. *STOP NAMBAH MODEL*
=========================

ini kesimpulan lain lagi (sama tapi aku rangkum)
Kesimpulannya @all 

Arah Kita kemana ya:
1. Coba Plan A: Judul tetap tapi nambah data
2. Baru Plan B: Ganti Judul ke Validasi & Kebocoran

Data Sekarang: CSV 2023, kurang 2022 & 2024

Notebok sekarang
1. A (yg analisis utama): Udah lengkap overall. Pasangan Ridge-XGBoost masih usulan, uji label hilang lol. Sepakatii kalo 34 provinsi sama ridgexgboost uji q2; *Hasil Run:* lengkap; RQ1 lemah; RQ2 RQ3 kuat; RQ4 kandidat aja; *Temuan eda* : (a) Provinsi menjelaskan 49% var stunting; (b) X provinsi hanya 34 nilai poin terkuat untuk paper (liat d klot lengkapnya); (c) Kota & kab berbeda; (d) CI survei lebar; (e) 13 dari 15 daerah tanpa ada data Papua (keterbatasan); *Hati2* : (a) jangan membuat peringkat model di LOPO; (b) Interval 90% memang menandai 10% daerah; (C) SHAP kedua model tidak sepakat
2. Notebook B EDA: Uji Plasebo, RQ2 stabil khusus XGBoost, tiada tanda kebocoran TAPI Positive deviance lemah.

Perdalam Notebook A:
- Uji Label Acak
- Ulangi tuning dengan beberapa seed
- Galat per provinsi
- XGBoost vs rata2 per provinsi
- *PENTING UNTUK MEMPERTAHANKAN JUDUL:* Cek kandidat di SSGI 2022 atau 2024
=========================
