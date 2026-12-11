import json,re,collections
D=json.load(open('data.json'));pg={int(k):v for k,v in D['pg'].items()};raw={int(k):v for k,v in D['raw'].items()};lay={int(k):v for k,v in D['lay'].items()}
app=json.load(open('/home/claude/pipe_spool/spools.json'))['items']
A={k:v for k,v in app.items() if v[0]==1}
dp=collections.OrderedDict()
for n in sorted(pg): dp.setdefault(pg[n]['d'],[]).append(n)
sp={d:sorted(set(s for n in ps for s in pg[n]['sp'])) for d,ps in dp.items()}
appd=collections.defaultdict(dict)
for k,v in A.items():
    d,s=k.rsplit('-',1); appd[d][s]=v
print('bản vẽ app',len(appd),'PDF',len(dp))
print('chỉ app:',[d for d in appd if d not in dp]); print('chỉ PDF:',[d for d in dp if d not in appd])
add=[(d,s,dp[d]) for d in dp if d in appd for s in sp[d] if s not in appd[d]]
rem=[(d,s,appd[d][s][1]) for d in appd if d in dp for s in appd[d] if s not in sp[d]]
print('thêm',add); print('bỏ',rem)
def bom(t): return [round(float(x)*1000) for x in re.findall(r'\sP\s+[\d./]+\s+([\d.]+)M\s+PIPE',t)]
bad=[];ok=0;nol=0
for k,v in sorted(A.items()):
    d,s=k.rsplit('-',1)
    if d not in dp: continue
    al=[int(x.replace('.','')) for x in re.findall(r'dài ([\d.]+) mm',v[2])]
    if not al: nol+=1; continue
    vals=set()
    for n in dp[d]:
        if re.search(r'\b'+s+r'\b',lay[n]): vals|=set(bom(lay[n]))
    if any(abs(a-b)<=1 for a in al for b in vals) or (len(al)>1 and any(abs(sum(al)-b)<=1 for b in vals)): ok+=1
    else: bad.append((k,v[1],al,sorted(vals)))
print('dài khớp',ok,'không có',nol,'lệch',len(bad))
for b in bad: print(b)
# material per drawing
def mat(t): 
    s=set()
    if re.search(r'A312|A403-WP316|A182-F316',t): s.add('inox')
    if re.search(r'A106|A234|A105|A333|A350',t): s.add('cs')
    return s
md=[]
for d in dp:
    if d not in appd: continue
    nm=set().union(*[mat(raw[n]) for n in dp[d]])
    am=set('inox' if 'inox' in v[3].lower() else 'cs' for v in appd[d].values())
    if nm!=am: md.append((d,sorted(am),sorted(nm)))
print('vật liệu khác',md)
