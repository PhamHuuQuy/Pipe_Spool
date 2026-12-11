import json,re,collections,openpyxl,shutil,os,sys
sys.path.insert(0,'/home/claude/o1')
from mkimg import crop
R='/home/claude/pipe_spool/'
pg={int(k):v for k,v in json.load(open('pages.json')).items()}
pg[236]['d']='210-GW-32022-32'
dp=collections.OrderedDict()
for n in sorted(pg): dp.setdefault(pg[n]['d'],[]).append(n)
sp={d:sorted(set(s for n in ps for s in pg[n]['sp'])) for d,ps in dp.items()}
own={}
for d,ps in dp.items():
    assert len(ps)==len(sp[d])+1,(d,ps,sp[d])
    for i,s in enumerate(sp[d]): own[(d,s)]=ps[i+1]
S=json.load(open(R+'spools.json')); I=S['items']
# 1. renumber
miss=[];chg=0
for k,v in I.items():
    if v[0]!=0: continue
    d,s=k.rsplit('-',1)
    if (d,s) not in own: miss.append(k); continue
    if v[1]!=str(own[(d,s)]): chg+=1
    v[1]=str(own[(d,s)])
print('renumbered',chg,'missing',miss)
# 2. length fixes
fix={'210-DI-38002-71-SP02':('1.377','1.375','1377','1375'),'210-DI-38004-72-SP02':('1.272','1.252','1272','1252'),'210-DI-38006-72-SP02':('1.244','1.224','1244','1224')}
for k,(a,b,c,e) in fix.items():
    assert 'dài '+a+' mm' in I[k][2] and '> '+c in I[k][2],k
    I[k][2]=I[k][2].replace('dài '+a+' mm','dài '+b+' mm').replace('> '+c,'> '+e)
# 3. new spools
ws=openpyxl.load_workbook('/mnt/user-data/uploads/dbaa62af-ORF.xlsx',read_only=True,data_only=True)['Checklist ORF']
X={}
for r in list(ws.iter_rows(values_only=True))[3:]:
    if r[2] and r[3]: X[(r[2].strip(),r[3].strip())]=r
lay={}
for s,st in [('01-99',1)]:
    for i,p in enumerate(open(s+'.txt').read().split('\f')[:-1]): lay[st+i]=p
def sz(s): return s.replace('1.1/2','1-1/2')
new=['210-D-SS001-31','210-D-SS002-31','210-DI-38004-75','210-DI-38004-76','210-DI-38009-71']
added=[]
for d in new:
    for s in sp[d]:
        n=own[(d,s)]; t=lay[n]
        rows=[re.sub(r'\s+',' ',l).strip() for l in t.split('\n') if re.match(r'\s*\d+\s+1C4',l)]
        parts=[];cut=[]
        D='"'
        for l in rows:
            m=re.match(r'(\d+) 1C4 (\w+) ([\d./]+)(?: x ([\d./]+))? (?:B )?([\d.]+M|\d+) (.*)',l)
            if not m: continue
            it,ty,size,size2,q,rest=m.groups(); size=sz(size)
            if ty=='P': ln=round(float(q[:-1])*1000); sch=re.search(r'S(\d+)',rest).group(0); pipe=f'ống {size}{D} thép carbon ({sch}) dài {ln:,}'.replace(',','.')+' mm'; parts.insert(0,pipe)
            elif ty=='E9': parts.append(f'{q} cút 90° {size}{D} (thép carbon, '+('A105, 3000#' if 'A105' in rest else 'A234-WPB, '+re.search(r'S\d+',rest).group(0))+')')
            elif ty=='F': parts.append(f'{q} mặt bích '+('hàn socket (SW)' if 'SW FLANGE' in rest else 'cổ hàn (WN)')+f' {size}{D} CL150, mặt RF, '+re.search(r'S\d+',rest).group(0))
            elif ty=='FC': parts.append(f'{q} khớp nối đủ (full coupling) {size}{D} (thép carbon, A105, 3000#)')
            elif ty=='T': parts.append(f'{q} tê đều {size}{D}x{sz(size2 or size)}{D} (thép carbon, A105, 3000#)')
        cuts=[(a,b) for a,b in re.findall(r'<(\d+)>\s+(\d{2,5})\b',t)]
        seen=[];
        for a,b in cuts:
            if (a,b) not in seen: seen.append((a,b))
        flu='Đường xả (drain, D)' if '-D-' in d else 'Đường ống dầu diesel (DI)'
        desc=flu+'. '+'; '.join(parts)+('. Các đoạn cắt (mm): '+', '.join(f'<{a}> {b}' for a,b in seen) if seen else '')
        r=X[(d,s)]
        pf='Y' if str(r[17]).strip().lower().startswith('y') else 'N'
        key=f'{d}-{s}'; imgp=f'img/orf1/{key}.png'
        crop(n,R+imgp)
        I[key]=[0,str(n),desc,'thép carbon','D' if '-D-' in d else 'DI','','','',imgp,'','Sơn' if pf=='Y' else 'Không sơn (theo mã lưu chất)','',(r[13] or '').replace('\n',' ').strip(),str(r[14] or ''),str(r[18] or ''),str(r[20] or ''),pf]
        added.append((key,n,desc,I[key][12:]))
json.dump(S,open(R+'spools.json','w'),ensure_ascii=False,separators=(',',':'))
for a in added: print(a)
