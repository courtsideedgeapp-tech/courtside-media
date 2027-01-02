import sys,json,subprocess,numpy as np,cv2,soundfile as sf,os
from PIL import Image,ImageDraw,ImageFont
mode=sys.argv[1]; V=mode=='short'; only=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
L=json.load(open(f'{mode}_t.json')); FPS=30
F='/home/claude/courtside-media/studio/fonts/'
def ft(n,s): return ImageFont.truetype(F+n+'.ttf',s)
if V: W,H=1080,1920; WIN=(50,236,980,900); CW=430; 
else: W,H=1920,1080; WIN=(40,112,1340,828); CW=1120
GREEN,RED,ORG,GOLD,INK,MUT=(53,197,133),(229,72,77),(255,107,26),(245,198,66),(244,241,235),(150,156,168)
shots={}
def shot(n):
    if n not in shots: shots[n]=cv2.cvtColor(cv2.imread(f'shots/{n}.png'),cv2.COLOR_BGR2RGB)
    return shots[n]
# timeline
t=0.25; gap=0.22; ev=[]; 
for i,l in enumerate(L):
    l['t0']=t; l['t1']=t+l['dur']
    for f,e in l['ev']: ev.append((t+f*l['dur'],e))
    t=l['t1']+(0.75 if l.get('verdict') else gap)+(1.3 if l.get('end') else 0)
T=t
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
# state tracks
cam=[];cur=[];img=[];hl=[];clk=[]
s=dict(y=0,z=1.0);c=(W/4,300);
for tt,e in ev:
    if 'img' in e: img.append((tt,e['img']))
    if 'y' in e or 'z' in e:
        s=dict(y=e.get('y',s['y']),z=e.get('z',s['z'])); cam.append((tt,(s['y'],s['z']),bool('img' in e and 'y' in e and e.get('click'))))
    if 'hl' in e: hl.append((tt,e['hl']))
    elif 'img' in e: hl.append((tt,None))
    if 'cur' in e: cur.append((tt,tuple(e['cur'])))
    if e.get('click'): clk.append(tt)
def track(tr,t,dur):
    v=None
    prev=tr[0][1]; 
    val=np.array(prev,float)
    for k,x in enumerate(tr):
        if t<x[0]: break
        tgt=np.array(x[1],float); a=1.0 if (len(x)>2 and x[2]) or k==0 else ease((t-x[0])/dur); val=val+(tgt-val)*a if a<1 else tgt
    return val
def last(tr,t):
    r=None
    for x in tr:
        if x[0]<=t: r=x
    return r
def cover(im): return im
bg=Image.new('RGB',(W,H),(8,10,16)); d=ImageDraw.Draw(bg)
yy,xx=np.mgrid[0:H,0:W]; g=Image.fromarray((np.clip(1-np.hypot(xx/W,yy/H)/0.75,0,1)**2*90).astype(np.uint8))
bg=Image.composite(Image.new('RGB',(W,H),(60,28,10)),bg,g)
logo=Image.open('/home/claude/courtside-media/studio/logo.png').convert('RGBA')
def text(d,xy,s,f,fill,anchor='la'): d.text(xy,s,font=f,fill=fill,anchor=anchor)
def fit(s,n,sz,w):
    while ft(n,sz).getlength(s)>w: sz-=2
    return ft(n,sz)
