"""Small helpers for writing layered colour icons on Fluent's 20-unit grid.

A paint is a colour string or one of:
  L(x1,y1,x2,y2, *stops)  linear      R(x,y,r, *stops)  radial
  glow(x,y,r,colour,a)    light that fades out
  shade(x,y,r,colour,a,k) shadow: solid to fraction k of r, then fades out
Stops are colours (evenly spaced) or (offset, colour[, opacity]).

icon(name, [(shape, paint), ...], box) writes one file, first layer at the back.
A shape is path data starting with M, or circ(), rect() markup.
Set SHAPES, ART and OUT before use.
"""
import os,re,math
SHAPES,ART,OUT='shapes','fluent','out'
J=''.join
def paths(file): return re.findall(r'<path[^>]*? d="([^"]*)"',open(file,encoding='utf-8').read())
def sub(n):
    """Subpaths of a filled icon, so that each part can have its own paint. Holes are subpaths too: join them to their part."""
    d=paths(f'{SHAPES}/{n}.svg'); assert len(d)==1,f'{n} has {len(d)} paths: use paths()'
    return re.findall(r'M[^M]*',d[0])
def write(name,text):
    os.makedirs(OUT,exist_ok=True)
    open(f'{OUT}/{name}.svg','w',encoding='utf-8',newline='\n').write(text)
def st(stops):
    o=''
    for i,s in enumerate(stops):
        off,c=s[0],s[1]; a=s[2] if len(s)>2 else 1
        o+=f'<stop offset="{off}" stop-color="{c}"'+(f' stop-opacity="{a}"' if a!=1 else '')+'/>'
    return o
# paints
def L(x1,y1,x2,y2,*s): return ('L',(x1,y1,x2,y2),s if isinstance(s[0],tuple) else tuple((round(i/(len(s)-1),3),c) for i,c in enumerate(s)))
def R(x,y,r,*s): return ('R',(x,y,r),s if isinstance(s[0],tuple) else tuple((round(i/(len(s)-1),3),c) for i,c in enumerate(s)))
def glow(x,y,r,c,a=.6): return R(x,y,r,(0,c,a),(1,c,0))
def shade(x,y,r,c,a=.5,k=.4): return R(x,y,r,(k,c,a),(1,c,0))
def icon(name,parts,box='2 2 16 16'):
    body=defs='';k=0
    for shape,p in parts:
        if isinstance(p,str): fill=p
        else:
            i=f'{name}_g{k}';k+=1;fill=f'url(#{i})';t,g,s=p
            if t=='L': defs+=f'<linearGradient id="{i}" x1="{g[0]}" y1="{g[1]}" x2="{g[2]}" y2="{g[3]}" gradientUnits="userSpaceOnUse">{st(s)}</linearGradient>'
            else: defs+=f'<radialGradient id="{i}" cx="{g[0]}" cy="{g[1]}" r="{g[2]}" gradientUnits="userSpaceOnUse">{st(s)}</radialGradient>'
        body+=(f'<path fill-rule="evenodd" d="{shape}" fill="{fill}"/>' if shape[0]=='M' else shape.replace('/>',f' fill="{fill}"/>'))
    write(name,f'<svg width="20" height="20" viewBox="{box}" fill="none" xmlns="http://www.w3.org/2000/svg">{body}<defs>{defs}</defs></svg>\n')
def original(name,src,box='2 2 16 16'):
    """Microsoft's artwork as it is, cropped to the size of the outline icons."""
    t=open(f'{ART}/{src}.svg',encoding='utf-8').read(); assert 'viewBox="0 0 20 20"' in t
    write(name,t.replace('viewBox="0 0 20 20"',f'viewBox="{box}"'))
circ=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}"/>'
rect=lambda x,y,w,h,r:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
ring=lambda r,h,x=10,y=10:f'M{x} {y-r}a{r} {r} 0 1 0 0 {2*r}a{r} {r} 0 1 0 0 {-2*r}ZM{x} {y-h}a{h} {h} 0 1 1 0 {2*h}a{h} {h} 0 1 1 0 {-2*h}Z'
def place(d,k,dx,dy):
    """Scale by k, then move. Absolute M L H V C Z only, as in Fluent's paths."""
    out=[]
    for cmd,args in re.findall(r'([MLHVCZ])([^MLHVCZ]*)',d):
        v=[float(x) for x in re.findall(r'-?[\d.]+',args)]
        v=[v[0]*k+dx] if cmd=='H' else [v[0]*k+dy] if cmd=='V' else [a*k+(dy if i%2 else dx) for i,a in enumerate(v)]
        out.append(cmd+' '.join(f'{a:.3f}' for a in v))
    return J(out)
def wedge(mid,half,R0=8,r0=1.7):
    pt=lambda q,rr:(10+rr*math.cos(math.radians(q)),10+rr*math.sin(math.radians(q)))
    (x1,y1),(x2,y2),(x3,y3),(x4,y4)=pt(mid-half,R0),pt(mid+half,R0),pt(mid+half,r0),pt(mid-half,r0)
    return f'M{x1:.3f} {y1:.3f}A{R0} {R0} 0 0 1 {x2:.3f} {y2:.3f}L{x3:.3f} {y3:.3f}A{r0} {r0} 0 0 0 {x4:.3f} {y4:.3f}Z'
# soft light across a disc: wide wedge, brightest along its middle
def sheen(mid,half,c,a):
    q=math.radians(mid+90);w=8*math.sin(math.radians(half))*.8;m=math.radians(mid)
    x,y=10+4*math.cos(m),10+4*math.sin(m)
    return (wedge(mid,half),L(*(round(v,2) for v in (x-w*math.cos(q),y-w*math.sin(q),x+w*math.cos(q),y+w*math.sin(q))),(0,c,0),(.5,c,a),(1,c,0)))

