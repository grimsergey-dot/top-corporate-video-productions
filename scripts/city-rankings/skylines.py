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

def waves(y,color,step=100,op=.5,n=3,gap=13):
    return ''.join(f'<path d="M{x},{y+((x//step)%n)*gap} q22,-7 44,0" stroke="{color}" stroke-width="2" fill="none" opacity="{op}"/>' for x in range(20,W,step))

def sf():
    b=[]; G=296
    # hills
    b.append(path(f'M0,{G} L0,206 C120,150 240,176 350,214 S 560,250 700,212 S 980,150 1120,190 S 1340,230 {W},182 L{W},{G} Z',C['far']))
    b.append(generic(31,G,C['far'],80,170,24,54,x0=600,x1=1440))
    b.append(generic(32,G,C['mid'],55,140,22,50,x0=600,x1=1440,win=C['win'],skip=((760,880),(990,1080),(1170,1400))))
    # Salesforce Tower
    sx=1035
    b.append(path(f'M{sx-31},{G} L{sx-31},{G-196} Q{sx-29},{G-262} {sx-14},{G-266} L{sx+14},{G-266} Q{sx+29},{G-262} {sx+31},{G-196} L{sx+31},{G} Z',C['mid2']))
    b.append(windows(sx-26,G-214,52,208,C['win'],cols=7,rows=24,op=.45,seed=5))
    b.append(''.join(rect(sx-20,G-254+i*9,40,3,C['win'],' opacity=".5"') for i in range(4)))
    # Transamerica Pyramid
    tx=820
    b.append(poly([(tx-46,G),(tx-3,G-268),(tx+3,G-268),(tx+46,G)],C['front']))
    b.append(poly([(tx-23,G-96),(tx-30,G-96),(tx-13,G-196),(tx-8,G-196)],C['deep'])); b.append(poly([(tx+23,G-96),(tx+30,G-96),(tx+13,G-196),(tx+8,G-196)],C['deep']))
    for i in range(17):
        y=G-12-i*11; hw=46-(G-y)*43/268-6
        b.append(''.join(rect(tx-hw+j*9,y-5,5,5,C['win'],' opacity=".45"') for j in range(int(hw*2//9))))
    b.append(rect(tx-1.2,G-290,2.4,26,C['deep']))
    # hill with Coit Tower
    b.append(path(f'M1140,{G} Q1200,{G-74} 1285,{G-78} T1440,{G-20} L1440,{G} Z',C['mid2']))
    b.append(trees(33,G-62,C['mid2'],14,1200,1360,10,18))
    cx=1282
    b.append(rect(cx-13,G-166,26,96,C['front'])); b.append(rect(cx-16,G-174,32,12,C['front']))
    b.append(''.join(rect(cx-10+i*8,G-160,4,14,C['win'],' opacity=".6"') for i in range(3)))
    b.append(rect(cx-11,G-184,22,11,C['front'])); b.append(''.join(rect(cx-9+i*7,G-100+0,2,28,C['win'],' opacity=".25"') for i in range(3)))
    # Painted Ladies row
    for i,x in enumerate(range(1120,1440,52)):
        col=[C['front'],C['pink'],C['mid'],C['front'],C['pink'],C['mid2'],C['front']][i%7]
        b.append(rect(x,G-44,46,60,col)); b.append(poly([(x-2,G-44),(x+23,G-72),(x+48,G-44)],col))
        w=C['win']; b.append(rect(x+18,G-58,10,9,w,' opacity=".8"'))
        b.append(''.join(rect(x+6+k*13,G-36,8,14,w,' opacity=".8"') for k in range(3))); b.append(rect(x+7,G-14,20,14,w,' opacity=".6"')); b.append(rect(x+32,G-14,8,18,C['ink'],' opacity=".6"'))
    # bay
    b.append(rect(0,G,W,H-G,'#3F2A9A'))
    b.append(waves(G+24,C['mid2']))
    # Golden Gate Bridge (front, left)
    by=G-14; t1,t2=170,520; top=86
    b.append(f'<path d="M0,{by-70} Q{t1*0.55:.0f},{by-20} {t1},{top} Q{(t1+t2)/2:.0f},{2*(by-10)-top:.0f} {t2},{top} Q{t2+80},{by-20} {t2+190},{by-4}" stroke="{C["ink"]}" stroke-width="4" fill="none"/>')
    def cable(x):
        if t1<=x<=t2:
            t=(x-t1)/(t2-t1); return top*(1-t)**2+2*t*(1-t)*(2*(by-10)-top)+top*t*t
        return None
    b.append(''.join(f'<line x1="{x}" y1="{cable(x):.1f}" x2="{x}" y2="{by}" stroke="{C["ink"]}" stroke-width="1.3" opacity=".65"/>' for x in range(t1+18,t2-8,16)))
    b.append(rect(0,by,t2+190,10,C['front'])); b.append(rect(0,by+10,t2+190,4,C['ink']))
    b.append(path(f'M640,{G+3} Q690,{by-16} 730,{by-12} T800,{G+3} Z',C['mid2'])); b.append(trees(34,by+4,C['mid2'],6,690,770,8,13))
    for tx_ in (t1,t2):
        for dx in (-17,9): b.append(rect(tx_+dx,top-6,8,G+18-top,C['front']))
        for y in (top+2,top+46,top+92,top+140): b.append(rect(tx_-17,y,34,10,C['front']))
        b.append(rect(tx_-26,G+8,52,14,C['ink']))
    b.append(path(f'M0,{H-18} C 240,{H-34} 480,{H-8} 760,{H-22} S 1200,{H-30} {W},{H-14} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(650,92,44))

def boston():
    b=[]; G=292
    b.append(generic(41,G,C['far'],60,160,26,60))
    b.append(generic(42,G,C['mid'],50,128,24,54,win=C['win'],skip=((250,470),(560,700),(800,960))))
    # Prudential Tower
    px=330; b.append(rect(px-31,G-210,62,210,C['front'])); b.append(windows(px-27,G-196,54,190,C['win'],cols=8,rows=24,op=.35,seed=9))
    b.append(rect(px-31,G-206,62,5,C['deep'])); b.append(rect(px-20,G-222,40,12,C['front'])); b.append(rect(px-1.5,G-262,3,42,C['deep']))
    # Hancock tower (slim glass slab)
    hx=430; b.append(poly([(hx-23,G),(hx-23,G-236),(hx+25,G-246),(hx+25,G)],C['mid2']))
    b.append(poly([(hx+25,G),(hx+25,G-246),(hx+35,G-240),(hx+35,G)],C['front']))
    b.append(''.join(f'<path d="M{hx-23},{G-14-i*15} L{hx+25},{G-14-i*15.6:.1f}" stroke="{C["win"]}" stroke-width="1.6" opacity=".5"/>' for i in range(15)))
    # State House with the golden dome on Beacon Hill
    sx=640; b.append(path(f'M500,{G} Q560,{G-26} 640,{G-26} T780,{G} Z',C['mid2']))
    b.append(rect(sx-92,G-66,184,50,C['front'])); b.append(rect(sx-40,G-84,80,20,C['front'])); b.append(poly([(sx-44,G-84),(sx,G-102),(sx+44,G-84)],C['front']))
    b.append(''.join(rect(sx-36+i*10.4,G-80,4,38,C['win'],' opacity=".7"') for i in range(8)))
    b.append(''.join(rect(sx+d+i*11,G-56,6,12,C['win'],' opacity=".5"') for d in (-86,46) for i in range(4)))
    b.append(rect(sx-27,G-108,54,12,C['front'])); b.append(path(f'M{sx-27},{G-108} Q{sx-27},{G-146} {sx},{G-148} Q{sx+27},{G-146} {sx+27},{G-108} Z',C['sun']))
    b.append(rect(sx-5,G-160,10,14,C['front'])); b.append(poly([(sx-5,G-160),(sx,G-176),(sx+5,G-160)],C['sun']))
    # Custom House Tower
    cx=880; b.append(rect(cx-26,G-178,52,178,C['front'])); b.append(windows(cx-22,G-150,44,146,C['win'],cols=5,rows=15,op=.4,seed=3))
    b.append(f'<circle cx="{cx}" cy="{G-164}" r="9" fill="{C["win"]}"/><path d="M{cx},{G-164} v-6 M{cx},{G-164} h4" stroke="{C["ink"]}" stroke-width="1.6"/>')
    b.append(rect(cx-22,G-190,44,14,C['front'])); b.append(poly([(cx-22,G-190),(cx,G-244),(cx+22,G-190)],C['deep'])); b.append(rect(cx-1.2,G-258,2.4,16,C['deep']))
    b.append(rect(cx-44,G-44,88,44,C['front'])); b.append(''.join(rect(cx-38+i*13,G-38,5,34,C['win'],' opacity=".5"') for i in range(6)))
    # riverside trees, river
    b.append(trees(43,G+2,C['mid2'],18,0,980,9,17)); b.append(trees(44,G+2,C['pink'],7,0,960,8,14))
    b.append(rect(0,G,W,H-G,'#3F2A9A')); b.append(waves(G+26,C['mid2']))
    # Zakim Bridge (front, right)
    by=G-6; t1,t2=1090,1330
    b.append(rect(960,by,W-960,9,C['ink']))
    for t in (t1,t2):
        for d in range(1,10):
            b.append(f'<path d="M{t},{by-150+d*8} L{t-d*13},{by} M{t},{by-150+d*8} L{t+d*13},{by}" stroke="{C["front"]}" stroke-width="1.4" opacity=".75" fill="none"/>')
        b.append(poly([(t-24,G+22),(t-15,G+22),(t-2,by-100),(t-2,by-112),(t-5,by-112)],C['ink'])); b.append(poly([(t+24,G+22),(t+15,G+22),(t+2,by-100),(t+2,by-112),(t+5,by-112)],C['ink']))
        b.append(rect(t-5,by-168,10,66,C['ink'])); b.append(poly([(t-5,by-168),(t,by-190),(t+5,by-168)],C['ink']))
    # sailboats
    for x,y,k in ((180,G+34,1.0),(540,G+44,1.2),(770,G+30,.9)):
        b.append(poly([(x,y-38*k),(x,y-4),(x+20*k,y-4)],C['win'])); b.append(poly([(x-3,y-32*k),(x-3,y-4),(x-15*k,y-4)],C['pink'])); b.append(path(f'M{x-18*k:.1f},{y-1} h{42*k:.1f} l{-7*k:.1f},{8*k:.1f} h{-28*k:.1f} Z',C['ink']))
    return wrap(''.join(b),(1210,84,42))

def atlanta():
    b=[]; G=312
    b.append(generic(51,G,C['far'],70,180,28,62))
    b.append(generic(52,G,C['mid'],50,140,26,56,win=C['win'],skip=((240,480),(590,760),(860,1010),(1080,1330))))
    # Bank of America Plaza: shaft, stepped crown, open gold spire
    bx=670; b.append(rect(bx-37,G-206,74,206,C['front'])); b.append(windows(bx-33,G-198,66,192,C['win'],cols=8,rows=22,op=.4,seed=4))
    for i,(w,h) in enumerate([(62,8),(50,8)]): b.append(rect(bx-w/2,G-214-i*8,w,h+1,C['front']))
    b.append(poly([(bx-24,G-222),(bx,G-282),(bx+24,G-222)],C['sun']))
    b.append(''.join(f'<path d="M{bx-24+i*5.4:.1f},{G-222-i*13.5:.1f} h{48-i*10.8:.1f}" stroke="{C["front"]}" stroke-width="2"/>' for i in range(1,4)))
    b.append(rect(bx-1.3,G-304,2.6,24,C['deep']))
    # Westin Peachtree Plaza: cylinder with a restaurant on top
    wx=410; b.append(rect(wx-27,G-212,54,212,C['mid2'])); b.append(f'<ellipse cx="{wx}" cy="{G-212}" rx="27" ry="6" fill="{C["mid2"]}"/>')
    b.append(''.join(rect(wx-25+i*7.4,G-198,3.4,192,C['win'],' opacity=".4"') for i in range(7)))
    b.append(rect(wx-31,G-222,62,12,C['front'],' rx="5"')); b.append(rect(wx-15,G-232,30,10,C['front'])); b.append(rect(wx-1.2,G-254,2.4,24,C['deep']))
    b.append(rect(wx+27,G-196,9,196,C['front']))
    # One Atlantic Center style tower: pitched copper roof
    ax=930; b.append(rect(ax-31,G-176,62,176,C['front'])); b.append(windows(ax-27,G-168,54,162,C['win'],cols=6,rows=18,op=.4,seed=12))
    b.append(poly([(ax-31,G-176),(ax-18,G-198),(ax+18,G-198),(ax+31,G-176)],C['front'])); b.append(poly([(ax-18,G-198),(ax,G-240),(ax+18,G-198)],C['pink'])); b.append(rect(ax-1.2,G-258,2.4,20,C['deep']))
    # Ferris wheel
    import math as m
    fx,fy,r=250,G-86,70
    b.append(poly([(fx-40,G+4),(fx-33,G+4),(fx+3,fy),(fx-3,fy)],C['ink'])); b.append(poly([(fx+40,G+4),(fx+33,G+4),(fx-3,fy),(fx+3,fy)],C['ink']))
    b.append(f'<circle cx="{fx}" cy="{fy}" r="{r}" fill="none" stroke="{C["front"]}" stroke-width="4"/><circle cx="{fx}" cy="{fy}" r="{r-9}" fill="none" stroke="{C["front"]}" stroke-width="1.5"/>')
    for i in range(16):
        a=i*m.pi/8; x,y=fx+r*m.cos(a),fy+r*m.sin(a)
        b.append(f'<line x1="{fx}" y1="{fy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{C["front"]}" stroke-width="1.4" opacity=".8"/>')
        b.append(rect(x-5,y-2,10,10,[C['win'],C['sun'],C['pink']][i%3],f' rx="3" stroke="{C["front"]}" stroke-width="1.5"'))
    b.append(f'<circle cx="{fx}" cy="{fy}" r="6" fill="{C["ink"]}"/>')
    # stadium with a faceted, petal-like roof
    sx=1205; y0=G-64
    b.append(poly([(sx-122,G),(sx-134,y0+8),(sx-96,y0-22),(sx+96,y0-22),(sx+134,y0+8),(sx+122,G)],C['front']))
    for i in range(8):
        xa=sx-122+i*30.5
        b.append(poly([(xa+2,G),(xa+15,y0-14),(xa+28.5,G)],C['mid2'] if i%2 else C['win'])); 
    b.append(rect(sx-122,G-9,244,9,C['front']))
    b.append(poly([(sx-96,y0-22),(sx-42,y0-42),(sx,y0-30),(sx+42,y0-42),(sx+96,y0-22)],C['deep']))
    # tree canopy and park
    b.append(trees(53,G+4,C['mid2'],34,330,W,11,21)); b.append(trees(54,G+4,C['pink'],12,320,W,10,17)); b.append(trees(55,G+4,C['mid2'],7,0,150,12,20))
    b.append(rect(0,G,W,H-G,C['deep']))
    b.append(path(f'M0,{G+16} C 280,{G+2} 620,{G+26} 900,{G+14} S 1320,{G+6} {W},{G+18} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1110,74,40))

def dallas():
    import math as m
    b=[]; G=312
    b.append(generic(61,G,C['far'],60,170,28,64))
    b.append(generic(62,G,C['mid'],40,130,26,58,win=C['win'],skip=((250,420),(560,720),(820,980),(1040,1420))))
    # Fountain Place: faceted prism
    fx=880; b.append(poly([(fx-40,G),(fx-40,G-150),(fx-8,G-232),(fx+40,G-168),(fx+40,G)],C['mid2']))
    b.append(poly([(fx-8,G-232),(fx+40,G-168),(fx+40,G),(fx-8,G)],C['front'])); b.append(windows(fx-4,G-160,40,154,C['win'],cols=5,rows=16,op=.35,seed=21))
    # Bank of America Plaza: tall slab with outline lights
    bx=640; b.append(rect(bx-34,G-250,68,250,C['front'])); b.append(windows(bx-30,G-242,60,236,C['win'],cols=7,rows=26,op=.35,seed=22))
    b.append(rect(bx-34,G-250,68,250,'none',f' stroke="{C["sun"]}" stroke-width="2.5"'))
    b.append(rect(bx-22,G-262,44,12,C['front'])); b.append(rect(bx-1.2,G-282,2.4,20,C['deep']))
    # Renaissance-style tower with X bracing
    rx=470; b.append(rect(rx-28,G-196,56,196,C['mid2'])); b.append(poly([(rx-28,G-196),(rx,G-226),(rx+28,G-196)],C['mid2']))
    b.append(''.join(f'<path d="M{rx-28},{G-196+i*48} L{rx+28},{G-148+i*48} M{rx+28},{G-196+i*48} L{rx-28},{G-148+i*48}" stroke="{C["win"]}" stroke-width="1.6" opacity=".55"/>' for i in range(4)))
    # Reunion Tower: shaft and lit geodesic ball
    tx=330; b.append(poly([(tx-14,G),(tx-5,G-210),(tx+5,G-210),(tx+14,G)],C['front'])); b.append(rect(tx-1.5,G-210,3,210,C['deep']))
    b.append(f'<circle cx="{tx}" cy="{G-228}" r="30" fill="{C["front"]}"/>')
    b.append(''.join(f'<circle cx="{tx+r*m.cos(a):.1f}" cy="{G-228+r*m.sin(a):.1f}" r="2.2" fill="{C["sun"]}"/>' for r in (10,20,27) for a in [i*m.pi/(4 if r==10 else 8 if r==20 else 11) for i in range(8 if r==10 else 16 if r==20 else 22)]))
    b.append(rect(tx-1.2,G-272,2.4,16,C['deep']))
    # Margaret Hunt Hill Bridge: white arch with cable fan over the Trinity
    ax,ay=1230,G-6
    b.append(path(f'M{ax-160},{ay} Q {ax},{ay-210} {ax+160},{ay}',"none",f' stroke="{C["win"]}" stroke-width="7"'))
    for i in range(1,16):
        t=i/16; x=(1-t)**2*(ax-160)+2*(1-t)*t*ax+t*t*(ax+160); y=(1-t)**2*ay+2*(1-t)*t*(ay-210)+t*t*ay
        b.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{ax-190+i*23.75:.1f}" y2="{ay+4}" stroke="{C["win"]}" stroke-width="1.3" opacity=".85"/>')
    b.append(rect(ax-210,ay+2,420,8,C['front']))
    b.append(trees(63,G+4,C['mid2'],26,0,1000,11,20)); b.append(trees(64,G+4,C['pink'],9,0,1000,10,16))
    b.append(rect(0,G,W,H-G,C['deep']))
    b.append(path(f'M0,{G+16} C 300,{G+4} 640,{G+24} 960,{G+12} S 1320,{G+6} {W},{G+18} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1060,70,40))

def sandiego():
    import math as m
    b=[]; G=292
    b.append(generic(71,G,C['far'],60,150,26,60,x0=300,x1=1100))
    b.append(generic(72,G,C['mid'],40,120,24,54,x0=300,x1=1100,win=C['win'],skip=((520,600),(700,780),(860,940))))
    # One America Plaza: slender tower with pyramidal crown
    ox=740; b.append(rect(ox-26,G-220,52,220,C['front'])); b.append(windows(ox-22,G-212,44,206,C['win'],cols=5,rows=24,op=.38,seed=73))
    b.append(poly([(ox-26,G-220),(ox,G-262),(ox+26,G-220)],C['front'])); b.append(rect(ox-1.2,G-286,2.4,24,C['deep']))
    # stepped tower and twin towers
    sx=560; b.append(rect(sx-30,G-176,60,176,C['mid2'])); b.append(rect(sx-20,G-200,40,24,C['mid2'])); b.append(windows(sx-26,G-170,52,164,C['win'],cols=6,rows=18,op=.35,seed=74))
    for dx in (880,930):
        b.append(rect(dx-20,G-168,40,168,C['front'])); b.append(windows(dx-16,G-162,32,156,C['win'],cols=4,rows=18,op=.35,seed=dx))
        b.append(poly([(dx-20,G-168),(dx,G-186),(dx+20,G-168)],C['front']))
    # palms along the waterfront
    for i,x in enumerate(range(330,1100,96)):
        h=70+(i*37)%40
        b.append(path(f'M{x},{G} Q{x+6},{G-h/2} {x+2},{G-h}',"none",f' stroke="{C["ink"]}" stroke-width="4"'))
        for a in range(6):
            ang=m.pi*(1.05+a*0.18); b.append(path(f'M{x+2},{G-h} q{14*m.cos(ang):.1f},{-10+6*a%3:.1f} {30*m.cos(ang):.1f},{22*m.sin(ang)+8:.1f}',"none",f' stroke="{C["ink"]}" stroke-width="3"'))
    # bay
    b.append(rect(0,G,W,H-G,'#3F2A9A')); b.append(waves(G+22,C['mid2']))
    # USS Midway-style carrier silhouette at the pier
    cx=1200; b.append(poly([(cx-150,G+2),(cx+170,G+2),(cx+150,G+26),(cx-130,G+26)],C['front'])); b.append(rect(cx-150,G-4,330,8,C['mid2']))
    b.append(rect(cx+60,G-46,26,42,C['front'])); b.append(rect(cx+66,G-62,14,16,C['front'])); b.append(rect(cx+72,G-82,2,20,C['deep']))
    # Coronado Bridge: long curving deck on tall piers
    def deck(x): return G+64-118*m.sin(m.pi*min(1,max(0,(x-0)/360)))
    pts=[(x,deck(x)) for x in range(0,380,10)]
    b.append(path('M'+' L'.join(f'{x},{y:.1f}' for x,y in pts)+' L370,'+f'{deck(370)+9:.1f} '+' '.join(f'L{x},{y+9:.1f}' for x,y in reversed(pts))+' Z',C['front']))
    b.append(''.join(rect(x-4,deck(x)+9,8,H-deck(x)-9,C['mid2']) for x in range(30,360,48)))
    # sailboat
    for bx,sc in ((960,1.0),(1060,0.7)):
        b.append(poly([(bx,G+40),(bx,G+40-70*sc),(bx+34*sc,G+40)],C['win'])); b.append(poly([(bx-20*sc,G+42),(bx+44*sc,G+42),(bx+36*sc,G+52),(bx-12*sc,G+52)],C['front']))
    b.append(path(f'M0,{H-16} C 280,{H-30} 560,{H-8} 860,{H-20} S 1240,{H-28} {W},{H-12} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1180,96,44))

def lasvegas():
    import math as m
    b=[]; G=300
    # desert mountains behind the Strip
    b.append(path(f'M0,{G-40} L120,{G-120} L230,{G-70} L360,{G-150} L520,{G-60} L640,{G-110} L760,{G-50} L900,{G-130} L1040,{G-70} L1180,{G-140} L1320,{G-80} L{W},{G-120} L{W},{G} L0,{G} Z',C['far']))
    b.append(generic(81,G,C['mid'],50,140,30,66,x0=380,x1=1060,win=C['win'],skip=((560,640),(700,800),(880,960))))
    # Strat tower: tall shaft with pod and needle
    sx=230; b.append(poly([(sx-18,G),(sx-7,G-220),(sx+7,G-220),(sx+18,G)],C['front']))
    b.append(poly([(sx-30,G-222),(sx+30,G-222),(sx+22,G-246),(sx-22,G-246)],C['front'])); b.append(rect(sx-26,G-238,52,4,C['sun']))
    b.append(rect(sx-1.6,G-290,3.2,44,C['deep']))
    # pyramid with beam
    px=600; b.append(poly([(px-80,G),(px,G-110),(px+80,G)],C['deep'])); b.append(poly([(px,G-110),(px+80,G),(px+20,G)],C['front']))
    b.append(f'<polygon points="{px-3},{G-112} {px+3},{G-112} {px+10},0 {px-10},0" fill="{C["win"]}" opacity=".45"/>')
    # Eiffel-style tower
    ex=760; b.append(poly([(ex-46,G),(ex-6,G-190),(ex+6,G-190),(ex+46,G),(ex+30,G),(ex,G-70),(ex-30,G)],C['front']))
    b.append(rect(ex-30,G-80,60,6,C['front'])); b.append(rect(ex-16,G-140,32,5,C['front'])); b.append(rect(ex-1.2,G-214,2.4,24,C['deep']))
    # curved resort towers
    for dx,h in ((900,200),(960,176)):
        b.append(path(f'M{dx-26},{G} L{dx-26},{G-h} Q{dx},{G-h-22} {dx+26},{G-h} L{dx+26},{G} Z',C['mid2'])); b.append(windows(dx-22,G-h+6,44,h-10,C['win'],cols=5,rows=20,op=.35,seed=dx))
    # observation wheel
    wx,wy,r=1210,G-120,104
    b.append(f'<circle cx="{wx}" cy="{wy}" r="{r}" fill="none" stroke="{C["front"]}" stroke-width="6"/>')
    b.append(''.join(f'<line x1="{wx}" y1="{wy}" x2="{wx+r*m.cos(i*m.pi/14):.1f}" y2="{wy+r*m.sin(i*m.pi/14):.1f}" stroke="{C["front"]}" stroke-width="1.4" opacity=".7"/>' for i in range(28)))
    b.append(''.join(f'<circle cx="{wx+r*m.cos(i*m.pi/14):.1f}" cy="{wy+r*m.sin(i*m.pi/14):.1f}" r="7" fill="{C["pink"] if i%3 else C["sun"]}"/>' for i in range(28)))
    b.append(poly([(wx-50,G),(wx-4,wy),(wx+4,wy),(wx+50,G)],C['deep']))
    # palms on the boulevard
    for i,x in enumerate(range(330,1100,110)):
        h=56+(i*29)%30
        b.append(path(f'M{x},{G} Q{x+5},{G-h/2} {x+2},{G-h}',"none",f' stroke="{C["ink"]}" stroke-width="4"'))
        for a in range(6):
            ang=m.pi*(1.05+a*0.18); b.append(path(f'M{x+2},{G-h} q{14*m.cos(ang):.1f},{-10+6*a%3:.1f} {28*m.cos(ang):.1f},{20*m.sin(ang)+8:.1f}',"none",f' stroke="{C["ink"]}" stroke-width="3"'))
    b.append(rect(0,G,W,H-G,C['deep']))
    b.append(''.join(rect(x,G+18,40,4,C['sun'],' opacity=".6"') for x in range(20,W,90)))
    b.append(path(f'M0,{G+30} C 300,{G+20} 640,{G+40} 960,{G+28} S 1320,{G+22} {W},{G+34} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1060,70,40))

def tampa():
    import math as m
    b=[]; G=286
    b.append(generic(91,G,C['far'],60,160,28,62,x0=420,x1=1180))
    b.append(generic(92,G,C['mid'],40,120,26,56,x0=420,x1=1180,win=C['win'],skip=((560,640),(700,780),(900,990))))
    # cylindrical tower
    cx=600; b.append(rect(cx-30,G-200,60,200,C['front'])); b.append(path(f'M{cx-30},{G-200} Q{cx},{G-216} {cx+30},{G-200} Z',C['front']))
    b.append(''.join(rect(cx-30,G-190+i*12,60,3,C['win'],' opacity=".35"') for i in range(16)))
    # tall tower with pyramid crown
    tx=740; b.append(rect(tx-28,G-232,56,232,C['mid2'])); b.append(poly([(tx-28,G-232),(tx,G-270),(tx+28,G-232)],C['mid2']))
    b.append(windows(tx-24,G-226,48,220,C['win'],cols=5,rows=24,op=.35,seed=93)); b.append(rect(tx-1.2,G-292,2.4,22,C['deep']))
    # slab tower
    ax=940; b.append(rect(ax-34,G-190,68,190,C['front'])); b.append(windows(ax-30,G-182,60,176,C['win'],cols=7,rows=20,op=.35,seed=94))
    # minarets with onion domes (historic hotel on the river)
    hx=250; b.append(rect(hx-120,G-70,240,70,C['mid2'])); b.append(windows(hx-114,G-62,228,52,C['win'],cols=18,rows=3,op=.4,seed=95))
    for dx,h in ((-100,120),(-40,150),(40,135),(100,110)):
        x=hx+dx; b.append(rect(x-7,G-h,14,h-70,C['mid2']))
        b.append(path(f'M{x-14},{G-h} Q{x-16},{G-h-22} {x},{G-h-34} Q{x+16},{G-h-22} {x+14},{G-h} Z',C['front']))
        b.append(f'<path d="M{x-2},{G-h-34} L{x},{G-h-44} L{x+2},{G-h-34} Z" fill="{C["sun"]}"/>')
    # palms
    for i,x in enumerate(list(range(40,420,74))+list(range(1200,1420,70))):
        h=62+(i*31)%36
        b.append(path(f'M{x},{G} Q{x+6},{G-h/2} {x+2},{G-h}',"none",f' stroke="{C["ink"]}" stroke-width="4"'))
        for a in range(6):
            ang=m.pi*(1.05+a*0.18); b.append(path(f'M{x+2},{G-h} q{14*m.cos(ang):.1f},{-10+6*a%3:.1f} {30*m.cos(ang):.1f},{22*m.sin(ang)+8:.1f}',"none",f' stroke="{C["ink"]}" stroke-width="3"'))
    # river and bay
    b.append(rect(0,G,W,H-G,'#3F2A9A')); b.append(waves(G+20,C['mid2']))
    # pirate-ship silhouette
    sx=1060; b.append(path(f'M{sx-90},{G+30} L{sx+90},{G+30} L{sx+70},{G+52} L{sx-74},{G+52} Z',C['front']))
    for mx,mh in ((sx-40,90),(sx+10,110),(sx+56,80)):
        b.append(rect(mx-1.5,G+30-mh,3,mh,C['deep'])); b.append(poly([(mx-2,G+30-mh+10),(mx-2,G+30-mh/3),(mx+30,G+30-mh/3-6)],C['win']))
    b.append(path(f'M0,{H-14} C 280,{H-28} 560,{H-8} 860,{H-20} S 1240,{H-26} {W},{H-10} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1200,90,44))

def cincinnati():
    import math as m
    b=[]; G=280
    b.append(generic(101,G,C['far'],50,150,28,62,x0=520,x1=1260))
    b.append(generic(102,G,C['mid'],40,120,26,56,x0=520,x1=1260,win=C['win'],skip=((640,720),(820,920),(1000,1080))))
    # Carew-style art-deco tower: stepped setbacks
    cx=680; b.append(rect(cx-40,G-150,80,150,C['mid2'])); b.append(rect(cx-30,G-190,60,40,C['mid2'])); b.append(rect(cx-20,G-215,40,25,C['mid2'])); b.append(rect(cx-10,G-232,20,17,C['mid2']))
    b.append(windows(cx-36,G-144,72,138,C['win'],cols=8,rows=14,op=.35,seed=103))
    # tall tower with an open "tiara" crown
    tx=870; b.append(rect(tx-30,G-236,60,236,C['front'])); b.append(windows(tx-26,G-228,52,222,C['win'],cols=6,rows=24,op=.35,seed=104))
    b.append(path(f'M{tx-34},{G-236} Q{tx-22},{G-300} {tx},{G-276} Q{tx+22},{G-300} {tx+34},{G-236}',"none",f' stroke="{C["front"]}" stroke-width="5"'))
    b.append(path(f'M{tx-20},{G-236} Q{tx-10},{G-280} {tx},{G-262} Q{tx+10},{G-280} {tx+20},{G-236}',"none",f' stroke="{C["front"]}" stroke-width="3"'))
    # slab tower
    sx=1040; b.append(rect(sx-34,G-178,68,178,C['front'])); b.append(windows(sx-30,G-170,60,164,C['win'],cols=7,rows=18,op=.35,seed=105))
    # hills of Kentucky on the left
    b.append(path(f'M0,{G} L0,{G-70} C 120,{G-120} 260,{G-60} 380,{G-96} S 520,{G-40} 560,{G-30} L560,{G} Z',C['far']))
    b.append(trees(106,G+2,C['mid2'],22,0,520,10,18))
    # river
    b.append(rect(0,G,W,H-G,'#3F2A9A')); b.append(waves(G+22,C['mid2']))
    # Roebling-style suspension bridge: two stone towers, cables, deck
    L,R,top,dk=150,560,G-150,G-8
    for x in (L,R):
        b.append(rect(x-18,top,36,dk-top+60,C['mid2'])); b.append(rect(x-24,top-10,48,12,C['mid2']))
        b.append(path(f'M{x-8},{top+30} L{x-8},{top+70} Q{x},{top+56} {x+8},{top+70} L{x+8},{top+30} Z',C['deep']))
    b.append(path(f'M{L},{top} Q{(L+R)/2},{dk-10} {R},{top}',"none",f' stroke="{C["ink"]}" stroke-width="3"'))
    b.append(path(f'M-60,{dk-6} Q{(L-60)/2},{top+40} {L},{top}',"none",f' stroke="{C["ink"]}" stroke-width="3"'))
    b.append(path(f'M{R},{top} Q{R+120},{top+50} {R+190},{dk-6}',"none",f' stroke="{C["ink"]}" stroke-width="3"'))
    for i in range(1,20):
        t=i/20; x=L+(R-L)*t; y=(1-t)**2*top+2*(1-t)*t*(dk-10)+t*t*top
        b.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{dk}" stroke="{C["ink"]}" stroke-width="1" opacity=".6"/>')
    b.append(rect(-20,dk,R+230,8,C['front']))
    b.append(path(f'M0,{H-14} C 280,{H-28} 560,{H-8} 860,{H-20} S 1240,{H-26} {W},{H-10} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1240,86,42))

def houston():
    import math as m
    b=[]; G=300
    b.append(generic(111,G,C['far'],60,170,28,64,x0=260,x1=1200))
    b.append(generic(112,G,C['mid'],40,130,26,58,x0=260,x1=1200,win=C['win'],skip=((420,520),(600,700),(780,900),(980,1080))))
    # gothic stepped-gable tower
    gx=470; b.append(rect(gx-40,G-190,80,190,C['mid2']))
    for k,(w,h) in enumerate(((80,190),(60,226),(40,256))):
        b.append(poly([(gx-w/2,G-h),(gx-w/2+w/6,G-h-20),(gx-w/2+w/3,G-h),(gx,G-h-24),(gx+w/2-w/3,G-h),(gx+w/2-w/6,G-h-20),(gx+w/2,G-h)],C['mid2']))
        if k<2: b.append(rect(gx-w/2+10,G-h-(36 if k==0 else 30),w-20,36 if k==0 else 30,C['mid2']))
    b.append(windows(gx-36,G-184,72,178,C['win'],cols=8,rows=18,op=.35,seed=113))
    # twin trapezoid towers with a gap
    for dx,flip in ((640,1),(700,-1)):
        b.append(poly([(dx-26,G),(dx-26,G-200 if flip>0 else G-176),(dx+26,G-176 if flip>0 else G-200),(dx+26,G)],C['front']))
    b.append(windows(614,G-168,46,160,C['win'],cols=5,rows=16,op=.3,seed=114)); b.append(windows(678,G-168,46,160,C['win'],cols=5,rows=16,op=.3,seed=115))
    # tallest tower: five-sided, flat top
    jx=840; b.append(poly([(jx-36,G),(jx-36,G-262),(jx-8,G-276),(jx+36,G-262),(jx+36,G)],C['front']))
    b.append(windows(jx-32,G-254,64,248,C['win'],cols=7,rows=26,op=.35,seed=116))
    # slender spire tower off to the west with a beacon
    wx=1240; b.append(poly([(wx-22,G),(wx-22,G-210),(wx,G-246),(wx+22,G-210),(wx+22,G)],C['mid2'])); b.append(windows(wx-18,G-204,36,198,C['win'],cols=4,rows=22,op=.35,seed=117))
    b.append(f'<circle cx="{wx}" cy="{G-252}" r="5" fill="{C["sun"]}"/>')
    # oaks along the bayou
    b.append(trees(118,G+4,C['mid2'],30,0,1440,10,20)); b.append(trees(119,G+4,C['pink'],8,0,1440,9,14))
    b.append(rect(0,G,W,H-G,C['deep']))
    # freeway ribbons
    b.append(path(f'M0,{G+22} C 360,{G+8} 720,{G+34} 1080,{G+16} S 1360,{G+10} {W},{G+20}',"none",f' stroke="{C["mid2"]}" stroke-width="6" opacity=".7"'))
    b.append(''.join(rect(x,G+30,30,3,C['sun'],' opacity=".55"') for x in range(30,W,80)))
    b.append(path(f'M0,{G+40} C 300,{G+30} 640,{G+50} 960,{G+38} S 1320,{G+32} {W},{G+44} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1080,76,42))

def orlando():
    import math as m
    b=[]; G=286
    b.append(generic(131,G,C['far'],50,150,28,62,x0=380,x1=1240))
    b.append(generic(132,G,C['mid'],36,110,26,56,x0=380,x1=1240,win=C['win'],skip=((520,600),(660,740),(860,940))))
    # tallest tower with a stepped, pointed crown
    tx=560; b.append(rect(tx-30,G-226,60,226,C['front']))
    for k,(w,h) in enumerate(((48,14),(34,14),(20,14))): b.append(rect(tx-w/2,G-226-14*(k+1),w,14,C['front']))
    b.append(poly([(tx-10,G-268),(tx,G-298),(tx+10,G-268)],C['front'])); b.append(windows(tx-26,G-218,52,212,C['win'],cols=6,rows=24,op=.35,seed=133))
    # tower with a curved, tiered top
    ax=700; b.append(rect(ax-28,G-196,56,196,C['mid2'])); b.append(path(f'M{ax-28},{G-196} Q{ax},{G-236} {ax+28},{G-196} Z',C['mid2']))
    b.append(windows(ax-24,G-188,48,182,C['win'],cols=5,rows=20,op=.35,seed=134))
    # slab tower
    sx=900; b.append(rect(sx-34,G-170,68,170,C['front'])); b.append(windows(sx-30,G-162,60,156,C['win'],cols=7,rows=18,op=.35,seed=135))
    # observation wheel
    wx,wy,R=1120,G-118,104
    b.append(f'<circle cx="{wx}" cy="{wy}" r="{R}" fill="none" stroke="{C["deep"]}" stroke-width="5"/>')
    b.append(f'<circle cx="{wx}" cy="{wy}" r="{R-16}" fill="none" stroke="{C["deep"]}" stroke-width="2" opacity=".6"/>')
    for i in range(16):
        a=2*m.pi*i/16; x,y=wx+R*m.cos(a),wy+R*m.sin(a)
        b.append(path(f'M{wx},{wy} L{x:.1f},{y:.1f}',"none",f' stroke="{C["deep"]}" stroke-width="1.6" opacity=".7"'))
        b.append(rect(x-6,y-5,12,10,C['front'])) 
    b.append(f'<circle cx="{wx}" cy="{wy}" r="9" fill="{C["deep"]}"/>')
    b.append(poly([(wx-8,wy),(wx-46,G),(wx-34,G),(wx,wy+12)],C['deep'])); b.append(poly([(wx+8,wy),(wx+46,G),(wx+34,G),(wx,wy+12)],C['deep']))
    # palms
    for i,x in enumerate(list(range(30,360,66))+list(range(1270,1430,62))):
        h=60+(i*29)%38
        b.append(path(f'M{x},{G} Q{x+6},{G-h/2} {x+2},{G-h}',"none",f' stroke="{C["ink"]}" stroke-width="4"'))
        for a in range(6):
            ang=m.pi*(1.05+a*0.18); b.append(path(f'M{x+2},{G-h} q{14*m.cos(ang):.1f},{-10+6*a%3:.1f} {30*m.cos(ang):.1f},{22*m.sin(ang)+8:.1f}',"none",f' stroke="{C["ink"]}" stroke-width="3"'))
    # lake with the tiered fountain
    b.append(rect(0,G,W,H-G,'#3F2A9A')); b.append(waves(G+20,C['mid2']))
    fx=300; 
    for k,(w,h) in enumerate(((120,10),(84,10),(52,10),(24,12))): b.append(rect(fx-w/2,G+26-h*(k+1),w,h,C['pink'] if k%2 else C['win'],' opacity=".9"'))
    b.append(path(f'M{fx},{G-18} Q{fx-30},{G-60} {fx-58},{G+6} M{fx},{G-18} Q{fx+30},{G-60} {fx+58},{G+6} M{fx},{G-18} L{fx},{G-66}',"none",f' stroke="{C["win"]}" stroke-width="3" opacity=".8"'))
    # swan boats
    for bx in (520,640):
        b.append(path(f'M{bx-20},{G+50} L{bx+18},{G+50} Q{bx+20},{G+38} {bx+8},{G+40} Q{bx+12},{G+22} {bx+4},{G+20} Q{bx},{G+30} {bx+2},{G+40} L{bx-20},{G+40} Z',C['win']))
    b.append(path(f'M0,{H-14} C 280,{H-28} 560,{H-8} 860,{H-20} S 1240,{H-26} {W},{H-10} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1300,84,40))

def austin():
    import math as m
    b=[]; G=280
    b.append(generic(141,G,C['far'],60,170,28,62,x0=360,x1=1300))
    b.append(generic(142,G,C['mid'],40,130,26,56,x0=360,x1=1300,win=C['win'],skip=((520,600),(700,780),(900,990),(1080,1160))))
    # capitol dome
    cx=250; b.append(rect(cx-150,G-60,300,60,C['mid2'])); b.append(windows(cx-142,G-52,284,44,C['win'],cols=22,rows=3,op=.4,seed=143))
    b.append(rect(cx-60,G-96,120,36,C['mid2'])); b.append(''.join(rect(cx-54+i*13,G-92,5,30,C['win'],' opacity=".45"') for i in range(9)))
    b.append(rect(cx-46,G-112,92,16,C['mid2'])); b.append(path(f'M{cx-46},{G-112} Q{cx-46},{G-176} {cx},{G-180} Q{cx+46},{G-176} {cx+46},{G-112} Z',C['mid2']))
    b.append(rect(cx-9,G-200,18,22,C['mid2'])); b.append(path(f'M{cx-9},{G-200} Q{cx},{G-212} {cx+9},{G-200} Z',C['mid2'])); b.append(rect(cx-1.5,G-226,3,16,C['deep']))
    b.append(f'<circle cx="{cx}" cy="{G-228}" r="4" fill="{C["sun"]}"/>')
    # stepped "owl" tower with a spire
    ox=560; b.append(rect(ox-30,G-206,60,206,C['front']))
    for k in range(4): b.append(poly([(ox-30+k*6,G-206-k*14),(ox-30+k*6,G-220-k*14),(ox+30-k*6,G-220-k*14),(ox+30-k*6,G-206-k*14)],C['front']))
    b.append(poly([(ox-10,G-262),(ox,G-296),(ox+10,G-262)],C['front'])); b.append(rect(ox-1.2,G-316,2.4,22,C['deep']))
    b.append(windows(ox-26,G-198,52,192,C['win'],cols=6,rows=22,op=.35,seed=144))
    # stacked "Jenga" tower: offset blocks
    jx=740; r=__import__('random').Random(145)
    for k in range(11):
        off=(-10,8,-4,12,-12,6,-6,10,-8,4,0)[k]; w=56+(k%3)*6
        b.append(rect(jx-w/2+off,G-22*(k+1),w,21,C['mid2'] if k%2 else C['front']))
        b.append(''.join(rect(jx-w/2+off+5+i*9,G-22*(k+1)+7,4,7,C['win'],' opacity=".4"') for i in range(int(w//9)-1)))
    # clock tower (university)
    ux=940; b.append(rect(ux-20,G-200,40,200,C['mid2'])); b.append(rect(ux-26,G-214,52,18,C['mid2'])); b.append(rect(ux-16,G-238,32,24,C['mid2']))
    b.append(poly([(ux-16,G-238),(ux,G-256),(ux+16,G-238)],C['mid2'])); b.append(f'<circle cx="{ux}" cy="{G-226}" r="7" fill="{C["win"]}" opacity=".7"/>')
    b.append(windows(ux-16,G-192,32,180,C['win'],cols=3,rows=20,op=.35,seed=146))
    # slim tower
    tx=1120; b.append(rect(tx-24,G-226,48,226,C['front'])); b.append(poly([(tx-24,G-226),(tx+24,G-246),(tx+24,G-226)],C['front'])); b.append(windows(tx-20,G-218,40,212,C['win'],cols=4,rows=24,op=.35,seed=147))
    b.append(trees(148,G+4,C['mid2'],26,0,1440,10,20)); b.append(trees(149,G+4,C['pink'],6,0,1440,8,13))
    # lake and arched bridge
    b.append(rect(0,G,W,H-G,'#3F2A9A')); b.append(waves(G+26,C['mid2']))
    b.append(rect(0,G+6,W,10,C['deep']))
    for x in range(40,W,120): b.append(path(f'M{x},{G+16} Q{x+60},{G+44} {x+120},{G+16} L{x+120},{G+16} Z',"none",f' stroke="{C["deep"]}" stroke-width="7"'))
    # bats over the bridge at dusk
    for i,(x,y) in enumerate(((1180,150),(1214,132),(1250,160),(1290,140),(1236,108),(1320,124),(1160,120))):
        s=.7+(i%3)*.15; b.append(path(f'M{x},{y} q{-8*s},{-6*s} {-16*s},{0} q{6*s},{-1*s} {8*s},{5*s} q{2*s},{-5*s} {8*s},{-5*s} q{6*s},{0} {8*s},{5*s} q{2*s},{-6*s} {8*s},{-5*s} q{-8*s},{-6*s} {-16*s},{0} Z',C['ink']))
    b.append(path(f'M0,{H-12} C 300,{H-26} 620,{H-6} 900,{H-18} S 1260,{H-24} {W},{H-10} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1240,96,44))

def kansascity():
    import math as m
    b=[]; G=290
    b.append(generic(151,G,C['far'],60,170,28,62,x0=380,x1=1380))
    b.append(generic(152,G,C['mid'],40,130,26,56,x0=380,x1=1380,win=C['win'],skip=((600,700),(880,980),(1120,1220))))
    # memorial tower on a hill with a flame on top
    tx=210; b.append(path(f'M0,{G} Q{tx},{G-70} 420,{G} Z',C['mid2']))
    b.append(rect(tx-22,G-262,44,228,C["front"])); b.append(rect(tx-30,G-270,60,12,C['front']))
    b.append(path(f'M{tx-10},{G-270} Q{tx},{G-300} {tx+10},{G-270} Z',C['sun'])); b.append(path(f'M{tx-5},{G-276} Q{tx},{G-292} {tx+5},{G-276} Z',C['pink']))
    # arched station hall
    sx=650; b.append(rect(sx-120,G-80,240,80,C['mid2']))
    for k in range(3): b.append(path(f'M{sx-90+k*60},{G} L{sx-90+k*60},{G-40} Q{sx-60+k*60},{G-78} {sx-30+k*60},{G-40} L{sx-30+k*60},{G} Z',C['win'],' opacity=".45"'))
    b.append(rect(sx-130,G-92,260,12,C['mid2']))
    # convention hall pylons with sculptures on top
    for px in (860,940,1020,1100):
        b.append(rect(px-6,G-210,12,210,C['front'])); b.append(f'<circle cx="{px}" cy="{G-222}" r="14" fill="{C["front"]}"/>'); b.append(rect(px-18,G-226,36,6,C['front']))
    b.append(rect(840,G-90,280,34,C['mid2']))
    # tall tower with a crown
    cx=1240; b.append(rect(cx-30,G-240,60,240,C['front'])); b.append(poly([(cx-30,G-240),(cx,G-276),(cx+30,G-240)],C['front']))
    for k in range(4): b.append(rect(cx-24+k*14,G-262+abs(1.5-k)*8,4,20,C['win'],' opacity=".5"'))
    b.append(windows(cx-26,G-232,52,226,C['win'],cols=6,rows=26,op=.35,seed=153))
    b.append(trees(154,G+4,C['mid2'],26,0,1440,10,20)); b.append(trees(155,G+4,C['pink'],6,0,1440,8,13))
    # fountain plaza
    b.append(rect(0,G,W,H-G,'#3F2A9A')); b.append(waves(G+24,C['mid2']))
    for fx in (420,760,1180):
        b.append(path(f'M{fx},{G+30} Q{fx-24},{G-20} {fx-44},{G+28} M{fx},{G+30} Q{fx+24},{G-20} {fx+44},{G+28} M{fx},{G+30} L{fx},{G-26}',"none",f' stroke="{C["win"]}" stroke-width="3" opacity=".8"'))
    b.append(path(f'M0,{H-12} C 300,{H-26} 620,{H-6} 900,{H-18} S 1260,{H-24} {W},{H-10} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1300,90,42))

def jacksonville():
    import math as m
    b=[]; G=270
    b.append(generic(161,G,C['far'],60,170,28,62,x0=300,x1=1200))
    b.append(generic(162,G,C['mid'],40,140,26,56,x0=300,x1=1200,win=C['win'],skip=((520,600),(760,860))))
    # tall bank tower with a stepped crown
    bx=640; b.append(rect(bx-32,G-250,64,250,C['front']))
    for k in range(3): b.append(rect(bx-26+k*8,G-266-k*14,52-k*16,16,C['front']))
    b.append(rect(bx-1.5,G-322,3,18,C['deep'])); b.append(windows(bx-28,G-242,56,236,C['win'],cols=6,rows=27,op=.35,seed=163))
    # slab tower and round-top tower
    sx=820; b.append(rect(sx-28,G-200,56,200,C['mid2'])); b.append(windows(sx-24,G-192,48,186,C['win'],cols=5,rows=21,op=.35,seed=164))
    rx=440; b.append(rect(rx-24,G-180,48,180,C['mid2'])); b.append(path(f'M{rx-24},{G-180} Q{rx},{G-214} {rx+24},{G-180} Z',C['mid2']))
    b.append(windows(rx-20,G-172,40,166,C['win'],cols=4,rows=19,op=.35,seed=165))
    # river
    b.append(rect(0,G,W,H-G,'#3F2A9A')); b.append(waves(G+30,C['mid2']))
    # blue lift bridge: two towers and a lifted span
    for tx in (1000,1220):
        b.append(rect(tx-14,G-150,28,190,C['deep'])); b.append(rect(tx-20,G-158,40,12,C['deep']))
        b.append(''.join(path(f'M{tx-14},{G-140+i*30} L{tx+14},{G-112+i*30} M{tx+14},{G-140+i*30} L{tx-14},{G-112+i*30}',"none",f' stroke="{C["win"]}" stroke-width="1.6" opacity=".5"') for i in range(5)))
    b.append(rect(1014,G-110,192,14,C['deep']))
    b.append(rect(860,G+8,140,10,C['deep'])); b.append(rect(1234,G+8,206,10,C['deep']))
    for x in range(870,1000,26): b.append(rect(x,G+18,6,24,C['deep']))
    # palms on the near bank
    for i,x in enumerate(list(range(30,300,62))):
        h=58+(i*31)%36
        b.append(path(f'M{x},{G} Q{x+6},{G-h/2} {x+2},{G-h}',"none",f' stroke="{C["ink"]}" stroke-width="4"'))
        for a in range(6):
            ang=m.pi*(1.05+a*0.18); b.append(path(f'M{x+2},{G-h} q{14*m.cos(ang):.1f},{-10+6*a%3:.1f} {30*m.cos(ang):.1f},{22*m.sin(ang)+8:.1f}',"none",f' stroke="{C["ink"]}" stroke-width="3"'))
    b.append(path(f'M0,{H-14} C 280,{H-28} 560,{H-8} 860,{H-20} S 1240,{H-26} {W},{H-10} L{W},{H} L0,{H} Z',C['ink']))
    return wrap(''.join(b),(1320,80,40))

os.makedirs('../../assets/city',exist_ok=True)
for n,f in [('washington-dc',dc),('chicago',chicago),('new-york',nyc),('san-francisco',sf),('boston',boston),('atlanta',atlanta),('dallas',dallas),('san-diego',sandiego),('las-vegas',lasvegas),('tampa',tampa),('cincinnati',cincinnati),('houston',houston),('orlando',orlando),('austin',austin),('kansas-city',kansascity),('jacksonville',jacksonville)]:
    open(f'../../assets/city/{n}.svg','w').write(f())
print('ok')
