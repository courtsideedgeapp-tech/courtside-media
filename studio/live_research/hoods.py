O='#1d1614'; SK='#a86f48'; SD='#8a5735'; CH='#3d4150'; CD='#2d303d'; OR='#f07a28'; CR='#f6efe2'
def st(w=6): return f'stroke="{O}" stroke-width={w} stroke-linejoin="round" stroke-linecap="round" '
def body(c=CH,d=CD,hand=SK,slim=0):
    s=slim
    return f'''<path d="M{150+s} 610 C{146+s} 470 {186+s} 396 300 392 C{414-s} 396 {454-s} 470 {450-s} 610Z" fill="{c}" {st()}/><path d="M{392-s} 424 C{440-s} 460 {452-s} 530 {450-s} 610 L{398-s} 610 C{412-s} 540 {412-s} 470 {392-s} 424Z" fill="{d}"/>
<path d="M{222+s/2} 610 L{230+s/2} 540 L{370-s/2} 540 L{378-s/2} 610" fill="{d}" {st(5)}/>
<path d="M{164+s} 520 C{120+s} 540 {84+s} 520 {80+s} 470 L{74+s} 424 L{120+s} 416 C{124+s} 452 {136+s} 466 {172+s} 452Z" fill="{c}" {st()}/><path d="M{68+s} 428 L{126+s} 418 L{124+s} 400 L{66+s} 410Z" fill="{OR}" {st(5)}/>
<g transform="rotate(-28 {90+s} 372)"><path d="M{6+s} 372 L{26+s} 362 L{26+s} 382Z" fill="{O}"/><rect x={24+s} y=359 width=34 height=26 rx=5 fill="{OR}" {st(5)}/><rect x={56+s} y=358 width=96 height=28 rx=8 fill="{CR}" {st(5)}/></g>
<path d="M{66+s} 404 C{48+s} 384 {54+s} 346 {84+s} 342 C{118+s} 338 {134+s} 364 {124+s} 402Z" fill="{hand}" {st()}/><path d="M{62+s} 362 h28 M{60+s} 380 h30" {st(5)} fill=none />'''
def strings(y=372): return f'<path d="M268 {y} L264 {y+72} M332 {y} L336 {y+66}" stroke="{O}" stroke-width=12 stroke-linecap=round /><path d="M268 {y} L264 {y+72} M332 {y} L336 {y+66}" stroke="{CR}" stroke-width=5 stroke-linecap=round />'
def headset(x,y,mx,my): return f'<path d="M{x} {y+30} C{x-6} {my+16} {mx+60} {my+8} {mx+16} {my}" fill=none stroke="{O}" stroke-width=7 stroke-linecap=round /><rect x={x-20} y={y-36} width=40 height=72 rx=19 fill="{OR}" {st()}/><rect x={mx-16} y={my-10} width=34 height=20 rx=10 fill="{O}"/>'
def eye(cx,cy,r,px,py,pr,lid=0,white='#fff',pc=O,lc=SK,low=0,w=6,ry=None):
    ry=ry or r; i=f'{int(cx)}{int(cy)}{int(lid*100)}{int(r)}{int(low*100)}'
    s=f'<clipPath id="c{i}"><ellipse cx={cx} cy={cy} rx={r} ry={ry} /></clipPath><ellipse cx={cx} cy={cy} rx={r} ry={ry} fill="{white}"/><circle cx={cx+px} cy={cy+py} r={pr} fill="{pc}"/><circle cx={cx+px-pr*.3} cy={cy+py-pr*.35} r={pr*.3} fill="#fff"/><g clip-path="url(#c{i})">'
    if lid: s+=f'<rect x={cx-r} y={cy-ry} width={2*r} height={2*ry*lid} fill="{lc}" {st(w)}/>'
    if low: s+=f'<rect x={cx-r-4} y={cy+ry-2*ry*low} width={2*r+8} height={2*ry*low+8} fill="{lc}" {st(w)}/>'
    return s+f'</g><ellipse cx={cx} cy={cy} rx={r} ry={ry} fill=none {st(w)}/>'
