from lienzo import *
F='2026-12-26'
def fir(c,q=L,x=952,y=1222): return I_(c,q,.056,x,y)
P=[]
OSC={V:WA,D:K,L:O,G:WA}                       # sobre negro
CLA={V:WA,B:N,N:WA,L:OV}                       # negativo: fondo washi, piezas negras
LIS={V:OV,G:WA,L:O}                            # claro directo
NEG={V:N,D:N,L:O}                              # a negro
M={'cuatro-piezas':CLA,'que-te-sigan':{V:N,N:WA,L:O},'que-te-encuentren':{D:WA,V:N,B:N,L:OV},'que-te-vean':LIS,'costo-por-cliente':NEG,'publicar-no-es-vender':{L:O},
'asi-se-trabaja':{'#1B1B1F':'#241F14',D:'#4A3A16',V:'#7A5E22',L:O},'no-con-tu-competencia':{D:N,V:WA,L:O},'antes-de-grabar':LIS,'un-mes-de-prosperidad':{V:O,B:WA,L:O},'tu-logo-no-es-tu-marca':CLA,
'sin-oferta-es-ruido':{L:O,'#2A1166':'#3A362D','#241052':'#2A2720'},'lo-que-no-se-cuenta':CLA,'30-segundos-4-horas':{D:N,L:O,'#CFC4F2':'#B9B3A6'},'encajamos-si':{L:WA},'prueba-del-intercambio':LIS,
'responder-tarde':NEG,'letras-de-20-cm':{L:WA},'primero-la-oferta':NEG,'no-en-una-semana':{D:N,V:'#8E8877','#5A2BB8':'#605B4E','#43208C':'#3F3B32','#371A74':'#28251F',L:O},'mira-el-espacio':{B:WA,V:OV},
'tapale-el-logo':{V:N,D:N,L:O,N:'#3A362D'},'dos-rondas':{L:WA},'este-ano':CLA}
def post(slug,fondo,cuerpo,texto_post,m=None):
    P.append((slug,texto_post)); pieza(f'07_redes/posts/{len(P):02d}_{slug}_1080x1350',1080,1350,fondo,cuerpo,m=m if m is not None else M.get(slug,OSC))
W=936
# 1 manifiesto
post('manifiesto',N,f(I_(WA,L,1.62,-270,-330),r(0,1290,1080,60,N))+f(r(0,980,1080,370,N))+t(72,996,W,150,'La fortuna\nse trabaja.')+f(fir(B)),
"La fortuna se trabaja.\n\nSomos Daikoku, agencia de marketing, publicidad y negocios en Portoviejo. No creemos en golpes de suerte. Creemos en escuchar, definir, hacer y contar, todos los meses.\n\n¿Qué quieres lograr este año? Escríbenos y lo conversamos.")
# 2 cuatro piezas
k=1.0;ox,oy=40,250
post('cuatro-piezas',V,t(72,84,W,98,'Cuatro piezas nuestras.\nLa quinta es tuya.')+f(''.join(d(b,B,.936,72,340) for b in BL),d(PUNTA,L,.936,72,340))
 +''.join(p(x,y,330,34,s,N,'d',e) for x,y,s,e in((100,366,'Marketing\nDigital',''),(622,366,'Branding',''),(100,790,'Paid\nMedia',''),(700,790,'Graphic\nProduction','text-align:right;width:280px')))
 +p(390,1180,300,40,'Tu empresa',N,'d','text-align:center'),
"Nuestro logo tiene cinco piezas.\n\nCuatro son los servicios: marketing digital, branding, publicidad pagada y producción gráfica. La quinta, la cima dorada, es tu empresa.\n\nSin ella, las otras cuatro no arman nada.")
# 3 una por nicho
g='';n=0
for j in range(8):
    for i in range(8):
        g+=d(PUNTA,L if (i,j)==(5,3) else '#26262B',.128,60+i*119,470+j*92-70)
