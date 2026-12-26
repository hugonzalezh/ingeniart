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
# tarjeta
k=.104; frente=[RR(-3,-3,96,56,N)]+ISO(V,L,k,45-500*k,-26)
dorso=[RR(-3,-3,96,56,B)]+NOM(N,30,7,7)+[tx('[Nombre Apellido]',7,29.5,13,N,'titulo',-.01),tx('[Cargo]',7,34,9,N),tx('[WhatsApp]   [correo]',7,41.2,9,N),tx('Portoviejo, Manabí, Ecuador',7,45.2,9,N)]+ISO(N,V,.0085,74.5,34.5+2.2)
sal('tarjeta',[frente,dorso],90,50)
# hoja membretada
hoja=[RR(-3,-3,216,303,B)]+LOGO(N,V,48,20,16)+[tx('Portoviejo, Manabí, Ecuador',20,283,9,X),tx('[WhatsApp]   [correo]   [dominio]',190,283,9,X,ancla='f')]
rev=[RR(-3,-3,216,303,N)]+ISO(V,L,.40,105-200,-20)
sal('hoja-A4',[hoja,rev],210,297)
# sobre
sal('sobre-DL',[[RR(-3,-3,226,116,B)]+LOGO(N,V,50,14,13)+[tx('Portoviejo, Manabí, Ecuador',14,99,9,X)],[RR(-3,-3,226,116,V)]+ISO(D,L,.226,-3,-88)],220,110)
# carpeta abierta 440x310 exterior
car=[RR(-3,-3,446,316,N)]+ISO(V,L,.316,223.5,-3)+[RR(-3,-3,223,316,N)]+LOGO(B,L,70,24,24)+[tx('La fortuna',24,270,46,B,'titulo',-.025),tx('se trabaja.',24,286,46,B,'titulo',-.025)]
sal('carpeta-abierta',[car],440,310)
# tarjeta de gracias A6 y certificado A4
sal('tarjeta-gracias',[[RR(-3,-3,154,111,L)]+[tx('Gracias por',12,30,44,N,'titulo',-.025),tx('confiar tu',12,45,44,N,'titulo',-.025),tx('nicho.',12,60,44,N,'titulo',-.025)]+ISO(N,N,.020,116,73),
 [RR(-3,-3,154,111,B),tx('Desde hoy trabajamos contigo y no con tu competencia.',12,20,11,N,'medio'),tx('Esto es lo que sigue:',12,32,11,N)]+[z for i,s in enumerate(['Reunión de arranque: [fecha]','Entrega de accesos y fotos: [fecha]','Primera propuesta: [fecha]']) for z in (tx(str(i+1),12,46+i*12,20,V,'titulo'),tx(s,22,45.5+i*12,11,N))]+[tx('[Nombre de quien te atiende]   [WhatsApp]',12,93,10,X)]],148,105)
cert=[RR(-3,-3,303,216,B),RR(-3,-3,90,216,N)]+[(mover(BLOQUES,.063,12,14),V),(mover(PUNTA,.063,12,14),L)]+NOM(B,63,12,183)+[tx('Nicho cerrado.',104,50,72,N,'titulo',-.025),tx('Daikoku Agency trabaja en exclusiva con',104,70,14,N),tx('[Empresa]',104,90,38,V,'titulo',-.02),tx('en el nicho de [actividad], en la ciudad de [ciudad],',104,106,14,N),tx('mientras dure nuestro contrato.',104,113,14,N),RR(104,160,70,.35,N),RR(196,160,70,.35,N),tx('[Nombre], por Daikoku Agency',104,167,10,N),tx('[Nombre], por [Empresa]',196,167,10,N),tx('Portoviejo, [día] de [mes] de [año]',104,192,10,X)]
sal('certificado-exclusividad-A4',[cert],297,210)
# credencial 54 x 86, lona 3 x 1 m (escala 1:10), rótulo luminoso
sal('credencial',[[RR(-3,-3,60,92,V)]+ISO(B,L,.026,14,12)+[tx('[Nombre]',6,60,20,B,'titulo',-.02),tx('[Apellido]',6,67.5,20,B,'titulo',-.02),tx('[Cargo]',6,75,11,B)]],54,86)
sal('lona-3x1m_escala-1-10',[[RR(-3,-3,306,106,N)]+ISO(V,L,.200,150,-50)+[RR(-3,-3,140,106,N),tx('La fortuna',14,46,92,B,'titulo',-.025),tx('se trabaja.',14,78,92,B,'titulo',-.025)]],300,100)
sal('rotulo-3x1m_escala-1-10',[[RR(-3,-3,306,106,N)]+LOGO(B,L,250,25,24)],300,100)
cerrar('papel')
# firma de correo
fi=f'''<table cellpadding="0" cellspacing="0" style="font-family:Arial,Helvetica,sans-serif;color:#000;font-size:14px;line-height:20px"><tr><td style="padding-right:16px"><img src="[URL pública de daikoku_avatar_negro.png]" width="72" height="72" alt="Daikoku Agency"></td><td><b style="font-size:16px">[Nombre Apellido]</b><br>[Cargo], Daikoku Agency<br>[WhatsApp] &middot; [correo]<br><span style="color:#7F3AED;font-weight:bold">La fortuna se trabaja.</span></td></tr></table>'''
escribir('06_papeleria/firma-de-correo.html','<!doctype html><meta charset="utf-8"><title>Firma de correo</title>\n'+fi)
