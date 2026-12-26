"""Versiones del logo, sello, seigaiha e íconos. Sin personaje."""
from kit import *
O,OV,WA,BE,K,N,B=(C[k] for k in('oro','oroviejo','washi','bermellon','carbon','negro','blanco'))
def _w(d):
    from fontTools.pens.boundsPen import BoundsPen
    b=BoundsPen(None); parse_path(d,b); return b.bounds
def vertical(c,p):
    k=1.7; dx=(4059.4-1000*k)/2
    return iso(c,p,k,dx,0)+[(mover(NOMBRE,1,-1190,2050),c),(mover(AGENCY,1,-1188+(4059.4-1251.3)/2,2110),p)]
def corto(c,p): return iso(c,p)+[(mover(NOMBRE,1.27,-321,93.5),c)]
def completo(c,p):
    L=principal(c,p)+[(rect(5600,0,26,1000),p)]
    for i,s in enumerate(('Marketing','Publicidad','Negocios')): L.append((texto(s,5830,196+i*390,268,'titulo',-.01)[0],c))
    return L
def nicho(n,c,p):
    """El nombre del nicho ocupa el lugar de «Agency». La cima siempre es dorada."""
    return iso(c,p)+[(mover(NOMBRE),c),(texto(n,1190,1000,250,'titulo',-.01)[0],p)]
CAJA={'principal':(0,-11,5249.4,1076),'palabra':(0,0,4440,724),'simbolo':(0,0,1000,1000),'vertical':(0,0,4059.4,3175),'completo':(0,-11,7190,1076),'corto':(0,0,6346,1000),'nicho':(0,-11,5249.4,1076)}
VERS={'completo':completo,'principal':principal,'corto':corto,'vertical':vertical,'palabra':lambda c,p:[(mover(LOGOTIPO),c)],'simbolo':iso}
_kj={}
def kanji(ch,x,y,cuerpo):
    from fontTools.varLib.instancer import instantiateVariableFont
    from fontTools import subset
    r=AQUI+'/fuentes/kanji-daikoku.ttf'
    if not os.path.exists(r):
        f=TTFont('/tmp/claude-0/s/640035055148/scratchpad/NotoSerifJP.ttf'); o=subset.Options(); o.layout_features=[]; z=subset.Subsetter(o); z.populate(text='大黒'); z.subset(f); instantiateVariableFont(f,{'wght':800},inplace=True); f.save(r)
    f=TTFont(r); gs=f.getGlyphSet(); pen=SVGPathPen(gs); k=cuerpo/f['head'].unitsPerEm; gs[f.getBestCmap()[ord(ch)]].draw(TransformPen(pen,(k,0,0,-k,x,y))); return pen.getCommands()
def sello(x=0,y=0,l=1000,tinta=BE,papel=WA):
    """Hanko: 大黒 en vertical, calado en bermellón. 700 x 1000."""
    k=l/1000; j=lambda d:mover(d,k,x,y)
    m=f'M40 0H660L700 38V962L664 1000H36L0 960V44Z'
    q=[]
    for ch,yy in(('大',62),('黒',508)):
        d=kanji(ch,0,0,1000); a,b,c_,e=_w(d); s=430/max(c_-a,e-b); q.append((j(mover(d,s,350-(a+c_)/2*s,yy+215-(b+e)/2*s)),papel))
    return [(j(m),tinta)]+q
def cima_marco(ox,oy,k):
    """tres cimas concéntricas, para el seigaiha"""
    out=[]
    for i,s in enumerate((1,.70,.42)):
        out.append(mover(PUNTA,k*s,ox-500*k*s,oy-1000*k*s))
    return out
def seigaiha(W,H,paso,c,fondo,x0=0,y0=0):
    k=paso/736; h=404*k; L=[]; f=0; y=y0+h*.0
    while y<y0+H+h*1.2:
        x=x0+(paso/2 if f%2 else 0)-paso*0
        while x<x0+W+paso:
            a,b,d_=cima_marco(x,y+h,k); L+=[(a,c),(b,fondo),(d_,c)]; x+=paso
        y+=h*.5*2*.62; f+=1
    return L
