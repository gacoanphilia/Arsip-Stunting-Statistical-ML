import pandas as pd,glob
d=pd.read_csv('stunting_kabkota_final_2024.csv').set_index('district_bps')
U='/mnt/user-data/uploads/'
F={'rata_lama_sekolah':'6ce9e8d0*','penduduk_miskin':'dccd6f59*','pengeluaran_per_kapita':'7b733a9a*','air_minum_layak':'03c7b109*','sanitasi_layak':'e052a90e*'}
FIX={'Kep. Seribu':'Kepulauan Seribu','Kotabaru':'Kota Baru','Kota Makasar':'Kota Makassar','Pangkajene Dan Kepulauan':'Pangkajene dan Kepulauan'}
def norm(s):
    s=s.strip(); s=FIX.get(s,s); return s.split(' / ')[0].lower()
idx={norm(i):i for i in d.index}; assert len(idx)==len(d)
for c,p in F.items():
    r=pd.read_csv(glob.glob(U+p)[0],skiprows=3,header=None,names=['n','v'],na_values='-')
    r=r[~r.n.apply(lambda s:s.isupper())].copy()
    r['k']=r.n.map(norm)
    dup=r.dropna().k.duplicated().sum()
    s=r.groupby('k').v.first()
    x=pd.Series({i:s.get(k,float('nan')) for k,i in idx.items()}); y=d[c].reindex(x.index)
    same=((x-y).abs()<1e-6)|(x.isna()&y.isna())
    print(c,'sama',same.sum(),'/',len(d),'| kosong dua2nya',(x.isna()&y.isna()).sum(),'| dup',dup,'| tak ada di BPS',[i for k,i in idx.items() if k not in s.index],'| BPS tak ada di file',[k for k in s.index if k not in idx])
    print(pd.DataFrame({'bps':x,'file':y})[~same])
