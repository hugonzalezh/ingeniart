"""Piezas comunes de la marca: trazos, color, texto a curvas, SVG, PDF en CMYK."""
import os,re,json,functools
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from trazos import *
AQUI=os.path.dirname(os.path.abspath(__file__)); RAIZ=os.path.dirname(AQUI)
C=dict(negro='#000000',washi='#F4EFE4',oro='#D4AF5A',oroviejo='#9C7726',bermellon='#E34234',carbon='#141414',blanco='#FFFFFF',texto='#5C564A')
CMYK={'#000000':(0,0,0,100),'#F4EFE4':(3,4,9,0),'#D4AF5A':(16,28,72,4),'#9C7726':(28,46,100,18),'#E34234':(0,85,80,0),'#141414':(0,0,0,92),'#FFFFFF':(0,0,0,0),'#5C564A':(0,6,18,72)}
NICHOS={'Gastronomía':('#FF7A1A','#FFE3C2'),'Salud':('#1FD3A0','#0A4D68'),'Construcción':('#2F80ED','#DDE8F7'),'Moda':('#FF3D9A','#FFD1E6'),'Belleza':('#CD82FF','#F3D5C0'),'Educación':('#FFD60A','#1D3557')}
def _cm(h):
    r,g,b=[int(h[i:i+2],16)/255 for i in(1,3,5)]; k=1-max(r,g,b); return tuple(round(100*(1-v-k)/(1-k)) for v in(r,g,b))+(round(100*k),)
for _a in NICHOS.values():
    for _h in _a: CMYK[_h]=_cm(_h)   # conversión directa: la imprenta la ajusta
PESOS=dict(titulo=('InterTight',dict(wght=600)),texto=('Inter',dict(opsz=14,wght=400)),medio=('Inter',dict(opsz=14,wght=600)),fuerte=('Inter',dict(opsz=14,wght=700)))
@functools.lru_cache(None)
def fuente(p):
    fam,ejes=PESOS[p]; ruta=f'{AQUI}/tmp/{fam}-{p}.ttf'
    if not os.path.exists(ruta):
        f=TTFont(f'{AQUI}/fuentes/{fam}-VF.ttf'); instantiateVariableFont(f,ejes,inplace=True); f.save(ruta)
    f=TTFont(ruta)
    kern={}
    return f,f.getGlyphSet(),f.getBestCmap(),f['head'].unitsPerEm
def _hb(p):
    import uharfbuzz as hb
    b=hb.Blob.from_file_path(f'{AQUI}/tmp/{PESOS[p][0]}-{p}.ttf'); return hb.Font(hb.Face(b))
_hbc={}
def texto(s,x,y,cuerpo,peso='texto',tr=0,ancla='i'):
    """Devuelve (d, ancho) con el texto en curvas y el kerning de la fuente."""
    import uharfbuzz as hb
    f,gs,cm,upm=fuente(peso)
    if peso not in _hbc:_hbc[peso]=_hb(peso)
    b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(_hbc[peso],b)
    k=cuerpo/upm; orden=f.getGlyphOrder(); adv=0; it=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        it.append((orden[i.codepoint],adv+p.x_offset*k)); adv+=p.x_advance*k+tr*cuerpo
    adv-=tr*cuerpo
    ox=x-(adv if ancla=='f' else adv/2 if ancla=='m' else 0)
    pen=SVGPathPen(gs,ntos=lambda v:('%.3f'%v).rstrip('0').rstrip('.'))
    for n,dx in it: gs[n].draw(TransformPen(pen,(k,0,0,-k,ox+dx,y)))
    return pen.getCommands(),adv
def mover(d,k=1,dx=0,dy=0):
    pen=SVGPathPen(None,ntos=lambda v:('%.3f'%v).rstrip('0').rstrip('.'))
    parse_path(d,TransformPen(pen,(k,0,0,k,dx,dy))); return pen.getCommands()
def svg(capas,vb,mm=None,fondo=None,titulo='Daikoku Agency'):
    x,y,w,h=vb; t=f' width="{mm[0]}mm" height="{mm[1]}mm"' if mm else ''
    r=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fondo}"/>' if fondo else ''
    n=lambda v:('%.3f'%v).rstrip('0').rstrip('.')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{n(x)} {n(y)} {n(w)} {n(h)}"{t} role="img"><title>{titulo}</title>{r}'+''.join(f'<path fill="{c}" d="{d}"/>' for d,c in capas)+'</svg>\n'
