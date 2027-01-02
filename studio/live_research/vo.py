import sys,json,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('/tmp/k/kokoro-v1.0.int8.onnx','/tmp/k/voices-v1.0.bin')
L=json.load(open(sys.argv[1])); out=[]
for i,l in enumerate(L):
    a,sr=k.create(l['say'],voice='am_michael',speed=1.12,lang='en-us'); a=np.trim_zeros(a); sf.write(f"{sys.argv[2]}_{i}.wav",a,sr); l['dur']=len(a)/sr
json.dump(L,open(sys.argv[1].replace('.json','_t.json'),'w')); print(sum(l['dur'] for l in L), sr)
