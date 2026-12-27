import re, pandas as pd
lines = open('ski2023.txt', encoding='utf-8').read().split('\n')
start = next(i for i,l in enumerate(lines) if re.search(r'Tabel 15\. 1 Prevalensi', l) and i > 1000)
pat = re.compile(r'^\s*(?P<name>[A-Za-z][A-Za-z .\'-]*?)\s+(?P<y>\d{1,2},\d)(?:\*\*|\*)?\s+(?P<lo>\d{1,2}(?:,\d)?)\s*-\s*(?P<hi>\d{1,2}(?:,\d)?)\b')
rows=[]; prov=None
for i,l in enumerate(lines[start:], start):
    mp = re.search(r'Tabel 15\. (\d+)\s+Prevalensi Status Gizi Balita menurut Kabupaten/Kota', l)
    if mp: pass
    mm = pat.match(l)
    if mm and not mm.group('name').isupper() and not mm.group('name').lower().startswith('tabel'):
        rows.append(dict(name=mm.group('name').strip(), y=float(mm.group('y').replace(',','.')),
                         lo=float(mm.group('lo').replace(',','.')), hi=float(mm.group('hi').replace(',','.')), line_no=i+1))
ski = pd.DataFrame(rows)
print('parsed rows:', len(ski), 'unique names:', ski.name.nunique())
ski.to_csv('ski2023_parsed.csv', index=False)
