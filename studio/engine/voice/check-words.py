import sherpa_onnx as so,soundfile as sf,sys
from scipy.signal import resample_poly
m='../../asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/'
r=so.OfflineRecognizer.from_transducer(encoder=m+'encoder.int8.onnx',decoder=m+'decoder.int8.onnx',joiner=m+'joiner.int8.onnx',tokens=m+'tokens.txt',num_threads=3,model_type='nemo_transducer')
a,sr=sf.read(sys.argv[1],dtype='float32')
def go(x):
    s=r.create_stream();s.accept_waveform(sr,x);r.decode_stream(s);return s.result
q=go(a);print(q.text);print(' '.join(f'{t}@{x:.2f}' for t,x in zip(q.tokens,q.timestamps)))
for s,t in [(6.1,8.8),(9.3,14.6),(14.9,18.6),(18.6,20.4),(21.3,28.6),(29.4,34.8),(35.1,41.3),(42.1,44.9),(45.2,47.5)]:
    print(s,t,go(a[int(s*sr):int(t*sr)]).text)
