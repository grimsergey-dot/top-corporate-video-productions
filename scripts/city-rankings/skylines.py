"""City hero illustrations (flat SVG, site palette). python3 skylines.py → ../../assets/city/*.svg"""
import random, os
W,H=1440,360
C=dict(far='#E3DBFF',mid='#CFC4FF',mid2='#B9A9FF',front='#5B3BEB',deep='#2B1078',ink='#1C0A45',win='#F5F2FF',pink='#FFB4C8',sun='#FFC94D')
def rect(x,y,w,h,f,extra=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}"{extra}/>'
def poly(pts,f): return '<polygon points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+f'" fill="{f}"/>'
def path(d,f,extra=''): return f'<path d="{d}" fill="{f}"{extra}/>'
def windows(x,y,w,h,color,cols=None,rows=None,op=.55,seed=0):
    r=random.Random(seed); out=[]; cols=cols or max(2,int(w//9)); rows=rows or max(2,int(h//12))
    cw=w/cols; rh=h/rows
    for i in range(cols):
        for j in range(rows):
            if r.random()<.62: out.append(rect(x+i*cw+cw*.28,y+j*rh+rh*.3,cw*.44,rh*.42,color,f' opacity="{op}"'))
    return ''.join(out)
def generic(seed,y0,color,hmin,hmax,wmin,wmax,x0=0,x1=W,win=None,skip=()):
    r=random.Random(seed); x=x0; out=[]
    while x<x1:
        w=r.uniform(wmin,wmax); h=r.uniform(hmin,hmax)
        if not any(a<=x<=b for a,b in skip):
            out.append(rect(x,y0-h,w,h+2,color))
            if r.random()<.3: out.append(rect(x+w*.3,y0-h-r.uniform(6,18),w*.4,r.uniform(6,18),color))
            if win: out.append(windows(x+3,y0-h+8,w-6,h-14,win,op=.35,seed=int(x)))
        x+=w+r.uniform(0,6)
    return ''.join(out)
def trees(seed,y0,color,n,x0=0,x1=W,rmin=10,rmax=22):
    r=random.Random(seed); return ''.join(f'<circle cx="{r.uniform(x0,x1):.1f}" cy="{y0-r.uniform(4,10):.1f}" r="{r.uniform(rmin,rmax):.1f}" fill="{color}"/>' for _ in range(n))
def wrap(body,sun=(1180,120,46)):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice" aria-hidden="true">'
            f'<circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2]}" fill="{C["sun"]}" opacity=".85"/>'+body+'</svg>')

def dc():
    b=[]; G=330
    b.append(generic(1,G,C['far'],40,110,30,70))
    b.append(generic(2,G,C['mid'],30,80,26,60,win=C['win']))
    # Washington Monument
    mx=960; b.append(poly([(mx-13,G),(mx-8,62),(mx,40),(mx+8,62),(mx+13,G)],C['mid2']))
    # Capitol
    cx=520; base=G
    b.append(rect(cx-230,base-46,460,46,C['front']))
    b.append(rect(cx-150,base-70,300,26,C['front']))
    b.append(''.join(rect(cx-140+i*14,base-66,5,22,C['win'],' opacity=".5"') for i in range(21)))
    b.append(rect(cx-60,base-104,120,36,C['front']))
    b.append(''.join(rect(cx-54+i*10,base-100,4,30,C['win'],' opacity=".5"') for i in range(12)))
    b.append(path(f'M{cx-62},{base-104} Q{cx-62},{base-190} {cx},{base-196} Q{cx+62},{base-190} {cx+62},{base-104} Z',C['front']))
    b.append(rect(cx-10,base-222,20,28,C['front'])); b.append(poly([(cx-12,base-222),(cx,base-236),(cx+12,base-222)],C['front']))
    b.append(rect(cx-2,base-250,4,16,C['deep']))
    b.append(''.join(rect(cx-230+i*40,base-30,6,30,C['win'],' opacity=".35"') for i in range(12)))
    # Lincoln Memorial
    lx=1210; b.append(rect(lx-90,G-58,180,58,C['front'])); b.append(rect(lx-100,G-66,200,10,C['front']))
    b.append(''.join(rect(lx-80+i*14,G-54,6,50,C['win'],' opacity=".5"') for i in range(12)))
    # cherry trees + ground
    b.append(trees(3,G+2,C['pink'],22,0,W,12,24))
    b.append(trees(4,G+2,C['mid2'],10,0,W,10,18))
    b.append(rect(0,G,W,H-G,C['deep']))
    b.append(path(f'M0,{G+10} C 300,{G+0} 600,{G+22} 900,{G+12} S 1300,{G+4} {W},{G+14} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1300,96,40))

def chicago():
    b=[]; G=300
    b.append(generic(11,G,C['far'],70,190,26,64))
    b.append(generic(12,G,C['mid'],60,150,24,56,win=C['win'],skip=((330,520),(820,940))))
    # Willis Tower
    wx=420
    for dx,h,w in [(-36,180,24),(-12,250,24),(12,215,24),(-36,120,72)]:
        b.append(rect(wx+dx,G-h,w,h,C['front']))
    for dx,h,w in [(-36,180,24),(-12,250,24),(12,215,24)]:
        b.append(windows(wx+dx+2,G-h+8,w-4,h-14,C['win'],cols=3,rows=int(h/9),op=.35,seed=int(h)))
    b.append(rect(wx-4,G-250,26,20,C['front'])); b.append(rect(wx-2,G-290,3,40,C['deep'])); b.append(rect(wx+14,G-282,3,32,C['deep']))
    # John Hancock
    hx=880; b.append(poly([(hx-38,G),(hx-24,G-228),(hx+24,G-228),(hx+38,G)],C['front']))
    for k in range(5):
        y1=G-k*45; y2=G-(k+1)*45; xa=38-k*2.8; xb=38-(k+1)*2.8
        b.append(f'<path d="M{hx-xa:.1f},{y1} L{hx+xb:.1f},{y2} M{hx+xa:.1f},{y1} L{hx-xb:.1f},{y2}" stroke="{C["win"]}" stroke-width="2" opacity=".55"/>')
    b.append(rect(hx-14,G-268,3,40,C['deep'])); b.append(rect(hx+11,G-268,3,40,C['deep']))
    # Marina City
    for mx in (640,680):
        b.append(rect(mx-14,G-150,28,150,C['mid2']))
        b.append(''.join(f'<ellipse cx="{mx}" cy="{G-150+i*9}" rx="17" ry="3.2" fill="{C["mid2"]}"/>' for i in range(14)))
        b.append(path(f'M{mx-14},{G-150} Q{mx},{G-166} {mx+14},{G-150} Z',C['mid2']))
    # L train track + river
    b.append(rect(0,G,W,H-G,C['deep']))
    b.append(rect(0,G-28,W,6,C['ink'])); b.append(''.join(rect(x,G-22,4,22,C['ink']) for x in range(20,W,70)))
    b.append(''.join(rect(1040+i*44,G-46,40,18,C['front'],' rx="3"') for i in range(5)))
    b.append(path(f'M0,{G+18} C 360,{G+8} 720,{G+30} 1080,{G+16} S {W-60},{G+10} {W},{G+18} L{W},{H} L0,{H} Z','#3F2A9A'))
    b.append(''.join(f'<path d="M{x},{G+40} q20,-6 40,0" stroke="{C["mid2"]}" stroke-width="2" fill="none" opacity=".5"/>' for x in range(30,W,120)))
    return wrap(''.join(b),(1220,90,44))

def nyc():
    b=[]; G=290
    b.append(generic(21,G,C['far'],80,200,24,60))
    b.append(generic(22,G,C['mid'],70,170,22,54,win=C['win'],skip=((300,420),(560,660),(860,960))))
    # Empire State
    ex=360
    for w,h in [(90,140),(70,190),(52,230),(34,258)]:
        b.append(rect(ex-w/2,G-h,w,h,C['front']))
    b.append(windows(ex-24,G-226,48,220,C['win'],cols=6,rows=26,op=.35,seed=7))
    b.append(rect(ex-6,G-282,12,26,C['front'])); b.append(rect(ex-1.5,G-318,3,38,C['deep']))
    # Chrysler
    cx=610
    b.append(rect(cx-34,G-170,68,170,C['front'])); b.append(rect(cx-24,G-206,48,40,C['front']))
    for i,r_ in enumerate([22,17,12,7]):
        b.append(path(f'M{cx-r_},{G-206-i*14} Q{cx},{G-206-i*14-26} {cx+r_},{G-206-i*14} Z',C['front']))
        b.append(''.join(f'<path d="M{cx-r_+k*r_/2.5:.1f},{G-206-i*14} l3,-6 l3,6" fill="{C["win"]}" opacity=".5"/>' for k in range(5)))
    b.append(poly([(cx-3,G-262),(cx,G-310),(cx+3,G-262)],C['deep']))
    # One WTC
    wx=910; b.append(poly([(wx-34,G),(wx-34,G-40),(wx-14,G-268),(wx+14,G-268),(wx+34,G-40),(wx+34,G)],C['mid2']))
    b.append(rect(wx-1.5,G-318,3,52,C['deep']))
    b.append(f'<path d="M{wx-34},{G-40} L{wx+14},{G-268} M{wx+34},{G-40} L{wx-14},{G-268}" stroke="{C["win"]}" stroke-width="2" opacity=".5"/>')
    # water
    b.append(rect(0,G,W,H-G,'#3F2A9A'))
    b.append(''.join(f'<path d="M{x},{G+28+((x//90)%3)*12} q22,-7 44,0" stroke="{C["mid2"]}" stroke-width="2" fill="none" opacity=".5"/>' for x in range(20,W,90)))
    # Brooklyn Bridge (front, right)
    by=G+20; t1,t2=1080,1340
    b.append(rect(980,by-6,W-980,8,C['ink']))
    for tx in (t1,t2):
        b.append(rect(tx-20,by-150,40,150,C['ink']))
        b.append(path(f'M{tx-13},{by-40} L{tx-13},{by-120} Q{tx-7},{by-134} {tx-2},{by-120} L{tx-2},{by-40} Z',C['mid2']))
        b.append(path(f'M{tx+2},{by-40} L{tx+2},{by-120} Q{tx+7},{by-134} {tx+13},{by-120} L{tx+13},{by-40} Z',C['mid2']))
    b.append(f'<path d="M980,{by-80} Q{(980+t1)/2},{by-10} {t1},{by-140} Q{(t1+t2)/2},{by-20} {t2},{by-140} Q{(t2+W)/2},{by-10} {W},{by-70}" stroke="{C["ink"]}" stroke-width="2.4" fill="none"/>')
    b.append(''.join(f'<line x1="{x}" y1="{by-6}" x2="{x}" y2="{by-30-abs(((x-t1)%(t2-t1))-(t2-t1)/2)/2.4:.1f}" stroke="{C["ink"]}" stroke-width="1" opacity=".6"/>' for x in range(t1+16,t2-16,16)))
    return wrap(''.join(b),(1180,84,42))

os.makedirs('../../assets/city',exist_ok=True)
for n,f in [('washington-dc',dc),('chicago',chicago),('new-york',nyc)]:
    open(f'../../assets/city/{n}.svg','w').write(f())
print('ok')
