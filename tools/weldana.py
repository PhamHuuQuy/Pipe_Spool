import json,sys,collections,os
d=json.load(open('/home/claude/pipe_spool/spools.json'));it=d['items'];P=d['pkgs']
names={'orf1':0,'orf2':1,'orf3':2,'tlf1':3,'jt':4,'tlf2':5,'jom':6}
T={'circle':'S','hex':'F','oval':'T','diamond':'B'}
out={}
for nm,pk in names.items():
    fn=f'res_{nm}.json'
    if not os.path.exists(fn): continue
    R=json.load(open(fn))
    c=collections.Counter()
    for k,v in it.items():
        if v[0]!=pk: continue
        pg=str(v[1])
        if pg not in R: c['nopage']+=1; out[k]=('nopage',); continue
        bal=R[pg]
        B={}; unk=[]
        for b in bal:
            if 'err' in b: unk.append('err'); continue
            if 'note' in b: unk.append('tackunassigned%d'%b['n']); continue
            t=T.get(b['shape'])
            if t is None: unk.append(b['n']+b['shape']); continue
            if b['shape']=='hex' and b['tack']: t='K'
            n=b['n'] if len(b['n'])>1 and b['n'][:2].isdigit() else b['n'].rjust(2,'0')
            B.setdefault(n,[]).append(t)
        app=v[5]
        A={}
        for w in [w for w in app.replace('!','').split(',') if w]: A[w[:-1]]=[w[-1]]
        Bn={n:t for n,t in B.items()}
        if not A and not Bn: st='empty_ok'
        elif not A: st='READ'
        elif A==Bn: st='match'
        else:
            onlyA=sorted(set(A)-set(Bn));onlyB=sorted(set(Bn)-set(A))
            tdiff=sorted(n for n in set(A)&set(Bn) if A[n]!=Bn[n])
            st='diff'
            out[k]=(st,dict(onlyA=onlyA,onlyB=onlyB,tdiff=[(n,A[n][0],''.join(Bn[n])) for n in tdiff],unk=unk,app=app,pdf=','.join(n+''.join(t) for n,t in sorted(B.items()))))
            c[st]+=1;continue
        if unk: st+='+unk'
        out[k]=(st,dict(unk=unk,app=app,pdf=','.join(n+''.join(t) for n,t in sorted(B.items()))))
        c[st]+=1
    print(nm,dict(c))
json.dump(out,open('ana.json','w'),ensure_ascii=False)
