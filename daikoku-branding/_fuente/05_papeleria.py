"""Papelería e impresos en milímetros. PDF en CMYK, textos en curvas, sangrado de 3 mm y marcas de corte."""
from lienzo import *
Z=0.352778 # mm por punto
def tx(s,x,y,pt,c,peso='texto',tr=0,ancla='i'): return (texto(s,x,y,pt*Z,peso,tr,ancla)[0],c)
def RR(x,y,w,h,c): return (rect(x,y,w,h),c)
def ISO(c,q,k,x,y): return iso(c,q,k,x,y)
def LOGO(c,q,w,x,y): return principal(c,q,w/5249.4,x,y+11*w/5249.4)
def NOM(c,w,x,y): return [(mover(LOGOTIPO,w/4440,x,y),c)]
def sal(slug,pags,W_,H_,s=3,px=1600):
    pdf(f'06_papeleria/imprenta/daikoku_{slug}_{W_}x{H_}mm_cmyk.pdf',[(c,(W_,H_),s,1,(0,0)) for c in pags])
    for i,c in enumerate(pags):
        n=f'daikoku_{slug}'+(f'_{i+1}' if len(pags)>1 else '')
        q=escribir(f'06_papeleria/editable-svg/{n}.svg',svg(c,(-s,-s,W_+2*s,H_+2*s),(W_+2*s,H_+2*s)))
        q2=escribir(f'_fuente/tmp/{n}.svg',svg(c,(0,0,W_,H_))); T.append(dict(html=q2,out=f'{RAIZ}/06_papeleria/vista/{n}.png',w=px,h=round(px*H_/W_)))
k=.104
def SEI(x,y,w,h,paso,c,fo): return [(_rec(a_,x,y,w,h),b_) for a_,b_ in seigaiha(w,h,paso,c,fo,x,y) if _rec(a_,x,y,w,h)]
import pathops
def _rec(d_,x,y,w,h):
    q=pathops.Path(); parse_path(d_,q.getPen()); z=pathops.Path(); parse_path(rect(x,y,w,h),z.getPen()); q=pathops.op(q,z,pathops.PathOp.INTERSECTION); pn=SVGPathPen(None,ntos=lambda v:'%.3f'%v); q.draw(pn); return pn.getCommands()
def HAN(x,y,h): return [(mover(a_,h/1000,x,y),b_) for a_,b_ in sello()]
frente=[RR(-3,-3,96,56,N)]+ISO(B,O,k,45-500*k,-26)
dorso=[RR(-3,-3,96,56,WA)]+[(a_,b_) for a_,b_ in principal(N,OV,34/5249.4,7,7)]+[tx('[Nombre Apellido]',7,30.5,12,N,'titulo',-.02),tx('[Cargo]',7,34.8,9,N),tx('[WhatsApp]   [Correo]',7,41.2,9,N),tx('[Dirección], Portoviejo',7,45.2,9,N)]+HAN(75.5,33.2,12)
sal('tarjeta',[frente,dorso],90,50)
sal('hoja-A4',[[RR(-3,-3,216,303,B)]+LOGO(N,OV,48,20,16)+[tx('[Dirección], Portoviejo, Ecuador',20,283,9,X),tx('[WhatsApp]   [Correo]   [Web]',178,283,9,X,ancla='f')]+HAN(181.6,272.5,12),[RR(-3,-3,216,303,N)]+ISO(B,O,.40,-95,-20)],210,297)
sal('sobre-DL',[[RR(-3,-3,226,116,WA)]+LOGO(N,OV,50,14,13)+[tx('[Dirección], Portoviejo, Ecuador',14,99,9,X)],[RR(-3,-3,226,116,N)]+SEI(-3,-3,226,116,26,'#141414',N)+HAN(103,37.5,20)[:0]+HAN(100.2,41,28)],220,110)
sal('carpeta-abierta',[[RR(-3,-3,446,316,N)]+ISO(B,O,.316,223.5,-3)+[RR(-3,-3,223,316,N)]+LOGO(B,O,70,24,24)+[tx('La fortuna',24,268,46,B,'titulo',-.02),tx('se trabaja.',24,285,46,B,'titulo',-.02)]+HAN(184,263,24)],440,310)
sal('tarjeta-gracias',[[RR(-3,-3,154,111,WA)]+[tx('Gracias por',12,30,42,N,'titulo',-.02),tx('confiar tu',12,46,42,N,'titulo',-.02),tx('nicho.',12,62,42,N,'titulo',-.02)]+HAN(120.5,69,24),
 [RR(-3,-3,154,111,N),tx('Desde hoy trabajamos contigo y no con tu competencia.',12,20,11,B,'medio'),tx('Esto es lo que sigue:',12,32,11,B)]+[z for i,s_ in enumerate(['Reunión de arranque: [fecha]','Entrega de accesos y fotos: [fecha]','Primera propuesta: [fecha]']) for z in (tx(str(i+1),12,46+i*12,20,O,'titulo'),tx(s_,22,45.5+i*12,11,B))]+[tx('[Nombre de quien te atiende]   [WhatsApp]',12,93,10,B)]],148,105)
