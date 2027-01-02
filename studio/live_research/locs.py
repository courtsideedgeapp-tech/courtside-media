import math
def bez(p,t):
    a,b,c,d=p; u=1-t
    return tuple(u**3*a[i]+3*u*u*t*b[i]+3*u*t*t*c[i]+t**3*d[i] for i in(0,1))
def loc(p,wd=17,bead=None,lit=True,n=15):
    # one lock: tapered rope with twists + left rim light
    L=[];R=[];C=[]
    N=40
    for k in range(N+1):
        t=k/N; x,y=bez(p,t); x2,y2=bez(p,min(t+.01,1)); x1,y1=bez(p,max(t-.01,0)); dx,dy=x2-x1,y2-y1; m=math.hypot(dx,dy) or 1; nx,ny=-dy/m,dx/m
        r=wd/2*(1+.10*math.sin(k*1.55))*(1-.3*max(0,(t-.7)/.3))*math.sqrt(max(0,1-max(0,(t-.95)/.05)**2)); L.append((x+nx*r,y+ny*r)); R.append((x-nx*r,y-ny*r)); C.append((x,y,nx,ny,r))
    f=lambda q:' '.join(f'{a:.1f},{b:.1f}' for a,b in q)
    s=f'<polygon points="{f(L+R[::-1])}" fill="url(#hair)" stroke="#0a0708" stroke-width="2.5" stroke-linejoin="round"/>'
    for k in range(3,N-1,3):
        x,y,nx,ny,r=C[k]; x2,y2,_,_,_=C[k+1]
        s+=f'<path d="M{x+nx*r*.85:.1f} {y+ny*r*.85:.1f} Q{x:.1f} {y+3:.1f} {x2-nx*r*.85:.1f} {y2-ny*r*.85+3:.1f}" stroke="#0a0708" stroke-width="2.6" fill="none" opacity=".75"/>'
    side=L if L[20][0]<R[20][0] else R
    if lit: s+=f'<polyline points="{f(side[2:-2])}" fill="none" stroke="url(#edge)" stroke-width="3.2" stroke-linecap="round"/>'
    if bead:
        k=int(bead*N); x,y,nx,ny,r=C[k]; a=math.degrees(math.atan2(-nx,ny))-90
        s+=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})"><rect x="{-r-2:.1f}" y="-8" width="{2*r+4:.1f}" height="16" rx="4" fill="url(#gold)"/></g>'
    return s
D='''<defs>
<linearGradient id="edge" gradientUnits="userSpaceOnUse" x1="90" y1="0" x2="520" y2="0"><stop offset="0" stop-color="#ffc27a"/><stop offset=".3" stop-color="#ff7a24"/><stop offset=".62" stop-color="#ff6b1a" stop-opacity=".35"/><stop offset="1" stop-color="#ff6b1a" stop-opacity=".12"/></linearGradient>
<linearGradient id="hair" gradientUnits="userSpaceOnUse" x1="150" y1="0" x2="480" y2="0"><stop offset="0" stop-color="#4a2b1d"/><stop offset=".4" stop-color="#2a1914"/><stop offset="1" stop-color="#171010"/></linearGradient>
<linearGradient id="gold" x1="0" x2="1"><stop offset="0" stop-color="#ffe0a0"/><stop offset=".5" stop-color="#f0a83a"/><stop offset="1" stop-color="#9a5a14"/></linearGradient>
<linearGradient id="hood" gradientUnits="userSpaceOnUse" x1="130" y1="60" x2="500" y2="420"><stop offset="0" stop-color="#2e3547"/><stop offset=".45" stop-color="#1b2130"/><stop offset="1" stop-color="#0c1019"/></linearGradient>
<linearGradient id="body" gradientUnits="userSpaceOnUse" x1="60" y1="380" x2="560" y2="640"><stop offset="0" stop-color="#2c3344"/><stop offset=".5" stop-color="#171c29"/><stop offset="1" stop-color="#0b0f17"/></linearGradient>
<linearGradient id="skin" gradientUnits="userSpaceOnUse" x1="215" y1="0" x2="400" y2="0"><stop offset="0" stop-color="#c47a48"/><stop offset=".35" stop-color="#8f5433"/><stop offset="1" stop-color="#4a2a1b"/></linearGradient>
<linearGradient id="knit" gradientUnits="userSpaceOnUse" x1="200" y1="0" x2="420" y2="0"><stop offset="0" stop-color="#ff9a4a"/><stop offset=".4" stop-color="#ee6a1a"/><stop offset="1" stop-color="#8a3708"/></linearGradient>
<linearGradient id="lens" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#fff0c4"/><stop offset=".45" stop-color="#ffc65a"/><stop offset="1" stop-color="#ff9d2c"/></linearGradient>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05060a" stop-opacity=".75"/><stop offset="1" stop-color="#05060a" stop-opacity="0"/></linearGradient>
<filter id="g1" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="16"/></filter><filter id="g2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="7"/></filter></defs>'''
def ribs(x0,x1,yt,yb,n,bow):
    s=''
    for i in range(1,n):
        t=i/n; x=x0+(x1-x0)*t; k=(t-.5)*2
        s+=f'<path d="M{x:.1f} {yb+bow*(1-k*k):.1f} Q{x+k*6:.1f} {(yt+yb)/2:.1f} {x-k*10:.1f} {yt+bow*(1-k*k):.1f}" stroke="#7a2f06" stroke-width="4" opacity=".55" fill="none"/>'
    return s
def man(m='calm'):
    E='stroke="url(#edge)" stroke-linejoin="round" stroke-linecap="round" fill="none"'
    s=f'''<path d="M30 660 C34 520 84 454 190 424 L262 396 L362 396 L432 424 C532 454 580 520 586 660Z" fill="url(#body)"/><path d="M30 660 C34 520 84 454 190 424" {E} stroke-width="6"/><path d="M118 660 C122 600 126 560 140 524" {E} stroke-width="3" opacity=".6"/>
<path d="M312 24 C196 24 138 118 142 248 C146 340 186 404 246 436 C288 456 340 456 380 436 C440 404 478 340 480 248 C484 118 426 24 312 24Z" fill="url(#hood)"/><path d="M246 436 C186 404 146 340 142 248 C138 118 196 24 312 24" {E} stroke-width="6"/><path d="M312 26 C352 50 378 76 392 110" stroke="#000" stroke-opacity=".35" stroke-width="4" fill="none"/>
<path d="M312 74 C226 74 186 142 190 244 C194 326 236 388 312 408 C388 388 430 326 434 244 C438 142 398 74 312 74Z" fill="#07090f"/>'''
    for p,wd in(([(220,170),(196,250),(206,330),(214,400)],18),([(404,170),(428,250),(420,330),(410,400)],18),([(236,170),(214,260),(226,350),(236,420)],17),([(388,170),(410,260),(400,350),(388,420)],17)): s+=loc(p,wd,lit=p[0][0]<300)
    s+=f'''<path d="M268 330 L264 408 C290 436 336 436 360 408 L356 330Z" fill="#3a2016"/>
<path d="M232 190 C226 262 236 316 262 348 C280 370 296 380 312 380 C328 380 346 370 362 348 C388 316 398 262 392 190Z" fill="url(#skin)"/>
<path d="M233 262 C236 312 246 330 262 348 C280 370 296 380 312 380 C328 380 346 370 362 348 C380 328 388 306 391 262 C384 292 374 306 352 306 C332 296 292 296 272 306 C250 306 240 292 233 262Z" fill="#1d1210"/><path d="M234 268 C238 314 248 332 264 350 C280 368 294 378 308 380" {E} stroke-width="3"/>
<path d="M312 236 C302 264 298 276 304 282 C310 287 318 286 324 281" stroke="#3a2016" stroke-width="5" fill="none" stroke-linecap="round"/>'''
    s+={'calm':'<path d="M286 327 C302 335 322 334 340 322" ','hype':'<path d="M282 322 C300 340 326 340 346 316" ','doubt':'<path d="M288 331 C304 324 320 325 336 331" ','num':'<path d="M286 326 C302 336 322 335 342 320" '}[m]+'stroke="#b8764c" stroke-width="6" stroke-linecap="round" fill="none"/>'
    s+='<path d="M228 180 H396 V262 H228Z" fill="url(#shade)"/>'
    Lx={'calm':(222,46),'hype':(216,56),'doubt':(232,28),'num':(214,58)}[m]; Rx={'calm':(222,46),'hype':(216,56),'doubt':(220,50),'num':(214,58)}[m]
    lp=lambda x,y,h,f:f'M{x} {y+6} Q{x} {y} {x+6} {y} H{x+66} Q{x+73} {y} {x+72} {y+7} L{x+68} {y+h-10} Q{x+66} {y+h} {x+56} {y+h} H{x+16} Q{x+6} {y+h} {x+4} {y+h-10}Z'
    l=lp(236,Lx[0],Lx[1],0); r=lp(317,Rx[0],Rx[1],0)
    s+=f'<g filter="url(#g1)" opacity="{1 if m!="doubt" else .75}"><path d="{l}" fill="#ff8a1e"/><path d="{r}" fill="#ff8a1e"/></g><path d="M304 232 Q312 226 320 232" stroke="#0c0a0c" stroke-width="7" fill="none"/><path d="{l}" fill="url(#lens)" stroke="#0c0a0c" stroke-width="6"/><path d="{r}" fill="url(#lens)" stroke="#0c0a0c" stroke-width="6"/>'
    if m=='num': s+='<text x="273" y="264" font-family="B" font-size="56" text-anchor="middle" fill="#1a0f08">9</text><text x="353" y="264" font-family="B" font-size="52" text-anchor="middle" fill="#1a0f08">10</text>'
    F=[([(216,200),(180,290),(214,380),(182,486)],19,.72),([(222,200),(202,310),(244,400),(222,536)],18,None),([(212,200),(178,280),(182,380),(146,452)],18,None),([(408,200),(446,290),(410,380),(442,486)],19,None),([(402,200),(424,310),(380,400),(402,536)],18,.66),([(412,200),(446,280),(442,380),(476,452)],18,None),([(230,196),(206,300),(236,420),(254,500)],16,.8),([(394,196),(420,300),(388,420),(368,500)],16,None)]
    for p,wd,bd in F: s+=loc(p,wd,bd)
    s+=f'''<path d="M222 176 C218 108 252 62 312 60 C372 62 406 108 402 176Z" fill="url(#knit)"/><clipPath id="tq"><path d="M222 176 C218 108 252 62 312 60 C372 62 406 108 402 176Z"/></clipPath><g clip-path="url(#tq)">{ribs(222,402,60,172,13,0)}</g><path d="M222 176 C218 108 252 62 312 60" {E} stroke-width="5"/>
<path d="M212 158 C250 138 374 138 412 158 Q420 162 419 172 L416 202 Q414 212 404 209 C364 192 260 192 220 209 Q210 212 208 202 L205 172 Q204 162 212 158Z" fill="url(#knit)"/>{ribs(212,412,146,196,17,-6)}<path d="M208 202 L205 172 Q204 162 212 158 C240 144 280 142 312 142" stroke="#ffd2a0" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M220 210 C260 193 364 193 404 210 L400 222 C360 206 264 206 224 222Z" fill="#000" opacity=".4"/>'''
    s+=f'''<path d="M312 24 C196 24 138 118 142 248 C144 300 158 344 182 378 C170 330 168 290 172 244 C168 132 218 62 312 60 C406 62 456 132 452 244 C456 290 452 330 440 378 C466 344 478 300 480 248 C484 118 426 24 312 24Z" fill="url(#hood)"/><path d="M182 378 C158 344 144 300 142 248 C138 118 196 24 312 24" {E} stroke-width="6"/><path d="M178 360 C168 322 168 286 172 244 C168 132 218 62 312 60" {E} stroke-width="3" opacity=".8"/>
<rect x="446" y="196" width="42" height="84" rx="20" fill="#1d2434" stroke="#ff6b1a" stroke-width="3"/><rect x="460" y="214" width="14" height="48" rx="7" fill="#ff6b1a"/><path d="M462 280 C456 338 412 366 366 352" stroke="#4a5368" stroke-width="7" fill="none"/><rect x="340" y="341" width="34" height="19" rx="9.5" fill="#f3ece0"/>'''
    return s
def svg(m,vb='0 0 620 640'): return f'<svg viewBox="{vb}">{D}{man(m)}</svg>'
if __name__=='__main__':
    h='''<!doctype html><meta charset=utf8><style>@font-face{font-family:B;src:url(/home/claude/courtside-media/studio/fonts/BSD900.ttf)}@font-face{font-family:P;src:url(/home/claude/courtside-media/studio/fonts/Plex600.ttf)}body{margin:0;background:#07090f;color:#f4f1eb;font-family:P;width:2000px;padding:36px;box-sizing:border-box}.bg{background:radial-gradient(circle at 30% 40%,#7a340c,#2a140a 45%,#0a0d15 78%);border:1px solid #2b3142;border-radius:20px;overflow:hidden;position:relative}.top{display:grid;grid-template-columns:1130px 1fr;gap:28px}.hero{height:1120px;display:flex;justify-content:center;align-items:flex-end}.hero svg{height:1100px}.m{display:grid;grid-template-rows:repeat(3,1fr);gap:20px}.m div{display:flex;align-items:center;font:900 46px B;line-height:1.02}.m svg{height:352px;flex:none;margin-right:10px}.m small{display:block;font:26px P;color:#c9b8a8;margin-top:8px;line-height:1.25}.f{height:850px;margin-top:28px}.app{position:absolute;left:44px;top:120px;width:1200px;height:640px;border-radius:16px;background:url(hb_app.jpg) 0 0/cover;border:3px solid #464c5e}.t{position:absolute;left:44px;top:36px;font:900 54px B}.t i{font-style:normal;background:#ff6b1a;color:#0c0c10;padding:2px 20px;border-radius:10px;margin-right:22px}.f>svg{position:absolute;right:-20px;bottom:0;height:760px}.cap{position:absolute;left:644px;transform:translateX(-50%);bottom:24px;background:#f4f1eb;color:#0c0e14;font-size:42px;padding:8px 26px;border-radius:13px}</style><div class=top>'''
    h+=f'<div class="bg hero">{svg("calm")}</div><div class=m>'
    for m,t,p in(('num','THE STAT HITS','Numbers light up in his glasses'),('doubt','NOT BUYING IT','One lens narrows'),('hype','FOUND ONE','Lenses go wide and flare')): h+=f'<div class=bg>{svg(m,"120 10 384 440")}<span>{t}<small>{p}</small></span></div>'
    h+=f'</div></div><div class="bg f" style="background:radial-gradient(circle at 80% 45%,#4a220c,#0a0d15 62%)"><div class=app></div><div class=t><i>FILM ROOM</i>KNICKS @ NUGGETS</div>{svg("calm")}<div class=cap>But look at the last five.</div></div>'
    open('board.html','w').write(h)
