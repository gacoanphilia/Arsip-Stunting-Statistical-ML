import pandas as pd,re,cocok24 as q
r=q.r.copy(); r.loc[r.nama=='Sibolga','district_bps']='Kota Sibolga'; r.loc[r.nama=='Tidore Kepulauan','district_bps']='Kota Tidore Kepulauan'
assert r.district_bps.is_unique and r.district_bps.notna().all() and len(r)==514
a,b,c,g=[pd.read_csv(f'stunting_kabkota_{n}.csv') for n in('final_2022','final_2023','final_2024','gabungan_2022_2023_2024')]
x=c.merge(r,on='district_bps',validate='1:1'); d=(x.stunting_pct-x.y).abs(); print('Y persis',(d<1e-6).sum(),'beda 0.1',((d>1e-6)&(d<.11)).sum(),'lebih',(d>=.11).sum())
ci=((x.stunting_ci_lo-x.lo).abs()<1e-6)&((x.stunting_ci_hi-x.hi).abs()<1e-6); print('CI sama',ci.sum(),x[~ci].district_bps.tolist())
assert ((c.stunting_ci_lo<=c.stunting_pct)&(c.stunting_pct<=c.stunting_ci_hi)).all()
# konsistensi gabungan
for y,o in((2022,a),(2023,b),(2024,c)):
    o=o.rename(columns=lambda k:re.sub('_2023$','',k)).set_index('district_bps'); z=g[g.tahun==y].set_index('district_bps').loc[o.index]
    for k in o.columns.intersection(z.columns): assert ((z[k]==o[k])|(z[k].isna()&o[k].isna())).all(),(y,k)
print('gabungan konsisten',g.shape)
w=g.pivot(index='district_bps',columns='tahun',values='stunting_pct'); ntt=a[a.y_prediksi==1].district_bps
print('maks |2024-2023| yg tampil',(w[2024]-w[2023]).abs().max(),'| >10 poin 2022->2023:',((w[2023]-w[2022]).abs()>10).sum(),'dari',(w[[2022,2023]].notna().all(axis=1)).sum())
print((w[2024]-w[2023]).abs().sort_values().tail(5)); print('rerata',w.mean().round(1).to_dict())
s=r[~r.district_bps.isin(c.district_bps)].merge(q.m,on='district_bps')
j=w[2023].reindex(s.district_bps).values; print('SAE: selisih thd 2023',pd.Series((s.y.values-j)).abs().describe())
o=s[['province','province_bps34','district_bps']].assign(tahun=2024,stunting_sae_pct=s.y,ci_lo=s.lo,ci_hi=s.hi,metode='SAE (estimasi model BPS)'); o['ci_tidak_wajar']=((o.ci_lo>o.stunting_sae_pct)|(o.stunting_sae_pct>o.ci_hi)|((o.ci_hi-o.ci_lo)>40)).astype(int)
print(len(o),o[o.ci_tidak_wajar==1]); o.sort_values('district_bps').to_csv('stunting_kabkota_sae_2024_terpisah.csv',index=False)
print('477 tanpa Y langsung 2024:',(w[[2022,2023]].notna().all(axis=1)&~w.index.isin(ntt)&w[2024].isna()).sum())
print('di BPS tak ada Y 2023:',sorted(set(q.m.district_bps)-set(b.district_bps)))
# kamus
K=pd.read_csv('kamus_data_gabungan_2022_2023_2024.csv'); suf={k[:-5]:k for k in b if k.endswith('_2023')}
def nm(k,df):
    return suf[k] if df is b and k in suf else (k if k in df else '-')
K.insert(1,'nama_di_file_2022',[nm(k,a) for k in K.kolom]);K.insert(2,'nama_di_file_2023',[nm(k,b) for k in K.kolom]);K.insert(3,'nama_di_file_2024',[nm(k,c) for k in K.kolom])
X=['sanitasi_layak','penduduk_miskin','rata_lama_sekolah','air_minum_layak','pengeluaran_per_kapita']
def per(k):
    if k=='stunting_pct':return 'Target (Y)'
    if k in X:return 'Prediktor utama (X)'
    if k.startswith('prov_'):return 'Prediktor provinsi (X), hanya 2022-2023'
    if 'DO_NOT' in k:return 'Uji kebocoran saja, bukan X'
    if k.startswith('ketidak'):return 'Tambahan, tidak dipakai lintas tahun'
    if k in('district_bps','tahun','province','province_bps34'):return 'Identitas/grup'
    return 'Informasi kualitas data'
K.insert(4,'peran',K.kolom.map(per)); t='SSGI 2024 Tabel 4.43-4.78'
K['sumber']=K.sumber.str.replace(t,t+' (edisi awal); dicocokkan dengan edisi revisi Tabel 4.3-4.40',regex=False)
K.loc[K.kolom=='flag','deskripsi']+='. Sisanya kosong = tidak ada tanda'
K.to_csv('kamus_data_gabungan_2022_2023_2024.csv',index=False); print(K.iloc[:,:5].to_string()); print('unlisted',[set(z.columns)-set(K.iloc[:,i+1]) for i,z in enumerate((a,b,c))])
