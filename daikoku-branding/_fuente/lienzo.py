"""Ayudas para componer piezas en HTML con la geometría del corte."""
from kit import *; import html as H
N,V,D,L,G,X,B=(C[k] for k in('negro','violeta','profundo','lima','gris','texto','blanco'))
BL=['M0 0H438V330H0Z','M562 0H1000V330H562Z','M0 454H434C404 650 290 800 0 884Z','M1000 454H566C596 650 710 800 1000 884Z']
ICON=json.load(open(AQUI+'/tmp/iconos.json'))
CSS=f"""@font-face{{font-family:A;src:url('file://{AQUI}/fuentes/Archivo-VF.ttf');font-weight:100 900;font-stretch:62% 125%}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:transparent}}body{{font-family:A;font-weight:400;-webkit-font-smoothing:antialiased;overflow:hidden;position:relative}}
.t{{position:absolute;font-weight:700;font-stretch:84%;letter-spacing:-.025em;line-height:.96;white-space:pre-line}}
.p{{position:absolute;font-weight:400;line-height:1.32;white-space:pre-line}}.m{{font-weight:600}}.d{{font-weight:700}}
svg.f{{position:absolute;left:0;top:0;overflow:visible}}img{{position:absolute}}"""
def t(x,y,w,s,tx,c=B,ex=''): return f'<div class="t" data-t style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;color:{c};{ex}">{tx}</div>'
def p(x,y,w,s,tx,c=B,cl='',ex=''): return f'<div class="p {cl}" data-t style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;color:{c};{ex}">{tx}</div>'
def f(*c,w=1080,h=1350): return f'<svg class="f" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+''.join(c)+'</svg>'
def d(path,c,k=1,x=0,y=0,ex=''): return f'<path d="{path}" fill="{c}" transform="translate({x} {y}) scale({k})" {ex}/>'
def r(x,y,w,h,c,ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {ex}/>'
def I_(c,q,k,x,y): return d(BLOQUES,c,k,x,y)+d(PUNTA,q,k,x,y)
def ico(n,c,q,k,x,y):
    n=[a for a in ICON if a.startswith(n)][0]; return d(ICON[n][0],c,k,x,y)+d(ICON[n][1],q,k,x,y)
def aur(n,x,y,w,h,ex='',v='v'):
    a=f'{RAIZ}/05_recursos/aurora/daikoku_aurora_{"h" if v=="h" else ""}{n:02d}_{"1920x1080" if v=="h" else "1080x1920"}.jpg'
    return f'<image href="file://{a}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" {ex}/>'
_id=[0]
def corteaurora(n,k,x,y,fondo,q,w=1080,h=1350,v='v'):
    """La aurora se ve solo dentro del corte 大; las piezas toman el color del fondo."""
    return f'<svg x="{x}" y="{y}" width="{1000*k}" height="{1000*k}" viewBox="0 0 1000 1000">'+aur(n,-1,-1,1002,1002,v=v)+d(BLOQUES,fondo,1.004,-2,-2)+(d(PUNTA,q,1,0,1) if q else '')+'</svg>'
def nombre(x,y,w,c): return d(LOGOTIPO,c,w/4440,x,y)
def logo(x,y,w,c,q):
    k=w/5249.4; return ''.join(d(a,b,k,x,y+12*k) for a,b in principal(c,q))
def pag(w,h,fondo,cuerpo): return f'<!doctype html><html lang="es"><meta charset="utf-8"><style>{CSS}</style><body style="width:{w}px;height:{h}px;background:{fondo}">{cuerpo}</body></html>'
T=[]
def pieza(ruta,w,h,fondo,cuerpo,k=1,ext='png'):
    n=ruta.replace('/','_'); s=escribir(f'_fuente/tmp/{n}.html',pag(w,h,fondo,cuerpo)); o=os.path.join(RAIZ,ruta+'.'+ext); os.makedirs(os.path.dirname(o),exist_ok=True)
    T.append(dict(html=s,out=o,w=w,h=h,k=k)); return o
def cerrar(n): json.dump(T,open(f'{AQUI}/tmp/{n}.json','w'))
