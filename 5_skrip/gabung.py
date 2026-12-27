import pandas as pd, numpy as np, glob
U="/mnt/user-data/uploads/"
a=pd.read_csv(U+"772eb280-stunting_kabkota_final_2022.csv"); c=pd.read_csv(U+"ec990edd-stunting_kabkota_final_2024.csv"); b=pd.read_csv("stunting_kabkota_final_2023.csv")
print("bentuk",a.shape,b.shape,c.shape)
for n,d in (("22",a),("23",b),("24",c)):
    assert d.district_bps.is_unique and d.stunting_pct.between(0,100).all(); print(n,"kosong",d.isna().sum()[lambda s:s>0].to_dict())
K=pd.concat([a,b,c]).groupby("district_bps")[["province","province_bps34"]].nunique(); print("provinsi beda antartahun:",K[(K>1).any(axis=1)].index.tolist())
m=pd.read_csv("stunting_kabkota_merged_ready.csv"); print("nama di luar 514 BPS:",set(a.district_bps)|set(c.district_bps)-set(m.district_bps)-set(a.district_bps) if False else (set(a.district_bps)|set(c.district_bps))-set(m.district_bps))
# sanitasi 2022 vs CSV BPS
s=open("final.py").read().split("b=pd.read_csv")[0]; ns={}; exec(s,ns)
d=ns["rd"]("131416b0*"); d["n"]=d.n.replace(ns["FIX"]); x=a.district_bps.map(d.groupby("n").v.first())
print("sanitasi 2022 sama:",int(((x==a.sanitasi_layak)|(x.isna()&a.sanitasi_layak.isna())).sum()),"/",len(a))
p=pd.read_csv("prov_ikps_2022.csv"); P=[k for k in p if k.startswith("prov_")]
a2=a.merge(p,on="province_bps34",how="left",validate="m:1"); assert a2[P].notna().all().all()
KX=["sanitasi_layak","penduduk_miskin","rata_lama_sekolah","air_minum_layak","pengeluaran_per_kapita"]; L=["wasting_pct_DO_NOT_USE_AS_X","underweight_pct_DO_NOT_USE_AS_X"]
b2=b.rename(columns={k+"_2023":k for k in KX+P}).assign(tahun=2023,y_prediksi=0); c2=c.assign(y_prediksi=0)
ren={"ketidakcukupan_pangan_pou":"ketidakcukupan_pangan_pou_kabkota"}
a2,c2=a2.rename(columns=ren),c2.rename(columns=ren)
src={2022:"SSGI 2022",2023:"SKI 2023",2024:"SSGI 2024"}
cols=["tahun","sumber_y","province","province_bps34","district_bps","stunting_pct","stunting_ci_lo","stunting_ci_hi","flag","y_prediksi","n_weighted","n_balita"]+KX+P+["ketidakcukupan_pangan_pou_kabkota"]+L
g=pd.concat([a2,b2,c2],ignore_index=True); g["sumber_y"]=g.tahun.map(src); g=g.reindex(columns=cols)
g["jumlah_tahun_ada_y"]=g.groupby("district_bps").tahun.transform("nunique")
g=g.sort_values(["district_bps","tahun"]).reset_index(drop=True)
assert len(g)==len(a)+len(b)+len(c) and not g.duplicated(["district_bps","tahun"]).any()
# cek balik ke asal
for y,o in ((2022,a),(2023,b),(2024,c)):
    q=g[g.tahun==y].set_index("district_bps"); o=o.rename(columns={k+"_2023":k for k in KX}).set_index("district_bps")
    for k in ["stunting_pct"]+KX+L: 
        z=q[k].reindex(o.index); assert ((z==o[k])|(z.isna()&o[k].isna())).all(),(y,k)
sep=[k for k in a2 if k not in P+L]+P+L
a2[sep].to_csv("stunting_kabkota_final_2022.csv",index=False); g.to_csv("stunting_kabkota_gabungan_2022_2023_2024.csv",index=False)
print("GABUNGAN",g.shape,g.tahun.value_counts().to_dict(),"tiga tahun:",(g.groupby("district_bps").size()==3).sum(),"unik",g.district_bps.nunique()); print(a2[sep].shape)
w=g.pivot(index="district_bps",columns="tahun",values="stunting_pct"); print(w.corr().round(2)); print("X r min:",{k:g.pivot(index="district_bps",columns="tahun",values=k).corr().values.min().round(3) for k in KX})
print("2022&2023 non-NTT:",(w[[2022,2023]].notna().all(axis=1)&~w.index.isin(a[a.y_prediksi==1].district_bps)).sum())
print(g.groupby("tahun")[["stunting_pct"]+KX].median())
