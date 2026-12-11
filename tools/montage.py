import sys,subprocess,glob,re,os
from PIL import Image
fs=sorted(glob.glob('/mnt/user-data/uploads/*ORF_-_PACKAGE_2_*.pdf'),key=lambda f:int(re.search(r'_(\d+)-\d+\.pdf',f).group(1)))
def page(n,dpi=70):
    for f in fs:
        a,b=map(int,re.search(r'_(\d+)-(\d+)\.pdf',f).groups())
        if a<=n<=b:
            subprocess.run(['pdftoppm','-f',str(n-a+1),'-l',str(n-a+1),'-r',str(dpi),'-png',f,f'/tmp/m{n}'],check=True)
            fn=[x for x in os.listdir('/tmp') if x.startswith(f'm{n}-')][0]; im=Image.open('/tmp/'+fn).convert('RGB'); os.remove('/tmp/'+fn); return im
ns=[int(x) for x in sys.argv[2:]]
ims=[page(n) for n in ns]
cols=2 if len(ims)>1 else 1
W=max(i.width for i in ims);H=max(i.height for i in ims)
rows=(len(ims)+cols-1)//cols
M=Image.new('RGB',(W*cols,H*rows),'white')
for i,im in enumerate(ims): M.paste(im,((i%cols)*W,(i//cols)*H))
M.save(sys.argv[1])
