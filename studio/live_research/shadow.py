import locs
from locs import loc,ribs
D=locs.D.replace('</defs>','''<linearGradient id="dk" gradientUnits="userSpaceOnUse" x1="120" y1="40" x2="500" y2="430"><stop offset="0" stop-color="#262c3b"/><stop offset=".4" stop-color="#151a26"/><stop offset="1" stop-color="#090c13"/></linearGradient>
<linearGradient id="dkb" gradientUnits="userSpaceOnUse" x1="40" y1="400" x2="560" y2="640"><stop offset="0" stop-color="#232938"/><stop offset=".5" stop-color="#121722"/><stop offset="1" stop-color="#070a10"/></linearGradient>
<linearGradient id="lin" gradientUnits="userSpaceOnUse" x1="170" y1="0" x2="460" y2="0"><stop offset="0" stop-color="#ff8a36"/><stop offset=".4" stop-color="#c9500f"/><stop offset="1" stop-color="#4a1c06"/></linearGradient>
<radialGradient id="void" gradientUnits="userSpaceOnUse" cx="312" cy="250" r="170"><stop offset="0" stop-color="#0b0809"/><stop offset="1" stop-color="#030305"/></radialGradient>
<linearGradient id="kn" gradientUnits="userSpaceOnUse" x1="205" y1="0" x2="420" y2="0"><stop offset="0" stop-color="#4a2410"/><stop offset=".3" stop-color="#1f120d"/><stop offset="1" stop-color="#0a0708"/></linearGradient>
<linearGradient id="eye" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a2a"/><stop offset=".55" stop-color="#ffc050"/><stop offset="1" stop-color="#ffe3a0"/></linearGradient>
<linearGradient id="ck" gradientUnits="userSpaceOnUse" x1="215" y1="0" x2="290" y2="0"><stop offset="0" stop-color="#b4602c" stop-opacity=".8"/><stop offset="1" stop-color="#5a2c16" stop-opacity="0"/></linearGradient></defs>''')
D=D.replace('<filter id="g1" x="-80%" y="-80%" width="260%" height="260%">','<filter id="g1" filterUnits="userSpaceOnUse" x="60" y="60" width="500" height="420">').replace('<filter id="g2" x="-30%" y="-30%" width="160%" height="160%">','<filter id="g2" filterUnits="userSpaceOnUse" x="60" y="60" width="500" height="420">')
# darker hair
D=D.replace('<stop offset="0" stop-color="#4a2b1d"/><stop offset=".4" stop-color="#2a1914"/><stop offset="1" stop-color="#171010"/>','<stop offset="0" stop-color="#2c1a14"/><stop offset=".4" stop-color="#150e0d"/><stop offset="1" stop-color="#09080a"/>')
E='stroke="url(#edge)" stroke-linejoin="round" stroke-linecap="round" fill="none"'
def eye(cx,cy,top,bot,sg,px=-6,pup=True,i=0):
    # relaxed almond: outer corner sits slightly lower than inner -> calm, not angry
    w=33; out=cx-w*sg; inn=cx+w*sg
    p=f'M{out} {cy-top*.28+3} Q{cx} {cy-top*1.15} {inn} {cy-top*.28} C{inn+1*sg} {cy+bot*.9} {cx+15*sg} {cy+bot*1.15} {cx} {cy+bot*1.15} C{cx-16*sg} {cy+bot*1.15} {out-1*sg} {cy+bot*.9} {out} {cy-top*.28+3}Z'
    s=f'<path d="{p}" fill="#ff8420" filter="url(#g1)"/><path d="{p}" fill="#ff9a30" filter="url(#g2)" opacity=".8"/><path d="{p}" fill="url(#eye)"/>'
    if pup: s+=f'<clipPath id="e{i}"><path d="{p}"/></clipPath><g clip-path="url(#e{i})"><circle cx="{cx+px}" cy="{cy+bot*.22}" r="{min(11,bot*.62)}" fill="#1a0b05"/><circle cx="{cx+px-4}" cy="{cy+bot*.02}" r="{min(3.4,bot*.2)}" fill="#fff3d0"/></g>'
    return s
