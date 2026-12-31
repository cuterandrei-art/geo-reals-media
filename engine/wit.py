"""Martorii: voci scurte Kokoro, cu inaltime schimbata"""
import sys,os,numpy as np,soundfile as sf,librosa
ep=sys.argv[1]; sys.path.insert(0,ep); from script import L
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/mt/assets/kokoro.onnx','/home/claude/mt/assets/voices.npz'); V={'LUX':('bf_lily',2.0,.95),'GBR':('bm_lewis',-1.0,.95),'ESP':('em_alex',0,1.0)}
for id_,who,at,t,o in L:
    if who=='J': continue
    v,st,sp=V[who]; a,sr=k.create(t,voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us'); a=librosa.effects.pitch_shift(a.astype(np.float32),sr=sr,n_steps=st) if st else a
    on=np.where(np.convolve(np.abs(a),np.ones(400)/400,'same')>.008)[0]; a=a[max(0,on[0]-600):on[-1]+1500]; sf.write(f'{ep}/narr/{id_}.wav',a,sr); print(id_,who,round(len(a)/sr,1))
