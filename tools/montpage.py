import sys,json,subprocess,glob,os
from PIL import Image,ImageDraw
# usage: mont.py spec_json out.png page1 page2 ...  (master pages)
spec=json.load(open(sys.argv[1]))['files'];out=sys.argv[2];pages=[int(x) for x in sys.argv[3:]]
import re
spec=sorted((a,b) for a,b in spec)
ims=[]
for pg in pages:
    st,f=max((a,b) for a,b in spec if a<=pg)
    n=pg-st+1
    subprocess.run(['pdftoppm','-r','75','-f',str(n),'-l',str(n),'-png',f,'/tmp/mm'],check=True)
    fn=glob.glob(f'/tmp/mm-*{n}.png')[0]
    im=Image.open(fn);W,H=im.size
    im=im.crop((int(0.03*W),int(0.03*H),int(0.80*W),int(0.78*H)))
    d=ImageDraw.Draw(im);d.text((5,5),f'p{pg}',fill=(255,0,0))
    ims.append(im);os.remove(fn)
w=max(i.size[0] for i in ims);h=max(i.size[1] for i in ims)
cols=2;rows=(len(ims)+1)//2
M=Image.new('RGB',(w*cols,h*rows),'white')
for i,im in enumerate(ims):M.paste(im,((i%cols)*w,(i//cols)*h))
M.save(out)
