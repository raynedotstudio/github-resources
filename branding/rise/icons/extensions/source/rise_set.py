from fluent_icons import *
import math
T=lambda d,k,dx,dy:f'<path transform="translate({dx} {dy}) scale({k})" d="{d}"/>'
WARM=('#FFAE4A','#F76B58','#D8489A')
def soft(x,y,edge,reach,c,a):
    """Shadow starting at a front part's edge, easing out over a long, gentle falloff."""
    s=lambda u:round((edge+(reach-edge)*u)/reach,3)
    return R(x,y,reach,(s(0),c,a),(s(.3),c,round(a*.55,3)),(s(.6),c,round(a*.2,3)),(1,c,0))
# --- lyrics: comment bubble (media warm), mic and lines
b=paths('shapes/comment.svg')[0];m=paths('fluent/mic16.svg');k,dx,dy=.72,1.35,2.75
lines=[rect(11.9,5.5,4.3,1.3,.65),rect(11.9,8.25,4.3,1.3,.65),rect(11.9,11,2.7,1.3,.65)]
ink=L(4,4,15,14,'#FFFFFF','#FFE4DC')
icon('lyrics',[(b,R(2.5,2.5,18.5,*WARM)),(b,L(9,10,10,18,(0,'#B12C9E',0),(1,'#B12C9E',.55))),
  (circ(7.15,9,5.6),soft(7.15,9.2,1.6,5.6,'#A62A5C',.2)),
  (T(m[0],k,dx,dy),L(5,8,11,14,'#FFFFFF','#FFD3CC')),(T(m[2],k,dx,dy),L(6,2,10,11,'#FFFFFF','#FFEDE6'))]+[(l,ink) for l in lines])
# --- shared display for both visualisers
tile=rect(2,2.6,16,14.8,3)
def screen(c,a=.55): return [(tile,R(3,3,20,'#6F7FA0','#36415E','#171B2E')),(tile,glow(10,11,8.5,c,a))]
# --- spectrum: chunky LED columns, one hue per row
rows=[('#4BE38A','#17A968'),('#8BE84F','#3DBB4B'),('#FFE45C','#F6B820'),('#FFB24A','#F57F2C'),('#FF7A6B','#E8385F')]
sp=[]
for r,(c0,c1) in enumerate(rows):
    y=14-r*2.2
    for i,h in enumerate((3,5,4,2)):
        x=round(3.9+i*3.15,2)
        sp.append((rect(x,y,2.75,1.75,.5),L(3,3,17,17,(0,'#C9D6FF',.16),(1,'#C9D6FF',.07)))) if r>=h else sp.append((rect(x,y,2.75,1.75,.5),L(x,y,x+2.75,y+1.75,c0,c1)))
icon('visualiser',screen('#1FB573',.35)+sp)
# --- hypnotic: spirograph of ring petals
def petal(rx,ry,a,w):
    q=math.radians(a);d=''
    for u,v in((rx,ry),(rx-w,ry-w)):
        x,y=u*math.cos(q),u*math.sin(q)
        d+=f'M{10+x:.3f} {10+y:.3f}A{u} {v} {a} 1 1 {10-x:.3f} {10-y:.3f}A{u} {v} {a} 1 1 {10+x:.3f} {10+y:.3f}Z'
    return d
