import pandas as pd
k=pd.read_csv("kamus_data_final_2023.csv").iloc[:,:4]
SKI=("Kemenkes, SKI 2023 Dalam Angka (Revisi I), Tabel 15.1-15.38, hlm. 908-925 (halaman PDF 947-964)","https://www.badankebijakan.kemkes.go.id/ski-2023-dalam-angka/")
R="https://www.bps.go.id/id/publication/2024/12/19/b87a8f73426081075be407fe/laporan-indeks-khusus-penanganan-stunting-ikps-2022-2023.html"
IK=("BPS, Laporan IKPS 2022-2023 (No. 04200.24024), Lampiran 2.1-2.34, bagian Tahun 2023, kolom Estimasi",R)
b="https://www.bps.go.id/id/statistics-table/2/"
X={"sanitasi_layak_2023":("BPS, tabel 6.2.1 Persentase rumah tangga yang memiliki akses terhadap sanitasi layak menurut kabupaten/kota, 2023",b+"Mjc0OCMy/6-2-1-persentase-rumah-tangga-yang-memiliki-akses-terhadap-sanitasi-layak-menurut-kabupaten-kota-persen.html"),
"penduduk_miskin_2023":("BPS, Persentase Penduduk Miskin (P0) Menurut Kabupaten/Kota, 2023",b+"NjIxIzI=/persentase-penduduk-miskin-p0-menurut-kabupaten-kota-persen.html"),
"rata_lama_sekolah_2023":("BPS, [Metode Baru] Rata-rata Lama Sekolah, 2023",b+"NDE1IzI=/-metode-baru--rata-rata-lama-sekolah.html"),
"air_minum_layak_2023":("BPS, Persentase Rumah Tangga yang Memiliki Akses terhadap Sumber Air Minum Layak menurut Kabupaten/Kota, 2023",b+"MjgzMCMy/persentase-rumah-tangga-yang-memiliki-akses-terhadap-sumber-air-minum-layak-menurut-kabupaten-kota.html"),
"pengeluaran_per_kapita_2023":("BPS, [Metode Baru] Pengeluaran per Kapita Disesuaikan, 2023",b+"NDE2IzI=/-metode-baru--pengeluaran-per-kapita-disesuaikan.html")}
S={"province_bps34":("Dibuat tim: provinsi SKI dipetakan ke 34 provinsi pada Laporan IKPS",R),"district_bps":("BPS, penamaan pada tabel sanitasi 6.2.1; perbedaan ejaan disamakan tim",X["sanitasi_layak_2023"][1]),
"flag":("Dibuat tim dari tanda RSE>25% di Tabel 15.1-15.38 SKI 2023",SKI[1])}
g=lambda c:S.get(c) or X.get(c) or (IK if c.startswith("prov_") else SKI)
k["sumber"]=[g(c)[0] for c in k.kolom]; k["link"]=[g(c)[1] for c in k.kolom]
D={"prov_apk_paud_2023":"Angka Partisipasi Kasar PAUD usia 3-6 tahun","prov_asi_eksklusif_2023":"% bayi <6 bulan yang mendapat ASI eksklusif","prov_imunisasi_dasar_lengkap_2023":"% anak 12-23 bulan dengan Imunisasi Dasar Lengkap",
"prov_kb_modern_2023":"Proporsi (%) perempuan 15-49 tahun atau pasangannya yang aktif secara seksual, ingin menunda/tidak menambah anak, dan memakai kontrasepsi modern","prov_kepemilikan_jkn_2023":"% penduduk yang memiliki JKN/Jamkesda",
"prov_ketidakcukupan_pangan_pou_2023":"Prevalensi (%) populasi dengan konsumsi pangan tidak cukup (PoU)","prov_mp_asi_2023":"% anak 6-23 bulan yang mendapat MP ASI","prov_penerima_bansos_pangan_2023":"% rumah tangga penerima KPS/KKS atau bantuan pangan (penduduk 40% terbawah)",
"prov_persalinan_nakes_faskes_2023":"% perempuan pernah kawin 15-49 tahun yang persalinan terakhirnya ditolong nakes terlatih di faskes"}
k["deskripsi"]=[("Tingkat provinsi: "+D[c]+", 2023") if c in D else d for c,d in zip(k.kolom,k.deskripsi)]
k.loc[k.kolom=="province","deskripsi"]="Provinsi (38, versi SKI 2023)"; k.loc[k.kolom=="province_bps34","deskripsi"]+="; usulan grup LOPO"
import pandas as p2; f=p2.read_csv("stunting_kabkota_final_2023.csv"); assert list(f.columns)==k.kolom.tolist() and k.notna().all().all()
k.to_csv("kamus_data_final_2023.csv",index=False); print(k.sumber.value_counts())
