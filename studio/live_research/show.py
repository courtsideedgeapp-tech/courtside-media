import sys,json,subprocess,numpy as np,cv2,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
FPS=30;W,H=1920,1080;sr=24000
F='/home/claude/courtside-media/studio/fonts/'
_f={}
def ft(n,s):
    if (n,s) not in _f: _f[(n,s)]=ImageFont.truetype(F+n+'.ttf',s)
    return _f[(n,s)]
L=json.load(open('show_t.json')); only=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
t=0.35
for l in L: l['t0']=t; l['t1']=t+l['dur']; t=l['t1']+.16+l.get('tail',0)
T=t
VO=np.zeros(int((T+.2)*sr),np.float32)
for i,l in enumerate(L):
    a,_=sf.read(f'vo2/s_{i}.wav',dtype='float32'); o=int(l['t0']*sr); VO[o:o+len(a)]+=a
VO*=.85/np.abs(VO).max()
# spectrum bars
NB=13;win=1024;edges=np.geomspace(110,4200,8)
def spec(t):
    o=int(t*sr)-win//2; x=np.zeros(win,np.float32); a=max(o,0);b=min(o+win,len(VO))
    if b>a: x[a-o:b-o]=VO[a:b]
    m=np.abs(np.fft.rfft(x*np.hanning(win))); fr=np.fft.rfftfreq(win,1/sr)
    return np.array([m[(fr>=edges[k])&(fr<edges[k+1])].mean() for k in range(7)])
NF=int(T*FPS)+1; S=np.array([spec(k/FPS) for k in range(NF)]); S/=np.percentile(S,97,axis=0)+1e-6; S=np.clip(S,0,1.15)**.6
B=np.zeros_like(S); 
for k in range(NF): B[k]=S[k] if k==0 else np.maximum(S[k],B[k-1]*.72)
A=np.array([np.sqrt(np.mean(VO[max(int(k/FPS*sr)-500,0):int(k/FPS*sr)+500]**2)) for k in range(NF)]); A=np.clip(A/np.percentile(A,95),0,1); A=np.convolve(A,np.ones(5)/5,'same')
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def out(x): x=min(max(x,0),1); return 1-(1-x)**3
# host
def prem(n): a=np.array(Image.open(n)).astype(np.float32); a[...,:3]*=a[...,3:]/255; return a
HB,HH=prem('h_body.png'),prem('h_head.png')
CX,CY=312,258
def facetext(s):
    sz=92
    while ft('BSD900',sz).getlength(s)>168: sz-=2
    im=Image.new('L',(460,300),0); ImageDraw.Draw(im).text((230,150),s,font=ft('BSD900',sz*2),fill=255,anchor='mm') if 0 else None
    im=Image.new('L',(920,600),0); ImageDraw.Draw(im).text((460,300),s,font=ft('BSD900',sz*2),fill=255,anchor='mm'); return np.array(im)
ftc={}
grad=np.linspace(0,1,600)[:,None,None]
def face(k,t,l):
    """returns mask 600x920 (2x host units) centred on face"""
    st=None
    for a,b,s in l.get('face',[]):
        if l['t0']+a*l['dur']<=t<l['t0']+b*l['dur']: st=(s,t-(l['t0']+a*l['dur']),l['t0']+b*l['dur']-t)
    m=np.zeros((600,920),np.uint8)
    if st and st[0]!='_':
        if st[0] not in ftc: ftc[st[0]]=facetext(st[0])
        q=min(out(st[1]/.16),out(st[2]/.1)); sc=.55+.45*q+.22*np.exp(-st[1]*14)*(st[1]>.05)
        M=np.float32([[sc,0,460*(1-sc)],[0,sc*max(q,.05),300*(1-sc*max(q,.05))]]); return cv2.warpAffine(ftc[st[0]],M,(920,600)),1.0
    fl=ease(st[1]/.15) if st else 0
    order=[6,5,4,3,2,1,0,1,2,3,4,5,6]
    for i in range(NB):
        v=B[min(k,NF-1)][order[i]]*(1-.045*abs(i-6)*2); idle=.5+.5*np.sin(t*2.6+i*.7)
        h=(7+5*idle+78*v)*(1-fl)+4*fl; x=460+(i-6)*24
        cv2.rectangle(m,(int(x-6),int(300-h)),(int(x+6),int(300+h)),255,-1,cv2.LINE_AA); cv2.circle(m,(int(x),int(300-h)),6,255,-1,cv2.LINE_AA); cv2.circle(m,(int(x),int(300+h)),6,255,-1,cv2.LINE_AA)
    return m,.55+.45*float(B[min(k,NF-1)].mean())