cert=[RR(-3,-3,303,216,WA),RR(-3,-3,90,216,N)]+ISO(B,O,.063,12,14)+NOM(B,63,12,183)+[tx('Nicho cerrado.',104,50,68,N,'titulo',-.02),tx('Daikoku Agency trabaja en exclusiva con',104,72,14,N),tx('[Empresa]',104,91,38,OV,'titulo',-.02),tx('en el nicho de [actividad], en la ciudad de [ciudad],',104,107,14,N),tx('mientras dure nuestro contrato.',104,114,14,N),RR(104,160,66,.35,N),RR(186,160,66,.35,N),tx('[Nombre], por Daikoku Agency',104,167,10,N),tx('[Nombre], por [Empresa]',186,167,10,N),tx('Portoviejo, [día] de [mes] de [año]',104,192,10,X)]+HAN(262,162,31)
sal('certificado-exclusividad-A4',[cert],297,210)
sal('credencial',[[RR(-3,-3,60,92,N)]+ISO(B,O,.026,14,12)+[tx('[Nombre]',6,60,19,B,'titulo',-.02),tx('[Apellido]',6,67.5,19,B,'titulo',-.02),tx('[Cargo]',6,75,11,O)]],54,86)

# señalética y merch
sal('valla-8x4m_escala-1-40',[[RR(-3,-3,206,106,N)]+ISO(B,O,.120,96,-14)+[tx('La fortuna',9,48,50,B,'titulo',-.02),tx('se trabaja.',9,66.5,50,B,'titulo',-.02)]],200,100)
sal('lona-3x1m_escala-1-10',[[RR(-3,-3,306,106,N)]+ISO(B,O,.200,164,-50)+[RR(-3,-3,163,106,N),tx('La fortuna',14,46,84,B,'titulo',-.02),tx('se trabaja.',14,77,84,B,'titulo',-.02)]],300,100)
sal('rotulo-3x1m_escala-1-10',[[RR(-3,-3,306,106,N)]+LOGO(B,O,250,25,24)],300,100)
sal('colgante-60x60cm_escala-1-4',[[RR(-3,-3,156,156,N)]+ISO(B,O,.090,30,30)],150,150)
sal('tote-28x32cm',[ISO(N,OV,.2,40,30)+NOM(N,200,40,260)],280,320,s=0)
sal('camiseta-espalda-28x36cm',[ISO(B,O,.24,20,10)+[tx('La fortuna',20,305,120,B,'titulo',-.02),tx('se trabaja.',20,348,120,B,'titulo',-.02)]],280,360,s=0)
sal('caja-M-tapa_300x220mm',[[RR(-3,-3,306,226,N)]+ISO(B,O,.34,-20,-60)+HAN(262,172,34)],300,220)
cerrar('papel')
# firma de correo
fi=f'''<table cellpadding="0" cellspacing="0" style="font-family:Arial,Helvetica,sans-serif;color:#000;font-size:14px;line-height:20px"><tr><td style="padding-right:16px"><img src="[URL pública de daikoku_avatar_negro.png]" width="72" height="72" alt="Daikoku Agency"></td><td><b style="font-size:16px">[Nombre Apellido]</b><br>[Cargo], Daikoku Agency<br>[WhatsApp] &middot; [correo]<br><span style="color:#9C7726;font-weight:bold">La fortuna se trabaja.</span></td></tr></table>'''
escribir('06_papeleria/firma-de-correo.html','<!doctype html><meta charset="utf-8"><title>Firma de correo</title>\n'+fi)