post('una-por-nicho',N,t(72,72,W,128,'Una sola empresa\npor nicho.')+f(g,fir(B))+p(72,1216,760,40,'En cada ciudad. Sin excepciones.',B),
"Si trabajamos contigo, no trabajamos con tu competencia.\n\nUna sola empresa por nicho, en cada ciudad. Así tu estrategia, tus números y tus ideas no terminan ayudando al de enfrente.\n\n¿Tu nicho está libre? Pregúntanos.")
# 4-7 servicios
def serv(slug,fondo,c,q,ic,ti,no,li,k,x,y,tc,cap): post(slug,fondo,f(ico(ic,c,q,k,x,y))+t(72,66,W,168 if chr(10) in ti else 146,ti,tc)+p(72,1130,800,44,no,tc,'d')+p(72,1190,800,36,li,tc)+f(fir(B if fondo!=B else N,L if fondo!=B else V)),cap)
serv('que-te-sigan',V,N,L,'s1','Que te sigan.','Marketing Digital','Estrategia, contenido y respuesta a mensajes.',.80,280,268,B,
"Que te sigan.\n\nMarketing digital es más que publicar: es saber a quién le hablas, qué le ofreces y contestarle cuando escribe.\n\nEstrategia y calendario del mes. Reels, posts e historias. Respuesta a mensajes de lunes a sábado.")
serv('que-te-recuerden',N,B,L,'s2','Que te\nrecuerden.','Branding','Estrategia, identidad y manual de marca.',.74,392,400,B,
"Que te recuerden.\n\nUna marca se recuerda cuando dice siempre lo mismo, con la misma cara, en todas partes.\n\nEstrategia de marca. Logo e identidad visual. Manual y aplicaciones para que cualquiera la use bien.")
serv('que-te-encuentren',D,V,L,'s3','Que te\nencuentren.','Paid Media','Campañas en Meta, Google y TikTok.',.82,420,376,B,
"Que te encuentren.\n\nHay gente buscando lo que vendes en este momento. La publicidad pagada sirve para aparecer ahí, y para saber cuánto costó cada cliente.\n\nCampañas en Meta, Google y TikTok. Pruebas A/B. Informe de costo por cliente.")
serv('que-te-vean',B,N,V,'s4','Que te vean.','Graphic Production','Lonas, rótulos, vallas e impresos.',.80,140,268,N,
"Que te vean.\n\nTu marca también vive en la calle: en el rótulo, en la lona, en el vinil de la vitrina.\n\nDiseño y producción con el mismo equipo que hace tus redes, para que todo se vea de la misma empresa.")
# 8 costo por cliente: cuadrantes
post('costo-por-cliente',B,f(r(0,0,473,520,V),r(607,0,473,520,D),r(0,654,1080,696,N))+t(48,48,400,72,'Lo que\ngastaste',B)+t(655,48,400,72,'Clientes\nnuevos',B)+t(48,330,400,150,'$',B)+t(655,330,400,150,'nº',B)
 +f(r(500,240,80,14,N),'<circle cx="540" cy="205" r="13"/><circle cx="540" cy="289" r="13"/>',r(500,570,80,12,N),r(500,594,80,12,N))
 +t(48,708,1000,142,'Cuánto te cuesta\ncada cliente',L)+p(48,1010,760,40,'Haz la cuenta con el mes pasado. Suma marketing y ventas.',B)+f(fir(B)),
"Una cuenta de un minuto:\n\n1. Suma lo que gastaste el mes pasado en marketing y ventas.\n2. Divide para los clientes nuevos que llegaron.\n\nEse es tu costo por cliente. Si nunca lo has sacado, es el primer número que vamos a mirar juntos.")
# 9 publicar no es vender
post('publicar-no-es-vender',L,t(72,90,W,226,'Publicar',N)+f(''.join(r(72,372+i*62,936,34,N,f'opacity="{1-.14*i:.2f}"') for i in range(6)))+t(72,800,W,226,'no es\nvender.',N,'line-height:.88')+f(fir(N,N)),
"Publicar no es vender.\n\nPuedes tener el mes lleno de posts y la caja igual. Lo que cambia el resultado es otra cosa: a quién le hablas, qué le ofreces y qué pasa cuando te escribe.\n\nPor eso empezamos por escuchar, no por diseñar.")
# 10 método
m=[('Escuchar','Tus ventas.'),('Definir','La oferta.'),('Hacer','El contenido.'),('Contar','Lo que entró.')]
hs=[0,.25,.5,.75];b=''
b+=f(*[r(i*270,1350-(230+i*250),270,1300,[ '#1B1B1F',D,V,L][i]) for i in range(4)])
b+=t(72,72,700,132,'Así se\ntrabaja.')
for i,(a,c) in enumerate(m):
    y=1350-(230+i*250); b+=t(i*270+24,y+30,246,54,a,N if i==3 else B)+p(i*270+26,y+104,240,34,c,N if i==3 else B,'')