N=8;HY=R(10,10,6.9,(.3,'#FFE88A'),(.48,'#FFA04A'),(.68,'#F4528C'),(.86,'#A66BFF'),(1,'#4CC2FF'))
icon('visualiser_spirograph',screen('#8A2B8F',.6)+[(petal(6.85,3.3,i*180/N,.5),HY) for i in range(N)]+[(circ(10,10,5),R(10,10,5,(0,'#FFFDF0',1),(.3,'#FFEFA0',1),(.6,'#FFC04A',.95),(.72,'#FF9A4A',.35),(1,'#FF9A4A',0)))])
# --- metadata manager: document (sky to indigo) + Microsoft's pencil unchanged
doc='M10 2H5.5C4.67157 2 4 2.67157 4 3.5V16.5C4 17.3284 4.67157 18 5.5 18H11.0708L16 13.4229V8L12 6L10 2Z'
fold='M10 6.5V2L16 8H11.5C10.67 8 10 7.33 10 6.5Z'
pen=paths('fluent/edit.svg');pg=open('fluent/edit.svg').read()
P=paths('fluent/clipboard.svg')[7:11]
lead='M11.86 18.782L11.1047 18.9706C10.4541 19.1335 9.86466 18.5434 10.0273 17.892L10.216 17.137C10.5 17.95 11.07 18.5 11.86 18.782Z'
icon('metadata_manager',[(doc,R(4,2,17.5,'#86E6FF','#3FA0F7','#3D52D5')),(doc,soft(12.8,6.4,1.6,5.6,'#2B45B8',.26)),(doc,soft(14.6,14.5,2,6.2,'#26309A',.36)),
  (fold,L(12.6,4.6,10.6,8,'#F2FDFF','#A9DBFF')),
  (rect(5.7,9.1,1.3,1.3,.65),L(5,9,8,16,'#FFFFFF','#CDEBFF')),(rect(5.7,11.7,1.3,1.3,.65),L(5,9,8,16,'#FFFFFF','#CDEBFF')),(rect(5.7,14.3,1.3,1.3,.65),L(5,9,8,16,'#FFFFFF','#CDEBFF')),
  (rect(7.8,9.1,5.6,1.3,.65),L(7,9,13,14,'#FFFFFF','#CDEBFF')),(rect(7.8,11.7,3.6,1.3,.65),L(7,9,13,14,'#FFFFFF','#CDEBFF')),(rect(7.8,14.3,1.9,1.3,.65),L(7,9,13,14,'#FFFFFF','#CDEBFF')),
  (P[0],L(13,12.8,16,16.6,'#FFB648','#FB5937')),(P[1],L(9.5,16.5,12.3,19.4,(.2,'#FFE0AE'),(1,'#FF921F'))),(lead,L(10.2,17.4,11.4,18.9,'#6A5A8C','#2E2650')),(P[2],L(18.2,10.6,15.8,13,'#F99BCB','#DD3CE2')),(P[3],L(16.8,13.4,14.6,12.4,'#FF921F','#FFE994'))],'2.4 1.95 17.4 17.4')
# --- github: official mark on slate, green branch badge
g=paths('fluent/github.svg')[0];br=paths('shapes/branch.svg')[0]
G=('#7BE38B','#22B573','#0B7A5A');bx,by,r=14.1,14.1,3.9
badge=lambda:[(circ(bx,by,r),R(bx-r*.75,by-r*.8,r*2.1,*G)),(circ(bx,by,r),L(bx,by,bx+1,by+r,(0,'#0B6E78',0),(1,'#0B6E78',.5)))]
sc=.652;ox=2-.5*sc;oy=2-1*sc
icon('github',[(circ(9.5,9.45,7.2),L(9,3,10,17,'#FFFFFF','#DCE4F2')),(T(g,sc,round(ox,3),round(oy,3)),R(3,2,27,'#93A1B5','#4A566B','#232A3D')),
  (circ(9.5,9.5,7.48),soft(bx,by+.1,3.8,6.4,'#3A4878',.3))]+badge()+[(T(br,.31,round(bx-.31*9.44,3),round(by-3.1,3)),L(12,12,16,17,'#FFFFFF','#D5F8DF'))])
# --- device support: iPod classic, drawn from its measurements in mm (body 5 mm wider than life), + sync badge
sy=paths('fluent/people_sync.svg')[6]
def ipod(name,W=67,H=103.5,corner=12,scr=(8.7,8.7,49.6,36.5),wheel=(73.5,21,7.8),x=2,y=2,h=16,bx=14.6,by=14.6,r=3.4):
    k=h/H;f=lambda v:round(v,3);w=W*k;cx=f(x+w/2);bd=rect(f(x),y,f(w),h,f(corner*k))
    sx,sy_,sw,sh=[v*k for v in scr];wy,wr,hub=f(y+wheel[0]*k),f(wheel[1]*k),f(wheel[2]*k);q=r*.215
    icon(name,[(bd,R(f(x+.4),2,17,'#B9D0E6','#6F8BA8','#3B4C6B')),(bd,soft(bx,by+.1,f(r-.1),f(r+2.8),'#22304F',.34)),
      (rect(f(x+sx),f(y+sy_),f(sw),f(sh),.8),R(f(x+sx),f(y+sy_),f(sw*1.25),'#6FE3FF','#2E9BF0','#2B55CF')),
      (circ(cx,f(wy+.12),f(wr+.8)),soft(cx,f(wy+.12),f(wr-.1),f(wr+.8),'#22304F',.22)),(ring(wr,hub,cx,wy),L(f(cx-2),f(wy-2.4),f(cx+1.6),f(wy+2.7),'#FFFFFF','#CBD9E8')),
      (circ(bx,by,r),R(f(bx-r*.75),f(by-r*.8),f(r*2.1),*G)),(circ(bx,by,r),L(bx,by,bx+1,f(by+r),(0,'#0B6E78',0),(1,'#0B6E78',.5))),
      (place(sy,q,bx-14.5*q,by-14.5*q),L(12,12,16,17,'#FFFFFF','#D5F8DF'))])
ipod('device_support')
