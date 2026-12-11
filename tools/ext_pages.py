import re,json,subprocess,os,glob
fs=sorted(glob.glob('/mnt/user-data/uploads/*ORF_-_PACKAGE_2_*.pdf'),key=lambda f:int(re.search(r'_(\d+)-\d+\.pdf',f).group(1)))
pat=re.compile(r'\b2[0-9]0-[A-Z]{1,4}-[A-Z0-9]{5}-\d{2,3}\b')
raw={};lay={}
for f in fs:
    st=int(re.search(r'_(\d+)-\d+\.pdf',f).group(1))
    a=subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout.split('\f')[:-1]
    b=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout.split('\f')[:-1]
    for i,(x,y) in enumerate(zip(a,b)): raw[st+i]=x; lay[st+i]=y
print(len(fs),len(raw))
out={}
for n,p in raw.items():
    m=re.search(r'KEY PLAN\s*\n?\s*('+pat.pattern+')',p)
    d=m.group(1) if m else None
    if not d:
        c=pat.findall(p); d=c[0] if c else None
    out[n]=dict(d=d,sp=sorted(set(re.findall(r'\bSP\d\d\b',p))))
json.dump(dict(raw=raw,lay=lay,pg=out),open('data.json','w'))
print(sum(1 for v in out.values() if not v['d']),'no dwg')
