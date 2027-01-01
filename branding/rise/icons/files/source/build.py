"""Rise file-association icons, drawn on a 64-unit grid. Run beside fluent_icons.py and shapes/.
Each pixel size gets its own SVG so that the page outline is always one crisp pixel."""
import sys, fluent_icons as F
from fluent_icons import *
F.OUT='v5'
SIZES=[16,20,24,32,40,48,64,128,256]
flat=lambda c,a:L(0,0,0,64,(0,c,a),(1,c,a))
n3=lambda v:round(v,3)
bar=lambda x0,x1,y,t:rect(n3(x0),n3(y-t/2),n3(x1-x0),n3(t),n3(t/2))
# --- Rise mark, from the app icon (1250 grid), without masks or filters
_a='M60.1352 1120.15V129.853C60.1352 30.5558 167.295 -31.792 253.62 17.2805'
_z='L253.619 1232.72C167.295 1281.79 60.1352 1219.44 60.1352 1120.15Z'
BLUE='M560 191.4L1124.64 512.428C1211.97 562.071 1211.97 687.929 1124.64 737.573L900 865.27Z'
PURP='M300 43.65L673.864 256.133C721.539 283.291 758.773 326.673 777.992 378.758L897.607 709.533C914.045 754.389 957.053 786.398 1007.61 786.398C1028.63 786.398 1048.36 780.943 1065.42 771.25L700 978.97Z'
ORAN=_a+'L369.033 82.7848C416.81 109.999 454.15 153.53 473.343 205.792L696.803 823.476C713.185 868.44 756.282 900.547 806.911 900.547C827.858 900.547 847.52 895.09 864.536 885.462'+_z
FULL=_a+'L1124.64 512.428C1211.97 562.071 1211.97 687.929 1124.64 737.573'+_z
def rise(x,y,size):
    k=size/1250; p=lambda d:place(d,k,x,y); q=lambda a,b:(n3(a*k+x),n3(b*k+y))
    cast=lambda px,py,c,a,w=170:L(*q(px,py),*q(px+.94*w,py-.34*w),(0,c,a),(1,c,0))
    v=lambda *s:L(*q(300,0),*q(300,1250),*s)
    return drop(p(FULL),'#5A1A4A')+[(p(BLUE),v('#45C6F8','#3DA0E0','#3C74BA')),(p(BLUE),cast(838,544,'#1E2F6A',.5)),
            (p(PURP),v('#BC3ADB','#8232CC','#532DC4')),(p(PURP),cast(585,515,'#4A0F5C',.5)),(p(ORAN),v('#FFA928','#EE6B45','#D92C72'))]
def drop(d,c): return [(place(d,1,0,dy),flat(c,a)) for dy,a in((2,.05),(1.5,.06),(1,.08),(.5,.1))]
# --- page
def sheet(x0,y0,x1,y1,r,f):
    c=r*.448
    return (f'M{x0+r} {y0}L{x1-f} {y0}L{x1} {y0+f}L{x1} {y1-r}C{x1} {y1-c} {x1-c} {y1} {x1-r} {y1}L{x0+r} {y1}'
            f'C{x0+c} {y1} {x0} {y1-c} {x0} {y1-r}L{x0} {y0+r}C{x0} {y0+c} {x0+c} {y0} {x0+r} {y0}Z')
def corner(ax,ay,bx,by,q): # fold: top point a, right point b, rounded inner corner
    c=q*.448
    return f'M{ax} {ay}L{bx} {by}L{ax+q} {by}C{ax+c} {by} {ax} {by-c} {ax} {by-q}Z'
