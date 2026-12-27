import pandas as pd, numpy as np, glob
U="/mnt/user-data/uploads/"
def rd(p):
    d=pd.read_csv(glob.glob(U+p)[0],skiprows=3,header=None,names=["n","v"],usecols=[0,1])
    d["n"]=d.n.str.strip(); d["v"]=pd.to_numeric(d.v,errors="coerce"); return d
FIX={"Toba Samosir / Toba":"Toba Samosir","Kep. Seribu":"Kepulauan Seribu","Kotabaru":"Kota Baru","Kota Makasar":"Kota Makassar","Mamuju Utara / Pasangkayu":"Mamuju Utara","Maluku Tenggara Barat / Kepulauan Tanimbar":"Maluku Tenggara Barat","Pangkajene Dan Kepulauan":"Pangkajene dan Kepulauan"}
b=pd.read_csv("stunting_kabkota_merged_ready.csv")
assert b.district_bps.is_unique and len(b)==514
T={"sanitasi_layak_2023":"ec0b1135*","penduduk_miskin_2023":"15184b99*","rata_lama_sekolah_2023":"a5c81af9*","air_minum_layak_2023":"924e6054*","pengeluaran_per_kapita_2023":"510457b2*"}
for c,p in T.items():
    d=rd(p); up=d.n.str.isupper()
    if c=="penduduk_miskin_2023":
        d["prov"]=d.n.where(up).ffill(); pv=d[~up].assign(n=lambda x:x.n.replace(FIX)).set_index("n").prov
    d=d[~up].copy(); d["n"]=d.n.replace(FIX)
    if d.n.duplicated().any():
        g=d.groupby("n").v; assert (g.count()<=1).all(); d=g.first().reset_index()   # baris ganda Papua: satu berisi, satu '-'
    print(c,"rows",len(d),"filled",d.v.notna().sum(),"unmatched",set(d.n)^set(b.district_bps))
    b[c]=b.district_bps.map(d.set_index("n").v)
norm=lambda s:s.replace(" ","").replace(".","").upper()
bad=b[b.district_bps.map(pv).map(norm)!=b.province.map(norm)]
print("province mismatch:",bad[["district_ski","district_bps","province"]].assign(p=bad.district_bps.map(pv)).values.tolist())
diff=b[b.district_ski.str.lower()!=b.district_bps.str.lower()]
print("name differs:",diff[["district_ski","district_bps"]].values.tolist())
X=list(T); P=[c for c in b if c.startswith("prov_") and c not in("prov_ikps_2023","prov_air_minum_layak_2023","prov_sanitasi_layak_2023")]
L=[c for c in b if "DO_NOT_USE" in c]
Y=["stunting_pct","stunting_ci_lo","stunting_ci_hi","flag","n_weighted"]
f=b[["province","province_bps34","district_ski","district_bps"]+Y+X+P+L]
fin=f[f.stunting_pct.notna()].reset_index(drop=True); ex=f[f.stunting_pct.isna()]
fin.to_csv("stunting_kabkota_final_2023.csv",index=False)
ex[["province","district_ski","district_bps","flag"]+X].to_csv("kabkota_dikeluarkan_tanpa_Y.csv",index=False)
print("FINAL",fin.shape,"excluded",len(ex),"prov",fin.province.nunique(),"prov34",fin.province_bps34.nunique())
print(list(fin.columns)); print(fin.isna().sum()[lambda s:s>0])
print("missing X:",fin.loc[fin[X].isna().any(axis=1),["district_bps","province"]].values.tolist())
print("dropped:",sorted(set(b)-set(f)))
print(fin[X].describe().round(2).to_string()); print(fin[X].corr().round(2).to_string())
def vif(c):
    Z=fin[c].fillna(fin[c].median()); return pd.Series(np.diag(np.linalg.inv(Z.corr())),c).round(1)
print("VIF X4\n",vif(X),"\nVIF all\n",vif(X+P))
s=b[["sanitasi_layak_2025","sanitasi_layak_2023"]].dropna()
print("2023 vs 2025 r",s.corr().iloc[0,1].round(3),"mean abs diff",(s.iloc[:,0]-s.iloc[:,1]).abs().mean().round(2))
print("rse",fin[fin.flag.notna()][["district_bps","stunting_pct","flag"]].values.tolist())
print(fin.nsmallest(6,"stunting_pct")[["district_ski","stunting_pct","stunting_ci_lo","stunting_ci_hi"]].to_string())
