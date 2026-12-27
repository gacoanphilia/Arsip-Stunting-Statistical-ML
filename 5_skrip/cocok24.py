import re,pandas as pd,numpy as np
r=pd.read_pickle('buku24.pkl'); c=pd.read_csv('stunting_kabkota_final_2024.csv'); 
m=pd.read_csv('stunting_kabkota_merged_ready.csv')[['province','province_bps34','district_bps']] if 'province_bps34' in pd.read_csv('stunting_kabkota_merged_ready.csv',nrows=1) else pd.read_csv('stunting_kabkota_merged_ready.csv')
k=lambda s:re.sub(r'[^a-z]','',re.sub(r'^(kab\.?|kabupaten)\s+','',s.lower().replace('kep.','kepulauan ')))
A={'toba':'tobasamosir','pasangkayu':'mamujuutara','kepulauantanimbar':'malukutenggarabarat'}
r['k']=r.nama.map(k).replace(A); mk={k(x):x for x in m.district_bps}
r['district_bps']=r.k.map(mk)
if __name__=='__main__':
    print(len(m),list(m.columns)[:8]); print('tak cocok nama',r[r.district_bps.isna()][['baris','prov','nama']].values.tolist()); print('BPS sisa',set(m.district_bps)-set(r.district_bps)); print('dup',r[r.district_bps.duplicated(keep=False)&r.district_bps.notna()].values.tolist())
    x=c.merge(r,on='district_bps',how='left')
    for a,b in (('stunting_pct','y'),('stunting_ci_lo','lo'),('stunting_ci_hi','hi'),('underweight_pct_DO_NOT_USE_AS_X','uw')):
        d=(x[a]-x[b]).abs(); print(a,'sama',(d<.051).sum(),'persis',(d<1e-6).sum(),'kosong',d.isna().sum(),'maks',d.max()); print(x[d>.051][['district_bps',a,b]].head(30).to_string())
    z=r[~r.district_bps.isin(c.district_bps)]; print(len(z)); z=z.assign(asim=((z.hi-z.y)-(z.y-z.lo)).round(2),w=z.hi-z.lo); print(z.asim.abs().describe(),z.w.describe()); print(z[z.asim.abs()>.15][['nama','y','lo','hi']]); 
    x['asim']=((x.hi-x.y)-(x.y-x.lo)); print('412: simetris',(x.asim.abs()<=.15).sum(),(x.hi-x.lo).describe())
