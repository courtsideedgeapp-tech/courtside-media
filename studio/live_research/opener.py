import sys,re
src=open('show.py').read()
argv=sys.argv[1:]
sys.argv=['show.py']
head=src[:src.index("L=json.load(open('show_t.json'))")]
exec(head)
only=[float(x) for x in argv[0].split(',')] if argv else None
SZ=6.4  # sizzle length
VOF=json.load(open('open_t.json'))   # {wav, segs:{name:[start,end]}}, caps:[[t0,t1,text]]
va,vs=sf.read(VOF['wav'],dtype='float32'); va=np.interp(np.arange(0,len(va)/vs,1/sr),np.arange(len(va))/vs,va).astype(np.float32); va*=.85/np.abs(va).max()
T=SZ+len(va)/sr+.9
VO=np.zeros(int((T+.2)*sr),np.float32); o=int(SZ*sr); VO[o:o+len(va)]=va
a=src.index('# spectrum bars'); b=src.index('# backgrounds'); exec(src[a:b])
a=src.index('# backgrounds'); b=src.index('shots={}'); exec(src[a:b])
shots={}
def shot(n):
    if n not in shots: shots[n]=cv2.cvtColor(cv2.imread(f'shots/{n}.png'),cv2.COLOR_BGR2RGB)
    return shots[n]
def view(n,x,y,w,ww=W,hh=H):
    """crop of screenshot: centre x,y and width w in css px (1280 wide)"""
    im=shot(n); ps=im.shape[1]/1280; k=ww/w; h=w*hh/ww; x=min(max(x-w/2,0),1280-w); y=min(max(y-h/2,0),im.shape[0]/ps-h)
    return cv2.warpAffine(im,np.float32([[k/ps,0,-x*k],[0,k/ps,-y*k]]),(ww,hh),flags=cv2.INTER_AREA),(x,y,k)
