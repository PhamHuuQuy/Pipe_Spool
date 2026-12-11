import pdfplumber,re,sys,json,math,gc
def segs_of(p):
    S=[]
    for o in p.lines:
        pts=o.get('pts')
        if pts and len(pts)==2:
            (x0,y0),(x1,y1)=pts
        else: x0,y0,x1,y1=o['x0'],o['top'],o['x1'],o['bottom']
        S.append((x0,y0,x1,y1))
    return S
def scan_page(p,lo=13.5,hi=15.6):
    W,H=p.width,p.height
    ch=[c for c in p.chars if lo<=c['size']<=hi and c['text'].strip()]
    ch.sort(key=lambda c:(round(c['top']),c['x0']))
    # group into tokens
    toks=[];cur=[]
    for c in ch:
        if cur and abs(c['top']-cur[-1]['top'])<1.5 and -1.5<=c['x0']-cur[-1]['x1']<2.5: cur.append(c)
        else:
            if cur: toks.append(cur)
            cur=[c]
    if cur: toks.append(cur)
    tt=[]
    for g in toks:
        t=''.join(c['text'] for c in g)
        x0=min(c['x0'] for c in g);x1=max(c['x1'] for c in g);top=min(c['top'] for c in g);bot=max(c['bottom'] for c in g)
        tt.append((t,x0,x1,top,bot))
    legend=lambda cx,cy: cx<0.12*W and cy>0.6*H
    tacks=[((x0+x1)/2,(top+bot)/2) for t,x0,x1,top,bot in tt if t=='Tack' and not legend((x0+x1)/2,(top+bot)/2)]
    curves=p.curves; S=None
    res=[]
    for t,x0,x1,top,bot in tt:
        if not re.fullmatch(r'\d{1,3}[A-Z]?',t): continue
        cx,cy=(x0+x1)/2,(top+bot)/2
        if cx>0.82*W: continue
        shape=None;dims=None
        best=None
        for o in curves:
            if o['x0']-1<=cx<=o['x1']+1 and o['top']-1<=cy<=o['bottom']+1:
                w=o['x1']-o['x0'];h=o['bottom']-o['top']
                if 12<=w<=50 and 12<=h<=45 and (best is None or w*h<best[0]): best=(w*h,o)
        if best:
            o=best[1];w=o['x1']-o['x0'];h=o['bottom']-o['top'];n=len(o.get('pts',[]))
            bez=any(c[0]=='c' for c in o.get('path',[]))
            r=w/h
            if n==7 and r<1.4: shape='hex'
            elif n==5 and bez and r<1.35: shape='circle'
            elif n==5 and bez: shape='oval'
            elif n==5: shape='diamond'
            else: shape='?c%d_%.2f'%(n,r)
            dims=(o['x0'],o['top'],o['x1'],o['bottom'])
        else:
            if S is None: S=segs_of(p)
            loc=[s for s in S if cx-22<=min(s[0],s[2]) and max(s[0],s[2])<=cx+22 and cy-16<=min(s[1],s[3]) and max(s[1],s[3])<=cy+16 and math.hypot(s[2]-s[0],s[3]-s[1])<20]
            hz=[s for s in loc if abs(s[1]-s[3])<0.3 and abs(s[0]-s[2])>3]
            sl=[s for s in loc if abs(s[1]-s[3])>=0.3 and abs(s[0]-s[2])>=0.3]
            # restrict to those that surround the text: those whose midpoints are within 16 of centre
            sl=[s for s in sl if math.hypot((s[0]+s[2])/2-cx,(s[1]+s[3])/2-cy)<18]
            hz=[s for s in hz if math.hypot((s[0]+s[2])/2-cx,(s[1]+s[3])/2-cy)<18 and abs((s[1]+s[3])/2-cy)<14 and abs((s[1]+s[3])/2-cy)>5]
            if len(hz)>=2 and len(sl)>=4: shape='hex'
            elif len(hz)==0 and len(sl)>=4: shape='diamond'
            elif len(loc)==0 and len(sl)==0: continue
            else: shape='?l h%d s%d'%(len(hz),len(sl))
            xs=[v for s in loc for v in (s[0],s[2])] or [x0,x1];ys=[v for s in loc for v in (s[1],s[3])] or [top,bot]
            dims=(min(xs),min(ys),max(xs),max(ys))
        res.append(dict(n=t,shape=shape,cx=round(cx,1),cy=round(cy,1),box=[round(v,1) for v in dims]))
    # tack assignment: nearest hex (box edge distance)
    for r in res: r['tack']=False
    hexes=[r for r in res if r['shape']=='hex']
    used=set()
    pairs=[]
    for ti,(tx,ty) in enumerate(tacks):
        for hi,r in enumerate(hexes):
            b=r['box'];dx=max(b[0]-tx,0,tx-b[2]);dy=max(b[1]-ty,0,ty-b[3]);pairs.append((math.hypot(dx,dy),ti,hi))
    pairs.sort();ut=set();uh=set()
    for d,ti,hi in pairs:
        if d>40: break
        if ti in ut or hi in uh: continue
        ut.add(ti);uh.add(hi);hexes[hi]['tack']=True
    if len(tacks)!=len(ut): res.append(dict(note='tack_unassigned',n=len(tacks)-len(ut)))
    return res
def run(files,out):
    R={}
    for st,f in files:
        pdf=pdfplumber.open(f)
        for i,p in enumerate(pdf.pages):
            try: R[st+i]=scan_page(p)
            except Exception as e: R[st+i]=[dict(err=str(e))]
            p.flush_cache()
            if i%25==0: gc.collect(); print(st+i,flush=True)
        pdf.close()
    json.dump({str(k):v for k,v in R.items()},open(out,'w'))
if __name__=='__main__':
    spec=json.load(open(sys.argv[1]));run([(a,b) for a,b in spec['files']],sys.argv[2])
