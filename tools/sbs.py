import sys,subprocess,glob,re,os
from PIL import Image
OLD={0:'/mnt/user-data/uploads/2__ORF-PACKAGE_01_05-11-26_.pdf',1:'/mnt/user-data/uploads/2__ORF-PACKAGE_02__05-11-26_.pdf',2:'/mnt/user-data/uploads/1__ORF-PACKAGE_03__05-11-26_.pdf'}
def newpdf(P,n):
    fs=sorted(glob.glob(f'/mnt/user-data/uploads/*ORF_-_PACKAGE_{P}_*.pdf'),key=lambda f:int(re.search(r'_(\d+)-\d+\.pdf',f).group(1)))
    for f in fs:
        a,b=map(int,re.search(r'_(\d+)-(\d+)\.pdf',f).groups())
        if a<=n<=b: return f,n-a+1
def rend(f,p,out,dpi=70):
    subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-r',str(dpi),'-png','-singlefile',f,out],check=True)
    im=Image.open(out+'.png');W,H=im.size
    return im.crop((0,0,int(W*0.81),int(H*0.78)))
pk=int(sys.argv[1]);op=int(sys.argv[2]);np_=int(sys.argv[3]);out=sys.argv[4]
a=rend(OLD[pk],op,'/tmp/sa');f,p=newpdf(pk+1,np_);b=rend(f,p,'/tmp/sb')
c=Image.new('RGB',(a.size[0]+b.size[0]+10,a.size[1]),'red');c.paste(a,(0,0));c.paste(b,(a.size[0]+10,0));c.save(out)
