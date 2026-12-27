import re,glob,pandas as pd
L=open(glob.glob('/mnt/user-data/uploads/6de7a6dc*')[0],encoding='utf-8').read().replace('\r','').split('\n')
seg=L[1613:2400]
N=r'(\d+(?:[.,]\d+)?)\*?'; D=r'\s*[-–]\s*'
pat=re.compile(r'^(.*?[A-Za-z)])\*?\s+'+N+r'\s+'+N+D+N+r'\s+'+N+r'\s+'+N+D+N+r'(.*)$')
f=lambda s:float(s.replace(',','.'))
rows=[];bad=[];prov=None
for i,l in enumerate(seg,1614):
    m=re.search(r'Balita Provinsi (.+?) Bermasalah',l)
    if m: prov=m[1]
    m=pat.match(l.strip())
    if m: rows.append([i,prov,m[1]]+[f(m[k]) for k in range(2,8)]+[m[8]])
    elif re.search(r'\d',l) and not re.match(r'\s*(Tabel|SURVEI|%)',l): bad.append((i,l))
r=pd.DataFrame(rows,columns='baris prov nama y lo hi uw uwlo uwhi sisa'.split())
if __name__=='__main__':
    print(len(r)); print(bad); print(r.groupby('prov',sort=False).size().to_dict())
r.to_pickle('buku24.pkl')
