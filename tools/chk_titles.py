import json,re,subprocess,glob,sys
spec={'orf1':0,'orf2':1,'orf3':2,'tlf1':3,'jt':4,'tlf2':5,'jom':6}
d=json.load(open('/home/claude/pipe_spool/spools.json'));it=d['items']
rx=re.compile(r'(\d{3})\s*-\s*([A-Z]{1,4})\s*-\s*([A-Z0-9_]+?)\s*-\s*(\d{2,3})\s*-\s*SP\s*(\d\d)')
rx2=re.compile(r'((?:2|1)\d0\s*-\s*[A-Z]{1,5}\s*-\s*[A-Za-z0-9_]+(?:\s*-\s*[A-Za-z0-9_]+)?\s*-\s*\d{2,3}\s*-\s*SP\s*\d\d)')
bad=[];tot=0
for nm,pk in spec.items():
    files=json.load(open(f'spec_{nm}.json'))['files']
    pages={}
    for st,f in sorted((a,b) for a,b in files):
        txt=subprocess.run(['pdftotext','-raw',f,'-'],capture_output=True,text=True).stdout.replace('\xad','-').split('\f')[:-1]
        for i,t in enumerate(txt): pages[st+i]=t
    for k,v in it.items():
        if v[0]!=pk: continue
        t=pages.get(int(v[1]))
        tot+=1
        if t is None: bad.append((k,v[1],'nopage'));continue
        pre=k.rsplit('-SP',1)[0]
        tt=re.sub(r'\s+','',t)
        if pre not in tt: bad.append((k,v[1],'dwg?'))
print(tot,len(bad))
json.dump(bad,open('bad_titles.json','w'),ensure_ascii=False)
for b in bad[:60]:print(b)
