"""Firma sonora original: cuatro golpes (las cuatro piezas) y una nota que sube (la punta). 3 segundos."""
import numpy as np,os; from scipy.io import wavfile; from scipy.signal import butter,sosfilt
from kit import RAIZ
SR=48000; D=3.0; N=int(SR*D); t=np.arange(N)/SR; rng=np.random.default_rng(7); L=np.zeros(N); Rr=np.zeros(N)
TI=[.20,.42,.64,.86]; FIN=1.12
def golpe(f,dur=.24):
    n=int(SR*dur); x=np.arange(n)/SR
    cuerpo=np.sin(2*np.pi*(f*x+f*.5*(1-np.exp(-x*60))/60))*np.exp(-x*22)
    parcial=.35*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*46)+.16*np.sin(2*np.pi*f*5.4*x)*np.exp(-x*80)
    ru=sosfilt(butter(2,[900,6000],'band',fs=SR,output='sos'),rng.standard_normal(n))*np.exp(-x*190)*.5
    e=np.minimum(x/.0015,1); return (cuerpo+parcial+ru)*e
def pon(s,t0,pan,g):
    i=int(t0*SR); s=s[:N-i]; L[i:i+len(s)]+=s*g*np.cos((pan+1)*np.pi/4); Rr[i:i+len(s)]+=s*g*np.sin((pan+1)*np.pi/4)
# Re-Re-La-La: grave, madera
for f,ti,p in zip([146.83,146.83,220.0,220.0],TI,[-.6,.6,-.35,.35]): pon(golpe(f),ti,p,.55)
def nota(f,dur,desde=None):
    n=int(SR*dur); x=np.arange(n)/SR; fr=f*np.ones(n)
    if desde: fr=f+(desde-f)*np.exp(-x*38)
    fa=2*np.pi*np.cumsum(fr)/SR; s=sum(a*np.sin(k*fa)*np.exp(-x*(1.4+.9*k)) for k,a in((1,1),(2,.38),(3,.16),(4,.07)))
    return s*np.minimum(x/.006,1)*np.minimum((dur-x)/.35,1).clip(0,1)
for f,g,p,de in((587.33,.42,0,440),(739.99,.2,-.4,None),(880,.16,.4,None),(293.66,.26,0,None),(146.83,.25,0,None)): pon(nota(f,1.85,de),FIN,p,g)
pon(golpe(293.66,.3),FIN,0,.4)
# sala corta
for ret,g in((.031,.16),(.047,.12),(.079,.09),(.113,.06),(.171,.04)):
    k=int(ret*SR); a,b=L.copy(),Rr.copy(); L[k:]+=b[:-k]*g; Rr[k:]+=a[:-k]*g
x=np.stack([L,Rr],1); x[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]; x*=10**(-1.5/20)/np.abs(x).max()
o=RAIZ+'/10_video/sonido'; os.makedirs(o,exist_ok=True); wavfile.write(o+'/daikoku_firma-sonora_3s.wav',SR,(x*32767).astype('int16'))
os.system(f'ffmpeg -v error -y -i {o}/daikoku_firma-sonora_3s.wav -b:a 256k {o}/daikoku_firma-sonora_3s.mp3')
