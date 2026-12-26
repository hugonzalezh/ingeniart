"""Aurora: violeta, negro y un hilo de lima, con grano. Generada por código, sin bancos de imagen."""
import numpy as np,os; from PIL import Image; from scipy.ndimage import gaussian_filter as G
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'05_recursos/aurora'); os.makedirs(R,exist_ok=True)
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
def lin(c):return (c/255)**2.2
def aurora(w,h,semilla,lima=.5,osc=.5):
    r=np.random.default_rng(semilla); W,H=w//2,h//2; e=max(W,H)
    y,x=np.mgrid[0:H,0:W]/e
    def ruido(s): n=G(r.standard_normal((H,W)),s*e,mode='wrap'); return n/n.std()
    a,b=ruido(.16),ruido(.12); x2=x+.11*a; y2=y+.13*b
    an=r.uniform(-.5,.5); u=y2*np.cos(an)+x2*np.sin(an)
    f=np.sin(u*2*np.pi*1.45+r.uniform(0,6)); g=np.sin(u*2*np.pi*3.1+r.uniform(0,6)+a*.5)
    v=.5*f+.16*g+.3*ruido(.25); q=np.sort(v.ravel())[::97]; v=np.interp(v,q,np.linspace(0,1,q.size))  # reparto fijo: 60 % oscuro
    par=[(0,'#000000'),(.34,'#050210'),(.52,'#2A1166'),(.72,'#6A2BDD'),(.84,'#7F3AED'),(.95,'#A06CFA'),(1,'#A877FF')]
    out=np.zeros((H,W,3))
    for k in range(3): out[...,k]=np.interp(v,[p for p,_ in par],[lin(hx(c))[k] for _,c in par])
    cr=np.clip((v-.972+(lima-.5)*.05)/.012,0,1)[...,None]; out=out*(1-cr)+lin(hx('#C6FF34'))*cr
    im=Image.fromarray((np.clip(out,0,1)**(1/2.2)*255).astype('uint8')).resize((w,h),Image.LANCZOS)
    z=np.asarray(im,float); gr=G(r.standard_normal((h,w)),.6); gr/=gr.std()
    z=z+gr[...,None]*(5+z.mean(-1,keepdims=True)*.085)
    return Image.fromarray(np.clip(z,0,255).astype('uint8'))
def _una(t):
    n,w,h,s=t; aurora(w,h,s).save(f'{R}/{n}.jpg',quality=90)
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(f'daikoku_aurora_{i:02d}_1080x1920',1080,1920,s) for i,s in enumerate([3,8,12,21,34,55,77,90],1)]+[(f'daikoku_aurora_h{i:02d}_1920x1080',1920,1080,s) for i,s in enumerate([5,9,14,27],1)]
    with Pool(4) as p: p.map(_una,J)
