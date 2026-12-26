"""Ayudas para componer piezas en HTML con la geometría del signo."""
from marca import *
from trazos import BLOQUES,PUNTA
W_=WA; X=C['texto']
# nombres heredados del primer armado: se traducen por pieza (ver mapas)
V,D,L,G='#7F3AED','#2A1166','#C6FF34','#F2F1F6'
BL=['M0 0H438V330H0Z','M562 0H1000V330H562Z','M0 454H434C404 650 290 800 0 884Z','M1000 454H566C596 650 710 800 1000 884Z']
try: ICON=json.load(open(AQUI+'/tmp/iconos.json'))
except FileNotFoundError: ICON={}
CSS=f"""@font-face{{font-family:T;src:url('file://{AQUI}/fuentes/InterTight-VF.ttf');font-weight:100 900}}@font-face{{font-family:A;src:url('file://{AQUI}/fuentes/Inter-VF.ttf');font-weight:100 900}}@font-face{{font-family:J;src:url('file://{AQUI}/fuentes/kanji-daikoku.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{background:transparent}}body{{font-family:A,J;font-weight:400;overflow:hidden;position:relative}}
.t{{position:absolute;font-family:T,J;font-weight:600;letter-spacing:-.02em;line-height:1;white-space:pre-line}}
.p{{position:absolute;font-weight:400;line-height:1.38;white-space:pre-line}}.m{{font-weight:600}}.d{{font-weight:600}}
svg.f{{position:absolute;left:0;top:0;overflow:visible}}img{{position:absolute}}"""
def t(x,y,w,s,tx,c='currentColor',ex=''): return f'<div class="t" data-t style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;color:{c};{ex}">{tx}</div>'
def p(x,y,w,s,tx,c='currentColor',cl='',ex=''): return f'<div class="p {cl}" data-t style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;color:{c};{ex}">{tx}</div>'
def f(*c,w=1080,h=1350): return f'<svg class="f" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'+''.join(c)+'</svg>'
def d(path,c,k=1,x=0,y=0,ex=''): return f'<path d="{path}" fill="{c}" transform="translate({x} {y}) scale({k})" {ex}/>'
def r(x,y,w,h,c,ex=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {ex}/>'
def I_(c,q,k,x,y): return d(BLOQUES,c,k,x,y)+d(PUNTA,q,k,x,y)
def capas(L_,k=1,x=0,y=0): return f'<g transform="translate({x} {y}) scale({k})">'+''.join(f'<path d="{a}" fill="{b}"/>' for a,b in L_)+'</g>'
def ico(n,c,q,k,x,y):
    n=[a for a in ICON if a.startswith(n)][0]; return d(ICON[n][0],c,k,x,y)+d(ICON[n][1],q,k,x,y)
def nombre(x,y,w,c): return d(LOGOTIPO,c,w/4440,x,y)
def logo(x,y,w,c,q,v='principal'):
    cj=CAJA[v]; k=w/cj[2]; return capas(VERS[v](c,q),k,x-cj[0]*k,y-cj[1]*k)
def logonicho(n,x,y,w,c,q): k=w/5249.4; return capas(nicho(n,c,q),k,x,y+11*k)
def hanko(x,y,h,ti=BE,pa=WA): return capas(sello(0,0,1000,ti,pa),h/1000,x,y)
def avance(x,y,w,pr,q=O,base='#3A372F'): return r(x,y,w,8,base)+r(x,y,w*pr,8,q)
def pag(w,h,fondo,cuerpo,tc=B): return f'<!doctype html><html lang="es"><meta charset="utf-8"><style>{CSS}</style><body style="width:{w}px;height:{h}px;background:{fondo};color:{tc}">{cuerpo}</body></html>'
def mapa(s,m):
    m={a.upper():b for a,b in m.items()}; return re.sub('|'.join(map(re.escape,m)),lambda z:m[z.group(0).upper()],s,flags=re.I) if m else s
T=[]
def pieza(ruta,w,h,fondo,cuerpo,k=1,ext='png',m={},tc=None):
    n=ruta.replace('/','_'); doc=mapa(pag(w,h,fondo,cuerpo,tc or (N if fondo in(B,WA,O,L,G) else B)),m); s=escribir(f'_fuente/tmp/{n}.html',doc); o=os.path.join(RAIZ,ruta+'.'+ext); os.makedirs(os.path.dirname(o),exist_ok=True)
    T.append(dict(html=s,out=o,w=w,h=h,k=k)); return o
def cerrar(n): json.dump(T,open(f'{AQUI}/tmp/{n}.json','w'))
