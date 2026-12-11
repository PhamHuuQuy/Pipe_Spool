import subprocess,os,sys,numpy as np
from PIL import Image
files={1:'9703bcf8-ORF_-_PACKAGE_1_01-99.pdf',100:'00452180-ORF_-_PACKAGE_1_100-198.pdf'}
def render(n,dpi=130):
    st=max(k for k in files if k<=n); f='/mnt/user-data/uploads/'+files[st]; p=n-st+1
    subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-r',str(dpi),'-gray','-png',f,f'/tmp/pg{n}'],check=True)
    fn=[x for x in os.listdir('/tmp') if x.startswith(f'pg{n}-')][0]
    im=Image.open('/tmp/'+fn).convert('L'); os.remove('/tmp/'+fn); return im
def crop(n,out):
    im=render(n); W,H=im.size; a=np.array(im)
    sx=W/1323; sy=H/929
    def wh(x0,y0,x1,y1): a[int(y0*sy):int(y1*sy),int(x0*sx):int(x1*sx)]=255
    wh(0,0,1323,24); wh(0,0,24,929); wh(0,908,1323,929)   # frame labels
    wh(1070,0,1323,929)                                  # BOM/title
    wh(0,708,138,929); wh(856,708,1080,929)              # legend, weld-type table
    wh(930,0,1080,125)                                   # north arrow
    ys,xs=np.where(a<200)
    pad=int(18*sx)
    x0,x1,y0,y1=max(xs.min()-pad,0),min(xs.max()+pad,W),max(ys.min()-pad,0),min(ys.max()+pad,H)
    Image.fromarray(a[y0:y1,x0:x1]).convert('L').save(out,optimize=True)
    return (x1-x0,y1-y0)
if __name__=='__main__':
    print(crop(int(sys.argv[1]),sys.argv[2]))
