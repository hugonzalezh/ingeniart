from lienzo import *
W=936
def fir(c,q=L,x=952,y=1214): return I_(c,q,.056,x,y)
# ---- Carrusel A: ¿cuánto te cuesta un cliente? (ejemplo) — un solo lienzo continuo
def carrusel(slug,n,fondo,cont,lam,mm):
    for i in range(n):
        pieza(f'07_redes/carruseles/{slug}/{i+1:02d}_{slug}_1080x1350',1080,1350,lam[i][0] or fondo,f(f'<g transform="translate({-i*1080} 0)">{cont}</g>')+lam[i][1]+f(avance(72,1300,936,(i+1)/n,N if lam[i][0]==L else O,'#8E887755')),m=mm[i])
num=lambda i,n,c: p(72,1218,300,34,f'{i} de {n}',c)
# franja continua: 600 dólares se vuelven 20 clientes
c=r(540,700,1692,180,V)+''.join(d(PUNTA,L,.084,2290+(i%10)*88,(700 if i<10 else 796)-0) for i in range(20))
lam=[(N,t(72,72,W,168,'¿Cuánto\nte cuesta un\ncliente?')+p(72,1000,700,42,'Una cuenta de un minuto. Desliza.')+f(fir(B))),
(N,t(72,72,W,120,'Suma lo que\ngastaste.')+p(72,380,820,42,'Anuncios, diseño, vendedores, volantes. Todo lo del mes pasado.')+t(72,980,W,150,'US$ 600')+p(588,1218,420,34,'Ejemplo','#B9B9C2','','text-align:right')+num(2,6,B)),
(N,t(72,72,W,120,'Cuenta los\nclientes nuevos.')+p(72,380,820,42,'Solo los que compraron por primera vez.')+t(72,980,W,150,'20 clientes',L)+p(588,1218,420,34,'Ejemplo','#B9B9C2','','text-align:right')+num(3,6,B)),
(L,t(72,72,W,120,'Divide.',N)+t(72,300,W,150,'600 ÷ 20',N)+f(r(72,500,936,8,N))+t(60,560,1000,520,'30',N,'line-height:.8')+p(72,1090,840,46,'Cada cliente costó US$ 30.',N,'d')+num(4,6,N)),
(D,t(72,72,W,120,'¿Es mucho o\nes poco?')+p(72,390,860,46,'Depende de cuánto te deja. Si ganas US$&nbsp;12 por venta y no vuelve, pierdes. Si ganas US$&nbsp;80, puedes invertir más.')+f(r(72,800,144,150,V),r(72,1000,936,150,L))+p(240,846,600,42,'Gana 12: pierde 18')+p(110,1046,700,42,'Gana 80: le quedan 50',N,'d')+num(5,6,B)),
(V,t(72,72,W,150,'Ahora haz\nla tuya.')+p(72,420,820,46,'Si te falta alguno de los dos números, empecemos por ahí. Escríbenos.')+f(I_(B,L,.6,72,640)))]
carrusel('cuanto-cuesta-un-cliente',6,N,c,lam,[{V:WA,L:O}]*3+[{L:O}]+[{D:N,V:'#5C564A',L:O}]+[{V:WA,B:N,L:OV}])
# ---- Carrusel B: cómo trabajamos: deslizar es armar el signo
pas=[('Escuchar','Auditamos tus cuentas, tus ventas y a tres competidores.'),('Definir','Acordamos a quién le vendes, qué le dices y qué vas a ofrecer.'),('Hacer','Grabamos, diseñamos, publicamos y respondemos.'),('Contar','Cada mes revisamos contigo cuánto entró y qué sigue.')]
def sg(k,x,y,m,c,q,li): return ''.join(d(BL[i],c,k,x,y) if i<m else f'<path d="{BL[i]}" transform="translate({x} {y}) scale({k})" fill="none" stroke="{li}" stroke-width="4"/>' for i in range(4))+(d(PUNTA,q,k,x,y) if m>4 else f'<path d="{PUNTA}" transform="translate({x} {y}) scale({k})" fill="none" stroke="{li}" stroke-width="4"/>')
lam=[(N,f(sg(.936,72,72,0,B,L,'#5E5E66'))+t(72,1040,W,110,'La fortuna se trabaja\nen cuatro pasos.','#FFFFFF')) ]
for i,(a,b) in enumerate(pas): lam.append((V if i%2==0 else D,f(sg(.70,72,72,i+1,B,L,'#B79BF5' if i%2==0 else '#7F62C9'))+t(72,836,W,170,a)+p(72,1024,860,46,b)+num(i+2,6,B)))
lam.append((N,f(sg(.86,110,72,5,B,L,N))+t(72,996,W,104,'Y ahí aparece\ntu empresa.')+p(72,1226,700,38,'¿Tu nicho está libre? Escríbenos.',L,'d')))
carrusel('cuatro-pasos',6,N,'',lam,[{L:O}]+[{V:WA,B:N,'#B79BF5':'#B5AB93',L:O} if i%2==0 else {D:N,'#7F62C9':'#5C564A',L:O} for i in range(4)]+[{L:O}])
# ---- Carrusel C: antes de pagar un logo
pr=[('¿Quién es tu\ncliente?','Si la respuesta es «todos», todavía no se puede diseñar.'),('¿Qué dices tú que\notro no puede?','Una frase. Si la firma tu competencia, sigue buscando.'),('¿Dónde se va\na ver?','Un letrero, un bordado y un ícono de 16 píxeles piden cosas distintas.'),('¿Quién lo va\na usar?','Tu imprenta, tu vendedora, tu sobrino. Necesitan reglas, no solo un archivo.'),('¿Qué archivos\nte entregan?','Pide SVG, PDF y PNG, en color, en negativo y a una tinta. Y la cesión de derechos por escrito.')]
lam=[(V,t(72,72,W,186,'Antes de\npagar\nun logo')+f(f'<rect x="72" y="690" width="936" height="400" fill="none" stroke="{L}" stroke-width="7" stroke-dasharray="30 22"/>')+t(72,830,936,110,'5 preguntas',L,'text-align:center')+f(fir(B)))]
fs=[(B,N,V),(N,B,L),(G,N,V),(D,B,L),(B,N,V)]
for i,(a,b) in enumerate(pr):
    fo,tx,ac=fs[i]; lam.append((fo,t(48,-20,1000,730,str(i+1),ac,'line-height:.95')+t(72,730,W,124,a,tx)+p(72,1010,880,44,b,tx)+num(i+2,7,tx)))