def host(fr,k,t,l,x0,y0,s):
    """draw host with host-unit origin at x0,y0 scale s"""
    amp=float(A[min(k,NF-1)]); bre=np.sin(t*1.5)*3; rot=np.sin(t*.9)*1.3+np.sin(t*2.3)*.5+amp*.9
    for a,b,q in l.get('face',[]):
        if q=='_' and l['t0']+a*l['dur']<=t<l['t0']+b*l['dur']: rot+=5*ease((t-l['t0']-a*l['dur'])/.25)
    px,py=312,452; th=np.deg2rad(rot); c,sn=np.cos(th)*s,np.sin(th)*s; dy=bre-amp*5
    tx=x0+px*s-(c*px-sn*py); ty=y0+(py+dy)*s-(sn*px+c*py); MH=np.float32([[c,-sn,tx],[sn,c,ty]])
    MB=np.float32([[s,0,x0],[0,s,y0+bre*.5*s]])
    X0,Y0=max(int(x0+30*s),0),max(int(y0-10*s),0); X1,Y1=min(int(x0+600*s),W),H
    reg=fr[Y0:Y1,X0:X1].astype(np.float32); w,h=X1-X0,Y1-Y0
    def warp(src,M,k_): N=M.copy(); N[:,:2]/=k_; N[0,2]-=X0; N[1,2]-=Y0; return cv2.warpAffine(src,N,(w,h),flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR)
    for src,M in((HB,MB),(HH,MH)):
        a=warp(src,M,2.0); reg=reg*(1-a[...,3:]/255)+a[...,:3]
    m,pw=face(k,t,l)
    N=MH@np.float32([[.5,0,CX-230],[0,.5,CY-150],[0,0,1]]); N[0,2]-=X0; N[1,2]-=Y0
    mm=cv2.warpAffine(m,N,(w,h)); 
    sm=cv2.resize(mm,(w//4,h//4),interpolation=cv2.INTER_AREA); g1=cv2.GaussianBlur(sm,(0,0),3.2*s); g2=cv2.GaussianBlur(sm,(0,0),9*s)
    g1=cv2.resize(g1,(w,h)).astype(np.float32)/255; g2=cv2.resize(g2,(w,h)).astype(np.float32)/255
    reg+=g1[...,None]*np.array([255,120,30])*.75*pw+g2[...,None]*np.array([255,90,15])*.9*pw
    f=mm.astype(np.float32)[...,None]/255; reg=reg*(1-f)+f*np.array([255,200,98]); fr[Y0:Y1,X0:X1]=np.clip(reg,0,255)
# backgrounds
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def bgm(cx,cy,r,p): d=np.clip(1-np.hypot((xx-cx)/1.15,yy-cy)/r,0,1)[...,None]**1.7; return (np.array([9,11,18])+d*np.array([132,56,14])*p)
BG=[bgm(1230,420,900,1.0).astype(np.uint8),bgm(1230,420,900,1.35).astype(np.uint8),bgm(1560,560,620,.62).astype(np.uint8)]
logo=Image.open('/home/claude/courtside-media/studio/logo.png').convert('RGBA'); logo.thumbnail((92,92)); LG=np.array(logo)
def blit(fr,a,x,y,al=1.0):
    h,w=a.shape[:2];x=int(x);y=int(y);x0,y0=max(x,0),max(y,0);x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0 or al<=0: return
    s=a[y0-y:y1-y,x0-x:x1-x]; m=s[...,3:4].astype(np.float32)/255*al; r=fr[y0:y1,x0:x1]; fr[y0:y1,x0:x1]=(r*(1-m)+s[...,:3]*m).astype(np.uint8)
tc={}
def txt(s,n,sz,fill,box=None,pad=(22,10),rad=12):
    key=(s,n,sz,fill,box)
    if key not in tc:
        f=ft(n,sz); w=int(f.getlength(s)); a,d=f.getmetrics(); 
        if box: im=Image.new('RGBA',(w+2*pad[0],sz+2*pad[1]+6),(0,0,0,0)); dr=ImageDraw.Draw(im); dr.rounded_rectangle((0,0,im.width-1,im.height-1),rad,fill=box); dr.text((im.width/2,im.height/2),s,font=f,fill=fill,anchor='mm')
        else: im=Image.new('RGBA',(w+12,a+d),(0,0,0,0)); ImageDraw.Draw(im).text((4,0),s,font=f,fill=fill)
        tc[key]=np.array(im)
    return tc[key]
def fit(s,n,sz,w):
    while ft(n,sz).getlength(s)>w: sz-=4
    return sz
shots={}
def shot(n):
    if n not in shots: shots[n]=cv2.cvtColor(cv2.imread(f'shots/{n}.png'),cv2.COLOR_BGR2RGB)
    return shots[n]
WX,WY,WW,WH=40,116,1236,800;CW=1120;sc0=WW/CW
cam=[];img=[];mark=[];tap=[]
s_=dict(y=0,z=1.0)
for l in L:
    for f,e in l.get('ev',[]):
        tt=l['t0']+f*l['dur']
        if 'img' in e: img.append((tt,e['img'])); mark.append((tt,None))
        if 'y' in e or 'z' in e: s_=dict(y=e.get('y',s_['y']),z=e.get('z',s_['z'])); cam.append((tt,s_['y'],s_['z'],'img' in e and 'y' in e)); mark.append((tt,None))
        if 'mark' in e: mark.append((tt,e['mark']))
        if 'tap' in e: tap.append((tt,e['tap']))
def last(tr,t):
    r=None
    for x in tr:
        if x[0]<=t: r=x
    return r
def camera(t):
    v=np.array([cam[0][1],cam[0][2]],float)
    for tt,y,z,cut in cam:
        if t<tt: break
        a=1 if cut else ease((t-tt)/.65); v=v+(np.array([y,z])-v)*a
    return v
def app(t):
    im=shot((last(img,t) or img[0])[1]); ps=im.shape[1]/CW; y,z=camera(t); z*=1+.012*np.sin(t*.5); ch=WH/sc0/z; y=min(max(y,0),im.shape[0]/ps-ch); x=0 if z<1.03 else 0; k=sc0*z
    M=np.float32([[k/ps,0,0],[0,k/ps,-y*k]]); w=cv2.warpAffine(im,M,(WW,WH),flags=cv2.INTER_AREA)
    for tt,(tx,ty) in tap:
        if 0<=t-tt+.18<.6: q=(t-tt+.18)/.6; cv2.circle(w,(int(tx*k),int((ty-y)*k)),int(12+70*q),(255,150,50),max(1,int(9*(1-q))),cv2.LINE_AA)
    m=last(mark,t)
    if m and m[1]:
        q=(t-m[0])/.55; bx,by,bw,bh=m[1]; cx,cy=(bx+bw/2)*k,(by+bh/2-y)*k; rx,ry=bw/2*k+20,bh/2*k+16
        dk=ease(q*1.2); 
        n=int(90*out(q)*1.06); pts=[]
        for i in range(n):
            a=-2.5+i/90*6.283; r=1+.035*np.sin(a*2+1)+.05*(i/95); p=3.2; ca,sa=np.cos(a),np.sin(a); pts.append([cx+np.sign(ca)*abs(ca)**(2/p)*rx*r,cy+np.sign(sa)*abs(sa)**(2/p)*ry*r])
        d=w.astype(np.float32)*(1-.5*dk); x0,y0,x1,y1=[int(max(v,0)) for v in(cx-rx,cy-ry,cx+rx,cy+ry)]; d[y0:y1,x0:x1]=w[y0:y1,x0:x1]; w=d.astype(np.uint8)
        if n>2:
            P=np.array(pts,np.float32); ly=np.zeros((WH//2,WW//2),np.uint8); cv2.polylines(ly,[np.int32(P/2)],False,255,7,cv2.LINE_AA); g=cv2.resize(cv2.GaussianBlur(ly,(0,0),9),(WW,WH)).astype(np.float32)[...,None]/255; w=np.clip(w+g*np.array([255,120,30])*.9,0,255).astype(np.uint8); cv2.polylines(w,[np.int32(P*8)],False,(255,198,90),8,cv2.LINE_AA,3)
    return w
def caption(l,t):
    ws=l['cap'].split();ch=[];cu=[]
    for w in ws:
        cu.append(w)
        if len(cu)>=7 or w[-1] in '.?!' or (w[-1]==',' and len(cu)>=2): ch.append(' '.join(cu));cu=[]
    if cu: ch.append(' '.join(cu))
    tot=sum(map(len,ch));x=(t-l['t0'])/l['dur']*tot;a=0
    for c in ch:
        a+=len(c)
        if x<a: break
    return c
def frame(k):
    t=k/FPS; i=0
    for j,l in enumerate(L):
        if t>=l['t0']-.12: i=j
    l=L[i]; isapp=l['sc']=='app'; prev=L[i-1]['sc'] if i else l['sc']; q=ease((t-l['t0']+.12)/.38) if prev!=l['sc'] else 1; p=q if isapp else 1-q  # p: 0 host,1 app
    amp=float(A[min(k,NF-1)]); fr=cv2.addWeighted(BG[0],1-amp,BG[1],amp,0) if p==0 else (BG[2].copy() if p==1 else cv2.addWeighted(BG[0],1-p,BG[2],p,0))
    if not isapp and p<.999:
        big=l['big']; al=1-p; q2=t-l['t0']+.1; y=190 if l.get('end') else 300
        for n,s in enumerate(big):
            sz=fit(s,'BSD900',330,880); e=out((q2-.09*n)/.28); im=txt(s,'BSD900',sz,(244,241,235) if n==0 else (255,138,40)); blit(fr,im,80-160*(1-e),y-ft('BSD900',sz).getmetrics()[0]*.12,e*al); y+=int(sz*.92)
        if l.get('end'): blit(fr,txt('Free research app. Invite-only.','Plex600',42,(244,241,235)),86,y+50,out((q2-.5)/.3)); blit(fr,txt('Details in the description.','Plex600',42,(255,198,98)),86,y+108,out((q2-.8)/.3))
    if p>0.001:
        nx=next(m for m in L[i:] if m.get('who')) if isapp and l.get('who') else None; cur=[m for m in L[:i+1] if m.get('who')][-1]
        ox=int(-(1-p)*1400); a=app(t); x=WX+ox
        if x+WW>0:
            x0=max(x,0); fr[WY:WY+WH,x0:x+WW]=a[:,x0-x:]; cv2.rectangle(fr,(x-2,WY-2),(x+WW+1,WY+WH+1),(74,80,98),3,cv2.LINE_AA)
        blit(fr,LG,40+ox,12); blit(fr,txt(cur['tag'],'BSD900',46,(12,12,16),(255,122,36)),148+ox,26); 
        nm=txt(cur['who'],'BSD900',fit(cur['who'],'BSD900',84,560),(244,241,235)); blit(fr,nm,1312,96,p); blit(fr,txt(cur['prop'],'BSD800',58,(255,198,98)),1312,96+84,p)
    s=1.62+(1.02-1.62)*p; cx=1330+(1600-1330)*p; top=80+(398-80)*p
    host(fr,k,t,l,cx-312*s,top,s)
    if l['t0']<=t<l['t1']+.1:
        c=txt(caption(l,min(t,l['t1']-.01)),'Plex700',46,(12,14,20),(244,241,235),(26,12),14); cx2=(W/2)*(1-p)+658*p; blit(fr,c,cx2-c.shape[1]/2,946)
    r=txt('Lines as of 3:22 AM ET, Jan 2. Research, not betting advice. 19+','Plex500',22,(150,156,168)); blit(fr,r,W-r.shape[1]-28,1040)
    return fr
if only:
    for n,x in enumerate(only): Image.fromarray(frame(int(x*FPS))).save(f'q_{n}.jpg',quality=88)
    print(round(T,1),[round(l['t0'],1) for l in L]); sys.exit()
# sound
M=VO.copy()
def add(tt,s): o=max(int(tt*sr),0); n=min(len(s),len(M)-o); M[o:o+n]+=s[:n]
rng=np.random.default_rng(2); n=np.arange(int(.5*sr))
hit=(np.sin(2*np.pi*(62*n/sr+26*(1-np.exp(-n/900))*.3))*np.exp(-n/3000)*.55+rng.normal(0,1,len(n))*np.exp(-n/260)*.10).astype(np.float32)
clk=np.zeros(int(.22*sr),np.float32)
for j in range(5): o=int(j*.035*sr); m_=int(.012*sr); clk[o:o+m_]+=rng.normal(0,1,m_)*np.exp(-np.arange(m_)/50)*.16
n2=np.arange(int(.4*sr)); sw=rng.normal(0,1,len(n2)); sw=np.convolve(sw,[1,-.95],'same')*np.sin(np.pi*n2/len(n2))**2*.045
whoosh=np.convolve(rng.normal(0,1,int(.35*sr)),np.ones(18)/18,'same')*np.sin(np.pi*np.arange(int(.35*sr))/int(.35*sr))**2*.35
for m_ in mark:
    if m_[1]: add(m_[0],sw.astype(np.float32))
for tt,_ in tap: add(tt-.02,clk[:int(.03*sr)]*1.5)
for i,l in enumerate(L):
    for a,b,s in l.get('face',[]):
        if s!='_': add(l['t0']+a*l['dur'],clk); add(l['t0']+a*l['dur']+.03,hit*(1.5 if l.get('verdict') else .6))
    if i and L[i-1]['sc']!=l['sc']: add(l['t0']-.2,whoosh.astype(np.float32))
    if l.get('hit'): add(l['t0']-.05,hit)
bt,bs=sf.read('/home/claude/courtside-media/studio/beat.wav',dtype='float32'); bt=bt.mean(1) if bt.ndim>1 else bt; bt=np.interp(np.arange(0,len(bt)/bs,1/sr),np.arange(len(bt))/bs,bt); bt=np.tile(bt,int(len(M)/len(bt))+2)[:len(M)]; g=np.ones(len(M))
for l in L:
    if l.get('verdict'): v=l['t0']+l['verdict']*l['dur']; g[int((v-1.0)*sr):int(v*sr)]=0
g=np.convolve(g,np.ones(1200)/1200,'same'); M=M+bt*g*.11/max(np.abs(bt).max(),1e-6)*1.0
sf.write('show.wav',np.clip(M,-1,1),sr)
pp=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','show.wav','-af','loudnorm=I=-15:TP=-1.5','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart','courtside_scout_cut.mp4'],stdin=subprocess.PIPE)
for k in range(int(T*FPS)): pp.stdin.write(frame(k).tobytes())
pp.stdin.close(); pp.wait(); print('done',T)
