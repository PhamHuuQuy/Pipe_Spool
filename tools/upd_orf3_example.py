import json,re,subprocess,os,glob,sys
sys.path.insert(0,'/home/claude/o1')
import mkimg
fs=sorted(glob.glob('/mnt/user-data/uploads/*ORF_-_PACKAGE_3_*.pdf'),key=lambda f:int(re.search(r'_(\d+)-\d+\.pdf',f).group(1)))
mkimg.files={int(re.search(r'_(\d+)-\d+\.pdf',f).group(1)):os.path.basename(f) for f in fs}
R='/home/claude/pipe_spool/'
S=json.load(open(R+'spools.json'));I=S['items']
chg=json.load(open('chg.json'))
skip=lambda k:k.startswith('210-PW-35065-34-SP0') and k[-4:]!='SP01' or k.startswith('210-PW-35065-35')
n=0
for k,(o,nw) in chg.items():
    if skip(k) and k!='210-PW-35065-34-SP01': continue
    assert I[k][0]==2 and I[k][1]==o; I[k][1]=str(nw); n+=1
I['210-PW-35065-34-SP01'][1]='657'
print('renumbered',n)
H='Đường ống nước sinh hoạt (PW). '
def d(p,ln,extra,cuts): return H+f'ống 1-1/2" thép carbon (S80) dài {ln} mm; '+extra+'. Các đoạn cắt (mm): '+cuts
E='1 cút 90° 1-1/2" (thép carbon, A105, 3000#)'
F='1 mặt bích hàn socket (SW) 1-1/2" CL150, mặt RF, S80'
new=[('210-PW-35037-31-SP01',523,d(0,'4.138',E,'<1> 602, <2> 3536')),
('210-PW-35037-31-SP02',524,d(0,'5.852',E,'<3> 5852')),
('210-PW-35037-31-SP03',525,d(0,'340',E+'; '+F,'<4> 222, <5> 118')),
('210-PW-35038-31-SP01',527,d(0,'162',F,'<5> 162')),
('210-PW-35038-31-SP02',528,d(0,'1.008',E,'<3> 900, <4> 108')),
('210-PW-35038-31-SP03',529,d(0,'1.086',E,'<2> 1086')),
('210-PW-35038-31-SP04',530,d(0,'4.902',E,'<1> 4902'))]
for k,p,desc in new:
    assert k not in I
    img=f'img/orf3/{k}.png'; mkimg.crop(p,R+img)
    I[k]=[2,str(p),desc,'thép carbon','PW','','','',img,'','Sơn','','E2','4',"As per maker's",'I-MT','Y']
json.dump(S,open(R+'spools.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(I))