def mouth(e,cx,cy,w,ink=O,glow=None):
    if e=='calm': return f'<path d="M{cx-w} {cy} Q{cx} {cy+w*.55} {cx+w} {cy-6}" fill=none stroke="{glow or ink}" stroke-width={9 if glow else 6} stroke-linecap=round />'
    if e=='hype':
        f=glow or '#5a1f1c'
        return f'<path d="M{cx-w*1.1} {cy-10} Q{cx} {cy+2} {cx+w*1.1} {cy-10} Q{cx+w*.9} {cy+w*.95} {cx} {cy+w} Q{cx-w*.9} {cy+w*.95} {cx-w*1.1} {cy-10}Z" fill="{f}" '+(st() if not glow else '')+'/>'+('' if glow else f'<path d="M{cx-w*.95} {cy-5} Q{cx} {cy+6} {cx+w*.95} {cy-5} L{cx+w*.88} {cy+8} Q{cx} {cy+18} {cx-w*.88} {cy+8}Z" fill="#fff"/><ellipse cx={cx} cy={cy+w*.78} rx={w*.42} ry={w*.2} fill="#e0715f"/>')
    return f'<path d="M{cx-w*.7} {cy+6} q{w*.35} -14 {w*.7} 0 t{w*.7} -2" fill=none stroke="{glow or ink}" stroke-width={9 if glow else 6} stroke-linecap=round />'
def brows(e,l,r,y,w,c=O,t=11):
    if e=='calm': a,b=(y,y-4),(y-4,y)
    elif e=='hype': a,b=(y-16,y-24),(y-24,y-16)
    else: a,b=(y+8,y+14),(y-34,y-20)
    return f'<path d="M{l-w} {a[0]} Q{l} {a[0]-12} {l+w} {a[1]} M{r-w} {b[0]} Q{r} {b[0]-12} {r+w} {b[1]}" fill=none stroke="{c}" stroke-width={t} stroke-linecap=round />'
def h1(e):
    lid={'calm':.28,'hype':0,'doubt':.42}[e]; A='#ffd06b'
    return f'''<path d="M150 250 C136 100 214 34 300 30 C386 34 464 100 450 250 C446 344 386 400 300 402 C214 400 154 344 150 250Z" fill="{CH}" {st()}/><path d="M372 52 C446 92 462 180 450 250 C446 330 406 376 356 394 C420 320 436 160 372 52Z" fill="{CD}"/><path d="M186 250 C178 138 236 92 300 92 C364 92 422 138 414 250 C410 324 362 364 300 366 C238 364 190 324 186 250Z" fill="{OR}" {st()}/><path d="M204 250 C198 152 248 110 300 110 C352 110 402 152 396 250 C392 310 352 346 300 348 C248 346 208 310 204 250Z" fill="#2a2030"/>'''+eye(256,222,38,-8,6,15,lid,A,O,'#2a2030',w=5)+eye(344,222,38,-8,6,15,.12 if e=='doubt' else lid,A,O,'#2a2030',w=5)+brows(e,256,344,168,30,'#ffd06b',9)+mouth(e,300,292,36,glow='#ffd06b')+headset(446,236,352,326)+strings(386)
