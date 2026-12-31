import sys,glob,re
from PIL import Image
ep,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); f=sorted(glob.glob(ep+'/still_*.png'),key=lambda p: float(re.findall(r'still_([\d.]+)\.png',p)[0])); h=w*9//16; r=(len(f)+c-1)//c
W=Image.new('RGB',(c*w,r*h))
for i,p in enumerate(f): W.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h))
W.save(ep+'/sheet.jpg',quality=84); print(len(f),W.size)
