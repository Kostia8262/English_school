# -*- coding: utf-8 -*-
# чистка белых «ушей» вокруг настоящей панели -> out/<n>.jpg
import sys, numpy as np, concurrent.futures as cf
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from zones import Z
from get import crop
K=2432/1123
def one(n):
    im=crop(n); a=np.asarray(im).copy(); H,W=a.shape[:2]; _,y,w=Z[n]
    wh=a[:,int(W*.72)].min(1)>236; t=next(i for i in range(H//8,H) if wh[i:i+120].all()); g=int(y*K)+4
    top=Image.fromarray(a[:t-6]).resize((W,g),Image.LANCZOS); a=np.vstack([np.asarray(top),a[t-6:]]); a=(a[:H] if len(a)>=H else np.vstack([a,a[-(H-len(a)):][::-1]])).copy()
    lab,_x=nd.label(a.min(2)>225); m=lab==lab[int((y+1079)/2*K),W//2]
    m=nd.binary_dilation(m,iterations=9)
    k=Image.new('L',(W,H)); d=ImageDraw.Draw(k)
    d.rounded_rectangle([26*K,(y+2)*K,768*K,1077*K],23*K,fill=255); d.rounded_rectangle([46*K,(y-24)*K,(42+w)*K,(y+24)*K],18*K,fill=255)
    keep=np.asarray(k)>0; hole=m|keep
    idx=nd.distance_transform_edt(hole,return_distances=False,return_indices=True)
    yy,xx=np.nonzero(m&~keep); ny,nx=idx[0][yy,xx],idx[1][yy,xx]; my=np.clip(2*ny-yy,0,H-1); mx=np.clip(2*nx-xx,0,W-1)
    bad=hole[my,mx]; my[bad]=ny[bad]; mx[bad]=nx[bad]
    src=a.copy(); a[yy,xx]=src[my,mx]; a[keep]=255
    Image.fromarray(a).save(f'out/{n}.jpg',quality=91); return n,t-g,len(yy)*100//(H*W)
if __name__=='__main__':
    ns=sys.argv[1:] or list(Z)
    with cf.ThreadPoolExecutor(4) as ex: print(list(ex.map(one,ns)))
    for p in range(0,len(ns),6):
        q=ns[p:p+6]; sh=Image.new('RGB',(3*610,2*430),'white')
        for i,n in enumerate(q):
            t=Image.open(f'out/{n}.jpg'); t=t.resize((600,850)).crop((0,0,600,420)); d=ImageDraw.Draw(t); _,y,w=Z[n]; f=600/794
            d.rounded_rectangle([44*f,(y-26)*f,(44+w)*f,(y+26)*f],20*f,fill=(67,56,202)); d.text((70,y*f-5),n,fill='white')
            sh.paste(t,(i%3*610,i//3*430))
        sh.save(f'c{p//6}.png')
