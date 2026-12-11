import sys,json,subprocess,glob,re,os,numpy as np
from PIL import Image,ImageFilter
from multiprocessing import Pool
sys.path.insert(0,'.')
R='/home/claude/pipe_spool/'
def hist(c): return json.loads(subprocess.run(['git','-C',R,'show',c+':spools.json'],capture_output=True,text=True).stdout)['items']
new=json.load(open(R+'spools.json'))['items']
old={0:hist('cb3bd90'),1:hist('cb3bd90'),2:hist('255f174')}
OLD={0:'/mnt/user-data/uploads/2__ORF-PACKAGE_01_05-11-26_.pdf',1:'/mnt/user-data/uploads/2__ORF-PACKAGE_02__05-11-26_.pdf',2:'/mnt/user-data/uploads/1__ORF-PACKAGE_03__05-11-26_.pdf'}
NF={}
for P in (1,2,3):
    NF[P-1]=[(int(re.search(r'_(\d+)-(\d+)\.pdf',f).group(1)),int(re.search(r'_(\d+)-(\d+)\.pdf',f).group(2)),f) for f in glob.glob(f'/mnt/user-data/uploads/*ORF_-_PACKAGE_{P}_*.pdf')]
def newpdf(pk,n):
    for a,b,f in NF[pk]:
        if a<=n<=b: return f,n-a+1
def rend(f,p,tag,dpi=60):
    out=f'/tmp/px{tag}{os.getpid()}'
    subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-r',str(dpi),'-gray','-png','-singlefile',f,out],check=True)
    im=Image.open(out+'.png').convert('L');os.remove(out+'.png');return im
def job(a):
    pk,k,op,np_=a
    try:
        A=rend(OLD[pk],op,'a');f,p=newpdf(pk,np_);B=rend(f,p,'b')
        W,H=A.size
        if B.size!=A.size: B=B.resize(A.size)
        box=(int(W*.02),int(H*.03),int(W*.80),int(H*.75))
        a_=A.crop(box).point(lambda v:255 if v<150 else 0);b_=B.crop(box).point(lambda v:255 if v<150 else 0)
        da=np.array(a_.filter(ImageFilter.MaxFilter(5)))>0;db=np.array(b_.filter(ImageFilter.MaxFilter(5)))>0
        x=np.array(a_)>0;y=np.array(b_)>0
        miss=((x&~db).sum()+(y&~da).sum())
        return dict(pk=pk,k=k,op=op,np=np_,d=int(miss),ink=int(x.sum()+y.sum()))
    except Exception as e: return dict(pk=pk,k=k,err=str(e))
if __name__=='__main__':
    jobs=[(v[0],k,int(old[v[0]][k][1]),int(v[1])) for k,v in new.items() if v[0] in (0,1,2) and k in old[v[0]]]
    print(len(jobs),flush=True)
    with Pool(3) as pool,open('pxd.jsonl','w') as f:
        for r in pool.imap_unordered(job,jobs,chunksize=8): f.write(json.dumps(r)+'\n');f.flush()
