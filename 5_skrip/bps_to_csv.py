import re, os, pandas as pd, numpy as np

U = "/mnt/user-data/uploads/"
OUT = "/home/claude/eda/bps_csv"
os.makedirs(OUT, exist_ok=True)
txt = open(U + "6cbc36d3-BPS0000-laporan_indeks_khusus_penanganan_stunting_ikps_2022_2023.pdf.txt", encoding="utf-8").read()
txt = txt.replace("https://www.bps.go.id", "")

PROV = {"11": "Aceh", "12": "Sumatera Utara", "13": "Sumatera Barat", "14": "Riau", "15": "Jambi",
        "16": "Sumatera Selatan", "17": "Bengkulu", "18": "Lampung", "19": "Kepulauan Bangka Belitung",
        "21": "Kepulauan Riau", "31": "DKI Jakarta", "32": "Jawa Barat", "33": "Jawa Tengah",
        "34": "DI Yogyakarta", "35": "Jawa Timur", "36": "Banten", "51": "Bali", "52": "Nusa Tenggara Barat",
        "53": "Nusa Tenggara Timur", "61": "Kalimantan Barat", "62": "Kalimantan Tengah",
        "63": "Kalimantan Selatan", "64": "Kalimantan Timur", "65": "Kalimantan Utara", "71": "Sulawesi Utara",
        "72": "Sulawesi Tengah", "73": "Sulawesi Selatan", "74": "Sulawesi Tenggara", "75": "Gorontalo",
        "76": "Sulawesi Barat", "81": "Maluku", "82": "Maluku Utara", "91": "Papua Barat", "94": "Papua"}
num = lambda s: float(s.replace(",", "."))

# 1) IKPS kab/kota 2022-2023 (Lampiran 3.1, 188 kab/kota dengan RSE<25%)
seg = txt[txt.index("Lampiran 3.1\nCapaian IKPS Kabupaten/Kota"):txt.index("Lampiran 3.2\nCapaian IKPS Kabupaten Lebak")]
rows = re.findall(r"^\d+\s+(\d{4})\.\s+(.+?)\s+(\d+,\d)\s+(\d+,\d)\s*$", seg, flags=re.M)
kab = pd.DataFrame(rows, columns=["kode_bps", "nama", "ikps_2022", "ikps_2023"])
kab["nama"] = kab.nama.str.replace(r"\s+", " ", regex=True).str.title().str.replace("S I A K", "Siak", case=False)
kab["nama"] = kab.nama.replace({"B A T A M": "Batam", "B A T A M".title(): "Batam"})
kab["jenis"] = np.where(kab.kode_bps.str[2] == "7", "Kota", "Kabupaten")
kab["kabupaten_kota"] = np.where(kab.jenis == "Kota", "Kota " + kab.nama, kab.nama)
kab["provinsi"] = kab.kode_bps.str[:2].map(PROV)
for c in ["ikps_2022", "ikps_2023"]: kab[c] = kab[c].map(num)
kab["perubahan"] = (kab.ikps_2023 - kab.ikps_2022).round(1)
kab = kab[["kode_bps", "provinsi", "kabupaten_kota", "jenis", "ikps_2022", "ikps_2023", "perubahan"]]
kab.to_csv(f"{OUT}/ikps_kabkota_2022_2023.csv", index=False)

# 2) IKPS provinsi & nasional per komponen (Lampiran 1.1 dan 2.1-2.34)
INDIK = ["Imunisasi", "Penolong persalinan oleh tenaga kesehatan di fasilitas kesehatan", "KB modern",
         "ASI eksklusif", "MP ASI", "Air minum layak", "Sanitasi layak", "Mengalami kerawanan pangan",
         "Ketidakcukupan konsumsi pangan", "PAUD", "Kepemilikan JKN/Jamkesda",
         "Penerima KPS/KKS atau bantuan pangan"]
DIM = ["Dimensi kesehatan", "Dimensi gizi", "Dimensi perumahan", "Dimensi pangan", "Dimensi pendidikan",
       "Dimensi perlindungan sosial", "IKPS"]
DIM_OF = {"Imunisasi": "kesehatan", "Penolong persalinan oleh tenaga kesehatan di fasilitas kesehatan": "kesehatan",
          "KB modern": "kesehatan", "ASI eksklusif": "gizi", "MP ASI": "gizi", "Air minum layak": "perumahan",
          "Sanitasi layak": "perumahan", "Mengalami kerawanan pangan": "pangan",
          "Ketidakcukupan konsumsi pangan": "pangan", "PAUD": "pendidikan",
          "Kepemilikan JKN/Jamkesda": "perlindungan sosial", "Penerima KPS/KKS atau bantuan pangan": "perlindungan sosial"}
key = lambda s: re.sub(r"[^a-z]", "", s.lower())
IK, DK = {key(i): i for i in INDIK}, {key(d): d for d in DIM}

