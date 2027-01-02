import torch,numpy as np,soundfile as sf,json
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
import librosa
torch.set_num_threads(2); m=ChatterboxTTS.from_local('/home/claude/cb','cpu'); m.prepare_conditionals('nat/A.wav',exaggeration=.45); wm=WhisperModel('/home/claude/wh',device='cpu',compute_type='int8',cpu_threads=2)
S=[('greet',"Yo, welcome in.",.25),('name',"I'm Bredge, and this is Courtside Edge. We do the homework here. Yeah, on purpose.",.45),('home',"This is home base.",.2),('ten',"Ten games on the board tonight.",.3),('match',"Every matchup, side by side.",.3),('lead',"Every lead, already scouted. You're welcome.",.4),('heat',"Heat Check says zero. Nothing cleared the bar. It could've lied to you. It didn't.",.5),('room',"We're building a room for people who think like this. Our Discord is getting a fresh coat of paint. Doors open soon.",.4),('seat',"So pull up a seat. Let's get to work.",.1)]
import re
norm=lambda s:re.sub(r'[^a-z ]','',s.lower()).split()
o=[];t=0;segs={};lines=[]
for j,(n,s,p) in enumerate(S):
    best=None
    for tr in range(1 if n not in('name','room') else 6):
        torch.manual_seed(11+j+tr*50+(50 if n=='name' else 0)); w=m.generate(s,exaggeration=.45,cfg_weight=.35,temperature=.7).squeeze().numpy(); e=np.where(np.abs(w)>.012)[0]; w=w[max(e[0]-300,0):e[-1]+1500]
        q,_=wm.transcribe(librosa.resample(w,orig_sr=m.sr,target_sr=16000),language='en',word_timestamps=True); W=[x for y in q for x in y.words]; h=norm(' '.join(x.word for x in W)); miss=len(set(norm(s))-set(h)); d=len(w)/m.sr
        print(n,tr,round(d,1),'miss',miss,' '.join(h),flush=True)
        if best is None or (miss,d)<(best[0],best[1]): best=(miss,d,w,W)
        
        if miss==0: break
    _,d,w,W=best; segs[n]=[t,t+d]; 
    if n=='heat': z=next((x for x in W if 'zero' in x.word.lower() or x.word.strip(' .')=='0'),None); segs['zero']=[t+(z.start if z else .8),t+d]
    lines.append((t,d,s)); o+=[w,np.zeros(int(p*m.sr),np.float32)]; t+=d+p
sf.write('open_vo.wav',np.concatenate(o),m.sr)
caps=[]
for t0,d,s in lines:
    ch=[];cu=[]
    for w in s.split():
        cu.append(w)
        if len(cu)>=8 or w[-1] in '.?!' or (w[-1]==',' and len(cu)>=3): ch.append(' '.join(cu));cu=[]
    if cu: ch.append(' '.join(cu))
    tot=sum(map(len,ch));a=0
    for c in ch: caps.append([t0+a/tot*d,t0+(a+len(c))/tot*d,c]); a+=len(c)
json.dump({'wav':'open_vo.wav','segs':segs,'caps':caps},open('open_t.json','w')); print('total',round(t,1),segs)