post('asi-se-trabaja',N,b,"Así se trabaja en Daikoku:\n\nEscuchar. Auditamos tus cuentas, tus ventas y a tres competidores.\nDefinir. Acordamos a quién le vendes, qué le dices y qué ofreces.\nHacer. Grabamos, diseñamos, publicamos y respondemos.\nContar. Cada mes revisamos contigo cuánto entró y qué sigue.")
# 11 competencia
post('no-con-tu-competencia',D,f(d(PUNTA,L,1.02,-190,250),'<g opacity=".95">'+f'<path d="{PUNTA}" transform="translate(268 250) scale(1.02)" fill="{D}" stroke="{V}" stroke-width="5" stroke-dasharray="26 20"/></g>',d(PUNTA,L,1.02,-190,250))+t(72,72,W,196,'Contigo sí.\nCon él, no.')+p(140,1190,360,40,'Tu empresa',N,'d','text-align:center')+p(620,1190,380,40,'Tu competencia',B,'','text-align:center'),
"Contigo sí. Con él, no.\n\nCuando tomamos una empresa, cerramos ese nicho en la ciudad. No atendemos a tu competencia mientras trabajemos contigo.\n\nPor eso preguntamos bastante antes de decir que sí.")
# 12 preguntas
post('antes-de-grabar',G,t(72,72,W,128,'Antes de grabar,\npreguntamos.',N)+''.join(f(r(72,470+i*230,936,4,N))+t(72,508+i*230,160,120,str(i+1),V)+t(230,520+i*230,790,72,s,N,'line-height:1.02') for i,s in enumerate(['¿Qué vendes que deja\nmás ganancia?','¿Quién lo compra\ny por qué a ti?','¿Qué pasa cuando\nalguien te escribe?']))+f(fir(N,V,952,1236)),
"Antes de grabar, preguntamos.\n\n¿Qué vendes que deja más ganancia?\n¿Quién lo compra y por qué a ti?\n¿Qué pasa cuando alguien te escribe?\n\nSi las tres respuestas están claras, el contenido casi se escribe solo. Si no, ahí está el trabajo.")
# 13 un mes de prosperidad: 114 piezas
g='';n=0
for j in range(10):
    for i in range(12):
        n+=1
        if n>114: break
        c=V if n<=12 else B if n<=24 else '#34343B'
        g+=r(72+i*79.2,440+j*66,64,51,c)
