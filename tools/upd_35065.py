# Rev B của 210-PW-35065-34/-35 (ORF-03): đánh lại spool theo trang thật trong PDF mới (11/12/2026)
import json,re,os,glob,sys
sys.path.insert(0,'tools')
import mkimg
fs=sorted(glob.glob('/mnt/user-data/uploads/*ORF_-_PACKAGE_3_*.pdf'),key=lambda f:int(re.search(r'_(\d+)-\d+\.pdf',f).group(1)))
mkimg.files={int(re.search(r'_(\d+)-\d+\.pdf',f).group(1)):os.path.basename(f) for f in fs}
mkimg.render.__defaults__=(190,)
R='/home/claude/pipe_spool/'
S=json.load(open(R+'spools.json'));I=S['items']
H='Đường ống nước sinh hoạt (PW). ống 2" thép carbon (S40) dài '
E90='1 cút 90° 2" (thép carbon, A234-WPB, S40)'
E45='2 cút 45° 2" (thép carbon, A234-WPB, S40)'
FL='1 mặt bích cổ hàn (WN) 2" CL150, mặt RF, S40'
base=I['210-PW-35065-34-SP01']
def mk(k,page,desc,welds,sz,cut):
    img=f'img/orf3/{k}.png'
    mkimg.crop(page,R+img)
    v=list(base); v[1]=str(page); v[2]=desc; v[5]=welds; v[6]='';v[7]='';v[8]=img;v[9]=cut;v[11]=sz
    I[k]=v
# 34-SP01 giữ nguyên trang 657; sửa cutlens theo mm
I['210-PW-35065-34-SP01'][9]='3000,6000,9000'
mk('210-PW-35065-34-SP02',658,H+'8.253 mm; '+E90+'. Các đoạn cắt (mm): <1> 6000, <2> 2253','04S,05S,06F','04:2,05:2','2253,6000,8253')
mk('210-PW-35065-34-SP03',659,H+'848 mm; '+E90+'. Các đoạn cắt (mm): <3> 848','07S,08F','07:2','848,924')
mk('210-PW-35065-34-SP04',660,H+'1.078 mm; '+E45+'. Các đoạn cắt (mm): <1> 284, <2> 794','09S,10S,11S','09:2,10:2,11:2','284,794,1078')
mk('210-PW-35065-35-SP01',662,H+'5.209 mm; '+E90+'; '+FL+'. Các đoạn cắt (mm): <2> 248, <3> 4961','01B,02S,03S,04S,05F','02:2,03:2,04:2','248,4961,5209')
mk('210-PW-35065-35-SP02',663,H+'7.798 mm; 2 cút 90° 2" (thép carbon, A234-WPB, S40). Các đoạn cắt (mm): <1> 1798, <2> 6000','06S,07S,08S','06:2,07:2,08:2','1798,6000,7798')
del I['210-PW-35065-35-SP03']
if os.path.exists(R+'img/orf3/210-PW-35065-35-SP03.png'): os.remove(R+'img/orf3/210-PW-35065-35-SP03.png')
json.dump(S,open(R+'spools.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(I))
