# -*- coding: utf-8 -*-
# get.py "61-3=url" ... -> gen/<n>.webp, контактный лист с панелью поверх: over.png
import sys, subprocess, concurrent.futures as cf
from PIL import Image, ImageDraw
from zones import Z
def crop(n):
    im=Image.open(f'gen/{n}.webp').convert('RGB'); s=2432/im.height
    im=im.resize((round(im.width*s),2432),Image.LANCZOS); w=round(794*2432/1123); x=(im.width-w)//2
    return im.crop((x,0,x+w,2432))
def dl(a):
    n,u=a.split('=',1); subprocess.run(['curl','-sf','-o',f'gen/{n}.webp',u],check=True); return n
if __name__=='__main__':
    with cf.ThreadPoolExecutor(8) as ex: ns=list(ex.map(dl,sys.argv[1:]))
    sh=Image.new('RGB',(len(ns)*560,780),'white')
    for i,n in enumerate(ns):
        im=crop(n).resize((550,778)); d=ImageDraw.Draw(im); k=550/794; _,y,w=Z[n]
        d.rounded_rectangle([24*k,y*k,770*k,1079*k],24*k,outline=(255,0,0),width=2)
        d.rounded_rectangle([44*k,(y-26)*k,(44+w)*k,(y+26)*k],20*k,fill=(67,56,202))
        sh.paste(im,(i*560,0))
    sh.save('over.png')