lam.append((L,t(72,72,W,140,'Con eso claro,\nel logo sale\nsolo.',N)+p(72,520,860,46,'Casi. Pero sale mejor, y dura más.',N)+f(I_(N,N,.56,72,700))))
carrusel('antes-de-pagar-un-logo',7,V,'',lam,[{V:N,L:O},{V:OV,B:WA},{L:O},{G:WA,V:OV},{D:N,L:O},{V:OV,B:WA},{L:O}])
# ---- Historias 1080x1920: libre 250 arriba, 340 abajo
MH={'01':{V:WA,B:N,N:WA,X:'#B9B3A6',L:OV},'05':{D:N,V:WA,L:O},'07':{V:OV,G:'#E6DECB',B:WA},'08':{V:N,L:O}}
def h(slug,fo,cu): pieza(f'07_redes/historias/daikoku_historia_{slug}_1080x1920',1080,1920,fo,cu,m=MH.get(slug[:2],{V:WA,L:O}))
F=lambda *c:f(*c,h=1920)
h('01_pregunta',V,t(72,260,W,170,'¿Qué quieres\nlograr este\nmes?')+F(r(72,850,936,480,B))+p(120,1060,840,48,'[ sticker de preguntas ]',X,'','text-align:center')+F(fir(B,L,72,1470)))
h('02_encuesta',N,F(r(0,0,1080,960,L))+t(72,270,W,200,'¿Publicar',N)+t(72,1010,W,200,'o vender?')+p(72,1290,840,48,'[ sticker de encuesta aquí ]','#B9B9C2')+p(72,500,800,48,'Elige lo que más te urge este mes.',N)+F(fir(B,L,72,1470)))
h('03_nuevo-reel',N,F(r(138,258,804,1024,O),r(150,270,780,1000,N))+p(150,740,780,44,'[ pega aquí el Reel ]','#B9B9C2','','text-align:center')+t(72,1330,W,130,'Nuevo Reel.'))
h('04_nicho-libre',N,F(d(BLOQUES,V,.8,140,260),f'<path d="{PUNTA}" transform="translate(140 260) scale(.8)" fill="none" stroke="{L}" stroke-width="8" stroke-dasharray="30 22"/>')+t(72,1120,W,160,'¿Tu nicho\nestá libre?')+p(72,1460,800,46,'Escríbenos «NICHO».',L,'d'))
h('05_dato',D,t(72,262,W,140,'Haz la cuenta.')+F(r(72,470,430,430,V),r(578,470,430,430,V))+t(110,510,360,64,'Lo que\ngastaste',N)+t(616,510,360,64,'Clientes\nnuevos',N)+t(490,620,100,110,'÷',B,'text-align:center')+F(r(72,976,936,520,L))+t(110,1020,860,120,'Lo que te\ncuesta cada\ncliente',N))
h('06_detras',N,F(r(72,270,936,936,'#26262B'))+p(72,700,936,44,'[ foto de la grabación ]','#B9B9C2','','text-align:center')+t(72,1250,W,150,'Hoy se\ntrabaja.')+F(fir(B,L,952,1470)))
h('07_testimonio',B,F(r(0,0,1080,960,G))+p(72,560,936,44,'[ foto del cliente, con su permiso ]',X,'','text-align:center')+t(72,1010,W,92,'[Frase real del\ncliente, máximo\n12 palabras]',N)+p(72,1330,900,44,'[Nombre, empresa y ciudad]',N,'d')+F(fir(N,V,72,1470)))
h('08_anuncio-reunion',V,F(ico('08',B,L,.62,72,262))+t(72,970,W,142,'Conversemos.')+p(72,1150,860,50,'Una reunión para saber qué vendes, a quién y qué quieres lograr.')+p(72,1440,800,46,'[ enlace o WhatsApp ]',L,'d'))
# ---- portadas de Reels: título dentro del 4:5 central
def rl(slug,fo,cu): pieza(f'07_redes/portadas-reels/daikoku_portada-reel_{slug}_1080x1920',1080,1920,fo,cu,m={V:N,D:WA,L:O} if fo!=D else {D:WA,B:N,L:OV})
for i,(sl,ti,ic,fo,ac,tc) in enumerate([('se-cuenta','Se\ncuenta.','03',V,L,B),('se-graba','Se\ngraba.','04',N,L,B),('se-pregunta','Se\npregunta.','01',D,L,B),('se-disena','Se\ndiseña.','s2',L,N,N)]):
    rl(f'{i+1:02d}_{sl}',fo,F(ico(ic,tc,ac if fo!=L else V,.66,350,300))+t(72,1010,W,216,ti,tc,'line-height:.9')+p(72,1440,860,46,'[ tema del Reel ]',tc)+F(fir(tc,ac if fo!=L else N,952,1450)))