def man(m='calm',bg=True):
    s=f'''<path d="M30 660 C34 524 84 456 190 428 L262 400 L362 400 L432 428 C532 456 580 524 586 660Z" fill="url(#dkb)"/><path d="M30 660 C34 524 84 456 190 428" {E} stroke-width="6"/><path d="M112 660 C116 604 122 566 138 530" {E} stroke-width="3" opacity=".5"/>
<path d="M300 14 C196 18 132 108 136 244 C140 344 184 410 246 442 C288 462 340 462 380 442 C442 410 484 344 486 244 C488 112 410 20 300 14Z" fill="url(#dk)"/>
<path d="M308 78 C222 80 180 148 184 248 C188 346 244 420 312 422 C382 420 436 346 440 248 C442 150 396 80 308 78Z" fill="url(#lin)"/>
<path d="M310 90 C236 92 198 156 202 250 C206 338 256 410 312 412 C370 410 420 338 424 250 C426 156 384 92 310 90Z" fill="url(#void)"/>
<path d="M232 236 C232 306 246 340 270 364 C284 378 298 386 312 388 C290 372 266 340 258 300 C252 272 250 250 250 232Z" fill="url(#ck)" filter="url(#g2)" opacity=".38"/>
<clipPath id="tq"><path d="M218 190 C214 132 250 96 312 94 C374 96 410 132 406 190Z"/></clipPath><path d="M218 190 C214 132 250 96 312 94 C374 96 410 132 406 190Z" fill="url(#kn)"/><g clip-path="url(#tq)" opacity=".5">{ribs(218,406,90,186,13,0)}</g>
'''
    F=[([(208,200),(186,270),(190,340),(232,420)],18),([(216,200),(202,280),(212,350),(258,424)],18),([(226,204),(220,280),(232,350),(282,428)],15),([(416,200),(438,270),(434,340),(392,420)],18),([(408,200),(422,280),(412,350),(366,424)],18),([(398,204),(404,280),(392,350),(342,428)],15)]
    s+='<clipPath id="op"><path d="M308 78 C222 80 180 148 184 248 C188 346 244 420 312 422 C382 420 436 346 440 248 C442 150 396 80 308 78Z"/></clipPath><g clip-path="url(#op)">'+''.join(loc(p,wd) for p,wd in F)+'</g>'
    s+=f'''<path d="M210 176 C250 158 374 158 414 176 Q421 180 420 190 L417 212 Q415 221 406 218 C364 204 260 204 218 218 Q209 221 207 212 L204 190 Q203 180 210 176Z" fill="url(#kn)"/><g opacity=".6">{ribs(212,412,166,208,17,-6)}</g><path d="M207 212 L204 190 Q203 180 210 176 C236 165 270 161 300 161" {E} stroke-width="3.5"/>'''
    if m=='num':
        t='<text x="312" y="296" font-family="B" font-size="84" text-anchor="middle" '
        s+=t+'fill="#ff8420" filter="url(#g1)">9/10</text>'+t+'fill="#ff9a30" filter="url(#g2)" opacity=".8">9/10</text>'+t+'fill="url(#eye)">9/10</text>'
    else:
        a,b={'calm':((8,23),(8,23)),'doubt':((3,11),(12,25)),'hype':((26,27),(26,27))}[m]
        s+=eye(270,258,*a,1,i=1+hash(m)%999)+eye(354,258,*b,-1,i=1001+hash(m)%999)
    s+=f'''<path d="M300 14 C196 18 132 108 136 244 C138 300 154 348 180 384 C166 336 164 292 168 246 C166 140 216 66 308 64 C404 66 458 142 456 246 C458 292 456 336 444 384 C470 348 484 300 486 244 C488 112 410 20 300 14Z" fill="url(#dk)"/><path d="M180 384 C154 348 138 300 136 244 C132 108 196 18 300 14" {E} stroke-width="6.5"/><path d="M176 366 C164 326 164 290 168 246 C166 140 216 66 308 64" {E} stroke-width="3" opacity=".85"/><path d="M206 84 C180 118 164 164 158 214" {E} stroke-width="2.5" opacity=".4"/><path d="M302 16 C348 34 388 62 412 104" stroke="#000" stroke-opacity=".4" stroke-width="4" fill="none"/>'''
    return s
def svg(m,vb='0 0 620 640'): return f'<svg viewBox="{vb}">{D}{man(m)}</svg>'
if __name__=='__main__':
    locs.svg=svg; src=open('locs.py').read(); src=src[src.index("    h='''<!doctype"):]
    src=src.replace("'Numbers light up in his glasses'","'His eyes turn into the number'").replace("'One lens narrows'","'One eye narrows'").replace("'Lenses go wide and flare'","'Eyes go wide and flare'").replace('120 10 384 440','118 4 390 448')
    import textwrap; exec(textwrap.dedent(src))