def h2(e):
    lid={'calm':.34,'hype':0,'doubt':.45}[e]
    return f'''<path d="M158 262 C140 104 214 36 300 32 C388 36 460 104 442 262 C438 356 380 404 300 404 C220 404 162 356 158 262Z" fill="{CH}" {st()}/><path d="M370 52 C442 92 454 180 442 262 C438 340 400 382 350 398 C414 320 430 160 370 52Z" fill="{CD}"/>
<path d="M188 234 C186 130 240 96 300 96 C360 96 414 130 412 234 C414 320 372 378 300 380 C228 378 186 320 188 234Z" fill="{SK}" {st()}/><path d="M190 262 C196 340 240 378 300 380 C360 378 404 340 411 262 C398 292 380 282 356 282 C330 270 270 270 244 282 C220 282 202 292 190 262Z" fill="#4b3026"/><path d="M196 166 C216 112 258 100 300 100 C342 100 384 112 404 166 C360 138 240 138 196 166Z" fill="#241a18"/>'''+eye(255,212,40,-9,4,9,lid)+eye(341,212,40,-9,4,9,.1 if e=='doubt' else lid)+brows(e,255,341,154,30)+f'<path d="M296 226 C270 232 262 262 286 264 C298 264 306 258 308 250" fill="{SK}" {st()}/>'+mouth(e,300,314,38)+headset(440,244,350,352)+strings(392)
def h3(e):
    lid={'calm':.2,'hype':0,'doubt':.4}[e]
    GB='#c9c5bd'
    return f'''<path d="M118 232 C112 84 200 22 300 20 C400 22 488 84 482 232 C480 340 410 398 300 400 C190 398 120 340 118 232Z" fill="{OR}" {st()}/><path d="M392 42 C476 86 490 170 482 232 C480 320 430 372 372 390 C440 300 456 140 392 42Z" fill="#cf5f17"/><path d="M160 236 C156 130 220 84 300 84 C380 84 444 130 440 236 C438 320 380 364 300 366 C220 364 162 320 160 236Z" fill="{SK}" {st()}/>
<path d="M162 250 C168 330 226 364 300 366 C374 364 432 330 438 250 C424 284 402 290 372 276 C340 262 260 262 228 276 C198 290 176 284 162 250Z" fill="{GB}" {st()}/><path d="M176 190 C160 130 220 86 300 84 C380 86 440 130 424 190 C410 150 372 128 300 128 C228 128 190 150 176 190Z" fill="{GB}" {st(5)}/>'''+eye(240,214,50,10,2,13,lid,w=10)+eye(360,214,50,-10,2,13,.1 if e=='doubt' else lid,w=10)+f'<path d="M290 210 Q300 200 310 210 M190 206 L164 198 M410 206 L436 198" {st(10)} fill=none />'+brows(e,240,360,148,30,'#8f8a82',13)+f'<path d="M288 262 Q300 274 312 262" fill=none {st()}/>'+mouth(e,300,304,34)+headset(478,232,370,336)+strings(388)
def h4(e):
    lid={'calm':0,'hype':0,'doubt':.4}[e]; C2='#5a6b8c'
    ns=lambda s:s
    e1=lambda x:{'calm':f'<ellipse cx={x} cy=226 rx=13 ry=19 fill="{O}"/><circle cx={x-4} cy=218 r=5 fill="#fff"/>','hype':f'<path d="M{x-20} 232 Q{x} 202 {x+20} 232" fill=none stroke="{O}" stroke-width=10 stroke-linecap=round />','doubt':(f'<path d="M{x-18} 226 h36" stroke="{O}" stroke-width=10 stroke-linecap=round />' if x<300 else f'<ellipse cx={x} cy=222 rx=14 ry=21 fill="{O}"/><circle cx={x-4} cy=213 r=5 fill="#fff"/>')}[e]
    return f'''<path d="M142 120 Q142 40 222 40 L378 40 Q458 40 458 120 L458 320 Q458 400 378 400 L222 400 Q142 400 142 320Z" fill="{C2}"/><path d="M400 43 Q458 52 458 120 L458 320 Q458 388 400 397Z" fill="#4a5976"/><path d="M180 152 Q180 92 240 92 L360 92 Q420 92 420 152 L420 302 Q420 362 360 362 L240 362 Q180 362 180 302Z" fill="{CR}"/><path d="M194 158 Q194 106 246 106 L354 106 Q406 106 406 158 L406 296 Q406 348 354 348 L246 348 Q194 348 194 296Z" fill="{SK}"/><path d="M194 158 Q194 106 246 106 L354 106 Q406 106 406 158 Q370 136 330 150 Q260 168 194 158Z" fill="#33221d"/><path d="M194 250 L194 296 Q194 348 246 348 L354 348 Q406 348 406 296 L406 250 Q396 286 356 276 Q300 262 244 276 Q204 286 194 250Z" fill="#33221d" opacity=.92 /><rect x=252 y=280 width=96 height=44 rx=22 fill="{SK}"/>'''+e1(252)+e1(348)+brows(e,252,348,184,20,'#33221d',9)+f'<ellipse cx=300 cy=254 rx=15 ry=10 fill="{SD}"/>'+mouth(e,300,{'calm':296,'hype':294,'doubt':296}[e],22)+f'<path d="M456 262 C452 330 410 340 366 326" fill=none stroke="#33384a" stroke-width=8 stroke-linecap=round /><rect x=434 y=184 width=46 height=84 rx=22 fill="{OR}"/><rect x=344 y=314 width=36 height=22 rx=11 fill="#33384a"/>'+'<path d="M266 384 v64 M334 384 v58" stroke="#f6efe2" stroke-width=9 stroke-linecap=round />'