# ---- destacadas, perfil, portadas
for n,sl,ic,fo,c_,q in [(1,'servicios','s1',V,B,L),(2,'marca','s2',N,B,L),(3,'resultados','03',D,B,L),(4,'preguntas','01',B,N,V),(5,'equipo','08',L,N,V),(6,'nicho','05',N,B,L)]:
    pieza(f'07_redes/destacadas/daikoku_destacada_{n:02d}_{sl}_1080x1920',1080,1920,N,F(ico(ic,B,O,.36,360,780)))
g=lambda *c,w,h:f(*c,w=w,h=h)
pieza('07_redes/perfil/daikoku_portada-facebook_1702x630',1702,630,N,g(I_(WA,O,1.5,900,-560),r(1640,560,40,40,N,'opacity="0"'),w=1702,h=630)+t(150,170,760,150,'La fortuna\nse trabaja.')+p(150,490,560,34,'Marketing, publicidad y negocios'))
pieza('07_redes/perfil/daikoku_portada-linkedin_1128x191',1128,191,N,g(I_(WA,O,.62,640,-190-120),w=1128,h=191)+t(300,44,330,50,'La fortuna\nse trabaja.'),k=2)
pieza('07_redes/perfil/daikoku_portada-youtube_2560x1440',2560,1440,N,g(I_(WA,O,2.3,1330,-900),w=2560,h=1440)+t(560,560,700,150,'La fortuna\nse trabaja.'))
# ---- anuncios
def an(slug,fo,cu,cu2):
    pieza(f'07_redes/anuncios/daikoku_anuncio_{slug}_1080x1350',1080,1350,fo,cu,m={V:WA,L:O} if fo==N else {V:WA,B:N,N:WA,L:BE}); pieza(f'07_redes/anuncios/daikoku_anuncio_{slug}_1080x1920',1080,1920,fo,cu2,m={V:WA,L:O} if fo==N else {V:WA,B:N,N:WA,L:BE})
nk=lambda x,y,k:d(BLOQUES,V,k,x,y)+f'<path d="{PUNTA}" transform="translate({x} {y}) scale({k})" fill="none" stroke="{L}" stroke-width="8" stroke-dasharray="30 22"/>'
btn=lambda x,y,tx,b,c,w=470:f(r(x,y,w,96,b),h=1920)+p(x,y+22,w,40,tx,c,'d','text-align:center')
an('nicho-libre',N,f(nk(150,60,.78))+t(72,880,W,132,'¿Tu nicho\nestá libre?')+btn(72,1182,'Pregunta ahora',BE,B)+f(fir(B)),F(nk(265,285,.55))+t(72,880,W,140,'¿Tu nicho\nestá libre?')+p(72,1170,860,40,'Una sola empresa por nicho, en cada ciudad.'))
an('costo-por-cliente',V,t(72,72,W,168,'¿Cuánto\nte cuesta\nun cliente?')+f(r(72,640,936,420,B))+t(112,690,860,120,'US$ [  ? ]',N)+p(112,860,840,46,'Si no lo sabes, es lo primero que vamos a contar juntos.',N)+btn(72,1182,'Haz la cuenta',BE,'#FFFFFE')+f(I_(N,'#9C7726',.056,952,1222).replace(N,B)),t(72,290,W,160,'¿Cuánto\nte cuesta\nun cliente?')+F(r(72,800,936,400,B))+t(112,846,860,120,'US$ [  ? ]',N)+p(112,1010,840,44,'Si no lo sabes, es lo primero que vamos a contar juntos.',N))
cerrar('redes')
