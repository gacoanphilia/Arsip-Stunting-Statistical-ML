import pandas as pd,glob
d=pd.read_csv('stunting_kabkota_final_2022.csv').set_index('district_bps')
U='/mnt/user-data/uploads/'
F={'rata_lama_sekolah':'4e90f934*','penduduk_miskin':'8ace5c3b*','pengeluaran_per_kapita':'7381740c*','air_minum_layak':'84b3bed0*'}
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
e=pd.read_csv('stunting_kabkota_final_2023.csv').set_index('district_bps')
t=['Lanny Jaya','Mamberamo Tengah','Yalimo']
for i in t: print(i,'2022 Y',d.stunting_pct.get(i),'| di 2023:',i in e.index, e.sanitasi_layak_2023.get(i))