b4=body('#5a6b8c','#4a5976').replace(f'stroke="{O}"','stroke="#3b4762"')
N=[('1','NIGHT SHIFT','Your Hood, made friendly. Face still hidden, but round warm eyes and a grin.',body(hand='#2a2030'),h1,'#f4a14b'),('2','THE REGULAR','A sitcom guy in a hoodie: tired eyes, beard, dry humour. Most adult and most believable.',body(),h2,'#6fb7c4'),('3','THE VET','Grey beard, big glasses, seen every box score since 1985. Funny, warm and trusted.',body(OR,'#cf5f17'),h3,'#f2c75c'),('4','THE SOFTIE','Rounded shapes with almost no outlines. Warm and modern, the gentlest of the four.',b4,h4,'#e98b6b')]
def sv(c,vb): return f'<svg viewBox="{vb}">{c}</svg>'
h='''<!doctype html><meta charset=utf8><style>@font-face{font-family:B;src:url(/home/claude/courtside-media/studio/fonts/BSD900.ttf)}@font-face{font-family:P;src:url(/home/claude/courtside-media/studio/fonts/Plex600.ttf)}body{margin:0;background:#07090f;color:#f4f1eb;font-family:P;width:2000px}.g{display:grid;grid-template-columns:1fr 1fr;gap:34px 32px;padding:36px}.f{height:660px;border-radius:20px;overflow:hidden;display:flex}.m{flex:1;display:flex;align-items:flex-end;justify-content:center}.m svg{height:650px}.e{width:212px;background:#0003;display:flex;flex-direction:column;justify-content:space-evenly;align-items:center;font-size:22px;color:#1d1614;text-align:center}.e svg{height:176px;display:block}h2{font:900 56px B;margin:14px 0 2px;line-height:1}h2 b{color:#ff6b1a;margin-right:14px}p{font-size:26px;margin:0;color:#a9afbd;line-height:1.35}</style><div class=g>'''
k=0
import re
def uniq(s):
    global k; k+=1; return re.sub(r'(id="c|url\(#c)',lambda m:m.group(1)+f'{k}_',s)
for n,t,p,b,hd,bg in N:
    h+=f'<div><div class=f style="background:{bg}"><div class=m>{uniq(sv(b+hd("calm"),"10 0 520 606"))}</div><div class=e>'+''.join(f'<div>{uniq(sv(hd(x),"108 10 400 404"))}{l}</div>' for x,l in(('hype','Found one'),('doubt','Not buying it'),('calm','Listening')))+f'</div></div><h2><b>{n}</b>{t}</h2><p>{p}</p></div>'
open('board.html','w').write(h+'</div>')
