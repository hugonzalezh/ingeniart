from kit import *; import pathops,subprocess,zipfile,struct
T=[]
V={'color-oscuro':('#FFFFFF','#C6FF34','#000000'),'color-claro':('#000000','#7F3AED','#FFFFFF'),'color-violeta':('#FFFFFF','#C6FF34','#7F3AED'),
'una-tinta-negro':('#000000','#000000','#FFFFFF'),'una-tinta-blanco':('#FFFFFF','#FFFFFF','#000000'),'una-tinta-violeta':('#7F3AED','#7F3AED','#FFFFFF')}
def vertical(c,p):
    k=1.7; dx=(4059.4-1000*k)/2
    return iso(c,p,k,dx,0)+[(mover(NOMBRE,1,-1190,2050),c),(mover(AGENCY,1,-1188+(4059.4-1251.3)/2,2110),c)]
CAJA['vertical']=(0,0,4059.4,3175)
def descriptor(c,p):
    s='Comunicación, marketing y negocios'; _,a=texto(s,0,0,100,'medio'); cu=100*4059.4/a
    d,_=texto(s,1190,1000-0,cu,'medio'); return iso(c,p)+[(mover(NOMBRE),c),(d,c)]
CAJA['descriptor']=(0,-11,5249.4,1072)
F={'01_principal':('principal',principal),'02_vertical':('vertical',vertical),'03_descriptor':('descriptor',descriptor),
'04_nombre':('logotipo',lambda c,p:[(mover(LOGOTIPO),c)]),'05_isotipo':('isotipo',iso)}
for car,(cj,fn) in F.items():
    for v,(c,p,f) in V.items():
        if car=='04_nombre' and v.startswith('color-violeta'): continue
        b=f'02_logo/{car}/daikoku_{cj}_{v}'; caja=CAJA[cj]; cap=fn(c,p)
        s=escribir(b+'.svg',svg(cap,caja)); mmw=100 if cj!='isotipo' else 40; k=mmw/caja[2]
        pdf(b+'_cmyk.pdf',[(cap,(mmw,caja[3]*k),0,k,(caja[0],caja[1]))])
        w=2400 if cj!='isotipo' else 1200; h=round(w*caja[3]/caja[2])
        T.append(dict(html=s,out=os.path.join(RAIZ,b+'.png'),w=w,h=h,alfa=1))
        fx=caja[2]*.14; cc=(caja[0]-fx,caja[1]-fx,caja[2]+2*fx,caja[3]+2*fx)
        if v in('color-oscuro','color-claro','color-violeta'):
            s=escribir(f'_fuente/tmp/{cj}_{v}_f.svg',svg(cap,cc,fondo=f)); T.append(dict(html=s,out=os.path.join(RAIZ,b+'_con-fondo.png'),w=w,h=round(w*cc[3]/cc[2])))
# avatar y favicon
for n,(f,c,p) in {'negro':('#000000','#FFFFFF','#C6FF34'),'violeta':('#7F3AED','#FFFFFF','#C6FF34')}.items():
    s=escribir(f'02_logo/06_avatar-y-favicon/daikoku_avatar_{n}.svg',svg(iso(c,p,.52,240,240),(0,0,1000,1000),fondo=f)); T.append(dict(html=s,out=s[:-3]+'png',w=1080,h=1080))
s=escribir('02_logo/06_avatar-y-favicon/favicon.svg',svg(iso('#FFFFFF','#C6FF34',.76,120,120),(0,0,1000,1000),fondo='#000000'))
for q in(16,32,180,512): T.append(dict(html=s,out=s[:-4]+f'-{q}.png',w=q,h=q))
# ---------- iconos: dos mitades separadas por el corte de 124 y un núcleo de color
P=lambda *ds:' '.join(ds)
def rr(x,y,w,h,r): return f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w} {y+r}V{y+h-r}A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x} {y+h-r}V{y+r}A{r} {r} 0 0 1 {x+r} {y}Z'
def cir(x,y,r): return f'M{x-r} {y}A{r} {r} 0 1 0 {x+r} {y}A{r} {r} 0 1 0 {x-r} {y}Z'
def pp(d):
    q=pathops.Path(); parse_path(d,q.getPen()); q.convertConicsToQuads(); return q
def corte(cuerpo,nucleo,detalle='',vert=True,aire=124):
    b=pp(cuerpo); b.simplify()
    if vert: b=pathops.op(b,pp(rect(438,-50,124,1100)),pathops.PathOp.DIFFERENCE)
    n=pp(nucleo); n.simplify(); g=pathops.Path(n); g.stroke(aire,pathops.LineCap.ROUND_CAP,pathops.LineJoin.ROUND_JOIN,4); g.convertConicsToQuads(); g=pathops.op(g,n,pathops.PathOp.UNION)
    b=pathops.op(b,g,pathops.PathOp.DIFFERENCE)
    if detalle: n=pathops.op(n,pp(detalle),pathops.PathOp.DIFFERENCE)
    def s(q):
        pen=SVGPathPen(None,ntos=lambda v:('%.2f'%v).rstrip('0').rstrip('.')); q.convertConicsToQuads(); q.draw(pen); return pen.getCommands()
    return s(b),s(n)
def menos(a,b): 
    q=pathops.op(pp(a),pp(b),pathops.PathOp.DIFFERENCE); q.convertConicsToQuads(); pen=SVGPathPen(None); q.draw(pen); return pen.getCommands()