def escribir(ruta,s):
    ruta=os.path.join(RAIZ,ruta); os.makedirs(os.path.dirname(ruta),exist_ok=True)
    open(ruta,'w' if isinstance(s,str) else 'wb').write(s); return ruta
# --- logos: lista de capas + caja
def iso(c,p,k=1,dx=0,dy=0): return [(mover(BLOQUES,k,dx,dy),c),(mover(PUNTA,k,dx,dy),p)]
def principal(c,p,k=1,dx=0,dy=0): return iso(c,p,k,dx,dy)+[(mover(NOMBRE,k,dx,dy),c),(mover(AGENCY,k,dx,dy),p)]
CAJA=dict(principal=(0,-11,5249.4,1076),logotipo=(0,0,4440,724),isotipo=(0,0,1000,1000))
def rect(x,y,w,h): return f'M{x} {y}H{x+w}V{y+h}H{x}Z'
# --- PDF en CMYK con sangrado
def pdf(ruta,paginas,modo='cmyk',marcas=True):
    """paginas: [(capas, (ancho_mm, alto_mm), sangrado_mm, k_unidades_a_mm, (ox,oy))]"""
    from reportlab.pdfgen import canvas
    from reportlab.lib.units import mm
    from reportlab.lib.colors import CMYKColor,HexColor
    from fontTools.pens.basePen import BasePen
    ruta=os.path.join(RAIZ,ruta); os.makedirs(os.path.dirname(ruta),exist_ok=True)
    cv=canvas.Canvas(ruta,pageCompression=1); cv.setTitle('Daikoku Agency'); cv.setAuthor('Daikoku Agency')
    col=lambda c:(CMYKColor(*[v/100 for v in CMYK[c.upper()]]) if modo=='cmyk' else HexColor(c))
    for capas,(W,H),b,k,(ox,oy) in paginas:
        g=8 if (b and marcas) else 0; m=b+g
        PW,PH=(W+2*m)*mm,(H+2*m)*mm; cv.setPageSize((PW,PH))
        if b: cv.setTrimBox((m*mm,m*mm,(m+W)*mm,(m+H)*mm)); cv.setBleedBox((g*mm,g*mm,(m+W+b)*mm,(m+H+b)*mm))
        class P(BasePen):
            def __init__(s,p): super().__init__(None); s.p=p
            def _moveTo(s,q): s.p.moveTo(*q)
            def _lineTo(s,q): s.p.lineTo(*q)
            def _curveToOne(s,a,b,c): s.p.curveTo(*a,*b,*c)
            def _closePath(s): s.p.close()
        cv.saveState()
        if b:
            cp=cv.beginPath(); cp.rect(g*mm,g*mm,(W+2*b)*mm,(H+2*b)*mm); cv.clipPath(cp,stroke=0)
        for d,c in capas:
            p=cv.beginPath(); parse_path(d,TransformPen(P(p),(k*mm,0,0,-k*mm,(m-ox*k)*mm,PH-(m-oy*k)*mm)))
            cv.setFillColor(col(c)); cv.drawPath(p,stroke=0,fill=1,fillMode=1)
        cv.restoreState()
        if g:
            cv.setStrokeColor(CMYKColor(1,1,1,1)); cv.setLineWidth(.25)
            for x in (m,m+W):
                for y0,y1 in ((0,g-3),(PH/mm-g+3,PH/mm)): cv.line(x*mm,y0*mm,x*mm,y1*mm)
            for y in (m,m+H):
                for x0,x1 in ((0,g-3),(PW/mm-g+3,PW/mm)): cv.line(x0*mm,y*mm,x1*mm,y*mm)
        cv.showPage()
    cv.save()
    # quita la referencia a Helvetica que reportlab agrega sin usarla
    from pypdf import PdfReader,PdfWriter
    from pypdf.generic import NameObject
    w=PdfWriter(clone_from=PdfReader(ruta))
    for g in w.pages: g['/Resources'].get_object().pop('/Font',None)
    w.compress_identical_objects(remove_orphans=True); w.write(ruta); return ruta
def lum(h):
    f=lambda v:v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    r,g,b=[f(int(h[i:i+2],16)/255) for i in (1,3,5)]; return .2126*r+.7152*g+.0722*b
def contraste(a,b):
    a,b=sorted((lum(a),lum(b)),reverse=True); return (a+.05)/(b+.05)
if __name__=='__main__':
    for a in C:
        print(a.ljust(9),*(f'{b}:{contraste(C[a],C[b]):.2f}' for b in C if b!=a))