post('un-mes-de-prosperidad',N,t(72,72,W,140,'114 piezas.\nUn mes.')+p(72,360,W,34,'Plan Prosperidad',L,'d')+f(g,r(72,1150,34,34,V),r(72,1200,34,34,B),r(72,1250,34,34,'#34343B'),fir(B))+p(124,1142,500,34,'12 Reels')+p(124,1192,500,34,'12 posts')+p(124,1242,500,34,'90 historias'),
"Esto es un mes del plan Prosperidad, pieza por pieza: 12 Reels, 12 posts y 90 historias.\n\nIncluye 2 jornadas de grabación de hasta 4 horas, un cronograma que apruebas antes, 2 rondas de revisión, respuesta a mensajes de lunes a sábado y un informe mensual.\n\nPide tu cotización.")
# 14 logo no es marca
post('tu-logo-no-es-tu-marca',B,t(72,80,W,64,'Tu logo',N)+f(r(72,170,936,6,N))+t(60,196,1000,360,'es\nesto.',N,'line-height:.8;font-size:92px')if 0 else
 f(r(0,0,1080,1350,V),r(72,72,190,190,B))+p(72,140,190,38,'Tu logo',N,'d','text-align:center')+t(64,560,1000,310,'Tu\nmarca.',B,'line-height:.84')+p(72,1130,820,44,'Todo lo demás: cómo contestas, cómo entregas, qué dicen de ti.',B)+f(fir(B)),
"El logo es la firma. La marca es todo lo demás.\n\nCómo contestas, cómo entregas, cómo se ve tu local, qué cuentan de ti cuando no estás.\n\nPor eso un branding empieza por la estrategia y no por el dibujo.")
# 15 ruido
import random;random.seed(4)
ru=''.join(f'<div class="t" style="left:{random.randint(-60,980)}px;top:{random.randint(-30,1300)}px;font-size:{random.choice([34,48,60,90])}px;color:{random.choice(["#2A1166","#241052","#34343B","#1d1d22"])}">{random.choice(["¡Oferta!","Calidad","Somos líderes","Los mejores","Precios bajos","Variedad","Contáctanos","Info al DM","Servicio","Aprovecha"])}</div>' for _ in range(110))
post('sin-oferta-es-ruido',N,ru+f(r(72,440,936,470,L))+f(r(890,1160,190,190,N))+t(116,484,860,132,'Un anuncio\nsin oferta\nes ruido.',N)+f(fir(B)),
"Un anuncio sin oferta es ruido.\n\n«Calidad y buen servicio» lo dice todo el mundo. Una oferta dice qué, para quién, cuánto y hasta cuándo.\n\nRevisa tu último anuncio: ¿responde a las cuatro?")
# 16 contar
def tarja(x,y,h,c,q): return ''.join(r(x+i*52,y,26,h,c) for i in range(4))+f'<path d="M{x-34} {y+h*.80}L{x+216} {y+h*.02}V{y+h*.17}L{x-34} {y+h*.95}Z" fill="{q}"/>'
post('lo-que-no-se-cuenta',V,f(''.join(tarja(106+(i%3)*320,96+(i//3)*350,290,B,L if i<5 else 'none') for i in range(6)))+t(72,870,W,136,'Lo que no\nse cuenta,\nno mejora.')+f(fir(B)),
"Lo que no se cuenta, no mejora.\n\nCada mes nos sentamos contigo a contar: cuántos escribieron, cuántos compraron, cuánto costó cada uno y qué sigue.\n\nSin gráficos de adorno. Con decisiones.")
# 17 tu nicho libre
post('tu-nicho-esta-libre',N,f(d(BLOQUES,V,.88,100,72),f'<path d="{PUNTA}" transform="translate(100 72) scale(.88)" fill="none" stroke="{L}" stroke-width="7" stroke-dasharray="30 22"/>')+t(72,1012,W,138,'¿Tu nicho\nestá libre?')+f(fir(B)),
"¿Tu nicho está libre?\n\nAceptamos una sola empresa por nicho en cada ciudad. Escríbenos con el nombre de tu empresa y a qué te dedicas, y te decimos si el lugar está disponible.")
# 18 segundos vs horas  480:1
A=1080*1350; a=(A/481)**.5
post('30-segundos-4-horas',D,f(r(72,72,a,a,L))+p(72+a+22,72,600,38,'30 segundos de Reel',L,'d')+t(72,560,W,250,'Hasta\n4 horas',B,'line-height:.88')+p(72,1040,800,50,'de grabación detrás.',B)+p(72,1246,800,28,'Las dos áreas están a escala: 1 a 480.','#CFC4F2')+f(fir(B)),
"El cuadrito dorado es un Reel de 30 segundos. El resto es una jornada de grabación de hasta 4 horas.\n\nEstá a escala: 1 a 480.\n\nLo que se ve rápido casi nunca se hizo rápido.")
# 19 encajamos
def lista(x,y,w,its,c,ln): return ''.join(f(r(x,y+i*150,w,3,ln))+p(x,y+22+i*150,w,34,s,c) for i,s in enumerate(its))
post('encajamos-si',B,f(r(0,0,1080,675,L),r(0,675,1080,675,N))+t(72,60,W,100,'Encajamos si',N)+lista(72,196,936,['Tu empresa ya vende y tiene un producto probado.','Quien decide participa en las reuniones.','Estás dispuesto a mirar los números.'],N,N)+t(72,735,W,100,'No encajamos si',B)+lista(72,871,936,['Solo buscas a alguien que publique.','Esperas resultados garantizados en una semana.','Ya trabajamos con una empresa de tu nicho.'],B,'#55555D'),
"Preferimos decirlo antes.\n\nEncajamos si tu empresa ya vende, si quien decide se sienta a la mesa y si quieres mirar los números.\n\nNo encajamos si solo buscas a alguien que publique o si esperas resultados garantizados en una semana.")
# 20 prueba del intercambio
post('prueba-del-intercambio',G,t(72,72,W,118,'Cambia el logo\nde tu anuncio\npor el del vecino.',N)+f(f'<rect x="72" y="520" width="936" height="400" fill="none" stroke="{V}" stroke-width="6" stroke-dasharray="28 20"/>')+p(72,690,936,50,'[ logo del vecino ]',V,'d','text-align:center')+t(72,985,W,96,'¿Sigue funcionando?\nEntonces no es tuyo.',N)+f(fir(N,V)),
"Una prueba rápida para tu próximo anuncio:\n\nTapa tu logo y pon el de tu competencia. Si el anuncio sigue teniendo sentido, no dice nada de ti.\n\nBusca la frase, la foto o el dato que solo tu empresa puede firmar.")
# 21 responder tarde
def globo(x,y,w,h,c,lado): 
    q=f'M{x+60} {y+h-2}L{x+60} {y+h+50}L{x+130} {y+h-2}Z' if lado=='i' else f'M{x+w-60} {y+h-2}L{x+w-60} {y+h+50}L{x+w-130} {y+h-2}Z'
    return r(x,y,w,h,c)+f'<path d="{q}" fill="{c}"/>'
post('responder-tarde',V,f(globo(72,90,700,180,B,'i'),globo(368,760-60,640,180,L,'d'))+p(112,122,640,48,'Hola, ¿tienen disponible?',N,'d')+p(112,196,560,34,'9:02',X)+p(408,732,560,48,'Sí, claro. ¿Le ayudo?',N,'d')+p(408,806,560,34,'18:47',N)+t(72,340,900,250,'…',B)+t(72,1010,W,100,'Responder tarde\ntambién es un no.')+f(fir(B)),
"Responder tarde también es un no.\n\nQuien te escribe a las 9 probablemente le escribió a otros dos. A las 18:47 ya compró.\n\nAntes de pagar más anuncios, revisa cuánto tardas en contestar.")
# 22 lona 20 m -> 20 cm
post('letras-de-20-cm',N,f(r(0,0,1080,760,L))+''.join(t(72,y,900,s,'20 metros',N) for y,s in((70,36),(130,62),(222,108),(368,196)))+p(72,640,940,34,'Lo que ves en la mesa lo leen desde la otra vereda.',N,'m')+t(72,830,W,112,'A 20 metros,\nletras de 20 cm.')+p(72,1090,800,40,'Regla de partida: distancia dividida para cien.',B)+f(fir(B)),
"Regla para tu próximo rótulo o lona:\n\nDivide la distancia para cien. Si te van a leer a 20 metros, las letras principales deberían medir unos 20 centímetros.\n\nEs un punto de partida: con autos en movimiento o poca luz, más grande. Y pocas palabras.")
# 23 primero la oferta
post('primero-la-oferta',B,f(r(0,0,1080,860,V))+t(64,60,980,232,'Primero\nla oferta.',B,'line-height:.88')+f(ico('07',B,L,.26,72,560))+t(72,930,W,92,'Después, el diseño.',N)+p(72,1060,820,42,'Un buen diseño hace que se vea. La oferta hace que se compre.',N)+f(fir(N,V)),
"Primero la oferta. Después, el diseño.\n\nEl diseño logra que se detengan. La oferta logra que compren. Si solo una de las dos está bien, la otra trabaja de más.")
# 24 informe
post('una-pregunta',N,f(r(72,72,936,1000,WA))+p(120,116,840,38,'Informe del mes',X)+t(120,330,860,230,'¿Cuánto\nentró?',N,'line-height:.9')+f(r(120,900,840,4,N))+p(120,936,840,40,'¿Y qué hacemos el próximo mes?',N,'d')+f(fir(B)),
"El informe cabe en una pregunta: ¿cuánto entró?\n\nLos seguidores y las vistas ayudan a entender el camino. Pero la reunión del mes empieza por las ventas y termina con una decisión.")
# 25 no en una semana
g='';
for i in range(28):
    x,y=72+(i%7)*136,430+(i//7)*136; g+=r(x,y,120,120,L if i==27 else V if i<7 else ('#5A2BB8' if i<14 else '#43208C' if i<21 else '#371A74') )
post('no-en-una-semana',D,t(72,72,W,128,'No prometemos\nuna semana.')+f(g)+t(72,1040,W,84,'Prometemos trabajar\nlas cuatro.')+f(fir(B)),
"No prometemos resultados en una semana.\n\nPrometemos trabajar las cuatro: definir, grabar, publicar, responder. Y sentarnos al final a contar cuánto entró.\n\nQuien te garantice lo contrario te está vendiendo otra cosa.")
# 26 el signo
post('mira-el-espacio',B,f(I_(N,V,.936,72,60))+t(72,1060,W,96,'No mires las piezas.\nMira el espacio.',N)+f(),
"No mires las piezas. Mira el espacio que queda entre ellas.\n\nAhí está 大, que en japonés significa «grande». Es la primera letra de 大黒, Daikoku: «gran negro», el nombre del dios de la prosperidad.\n\nLo grande aparece cuando las piezas están en su lugar.")
# 27 tápale el logo
post('tapale-el-logo',V,f(corteaurora(5,1.62,-270,-60,V,L),r(72,96,430,130,N))+t(72,960,W,130,'Tápale el logo.\n¿Quién es?')+p(72,1236,760,38,'Si se reconoce, hay marca.')if 0 else
 f(I_(WA,L,1.34,-130,-230),r(0,800,1080,550,D),r(72,1206,330,72,N))+t(72,868,W,138,'Tápale el logo.\n¿Quién es?')+p(430,1218,600,38,'Si se reconoce, hay marca.'),
"Haz la prueba con tus últimas tres publicaciones: tápales el logo.\n\n¿Todavía se nota que son tuyas? Si sí, hay marca. Si no, hay publicaciones sueltas.\n\n(Con esta también funciona.)")
# 28 dos rondas
post('dos-rondas',L,t(48,-40,700,1000,'2',N,'line-height:.9;letter-spacing:-.04em')+t(640,600,400,92,'rondas,\nno veinte.',N)+f(r(72,930,936,5,N))+p(72,964,930,44,'Primero acordamos el rumbo. Después corregimos los detalles, dos veces por pieza.',N)+f(fir(N,N)),
"Dos rondas de revisión por pieza. No veinte.\n\nNo es por ahorrarnos trabajo: es que el rumbo se acuerda antes de diseñar. Cuando la idea está aprobada, corregir es rápido.")
# 29 portoviejo
post('en-portoviejo',N,f(f'<clipPath id="pin"><path d="M540 60C340 60 180 220 180 420C180 665 380 830 540 1010C700 830 900 665 900 420C900 220 740 60 540 60Z"/></clipPath><g clip-path="url(#pin)">'+r(0,0,1080,1100,O)+capas(seigaiha(760,1010,150,'#C39F4C',O,160,40))+'</g>',d(PUNTA,N,.44,320,130))+t(72,1050,860,124,'Se trabaja en\nPortoviejo.')+f(fir(B)),
"Se trabaja en Portoviejo.\n\nMarketing digital, branding, publicidad pagada y producción gráfica, con un solo equipo.\n\nSi tu empresa está en Manabí, nos queda cerca una reunión.",{L:O})
# 30 pregunta
post('este-ano',V,t(72,72,W,168,'¿Qué quieres\nlograr este\naño?')+f(r(72,640,936,430,B),r(112,700,6,90,V))+p(140,712,800,54,'Escríbelo aquí.','#8A8A93')+p(72,1130,800,42,'Lo decimos en serio: cuéntanos en los comentarios.')+f(fir(B)),
"¿Qué quieres lograr este año?\n\nNo «crecer». Algo que se pueda contar: abrir otro local, llenar los martes, vender un producto nuevo.\n\nEscríbelo en los comentarios. Leemos todos.")
NT={'Gastronomía':('Un solo\nrestaurante.','que la gente vuelva un martes'),'Salud':('Una sola\nclínica.','que el paciente te encuentre antes que al buscador'),'Construcción':('Una sola\nconstructora.','que pidan tu cotización por tus obras'),'Moda':('Una sola\ntienda.','que el probador se llene'),'Belleza':('Un solo\nsalón.','que la agenda se llene con anticipación'),'Educación':('Un solo\ninstituto.','que la matrícula no dependa de enero')}
for i,(n,(p1,p2)) in enumerate(NICHOS.items()):
    ti,qu=NT[n]; osc=contraste(p2,N)<3; tc=N
    post('nicho-'+['gastronomia','salud','construccion','moda','belleza','educacion'][i],p1,f(d(BLOQUES,p2,1.5,[-420,-60,-420,-60,-420,-60][i],-330),r(0,860,1080,490,N))+f(d(PUNTA,O,1.5,[-420,-60,-420,-60,-420,-60][i],-330) if 0 else d(PUNTA,O,1.0,[-170,190,-170,190,-170,190][i],-140))+t(72,884,W,140,ti,B)+f(logonicho(n,72,1216,400,B,O))+p(560,1240,448,36,'En cada ciudad.',B,'','text-align:right'),
    f"{n}: {ti.replace(chr(10),' ').lower()} Uno por ciudad.\n\nTomamos una empresa por nicho y trabajamos para {qu}. Si entras tú, no entra tu competencia.\n\n¿El lugar de {n.lower()} está libre en tu ciudad? Escríbenos.",{})
md='# 36 posts: textos listos para publicar\n\n'+'\n'.join(f'## {i:02d}. {s}\n\n{c}\n' for i,(s,c) in enumerate(P,1))
escribir('07_redes/posts/textos-de-los-posts.md',md); cerrar('posts')
