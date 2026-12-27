import pandas as pd, re
s=pd.read_csv('ski2023_parsed.csv')
s['name']=s['name'].str.replace('=.*','',regex=True).str.strip()
# rows like 'Malang=Kepanjen' are fine after cleanup; drop duplicate names keeping first occurrence
s=s.drop_duplicates('name')
MAP={'Banggai laut':'Banggai Laut','Batanghari':'Batang Hari','Bolang Mongondow':'Bolaang Mongondow',
'Bolaang Mangondow Utara':'Bolaang Mongondow Utara','Dharmas Raya':'Dharmasraya','Kepulauan Tanimbar':'Maluku Tenggara Barat',
'Kota Lubuk Linggau':'Kota Lubuklinggau','Kota Mobagu':'Kota Kotamobagu','Kota Padangsidampuan':'Kota Padangsidimpuan',
'Kota Pekan Baru':'Kota Pekanbaru','Musi Banyu Asin':'Musi Banyuasin','Pangkajene Kepulauan':'Pangkajene dan Kepulauan',
'Pasangkayu':'Mamuju Utara','Sangihe Talaud':'Kepulauan Sangihe','Selayar':'Kepulauan Selayar','Toba':'Toba Samosir',
'Toli-toli':'Toli-Toli','Tulang Bawang':'Tulangbawang','Tulangbawang Barat':'Tulang Bawang Barat',
'penukal Abab Lematang Ilir':'Penukal Abab Lematang Ilir','Bolaang Mongondow':'Bolaang Mongondow'}
s['key']=s['name'].map(lambda x: MAP.get(x,x))
c=pd.read_csv('/home/claude/eda/stunting_kabkota_final_2023.csv')
m=c.merge(s[['key','y','lo','hi','name']], left_on='district_bps', right_on='key', how='left', indicator=True)
print('merge:', m['_merge'].value_counts().to_dict())
print('CSV unmatched:', m.loc[m['_merge']=='left_only','district_bps'].tolist())
mm=m[m['_merge']=='both'].copy()
mm['dy']=(mm.stunting_pct-mm.y).round(2)
mm['dlo']=(mm.stunting_ci_lo-mm.lo).round(2); mm['dhi']=(mm.stunting_ci_hi-mm.hi).round(2)
print('Y exact (|d|<0.05):', (mm.dy.abs()<0.05).sum(), 'of', len(mm))
print('CI lo/hi exact:', ((mm.dlo.abs()<0.05)&(mm.dhi.abs()<0.05)).sum(), 'of', len(mm))
bad=mm[(mm.dy.abs()>=0.05)|(mm.dlo.abs()>=0.05)|(mm.dhi.abs()>=0.05)]
print(bad[['district_bps','stunting_pct','y','stunting_ci_lo','lo','stunting_ci_hi','hi']].to_string())
print('PDF names not used:', sorted(set(s.name)-set(mm.name)))