cache={}
def chrome(i,t):
    """static overlay by state: index of line, items shown, verdict"""
    l=L[i]; tag=game=who=prop=None; items=[]; verd=None
    for j in range(i+1):
        m=L[j]
        tag=m.get('tag',tag)
        if m.get('reset'): items=[];verd=None;game,who,prop=m['game'],m['who'],m['prop']
        st=m['t0']+m['dur']*0.45
        for k in('pro','con'):
            if m.get(k) and t>=st: items.append((k,m[k],st))
        if m.get('verdict') and t>=m['t0']+m['dur']*m['verdict'][2]: verd=(m['verdict'],m['t0']+m['dur']*m['verdict'][2])
        if m.get('end'): items=[];verd=None;who=None
    if V: who,prop,game='JULIAN STRAWTHER','OVER 13.5 PTS','KNICKS @ NUGGETS'
    end=l.get('end')
    key=(tag,who,len(items),verd is not None,bool(end))
    if key not in cache:
        im=bg.copy(); d=ImageDraw.Draw(im)
        lg=logo.copy(); 
        if V:
            lg.thumbnail((150,150)); im.paste(lg,(50,48),lg)
            text(d,(220,62),'LIVE RESEARCH' if not verd else 'THE VERDICT',ft('Plex700',30),ORG)
            text(d,(220,100),"WHY HE'S THE PICK" ,ft('BSD900',100),INK)
            x0,y0,x1,y1=50,1330,1030,1730
            items_f=ft('Plex600',38);rh=66
            d.rounded_rectangle((x0,y0,x1,y1),24,fill=(18,22,32),outline=(44,50,66),width=2)
            n='FULL BREAKDOWN ON THE CHANNEL' if end else 'THE CASE SO FAR'
            text(d,(x0+32,y0+24),n,ft('Plex700',28),ORG)
            if end:
                text(d,(540,y0+150),'FREE RESEARCH APP',ft('BSD900',92),INK,'mm'); text(d,(540,y0+235),'Invite-only. Comment INVITE for a code.',ft('Plex600',36),GOLD,'mm')
            yy=y0+76
        else:
            lg.thumbnail((84,84)); im.paste(lg,(40,14),lg)
            d.rounded_rectangle((142,30,142+ft('Plex700',26).getlength(tag)+44,82),12,fill=GREEN if tag=='THE PICK' else ORG); text(d,(164,56),tag,ft('Plex700',26),(12,12,16),'lm')
            if who: text(d,(142+ft('Plex700',26).getlength(tag)+74,56),game,ft('BSD800',46),INK,'lm')
            text(d,(1880,56),'SATURDAY, JAN 2',ft('Plex600',26),MUT,'rm')
            x0,y0,x1,y1=1404,112,1880,940; rh=74; items_f=ft('Plex600',29)
            d.rounded_rectangle((x0,y0,x1,y1),24,fill=(18,22,32),outline=(44,50,66),width=2)
            if who:
                text(d,(x0+28,y0+26),'THE CASE',ft('Plex700',24),ORG)
                text(d,(x0+28,y0+58),who,fit(who,'BSD900',70,420),INK); text(d,(x0+28,y0+134),prop,ft('BSD800',46),GOLD)
                d.line((x0+28,y0+204,x1-28,y0+204),fill=(50,56,72),width=2)
            elif end:
                text(d,(x0+28,y0+26),'GET IN',ft('Plex700',24),ORG)
                for k,s_ in enumerate(['FREE','RESEARCH','APP']): text(d,(x0+28,y0+70+k*88),s_,ft('BSD900',100),INK)
                for k,s_ in enumerate(['Invite-only right now.','Details in the','description below.']): text(d,(x0+28,y0+380+k*44),s_,ft('Plex600',34),GOLD if k==0 else INK)
                text(d,(x0+28,y1-96),'Research, not betting advice. 19+',ft('Plex500',24),MUT)
            else:
                text(d,(x0+28,y0+26),'TONIGHT',ft('Plex700',24),ORG)
                for k,s_ in enumerate(['10 GAMES','2 DEEP DIVES','1 PICK']): text(d,(x0+28,y0+70+k*92),s_,ft('BSD900',88),[INK,INK,GOLD][k])
                text(d,(x0+28,y1-96),'Lines as of 3:22 AM ET',ft('Plex500',24),MUT)
            yy=y0+226
        d.rounded_rectangle((WIN[0]-3,WIN[1]-3,WIN[0]+WIN[2]+3,WIN[1]+WIN[3]+3),20,outline=(70,76,94),width=3)
        for k,(kind,s_,st) in enumerate(items):
            col=GREEN if kind=='pro' else RED; y=yy+k*rh; r=20 if V else 18; cy=y+(30 if V else 34)
            d.ellipse((x0+30,cy-r,x0+30+2*r,cy+r),fill=col); cx=x0+30+r
            if kind=='pro': d.line((cx-9,cy+1,cx-2,cy+8,cx+10,cy-8),fill=(10,12,16),width=5)
            else: d.line((cx-8,cy-8,cx+8,cy+8),fill=(10,12,16),width=5); d.line((cx+8,cy-8,cx-8,cy+8),fill=(10,12,16),width=5)
            text(d,(x0+86,cy),s_,fit(s_,'Plex600',38 if V else 29,x1-x0-110),INK,'lm')
        text(d,(W//2,H-(150 if V else 26)),'Research, not betting advice. 19+' ,ft('Plex500',26 if V else 20),(110,116,130),'mm')
        cache[key]=np.array(im)
    return cache[key],items,verd
caps={}
def caption(l,t):
    ws=l['cap'].split(); n=5 if V else 9; ch=[];cu=[]
    for w in ws:
        cu.append(w)
        if len(cu)>=n or (w[-1] in '.?!,' and len(cu)>=3): ch.append(' '.join(cu));cu=[]
    if cu:
        if len(cu)<2 and ch: ch[-1]+=' '+' '.join(cu)
        else: ch.append(' '.join(cu))
    tot=sum(len(c) for c in ch); x=(t-l['t0'])/l['dur']*tot; a=0
    for c in ch:
        a+=len(c)
        if x<a: break
    if c not in caps:
        f=fit(c,'Plex700',50 if V else 44,960 if V else 1780); w=f.getlength(c); im=Image.new('RGBA',(int(w)+56,86 if V else 76),(0,0,0,0)); dd=ImageDraw.Draw(im); dd.rounded_rectangle((0,0,im.width-1,im.height-1),16,fill=(244,241,235,255)); dd.text((im.width/2,im.height/2),c,font=f,fill=(12,14,20),anchor='mm'); caps[c]=np.array(im)
    return caps[c]
def blit(fr,a,x,y,al=1.0):
    h,w=a.shape[:2]; x=int(x);y=int(y); x0=max(x,0);y0=max(y,0);x1=min(x+w,W);y1=min(y+h,H)
    if x1<=x0 or y1<=y0: return
    s=a[y0-y:y1-y,x0-x:x1-x]; m=(s[...,3:4].astype(np.float32)/255*al); r=fr[y0:y1,x0:x1]; fr[y0:y1,x0:x1]=(r*(1-m)+s[...,:3]*m).astype(np.uint8)
ci=Image.new('RGBA',(160,200),(0,0,0,0)); cd=ImageDraw.Draw(ci); cd.polygon([(16,10),(16,138),(48,108),(70,160),(94,150),(72,100),(116,98)],fill=(255,255,255,255),outline=(10,10,14,255),width=8); CUR=np.array(ci.resize((48,60) if not V else (60,75),Image.LANCZOS))
def stamp(v):
    col=tuple(int(v[1][i:i+2],16) for i in(1,3,5)); im=Image.new('RGBA',(640,260),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((10,10,630,250),30,fill=(10,12,18,235),outline=col+(255,),width=14); d.text((320,128),v[0],font=ft('BSD900',200),fill=col+(255,),anchor='mm'); return im.rotate(7,expand=True,resample=Image.BICUBIC)
st={}
wx,wy,ww,wh=WIN; sc0=ww/CW
def frame(t):
    i=0
    for j,l in enumerate(L):
        if t>=l['t0']: i=j
    l=L[i]; base,items,verd=chrome(i,t); fr=base.copy()
    im=shot((last(img,t) or img[0])[1]); ps=im.shape[1]/CW
    y,z=track(cam,t,0.8); cw=CW/z; chh=wh/sc0/z; hh=im.shape[0]/ps; y=min(max(y,0),hh-chh)
    cx,cy=track(cur,t,0.6); x=min(max(cx-cw/2,0),CW-cw) if z>1.001 else 0
    M=np.array([[sc0*z/ps,0,-x*sc0*z],[0,sc0*z/ps,-y*sc0*z]],np.float32)
    win=cv2.warpAffine(im,M,(ww,wh),flags=cv2.INTER_AREA if sc0*z/ps<1 else cv2.INTER_LINEAR)
    h=last(hl,t)
    if h and h[1]:
        a=ease((t-h[0]-0.25)/0.35)
        if a>0:
            bx=[int((h[1][0]-x)*sc0*z)-6,int((h[1][1]-y)*sc0*z)-6,int((h[1][0]+h[1][2]-x)*sc0*z)+6,int((h[1][1]+h[1][3]-y)*sc0*z)+6]; bx=[max(bx[0],3),max(bx[1],3),min(bx[2],ww-4),min(bx[3],wh-4)]
            if bx[3]>bx[1]:
                dk=cv2.convertScaleAbs(win,alpha=1-0.45*a); dk[bx[1]:bx[3],bx[0]:bx[2]]=win[bx[1]:bx[3],bx[0]:bx[2]]; win=dk
                cv2.rectangle(win,(bx[0],bx[1]),(bx[2],bx[3]),(255,198,66),4,cv2.LINE_AA)
    px=(cx-x)*sc0*z;py=(cy-y)*sc0*z
    for c in clk:
        if 0<=t-c<0.45: q=(t-c)/0.45; cv2.circle(win,(int(px),int(py)),int(10+60*q),(255,140,50),max(1,int(7*(1-q))),cv2.LINE_AA)
    fr[wy:wy+wh,wx:wx+ww]=win
    if 0<py<wh-20: blit(fr,CUR,wx+px-4,wy+py-4)
    if l.get('end'): pass
    if verd:
        q=t-verd[1]; k=verd[0][0]
        if k not in st: st[k]=stamp(verd[0])
        s=1+0.9*(1-ease(q/0.16)); a=ease(q/0.1); g=st[k]; g=g.resize((int(g.width*s*(0.95 if V else .62)),int(g.height*s*(0.95 if V else .62)))) if q<0.3 else g.resize((int(g.width*(0.95 if V else .62)),int(g.height*(0.95 if V else .62))))
        cxs,cys=(540,930) if V else (1642,820); blit(fr,np.array(g),cxs-g.width/2,cys-g.height/2,a)
    if l['t0']<=t<l['t1']+0.2:
        c=caption(l,min(t,l['t1']-0.01)); blit(fr,c,W/2-c.shape[1]/2,1180 if V else 964)
    return fr
if only:
    for k,x in enumerate(only): Image.fromarray(frame(x)).save(f'f_{mode}_{k}.jpg',quality=88)
    print(T,[round(l['t0'],1) for l in L]); sys.exit()
# audio
sr=24000; A=np.zeros(int((T+.1)*sr),np.float32)
for i,l in enumerate(L):
    a,_=sf.read(f"vo/{'s' if V else 'l'}_{i}.wav",dtype='float32'); o=int(l['t0']*sr); A[o:o+len(a)]+=a
A*=0.85/np.abs(A).max()
def add(tt,s): o=int(tt*sr); n=min(len(s),len(A)-o); A[o:o+n]+=s[:n]
n=np.arange(int(.03*sr)); click=np.random.default_rng(1).normal(0,1,len(n)).astype(np.float32)*np.exp(-n/120)*.12
n=np.arange(int(.35*sr)); hit=(np.sin(2*np.pi*(70*n/sr+30*np.exp(-n/2000)))*np.exp(-n/2200)*.6).astype(np.float32)
for c in clk: add(c,click)
for l in L:
    if l.get('verdict'): add(l['t0']+l['dur']*l['verdict'][2],hit)
sf.write(f'{mode}.wav',np.clip(A,-1,1),sr)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',f'{mode}.wav','-stream_loop','-1','-i','/home/claude/courtside-media/studio/beat.wav','-filter_complex','[2:a]volume=0.07[b];[1:a][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5[a]','-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',f'out/{mode}.mp4'],stdin=subprocess.PIPE)
for k in range(int(T*FPS)): p.stdin.write(frame(k/FPS).tobytes())
p.stdin.close(); p.wait(); print('done',T)
