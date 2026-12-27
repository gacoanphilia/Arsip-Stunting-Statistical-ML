import re,glob,pandas as pd
T=open(glob.glob('/mnt/user-data/uploads/3d27973c*')[0],encoding='utf-8').read().replace('\r','')
m=pd.read_csv('stunting_kabkota_merged_ready.csv'); a=pd.read_csv('stunting_kabkota_final_2022.csv')
k=lambda s:re.sub(r'[^a-z]','',re.sub(r'^kab\.?\s+','',s.strip().lower()).replace('kep. ','kepulauan ').replace('=kepanjen',''))
A={'toba':'tobasamosir','pasangkayu':'mamujuutara','kepulauantanimbar':'malukutenggarabarat','kepulauankei':'malukutenggara','kotapadangsidampuan':'kotapadangsidimpuan','kotamobagu':'kotakotamobagu','bolangmongondow':'bolaangmongondow','bolangmongondowutara':'bolaangmongondowutara','sangihetalaud':'kepulauansangihe','kepulauansiautagolandangbiaro':'siautagulandangbiaro','mahakamhulu':'mahakamulu','selayar':'kepulauanselayar','ternate':'kotaternate','tidorekepulauan':'kotatidorekepulauan','mamberanotengah':'mamberamotengah','musibanyuasin':'musibanyuasin','tulangbawangbarat':'tulangbawangbarat'}
mk={k(x):x for x in m.district_bps}; prov={k(x) for x in m.province_bps34}|{k(x) for x in m.province}|{'kepbangkabelitung','kepulauanbangkabelitung','diyogyakarta','kepulauanriau','dkijakarta'}
def page(kind):
    out=[];log=[]
    for pg in re.split(r'\n\s*\n(?=\d{1,3}\n)',T):
        h=re.search(r'PREVALENSI BALITA '+kind+r' \(.*?PROVINSI (.*?),\s*SSGI 2022',pg,re.S)
        if not h or 'KABUPATEN/KOTA' not in pg[:h.end()]: continue
        body=pg[h.end():]; i=re.search(r'[A-Za-z]',body).start(); nums=body[:i]; names=body[i:]
        nums=re.sub(r'(\d\.\d)(?=\d+\.\d)',r'\1 ',nums); v=[float(x) for x in re.findall(r'\d+\.\d',nums)]
        # sumbu: dari 0.0 (atau '-') naik; ambil deret turun sebelum sumbu
        val=[v[0]]
        for x in v[1:]:
            if x>val[-1] or (x==0.0): break
            val.append(x)
        names=re.sub(r'(?<=[a-z])(?=(Kab\.|Kota ))','\n',names); n=[x.strip() for x in names.split('\n') if x.strip()]
        out.append((h[1].strip(),val,n)); 
        if len(val)!=len(n): log.append((h[1],len(val),len(n)))
    return out,log
if __name__=='__main__':
    for kind,col in (('STUNTING','stunting_pct'),('WASTING','wasting_pct_DO_NOT_USE_AS_X'),('UNDERWEIGHT','underweight_pct_DO_NOT_USE_AS_X')):
        o,log=page(kind); print('\n==',kind,'halaman',len(o),'jumlah tak sama',log); R=[];un=[]
        for p,v,n in o:
            for x,y in zip(v,n):
                q=k(y); q=A.get(q,q)
                if q in mk: R.append((mk[q],x,p))
                elif q in prov: pass
                else: un.append((p,y,x))
        r=pd.DataFrame(R,columns=['d','b','p']); print('terbaca',len(r),'tak kenal',un,'ganda',r[r.d.duplicated(keep=False)].values.tolist())
        z=a[['district_bps','province_bps34','y_prediksi',col]].merge(r.drop_duplicates('d',keep=False),left_on='district_bps',right_on='d',how='left'); d=(z[col]-z.b).abs()
        print('sama',(d<.051).sum(),'beda',(d>=.051).sum(),'tak ada di buku',z.b.isna().sum(),'di antaranya NTT',(z.b.isna()&(z.y_prediksi==1)).sum()); print(z[(d>=.051)|(z.b.isna()&(z.y_prediksi==0))].drop(columns=['d','p']).to_string())
