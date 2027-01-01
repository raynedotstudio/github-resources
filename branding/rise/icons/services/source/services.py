"""Stylised music-service icons on a 64-unit grid. Run beside fluent_icons.py and shapes/.
Each has a normal and a -small (16-20 px) drawing."""
import math, fluent_icons as F
from fluent_icons import *
F.OUT='svc'
_w=F.write
# 'data-s' marks a stroked path: its paint goes on the stroke instead of the fill
F.write=lambda n,t:_w(n,t.replace('data-s="" fill="','fill="none" stroke="'))
flat=lambda c,a:L(0,0,0,64,(0,c,a),(1,c,a)); n3=lambda v:round(v,3)
line=lambda d,w:f'<path d="{d}" stroke-width="{n3(w)}" stroke-linecap="round" data-s=""/>'
SOFT=((2.1,.05),(1.5,.07),(1,.09),(.5,.12))
def body(shape,rim,col,dark,bounce):
    """Lit surface: ground shadow, bright rim, main light, coloured bounce at the bottom."""
    return [(shape(.9,0),flat(dark,.10)),(shape(.5,0),flat(dark,.14)),
            (shape(0,0),L(20,4,42,60,*rim)),(shape(0,1),R(16,6,66,*col)),(shape(0,1),L(30,34,36,61,(0,bounce,0),(1,bounce,.6)))]
disc=lambda dy,i:circ(32,32+dy,28-i*.8)
def tile(dy,i):
    """Apple's continuous-corner tile."""
    a,b,c,k=4+i*.8,60-i*.8,17.6-i*.4,5.2-i*.2; t,u=a+dy,b+dy; f=lambda *v:' '.join(str(n3(q)) for q in v)
    return (f'M{f(a+c,t)}L{f(b-c,t)}C{f(b-k,t,b,t+k,b,t+c)}L{f(b,u-c)}C{f(b,u-k,b-k,u,b-c,u)}L{f(a+c,u)}C{f(a+k,u,a,u-k,a,u-c)}L{f(a,t+c)}C{f(a,t+k,a+k,t,a+c,t)}Z')
def apple(s):
    # current icon: black note on white. Size and position match the real one.
    k=.444 if s else .411; d=place(paths(f'{F.SHAPES}/apple_note.svg')[0],k,13.6 if s else 14.5,9.8 if s else 11.3); INK='#2A3042'
    e=1.6 if s else .3; rim=('#B9BFCB','#A9B0BD','#8E96A5') if s else ('#DDE1E8','#C6CBD5','#9EA5B3')
    return [(tile(y,0),flat(INK,a)) for y,a in((1.3,.06),(.8,.09),(.4,.12))]+\
        [(tile(0,0),L(24,4,40,60,*rim)),(tile(0,e/.8),R(18,6,66,'#FFFFFF','#F8F9FB','#E3E7EE')),
         (tile(0,e/.8),L(30,38,36,61,(0,'#C9D3E6',0),(1,'#C9D3E6',.45)))]+\
        [(place(d,1,0,dy),flat(INK,a)) for dy,a in((3,.03),(2.3,.04),(1.6,.06),(1,.08),(.5,.1))]+\
        [(d,L(20,11,40,54,'#6B7180','#4A4F5C','#5A606E')),(place(d,1,0,.35),L(24,10,36,53,(0,'#30333C'),(.45,'#08090B'),(.7,'#0C0D10'),(1,'#343844')))]
def spotify(s):
    A=[('M16.6 {}C27 20.6 39.6 21.9 48.6 {}',24.2,27.2,5.4),('M18.2 {}C27.4 30.7 37.6 31.9 45.4 {}',33.9,36.5,4.6),('M19.8 {}C27.6 40.2 35.6 41.1 42.2 {}',43,45.2,3.8)]
    def arcs(dy):
        o=[]
        for d,a,b,w in A:
            p=d.format(a,b); o.append(line(re.sub(r'(-?[\d.]+) (-?[\d.]+)',lambda m:f'{m[1]} {n3(float(m[2])+dy)}',p),w-(.5 if s else 0)))
        return o
    return body(disc,('#C6FFC9','#3BE477','#0B8A4A'),('#7DF08F','#1ED760','#0E9F55'),'#04361F','#0A8F8A')+\
        [(q,flat('#04452A',a)) for dy,a in SOFT for q in arcs(dy)]+[(q,L(18,16,46,50,'#FFFFFF','#F6FFF8','#C9F7D6')) for q in arcs(0)]
def youtube(s):
    r,w=(16.5,4) if s else (16.2,2.7); t=1 if s else 1
    tri=lambda dy:place('M-4.6 -7.1C-4.6 -8.3 -3.3 -9 -2.3 -8.4L8.7 -1.5C9.8 -0.8 9.8 0.8 8.7 1.5L-2.3 8.4C-3.3 9 -4.6 8.3 -4.6 7.1Z',.98*t,30.8,32+dy)
    hoop=lambda dy:ring(r+w/2,r-w/2,32,32+dy)
    return body(disc,('#FFC0B0','#FF4A4A','#A00038'),('#FF8068','#FF1F3D','#CC0037'),'#4A0018','#A8107A')+\
        [(q(dy),flat('#6A001C',a)) for dy,a in SOFT for q in(hoop,tri)]+[(hoop(0),L(20,16,44,48,'#FFFFFF','#FFE9E9','#FFC2C8')),(tri(0),L(28,24,38,42,'#FFFFFF','#FFDDE0'))]
def deezer(s):
    d=place(paths(f'{F.SHAPES}/deezer_heart.svg')[0],.56,4,3.6); at=lambda dy:place(d,1,0,dy)
    return [(at(y),flat('#2A0A66',a)) for y,a in((2,.06),(1.5,.08),(1,.12))]+\
        [(d,L(14,4,50,58,'#F6D2FF','#CE8AFF','#8A45EE')),(at(.65),R(15,5,62,'#DE86FF','#A238FF','#6A22E6')),
         (at(.65),L(30,28,36,60,(0,'#2F49F0',0),(1,'#2F49F0',.7))),(at(.65),glow(17,8,20,'#FFC4FF',.4))]
SVC={'AppleMusic':apple,'Spotify':spotify,'YouTubeMusic':youtube,'Deezer':deezer}
if __name__=='__main__':
    for n,f in SVC.items(): icon(n,f(False),'0 0 64 64'); icon(n+'-small',f(True),'0 0 64 64')