B0=0.5
beats=[0.0,.9,1.5,2.1,2.7,3.3,3.9,4.5]
# (start, end, kind, data)
SC=[(0,.9,'wave',None),(.9,1.5,'app',('hm_stats',(520,470,1040),(440,430,760),"WHO'S HOT")),(1.5,2.1,'app',('hm_match',(640,250,1180),(640,230,860),"WHO'S OUT")),(2.1,2.7,'face','9/10'),(2.7,3.3,'app',('hm_games',(640,420,1180),(640,420,820),"WHAT'S REAL")),(3.3,3.9,'app',('hm_scout',(420,420,800),(330,470,560),"WHAT'S A TRAP")),(3.9,4.5,'face','PASS'),(4.5,6.4,'logo',None)]
S0=SZ; sg=VOF['segs']
CAM=[(sg['home'][0],'hm_home',(640,400,1280)),(sg['ten'][0],'hm_home',(640,210,760)),(sg['match'][0],'hm_match',(640,300,1280)),(sg['match'][0]+.5,'hm_match',(640,455,1270)),(sg['lead'][0],'hm_scout',(640,400,1280)),(sg['lead'][0]+.45,'hm_scout',(330,500,820)),(sg['heat'][0],'hm_home',(640,400,1280)),(sg['heat'][0]+.35,'hm_home',(215,205,500))]
CAM=[(S0+t_,n,v) for t_,n,v in CAM]; TAPS=[(S0+sg['match'][0]-.12,(640,210)),(S0+sg['lead'][0]-.12,(640,745)),(S0+sg['heat'][0]-.12,(385,745))]
tour0=S0+sg['home'][0]-.1; tour1=S0+sg['room'][0]-.15
fake={'face':[]}
def shake(fr,a):
    if a<=.01: return fr
    dx,dy=int(np.sin(a*60)*16*a),int(np.cos(a*47)*12*a); return cv2.warpAffine(fr,np.float32([[1.03,0,-29+dx],[0,1.03,-16+dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def slam(fr,s,q,y=540,sz=300,col=(244,241,235),cx=W/2):
    z=1+.5*(1-out(q/.13)); im=txt(s,'BSD900',fit(s,'BSD900',sz,1700),col); im=cv2.resize(im,None,fx=z,fy=z) if z>1.01 else im; blit(fr,im,cx-im.shape[1]/2,y-im.shape[0]/2,out(q/.07))
def frame(k):
    t=k/FPS
    if t<SZ:
        sc=next(s for s in SC if s[0]<=t<s[1]); q=t-sc[0]; kd=sc[2]
        if kd=='wave':
            fr=np.zeros((H,W,3),np.uint8)+np.array([5,6,10],np.uint8); m=np.zeros((H,W),np.uint8); g=ease(q/.8)
            for i in range(41):
                e=np.exp(-((i-20)/9)**2); h=6+e*g*(70+190*abs(np.sin(t*17+i*.9)*np.cos(t*9+i*.37))); x=int(W/2+(i-20)*34); cv2.rectangle(m,(x-8,int(H/2-h)),(x+8,int(H/2+h)),255,-1)
            gl=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),9),(W,H)).astype(np.float32)[...,None]/255; f=m.astype(np.float32)[...,None]/255
            fr=fr+gl*np.array([255,95,18]); fr=np.clip(fr*(1-f)+f*np.array([255,196,90]),0,255).astype(np.uint8)
        elif kd=='app':
            n,v0,v1,s=sc[3]; e=out(q/.6); v=[a_+(b_-a_)*e for a_,b_ in zip(v0,v1)]; fr,_=view(n,*v); fr=(fr*.38).astype(np.uint8); slam(fr,s,q)
        elif kd=='face':
            fr=BG[1].copy(); l={'face':[[0,2,sc[3]]],'t0':sc[0]-.02,'dur':1}; z=2.3-.25*out(q/.6); host(fr,0,t,l,W/2-312*z,540-262*z,z)
        else:
            fr=BG[1].copy(); l={'face':[],'t0':0,'dur':1}; z=1.5; host(fr,int(2.0*FPS),t,l,1330-312*z,140,z)
            slam(fr,'COURTSIDE',q,400,250,cx=520) if False else None
            a_=out(q/.16); im=txt('COURTSIDE','BSD900',fit('COURTSIDE','BSD900',330,880),(244,241,235)); blit(fr,im,80-500*(1-a_),300,a_)
            if q>.15: a_=out((q-.15)/.16); im=txt('EDGE','BSD900',330,(255,138,40)); blit(fr,im,80-500*(1-a_),300+230,a_)
            if q>.55: blit(fr,txt('DO THE HOMEWORK','Plex700',54,(255,198,98)),90,880,out((q-.55)/.2))
        if kd!='wave': fr=shake(fr,max(0,1-q/.22)*.9); 
        if kd!='wave' and q<.07: fr=cv2.addWeighted(fr,.45,np.full_like(fr,(255,150,60)),.55,0)
    elif tour0<=t<tour1:
        c=None
        for x in CAM:
            if x[0]<=t+.1: c=x
        idx=CAM.index(c); v=np.array(c[2],float)
        if idx and CAM[idx-1][1]==c[1]: v=np.array(CAM[idx-1][2])+(v-np.array(CAM[idx-1][2]))*ease((t+.1-c[0])/.8)
        fr,(x0,y0,kk)=view(c[1],*v)
        # screen change slide-in flash
        st=[x for j,x in enumerate(CAM) if x[0]<=t+.1 and (j==0 or CAM[j-1][1]!=x[1])][-1][0]-.1; q=t-st
        if q<.25 and st>tour0+.05:
            p_=out(q/.25); fr=cv2.warpAffine(fr,np.float32([[1,0,(1-p_)*300],[0,1,0]]),(W,H),borderValue=(9,11,18))
        for tt,(tx,ty) in TAPS:
            if -.28<t-tt<.3:
                X,Y=int((tx-x0)*kk),int((ty-y0)*kk); q_=(t-tt+.28)/.58; cv2.circle(fr,(X,Y),int(26+90*q_),(255,160,60),max(2,int(12*(1-q_))),cv2.LINE_AA); cv2.circle(fr,(X,Y),20,(255,214,140),-1,cv2.LINE_AA)
        fade=ease((t-tour0)/.3); 
        ov=fr.copy(); ov[700:]=(ov[700:]*np.linspace(1,.18,380)[:,None,None]).astype(np.uint8); fr=ov
        z=.74; host(fr,k,t,fake_l(t),1660-312*z,H-470*z-70,z)
        if fade<1: fr=cv2.addWeighted(BG[0],1-fade,fr,fade,0)
    else:
        amp=float(A[min(k,NF-1)]); fr=cv2.addWeighted(BG[0],1-amp,BG[1],amp,0); v=t-S0
        if v<sg['name'][0]: big=['YO.','WELCOME IN']; q=v+.05
        elif v<sg['home'][0]: big=["I'M",'BREDGE']; q=v-sg['name'][0]
        elif v<sg['seat'][0]: big=['THE ROOM','OPENS SOON']; q=v-sg['room'][0]+.1
        else: big=['PULL UP','A SEAT']; q=v-sg['seat'][0]+.1
        y=300
        for n,s in enumerate(big):
            sz=fit(s,'BSD900',330,880); e=out((q-.09*n)/.25); blit(fr,txt(s,'BSD900',sz,(244,241,235) if n==0 else (255,138,40)),80-180*(1-e),y-ft('BSD900',sz).getmetrics()[0]*.12,e); y+=int(sz*.92)
        host(fr,k,t,fake_l(t),1330-312*1.62,80,1.62)
    if t>=SZ:
        for c0,c1,s in VOF['caps']:
            if c0<=t-S0<c1: c=txt(s,'Plex700',46,(12,14,20),(244,241,235),(26,12),14); blit(fr,c,W/2-c.shape[1]/2,956)
        r=txt('Research, not betting advice. 19+','Plex500',22,(170,176,188)); blit(fr,r,W-r.shape[1]-28,1040)
    return fr
def fake_l(t):
    h=S0+sg['zero'][0]; return {'face':[[0,sg['zero'][1]-sg['zero'][0]+.35,'0']],'t0':h,'dur':1} if t>=h-.01 else {'face':[],'t0':0,'dur':1}
if only:
    for n,x in enumerate(only): Image.fromarray(frame(int(x*FPS))).save(f'o_{n}.jpg',quality=88)
    print(T); sys.exit()
# --- sound: original synthesized hype bed
M=VO.copy(); rng=np.random.default_rng(5)
def add(tt,s,g=1): 
    o=int(tt*sr)
    if o<0: s=s[-o:];o=0
    n=min(len(s),len(M)-o)
    if n>0: M[o:o+n]+=s[:n]*g
def tt_(d): return np.arange(int(d*sr))/sr
def kick(): x=tt_(.38); return np.sin(2*np.pi*(46*x+ (110/28)*(1-np.exp(-28*x))))*np.exp(-x*8.5)*.8
def clap(): x=tt_(.22); n=rng.normal(0,1,len(x)); n=n-np.convolve(n,np.ones(9)/9,'same'); return n*np.exp(-x*24)*.20
def hat(): x=tt_(.05); n=rng.normal(0,1,len(x)); return np.diff(n,prepend=0)*np.exp(-x*90)*.05
def sub(f,d): x=tt_(d); return np.tanh(1.8*np.sin(2*np.pi*f*x))*np.minimum(1,x*60)*np.exp(-x*2.2)*.26
def stab(fs,d=.5): x=tt_(d); return sum(np.sin(2*np.pi*f*x+2.2*np.sin(2*np.pi*f*x)*np.exp(-x*9)) for f in fs)*np.exp(-x*5.5)*.07
x=tt_(.95); riser=np.convolve(rng.normal(0,1,len(x)),np.ones(6)/6,'same')*(x/.95)**2.2*.30+np.sin(2*np.pi*(80*x+170*x**2))*(x/.95)**2*.12
add(0,riser)
bt=.6; t0=.9; seq=[55,55,65.4,49]
for i in range(6):
    b_=t0+i*bt; add(b_,kick()); add(b_+bt*.5,clap()); add(b_,sub(seq[i%4],.55)); add(b_,stab([220,261.6,329.6] if i%2==0 else [196,246.9,293.7]))
    for h in range(4): add(b_+h*bt/4,hat(),1 if h%2 else .6)
    if i in(1,3): add(b_+bt*.75,kick(),.7)
add(4.5,kick(),1.5); x=tt_(1.9); add(4.5,(np.convolve(rng.normal(0,1,len(x)),np.ones(4)/4,'same')*np.exp(-x*3.2)*.22+np.sin(2*np.pi*41*x)*np.exp(-x*2)*.45)); add(4.5,stab([110,164.8,220,329.6],1.9),1.6)
# quiet groove under voice
i=0; b_=SZ+.2
while b_<T-1.2:
    add(b_,kick(),.20); add(b_+bt*.5,clap(),.22); add(b_,sub(seq[i%4],.55),.28)
    for h in range(4): add(b_+h*bt/4,hat(),.35)
    b_+=bt; i+=1
c_=np.zeros(int(.04*sr)); m_=int(.012*sr); c_[:m_]=rng.normal(0,1,m_)*np.exp(-np.arange(m_)/50)*.25
for a_,_ in TAPS: add(a_-.02,c_)
for j in range(5): add(S0+sg['zero'][0]+j*.035,c_,.7)
M=np.tanh(M*1.05); sf.write('opener.wav',M.astype(np.float32),sr)
pp=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','opener.wav','-af','loudnorm=I=-15:TP=-1.5','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart','bredge_show_opener.mp4'],stdin=subprocess.PIPE)
for k in range(int(T*FPS)): pp.stdin.write(frame(k).tobytes())
pp.stdin.close(); pp.wait(); print('done',T)
