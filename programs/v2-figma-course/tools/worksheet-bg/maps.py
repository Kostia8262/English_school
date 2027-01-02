# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw
from zones import Z
k=1200/1123; ox=(900-794*k)/2
for n,(i,y,w) in Z.items():
    im=Image.new('RGB',(900,1200),(118,110,200)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([ox+24*k,y*k,ox+770*k,1079*k],24*k,fill='white')
    d.rounded_rectangle([ox+44*k,(y-26)*k,ox+(44+w)*k,(y+26)*k],20*k,fill='white')
    im.save(f'maps/{n}.png')
