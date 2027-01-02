import shadow,re,math
def glow(p,extra=''): return f'<g fill="#ff8420" stroke="#ff8420" filter="url(#g1)">{p}</g><g fill="#ff9a30" stroke="#ff9a30" filter="url(#g2)" opacity=".85">{p}</g><g fill="url(#eye)" stroke="none">{p}</g>{extra}'
def P(d): return f'<path d="{d}" stroke-width="0"/>'
V={}
V['SLITS']=('Thin lines of light. Calm, sharp, hard to read.',glow(P('M236 262 Q270 250 302 260 Q272 267 236 262Z')+P('M388 262 Q354 250 322 260 Q352 267 388 262Z')))
V['EMBERS']=('Two small points of light. The simplest and most mysterious.',glow('<circle cx="274" cy="260" r="9" stroke-width="0"/><circle cx="350" cy="260" r="9" stroke-width="0"/>'))
V['THE LOOK']=('The first Hood\'s angle with no pupils. Confident, not angry.',glow(P('M240 250 L300 262 Q296 280 272 280 Q246 276 240 250Z')+P('M384 250 L324 262 Q328 280 352 280 Q378 276 384 250Z')))
V['ONE EYE']=('Half his face stays lost in the dark.',glow(P('M322 260 Q350 240 386 256 Q378 280 350 280 Q328 278 322 260Z'),'<circle cx="350" cy="263" r="8" fill="#1a0b05"/>'))
b=''.join(f'<rect x="{242+i*12}" y="{260-h/2}" width="6" height="{h}" rx="3" stroke-width="0"/>' for i,h in enumerate([8,16,30,20,44,62,38,70,46,28,40,18,10]))
V['THE VOICE']=('No eyes at all. His voice lights up in the dark as he talks.',glow(b).replace('fill="url(#eye)" stroke="none"','fill="#ffc050" stroke="none"'))
V['CRESCENTS']=('Curved like a grin. The warmest and friendliest.',glow('<path d="M240 270 Q270 236 300 270" fill="none" stroke-width="9" stroke-linecap="round"/><path d="M324 270 Q354 236 384 270" fill="none" stroke-width="9" stroke-linecap="round"/>').replace('fill="url(#eye)" stroke="none"','fill="none" stroke="#ffc050"'))
shadow.eye=lambda *a,**k:'@@'
base=shadow.man('calm'); i=base.index('@@'); 
h='''<!doctype html><meta charset=utf8><style>@font-face{font-family:B;src:url(/home/claude/courtside-media/studio/fonts/BSD900.ttf)}@font-face{font-family:P;src:url(/home/claude/courtside-media/studio/fonts/Plex600.ttf)}body{margin:0;background:#07090f;color:#f4f1eb;font-family:P;width:2000px}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:30px 26px;padding:36px}.f{height:640px;border-radius:20px;border:1px solid #2b3142;background:radial-gradient(circle at 30% 40%,#7a340c,#2a140a 45%,#0a0d15 78%);overflow:hidden;display:flex;justify-content:center;align-items:flex-end}svg{height:640px;display:block}h2{font:900 50px B;margin:12px 0 2px;line-height:1}h2 b{color:#ff6b1a;margin-right:12px}p{font-size:25px;margin:0;color:#a9afbd;line-height:1.35}</style><div class=g>'''
for n,(t,(d,e)) in enumerate(V.items(),1):
    c=base[:i]+e+base[i:].replace('@@','')
    h+=f'<div><div class=f><svg viewBox="70 0 480 510">{shadow.D}{c}</svg></div><h2><b>{n}</b>{t}</h2><p>{d}</p></div>'
open('board.html','w').write(h+'</div>')
