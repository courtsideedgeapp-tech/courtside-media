import torch,numpy as np,soundfile as sf,time,sys,re
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2); m=ChatterboxTTS.from_local('/home/claude/cb','cpu')
S=[("Yo, welcome in. It's Bredge.",.4),("Seven for sixteen. That's his record on this number. Inspiring stuff.",.5),("So why am I still here? Because his role changed. Fifteen minutes a night, now it's twenty-two.",.45),("Turns out, playing basketball helps.",.1)]
for n in sys.argv[1:]:
    t=time.time(); m.prepare_conditionals(f'nat/{n}.wav',exaggeration=.45); o=[]
    for j,(s,p) in enumerate(S):
        torch.manual_seed(11+j); w=m.generate(s,exaggeration=.45,cfg_weight=.35,temperature=.7).squeeze().numpy(); e=np.where(np.abs(w)>.012)[0]; o+=[w[max(e[0]-300,0):e[-1]+1500],np.zeros(int(p*m.sr),np.float32)]
    x=np.concatenate(o); sf.write(f'nat/cb_{n}.wav',x,m.sr); print(n,round(len(x)/m.sr,1),'took',round(time.time()-t),flush=True)