def page(e,pattern=(),small=False):
    x0,x1,y0,y1=(8,56,0,64) if small else (12,52,4,60)
    r,f=(4,16) if small else (2.6,13)
    ink=('#8B909B','#8B909B') if small else ('#868B96','#5A5F6B')
    t=.4142*e; k=.7; out=[]
    if not small: out+=[(sheet(x0-.15*i,y0+.45*i,x1+.15*i,y1+.45*i,r+.15*i,f),flat('#1B2030',.04)) for i in(1,2,3,4)]
    out.append((sheet(x0,y0,x1,y1,r,f),L(32,y0,32,y1,*ink)))
    out.append((sheet(x0+e,y0+e,x1-e,y1-e,max(r-e,.4),f-e+t),'#FFFFFF'))
    if not small: out.append((sheet(x0+e+k,y0+e+k,x1-e-k,y1-e-k,max(r-e-k,.4),f-e+t-k*.4),L(20,4,44,60,'#FEFEFF','#F7F8FA','#EEF0F4')))
    out+=pattern
    fx,fy=x1-f,y0+f
    if not small:
        w=3.2; ease=((0,'#2A3040',.2),(.4,'#2A3040',.08),(1,'#2A3040',0))
        out+=[(f'M{fx+1.5} {fy}L{x1-e} {fy}L{x1-e} {fy+w}L{fx+1.5} {fy+w}Z',L(fx,fy,fx,fy+w,*ease)),
              (f'M{fx+1.5} {fy}L{fx+1.5} {fy+w}C{fx} {fy+w} {fx-w*.6} {fy+w*.6} {fx-w*.6} {fy}Z',R(fx+1.5,fy,w,*ease))]
    out.append((corner(fx,y0,x1,fy,2.6),L(fx,y0,x1,fy,*ink) if small else L(fx,y0,x1,fy,'#868B96','#7C818C')))
    out.append((corner(n3(fx+e),n3(y0+e+e+t),n3(x1-e-e-t),n3(fy-e),max(2.6-e,.5)),L(fx+f*.55,y0+f*.45,fx+1,fy-1,'#FFFFFF','#F1F3F6','#D9DDE4')))
    return out
# --- faint paper patterns
P='#DDE1E8'
def staves(e):
    t=max(.55,e*.6); o=[]
    for top in(24.2,40.8):
        o+=[(rect(16,n3(top+2.7*i-t/2),32,n3(t),0),P) for i in range(5)]
    return o+[(rect(16,n3(7.6+2.7*i-t/2),20,n3(t),0),P) for i in range(4)]
def film(e):
    o=[]
    for i in range(8):
        y=8.2+6.45*i
        for x in(14.6,47):
            if x>40 and y<18: continue
            o+=[(rect(x,n3(y),2.4,3.7,1),L(0,y,0,y+3.7,'#BFC4CE','#DADEE5')),(rect(n3(x+.45),n3(y+.8),1.5,2.7,.7),'#F1F3F6')]
    return o
def seams(e):
    # jigsaw joints: a knob on a narrow neck, midway along every edge
    t=max(.7,e*.7); g=[]; xs,ys=(13.6,25.6,38.4,50.4),(5.6,18.8,32.4,46,58.4)
    def edge(x,y,x2,y2,s):
        h=y==y2; L_=abs(x2-x)+abs(y2-y); m=L_/2; pt=lambda u,v:f'{n3(x+u)} {n3(y+v*s)}' if h else f'{n3(x+v*s)} {n3(y+u)}'
        w=(s>0) == h
        return f'M{pt(0,0)}L{pt(m-1.1,0)}L{pt(m-1.1,.7)}A1.9 1.9 0 1 {0 if w else 1} {pt(m+1.1,.7)}L{pt(m+1.1,0)}L{pt(L_,0)}'
    for i,x in enumerate(xs[1:3]):
        for j in range(4): g.append(edge(x,ys[j],x,ys[j+1],1 if (i+j)%2 else -1))
    for j,y in enumerate(ys[1:4]):
        for i in range(3): g.append(edge(xs[i],y,xs[i+1],y,1 if (i+j)%2 else -1))
    return [(f'<path d="{"".join(g)}" stroke="#E3E6EC" stroke-width="{n3(t)}" stroke-linejoin="round"/>','none')]
def captions(e):
    t=max(1.5,e*1.1); o=[]
    for top in(10,28,46):
        o+=[(bar(16.5,20,top,t),P),(bar(23,30.5,top,t),P),(bar(32.5,36.5 if top<20 else 40,top,t),P),
            (bar(16.5,36 if top<20 else 47.5,top+4.6,t),P),(bar(16.5,34 if top<20 else 41,top+9.2,t),P)]
    return o
