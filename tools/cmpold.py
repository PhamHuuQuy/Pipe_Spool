import json,re,subprocess,collections
R='/home/claude/pipe_spool/'
def hist(commit): return json.loads(subprocess.run(['git','-C',R,'show',commit+':spools.json'],capture_output=True,text=True).stdout)['items']
new=json.load(open(R+'spools.json'))['items']
old={0:hist('cb3bd90'),1:hist('cb3bd90'),2:hist('255f174')}   # pages before each package update
oldtxt={0:'old_2__ORF-PACKAGE_01_05-11-26_.txt',1:'old_2__ORF-PACKAGE_02__05-11-26_.txt',2:'old_1__ORF-PACKAGE_03__05-11-26_.txt'}
newtxt={0:'new1.txt',1:'new2.txt',2:'new3.txt'}
tok=re.compile(r'(?:EL\s*[+\-]\s*\d+|\b\d{2,5}(?:\.\d+)?\b|\b\d\.\d{1,3}M\b)')
def toks(t):
    t=re.sub(r'(REV|OCT|NOV)[^\n]*','',t)
    return collections.Counter(x.replace(' ','') for x in tok.findall(t))
out={}
for p in (0,1,2):
    OT=open(oldtxt[p]).read().split('\f');NT=open(newtxt[p]).read().split('\f')
    res=[]
    for k,v in new.items():
        if v[0]!=p or k not in old[p]: continue
        op=int(old[p][k][1]);np_=int(v[1])
        if op>len(OT) or np_>len(NT): res.append((k,'?'));continue
        a=toks(OT[op-1]);b=toks(NT[np_-1])
        # drop tokens typical of title-block (project, dates) are same in both anyway
        da=a-b;db=b-a
        res.append((k,op,np_,sorted(da.elements()),sorted(db.elements())))
    out[p]=res
    ch=[r for r in res if len(r)>2 and (r[3] or r[4])]
    print('pkg',p,'spools',len(res),'đổi',len(ch))
json.dump(out,open('cmpold.json','w'))
