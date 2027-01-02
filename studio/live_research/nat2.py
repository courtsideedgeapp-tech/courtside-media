import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/k/full.onnx','/tmp/k/voices-v1.0.bin'); g=k.get_voice_style
# (voice, depth factor: <1 = deeper)
V={'A':(g('am_onyx')*.6+g('am_michael')*.4,.95),'B':(g('am_onyx')*.5+g('am_fenrir')*.5,.93),'C':(g('am_adam')*.5+g('am_michael')*.5,.95),'D':(g('am_eric')*.4+g('am_onyx')*.6,.91),'E':(g('am_michael'),.90)}
S=[("Yo. Welcome in. It's Bredge.",.97,.36),("Seven for sixteen.",.92,.45),("That's his record on this number. And I still can't leave him alone.",1.02,.4),("Why? His role just changed. Fifteen minutes a night... now it's twenty two.",1.0,.34),("Yeah. Let's do the homework.",.95,.1)]
for n,(v,d) in V.items():
    o=[]
    for t,sp,p in S:
        a,sr=k.create(t,voice=v,speed=sp/d,lang='en-us'); e=np.where(np.abs(a)>.01)[0]; a=a[max(e[0]-200,0):e[-1]+900]; a=np.interp(np.arange(0,len(a)-1,d),np.arange(len(a)),a); o+=[a,np.zeros(int(p*sr))]
    x=np.concatenate(o); sf.write(f'nat/{n}.wav',x,sr); print(n,round(len(x)/sr,1),flush=True)