# --- symbols: optical centre (midpoint of bounds and mass) lands on cx,cy
def note(cx,cy,k):
    dx,dy=cx-10.07*k,cy-10.28*k; d=place(J(sub('music_note_2')),k,dx,dy); f=lambda x,y:(n3(x*k+dx),n3(y*k+dy))
    out=drop(d,'#7A1848')+[(d,L(*f(7,2.5),*f(13,18),'#FFB02E','#F7694B','#D8267C'))]
    for x,y in((5.5,15.5),(13.5,13.5)):
        hx,hy=f(x,y); r=2.5*k; out.append((circ(hx,hy,n3(r)),R(n3(hx-r*.5),n3(hy-r*.75),n3(r*2.1),'#FFB648','#F6664C','#D8267C')))
    return out
def camera(cx,cy,k):
    dx,dy=cx-9.55*k,cy-10*k; b,l=[place(p,k,dx,dy) for p in sub('video')]; f=lambda x,y:(n3(x*k+dx),n3(y*k+dy))
    return drop(b+l,'#2C1A78')+[(l,L(*f(15,5),*f(18,15),'#E58CF7','#A45CF2','#6A3BDC')),(l,L(*f(13.8,10),*f(16.6,10),(0,'#2C1A78',.55),(1,'#2C1A78',0))),
            (b,R(*f(3,4),n3(15*k),'#E987F5','#A052F2','#4B2DC2')),(b,L(*f(7,11),*f(9,16.5),(0,'#3F6BFF',0),(1,'#3F6BFF',.45)))]
def puzzle(cx,cy,k):
    dx,dy=cx-10.1*k,cy-10*k; d=place(J(sub('puzzle_piece')),k,dx,dy); f=lambda x,y:(n3(x*k+dx),n3(y*k+dy))
    return drop(d,'#17356F')+[(d,R(*f(4,3),n3(18*k),'#6BE6FB','#2C9DEB','#3550BE')),(d,L(*f(10,10),*f(13,18),(0,'#6A3BDC',0),(1,'#6A3BDC',.55)))]
def subs(cx,cy,k):
    dx,dy=cx-10*k,cy-10*k; s=sub('subtitles'); o=place(s[0],k,dx,dy); f=lambda x,y:(n3(x*k+dx),n3(y*k+dy)); w='#FFFFFF'
    t=1.5*k; y1,y2=cy+.35*k,cy+3.1*k; X=lambda v:v*k+dx
    lines=[bar(X(4.2),X(11),y1,t),bar(X(12.6),X(15.8),y1,t),bar(X(4.2),X(7.2),y2,t),bar(X(8.8),X(15.8),y2,t)]
    return drop(o,'#07493A')+[(o,R(*f(3,4),n3(18*k),'#8BEB8E','#1FB57C','#0A7470')),(o,L(*f(9,10),*f(11,16),(0,'#0F8FB8',0),(1,'#0F8FB8',.5)))]+[(b,L(*f(4,9),*f(16,15),'#FFFFFF','#D6F7EA')) for b in lines]
def tracks(e):
    t=max(1.7,e*1.15); c=lambda x0,x1,y:(bar(x0,x1,y,t),L(16,y,48,y,'#8F95A1','#A9AEB9'))
    return [c(38.5,47.5,y) for y in(22,28,34)]+[c(a,b,y) for y in(40.5,46.5,52.5) for a,b in((16.5,37),(41.5,47.5))]
def build(n,z):
    e=n3(max(64/z,.8)); small=z<32
    if small:
        g={'audio':lambda:note(31.6,36,2.3),'video':lambda:camera(32,36.5,2.15),'extension':lambda:puzzle(32,36.5,2.05),'subtitles':lambda:subs(32,36.5,2.15),
           'playlist':lambda:rise(17,15.5,27)+[(rect(16,y,32,n3(e),0),'#9298A4') for y in((44,52) if z!=20 else (44.8,51.2))]}[n]()
        icon(f'{n}-{z}',page(e,small=True)+g,'0 0 64 64'); return
    pat,g={'audio':(staves,lambda:note(32,34.6,1.95)),'video':(film,lambda:camera(32,34.2,1.62)),'extension':(seams,lambda:puzzle(32,34.4,1.62)),
           'subtitles':(captions,lambda:subs(32,34.6,1.72)),'playlist':(tracks,lambda:rise(15.8,16.6,20.5))}[n]
    icon(f'{n}-{z}',page(e,pat(e))+g(),'0 0 64 64')
NAMES=['audio','video','playlist','subtitles','extension']
if __name__=='__main__':
    for n in NAMES:
        for z in SIZES: build(n,z)