blocks = re.split(r"\nLampiran (1\.1|2\.\d+)\n", "\n" + txt[txt.index("Lampiran 1.1\nCapaian IKPS Nasional"):txt.index("Lampiran 2.35\nKategori")])
long = []
for lab, body in zip(blocks[1::2], blocks[2::2]):
    if lab == "1.1":
        wilayah = "Indonesia"
    else:
        wilayah = re.search(r"Capaian IKPS Provinsi (.+?)\s*\n", body).group(1).strip()
    for year, part in re.findall(r"Tahun (2022|2023)\n(.*?)(?=Tahun 20\d\d\n|\Z)", body, flags=re.S):
        buf = ""
        for line in part.splitlines():
            line = line.strip()
            if not line or line.startswith("Indikator/Dimensi") or line.startswith("(1)") or line.startswith("a (2)"):
                continue
            m = re.match(r"^(.*?)\s*(\d+,\d)(?:\s+(\d+,\d))?$", line)
            if not m:
                buf = (buf + " " + line).strip(); continue
            name = (buf + " " + m.group(1)).strip(); buf = ""
            k = key(name)
            if k in IK:
                long.append(dict(wilayah=wilayah, tahun=int(year), tingkat="indikator", dimensi=DIM_OF[IK[k]],
                                 komponen=IK[k], estimasi=num(m.group(2)),
                                 indeks=num(m.group(3)) if m.group(3) else None))
            elif k in DK:
                long.append(dict(wilayah=wilayah, tahun=int(year),
                                 tingkat="ikps" if DK[k] == "IKPS" else "dimensi",
                                 dimensi=DK[k].replace("Dimensi ", "") if DK[k] != "IKPS" else "",
                                 komponen=DK[k], estimasi=None, indeks=num(m.group(2))))
L = pd.DataFrame(long)
L["wilayah"] = L.wilayah.str.replace(r"\s+", " ", regex=True)
L.to_csv(f"{OUT}/ikps_provinsi_nasional_komponen_2022_2023_long.csv", index=False)

ind = L[L.tingkat == "indikator"]
wide_est = ind.pivot_table(index=["wilayah", "tahun"], columns="komponen", values="estimasi").add_prefix("est_")
wide_idx = L.pivot_table(index=["wilayah", "tahun"], columns="komponen", values="indeks").add_prefix("idx_")
order = list(dict.fromkeys(L.wilayah))
wide = wide_est.join(wide_idx).reset_index()
wide["wilayah"] = pd.Categorical(wide.wilayah, order, ordered=True)
wide.sort_values(["wilayah", "tahun"]).to_csv(f"{OUT}/ikps_provinsi_nasional_2022_2023_wide.csv", index=False)

# 3) CSV ekspor BPS -> format rapi + provinsi (dari file gabungan SKI)
ref = pd.read_csv("/home/claude/eda/SKI2023 stunting by district merged.csv")[["province", "district_bps"]]
def tidy(path, col):
    d = pd.read_csv(path, skiprows=3, header=None, names=["kabupaten_kota", col], usecols=[0, 1])
    d[col] = pd.to_numeric(d[col], errors="coerce")
    d = d.merge(ref.rename(columns={"district_bps": "kabupaten_kota", "province": "provinsi_ski2023"}),
                on="kabupaten_kota", how="left")
    return d[["provinsi_ski2023", "kabupaten_kota", col]]
san = tidy(U + "23b79221-6.2.1__Persentase_rumah_tangga_yang_memiliki_akses_terhadap_sanitasi_layak_menurut_kabupaten_kota_2025.csv", "sanitasi_layak_pct_2025")
san.to_csv(f"{OUT}/sanitasi_layak_kabkota_2025.csv", index=False)
ik19 = tidy(U + "82acfcfc-Special_Index_for_Stunting_Handling_by_Regency___City_2019.csv", "ikps_2019")
ik19.to_csv(f"{OUT}/ikps_kabkota_2019.csv", index=False)

# ---- checks
print("ikps_kabkota_2022_2023:", kab.shape, "| provinsi tanpa nama:", kab.provinsi.isna().sum())
print(kab.head(3).to_string())
print("\nkomponen long:", L.shape, "| wilayah:", L.wilayah.nunique())
cnt = L.groupby(["wilayah", "tahun"]).size()
print("baris per wilayah-tahun (harusnya 18 nasional = 12 indikator+6 dim+IKPS→19; provinsi 11+6+1=18):")
print(cnt.value_counts().to_string())
print(cnt[cnt != cnt.mode()[0]].to_string())
chk = L[(L.wilayah == "Indonesia") & (L.tahun == 2023)][["komponen", "estimasi", "indeks"]]
print("\nNasional 2023:\n", chk.to_string(index=False))
print("\nsanitasi 2025:", san.shape, "provinsi kosong:", san.provinsi_ski2023.isna().sum(), "| ikps2019 non-missing:", ik19.ikps_2019.notna().sum())
