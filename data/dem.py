import numpy as np, subprocess, os, concurrent.futures as cf
from PIL import Image
Z=6; X=range(24,42); Y=range(12,27)
os.makedirs('tiles',exist_ok=True)
def g(t):
    x,y=t; p=f'tiles/{Z}_{x}_{y}.png'
    if not os.path.exists(p) or os.path.getsize(p)<100:
        subprocess.run(['curl','-sS','--retry','3','-m','60','-o',p,f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png'])
    return x,y,p
H=np.zeros((256*len(Y),256*len(X)),np.float32)
with cf.ThreadPoolExecutor(12) as ex:
    for x,y,p in ex.map(g,[(x,y) for x in X for y in Y]):
        a=np.asarray(Image.open(p).convert('RGB'),np.float32); h=a[...,0]*256+a[...,1]+a[...,2]/256-32768
        i,j=(y-Y[0])*256,(x-X[0])*256; H[i:i+256,j:j+256]=h
np.save('dem.npy',H); print(H.shape,H.min(),H.max())