I={
# servicios (trazo original de la web)
's1-marketing-digital':(P(rr(200,0,600,1000,130)),rr(270,110,460,680,8)),
's2-branding':('M290 30H710V200H290Z M290 300H710C750 370 800 450 830 560C710 720 602 900 562 1000H438C398 900 290 720 170 560C200 450 250 370 290 300Z',cir(500,600,96)),
's3-paid-media':(None,None),'s4-graphic-production':('M250 0H750V230H250Z '+rr(0,330,1000,430,90),rect(230,600,540,400),rect(320,720,360,50)+rect(320,840,260,50)),
'01-mensaje':(rr(0,60,1000,680,130)+'M120 640H400L120 960Z',cir(500,400,120)),
'02-calendario':(menos(rr(0,90,1000,910,110)+'M200 0H320V90H200Z M680 0H800V90H680Z',rect(0,330,1000,80)),rect(600,600,220,220),''),
'03-resultados':(rect(0,620,300,380)+rect(350,380,300,620),'M700 1000V200L850 0L1000 200V1000Z'),
'04-video':(rr(0,130,1000,740,120),'M380 290V710L740 500Z'),
'05-ciudad':('M500 0A400 400 0 0 1 900 400C900 640 680 830 500 1000C320 830 100 640 100 400A400 400 0 0 1 500 0Z',cir(500,390,150)),
'06-propuesta':('M100 0H660L900 240V1000H100Z',rect(300,560,400,120)),
'07-cotizacion':(rr(0,150,1000,700,100),cir(500,500,175)),
'08-reunion':(cir(230,250,170)+cir(770,250,170)+'M0 1000V720A230 230 0 0 1 438 720V1000Z M562 1000V720A230 230 0 0 1 1000 720V1000Z',cir(500,560,130)),
'09-edicion':('M500 0L720 220V1000H280V220Z',rect(280,560,440,170)),
'10-tiempo':(cir(500,500,500),'M440 200H560V470L770 640L690 740L440 545Z'),
'11-investigacion':(menos(cir(430,430,430),cir(430,430,270)),'M680 790L790 680L1000 890L890 1000Z'),
'12-anuncio':('M0 330H438V670H0Z M562 270L860 60V940L562 730Z','M922 380H1010V620H922Z'),
}
import re as _re
web=open('/dev/null').read()
ic3=('M438 3.9A500 500 0 0 0 3.9 438L191.2 438A315 315 0 0 1 438 191.2Z M562 3.9A500 500 0 0 1 996.1 438L808.8 438A315 315 0 0 0 562 191.2Z M562 996.1A500 500 0 0 0 996.1 562L808.8 562A315 315 0 0 1 562 808.8Z M438 996.1A500 500 0 0 1 3.9 562L191.2 562A315 315 0 0 0 438 808.8Z',cir(500,500,190))
ICON={}
for n,a in I.items():
    if n=='s3-paid-media': ICON[n]=ic3; continue
    vert=n not in('03-resultados','11-investigacion','12-anuncio')
    ICON[n]=corte(*a,vert=vert,aire=62 if n[0]=='s' else 124)
json.dump(ICON,open('tmp/iconos.json','w'))
for n,(b,c) in ICON.items():
    for v,(x,y) in {'claro':('#000000','#7F3AED'),'oscuro':('#FFFFFF','#C6FF34'),'una-tinta':('#000000','#000000')}.items():
        escribir(f'05_recursos/iconos/{v}/daikoku_icono_{n}_{v}.svg',svg([(b,x),(c,y)],(-40,-40,1080,1080)))
# patrones: el corte repetido, un solo módulo en lima
def patron(f,c,p,acento,n=6,m=6):
    L=[]
    for j in range(m):
        for i in range(n):
            x,y=i*1124,j*1124; L+= [(mover(BLOQUES,1,x,y),c),(mover(PUNTA,1,x,y),acento if (i,j)==(3,2) else p)]
    return L
for n,a in {'negro':('#000000','#1B1B1F','#1B1B1F','#C6FF34'),'violeta':('#7F3AED','#6D2BDA','#6D2BDA','#C6FF34'),'claro':('#FFFFFF','#F2F1F6','#F2F1F6','#7F3AED')}.items():
    s=escribir(f'05_recursos/patron/daikoku_patron_{n}.svg',svg(patron(*a),(-62,-62,6744,6744),fondo=a[0])); T.append(dict(html=s,out=s[:-3]+'png',w=2000,h=2000))
json.dump(T,open('tmp/t1.json','w'))
if __name__=='__main__':
    # hoja de control
    g=lambda s,w:f'<img src="{s}" style="width:{w}px">'
    h='<body style="margin:0;background:#888;display:grid;grid-template-columns:repeat(5,300px);gap:12px;padding:12px">'
    for car,(cj,_) in F.items():
        for v,f in (('color-oscuro','#000'),('color-claro','#fff'),('color-violeta','#7F3AED')):
            q=f'../../02_logo/{car}/daikoku_{cj}_{v}.svg'
            if os.path.exists('tmp/'+q): h+=f'<div style="background:{f};padding:30px">{g(q,240)}</div>'
    for n in ICON: h+=f'<div style="background:#fff;padding:20px;font:12px Arial">{g(f"../../05_recursos/iconos/claro/daikoku_icono_{n}_claro.svg",120)}{g(f"../../05_recursos/iconos/claro/daikoku_icono_{n}_claro.svg",28)}{n}</div>'
    open('tmp/control.html','w').write(h)
    T.append(dict(html=AQUI+'/tmp/control.html',out=AQUI+'/tmp/control.png',w=1580,h=1700)); json.dump(T,open('tmp/t1.json','w'))
