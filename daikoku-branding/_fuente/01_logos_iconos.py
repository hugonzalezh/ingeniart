from marca import *; import pathops
T=[]
V={'color-oscuro':(B,O,N),'color-claro':(N,OV,WA),'una-tinta-negro':(N,N,B),'una-tinta-blanco':(B,B,N),'una-tinta-oro':(O,O,N)}
def exporta(carp,nom,cj,fn):
    for v,(c,p_,f) in V.items():
        b=f'02_logo/{carp}/daikoku_{nom}_{v}'; caja=CAJA[cj]; cap=fn(c,p_)
        s=escribir(b+'.svg',svg(cap,caja)); mmw=40 if cj=='simbolo' else 60 if cj=='vertical' else 100; k=mmw/caja[2]
        pdf(b+'_cmyk.pdf',[(cap,(mmw,caja[3]*k),0,k,(caja[0],caja[1]))])
        w=1200 if cj in('simbolo','vertical') else 2400; T.append(dict(html=s,out=os.path.join(RAIZ,b+'.png'),w=w,h=round(w*caja[3]/caja[2]),alfa=1))
        if v[:5]=='color':
            fx=caja[2]*.12; cc=(caja[0]-fx,caja[1]-fx,caja[2]+2*fx,caja[3]+2*fx); s=escribir(f'_fuente/tmp/{nom}_{v}_f.svg',svg(cap,cc,fondo=f)); T.append(dict(html=s,out=os.path.join(RAIZ,b+'_con-fondo.png'),w=w,h=round(w*cc[3]/cc[2])))
for i,(n,fn) in enumerate(VERS.items(),1): exporta(f'{i:02d}_{n}',n,n,fn)
import unicodedata
lim=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
for n,(p1,p2) in NICHOS.items():
    for v,(c,q,f) in {'sobre-negro':(B,O,N),'sobre-claro':(N,OV,WA),'una-tinta-negro':(N,N,p1)}.items():
        cj=CAJA['nicho']; cap=nicho(n,c,q); b=f'08_nichos/{lim(n)}/daikoku_{lim(n)}_logo_{v}'; s=escribir(b+'.svg',svg(cap,cj)); T.append(dict(html=s,out=os.path.join(RAIZ,b+'.png'),w=2400,h=492,alfa=1)); pdf(b+'_cmyk.pdf',[(cap,(100,20.5),0,100/5249.4,(0,-11))])
for n,(f,c,p_) in {'negro':(N,B,O),'washi':(WA,N,OV)}.items():
    s=escribir(f'02_logo/07_avatar-y-favicon/daikoku_avatar_{n}.svg',svg(iso(c,p_,.52,240,240),(0,0,1000,1000),fondo=f)); T.append(dict(html=s,out=s[:-3]+'png',w=1080,h=1080))
s=escribir('02_logo/07_avatar-y-favicon/favicon.svg',svg(iso(B,O,.80,100,100),(0,0,1000,1000),fondo=N))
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
ic3=('M438 3.9A500 500 0 0 0 3.9 438L191.2 438A315 315 0 0 1 438 191.2Z M562 3.9A500 500 0 0 1 996.1 438L808.8 438A315 315 0 0 0 562 191.2Z M562 996.1A500 500 0 0 0 996.1 562L808.8 562A315 315 0 0 1 562 808.8Z M438 996.1A500 500 0 0 1 3.9 562L191.2 562A315 315 0 0 0 438 808.8Z',cir(500,500,190))
ICON={}
for n,a in I.items():
    if n=='s3-paid-media': ICON[n]=ic3; continue
    vert=n not in('03-resultados','11-investigacion','12-anuncio')
    ICON[n]=corte(*a,vert=vert,aire=62 if n[0]=='s' else 124)
json.dump(ICON,open('tmp/iconos.json','w'))
for n,(b,c) in ICON.items():
    for v,(x,y) in {'claro':(N,OV),'oscuro':(B,O),'una-tinta':('#000000','#000000')}.items():
        escribir(f'05_recursos/iconos/{v}/daikoku_icono_{n}_{v}.svg',svg([(b,x),(c,y)],(-40,-40,1080,1080)))
def dentro(cap,w,h): return cap
for n,(f,c) in {'negro':(N,'#17150F'),'washi':(WA,'#E6DECB')}.items():
    s=escribir(f'05_recursos/patron/daikoku_seigaiha_{n}.svg',svg(seigaiha(2000,2000,250,c,f),(0,0,2000,2000),fondo=f)); T.append(dict(html=s,out=s[:-3]+'png',w=2000,h=2000))
for n,(ti,pa) in {'bermellon':(BE,WA),'una-tinta-negro':(N,B)}.items():
    s=escribir(f'05_recursos/sello/daikoku_sello_{n}.svg',svg(sello(0,0,1000,ti,pa),(0,0,700,1000))); T.append(dict(html=s,out=s[:-3]+'png',w=700,h=1000,alfa=1)); pdf(f'05_recursos/sello/daikoku_sello_{n}_cmyk.pdf',[(sello(0,0,1000,ti,pa),(14,20),0,.02,(0,0))])
s_='<body style="margin:0;background:#777;display:grid;grid-template-columns:repeat(6,250px);gap:8px;padding:8px;font:11px Arial">'
g=lambda q,f,w=210:f'<div style="background:{f};padding:20px"><img src="{RAIZ}/{q}" style="width:{w}px"></div>'
for i,n in enumerate(VERS,1):
    s_+=g(f'02_logo/{i:02d}_{n}/daikoku_{n}_color-oscuro.svg',N)+g(f'02_logo/{i:02d}_{n}/daikoku_{n}_color-claro.svg',WA)
for n,(a_,b_) in NICHOS.items(): s_+=g(f'08_nichos/{lim(n)}/daikoku_{lim(n)}_logo_sobre-negro.svg',N)+g(f'08_nichos/{lim(n)}/daikoku_{lim(n)}_logo_una-tinta-negro.svg',a_)
for n in('negro','washi'): s_+=g(f'05_recursos/patron/daikoku_seigaiha_{n}.svg',N)
s_+=g('05_recursos/sello/daikoku_sello_bermellon.svg',WA,120)
for n in list(ICON)[:9]: s_+=g(f'05_recursos/iconos/claro/daikoku_icono_{n}_claro.svg',B,90)
c_=escribir('_fuente/tmp/control.html',s_); T.append(dict(html=c_,out=AQUI+'/tmp/control.png',w=1560,h=1500))
json.dump(T,open('tmp/t1.json','w'))
