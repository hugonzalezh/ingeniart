from lienzo import *
_p,_t=p,t
def p(x,y,w,s,tx,c='currentColor',cl='',ex=''): return _p(x,y,w,s,tx,c,cl,ex)
def t(x,y,w,s,tx,c='currentColor',ex=''): return _t(x,y,w,s,tx,c,ex)
W,HH=1600,900; PG=[]; n=[0]
MQ=f'file://{RAIZ}/11_maquetas/daikoku_maqueta_'; RD=f'file://{RAIZ}/07_redes/'
S=lambda *c:f(*c,w=W,h=HH)
def pg(cuerpo,fondo=B,tc=N,sec=''):
    n[0]+=1; pie='' if n[0]==1 or sec is None else p(80,842,600,18,sec,tc,'','opacity:.72')+p(1420,842,100,18,str(n[0]),tc,'m','text-align:right')
    PG.append(f'<section class="pag" style="background:{fondo};color:{tc}">{cuerpo}{pie}</section>')
T1=lambda s,c=N,z=72,w=1100,y=72,x=80:t(x,y,w,z,s,c)
def cols(items,x=80,y=300,w=1440,k=3,gap=40,c=N,ln=None,h1=34,h2=22,alt=0):
    cw=(w-gap*(k-1))/k; o=''
    for i,(a,b) in enumerate(items):
        X=x+(i%k)*(cw+gap); Y=y+(i//k)*alt; o+=S(r(X,Y,cw,3,ln or c))+t(X,Y+20,cw,h1,a,c,'line-height:1.05')+p(X,Y+20+h1*1.05*(a.count(chr(10))+1)+14,cw,h2,b,c)
    return o
IMG=lambda u,x,y,w,h,ex='':f'<img src="{u}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;{ex}">'
# 1 portada
pg(S(corteaurora(3,1.28,520,-300,N,L))+t(80,560,900,130,'Manual\nde marca')+S(logo(80,80,330,B,L))+p(80,828,800,22,'Versión 1.0, diciembre de 2026'),N,B)
# 2 indice
ind=[('La marca','Una página, propósito, valores, cliente, posición, voz'),('El logo','Idea, construcción, versiones, espacio, usos'),('El sistema','Color, letra, corte, aurora, íconos, patrón, foto, sonido'),('En uso','Redes, papelería, calle'),('Trabajar con esto','Archivos, imprenta, aprobaciones')]
pg(T1('Cómo usar\neste manual',z=96)+p(80,320,520,24,'Está hecho para que una imprenta, un editor de video o alguien nuevo en el equipo haga una pieza correcta sin tener que preguntar.\n\nSi algo no está aquí, manda la página 3. Si aun así hay duda, pregunta antes de publicar.')+''.join(S(r(760,80+i*146,760,3,N))+t(760,100+i*146,60,54,str(i+1),V)+t(840,100+i*146,680,44,a)+p(840,154+i*146,680,22,b,X) for i,(a,b) in enumerate(ind)) if 0 else T1('Cómo usar\neste manual',z=96)+p(80,320,520,24,'Está hecho para que una imprenta, un editor de video o alguien nuevo en el equipo haga una pieza correcta sin tener que preguntar.\n\nSi algo no está aquí, manda la página 3. Si aun así hay duda, pregunta antes de publicar.',N)+''.join(S(r(760,80+i*146,760,3,N))+t(760,100+i*146,60,54,str(i+1),V)+t(840,100+i*146,680,44,a,N)+p(840,154+i*146,680,22,b,X) for i,(a,b) in enumerate(ind)),B,N,'Índice')
# 3 una pagina
pg(T1('La marca en\nuna página',B,96)+S(I_(B,L,.30,80,480))+cols([('Qué hacemos','Marketing digital, branding, publicidad pagada y producción gráfica, con un solo equipo.'),('Para quién','Empresas que ya venden, tienen un producto probado y quieren crecer con números a la vista.'),('Qué prometemos','Una sola empresa por nicho en cada ciudad, y una cuenta clara cada mes.'),('Cómo hablamos','Directo, corto, con ejemplos. Tuteamos. Sin inglés de adorno.'),('Qué decimos siempre','La fortuna se trabaja.'),('Cómo se ve','Negro, violeta y un punto de lima. Letra Archivo. El corte del signo ordena todo.')],700,80,820,2,44,B,h1=36,h2=22,alt=246),V,B,'La marca')
# 4 proposito
pg(T1('Por qué\nexistimos',N,96)+cols([('Propósito','Que las empresas de Manabí que trabajan bien también vendan bien.'),('Misión','Ordenar lo que una empresa dice, cómo se ve y cómo consigue clientes, y contar cada mes si funcionó.'),('Visión','Ser la agencia a la que una empresa manabita llama primero cuando decide crecer.')],h1=44,h2=26,y=360)+S(r(0,650,1600,250,G))+p(80,680,1300,24,'El nombre. Daikoku (大黒) es el dios japonés de la prosperidad; literalmente, «gran negro». Tomamos la idea, no la figura: para nosotros la prosperidad no se espera, se trabaja. Por eso la marca no usa dioses, mascotas ni personajes.',N),B,N,'La marca')
# 5 valores
va=[('Se trabaja','Llegamos con la tarea hecha. Nada se improvisa en la reunión.'),('Se cuenta','Cada mes mostramos cuánto entró, también cuando fue poco.'),('Se dice claro','Una frase corta antes que un término técnico.'),('Se cuida el nicho','No atendemos a tu competencia mientras trabajemos contigo.'),('Se cumple la fecha','Si algo se atrasa, avisamos antes, no después.')]
pg(T1('Cinco valores,\ncinco conductas',N,84)+''.join(S(r(80+i*292,330,272,430,[N,D,V,G,L][i]))+t(104+i*292,356,236,46,a,B if i<3 else N,'line-height:1')+p(104+i*292,560,230,23,b,B if i<3 else N) for i,(a,b) in enumerate(va)),B,N,'La marca')
# 6 cliente
pg(T1('A quién le\nhablamos',N,96)+p(80,320,520,26,'Dueña, dueño o gerente de una empresa que ya factura, en Portoviejo y Manabí. Conoce su producto mejor que nadie. Ya publicó, ya probó con alguien, y no sabe si sirvió.')+p(80,600,520,20,'Perfil de partida, tomado de los criterios de «encajamos si» de la web. Se afina con las primeras entrevistas a clientes.',X)+cols([('Lo que dice','«Publico y publico, pero no sé si vende.»'),('Lo que le preocupa','Pagar otra vez y quedarse igual.'),('Lo que quiere','Saber cuánto le cuesta un cliente y cómo conseguir el siguiente.'),('En quién se convierte','En alguien que decide con números, no con corazonadas.')],700,80,820,2,44,N,h1=36,h2=24,alt=260)+S(r(700,620,820,180,N))+t(732,648,760,40,'El enemigo: publicar por publicar.',L)+p(732,702,740,23,'Llenar el mes de posts sin saber a quién, con qué oferta ni para qué.',B),B,N,'La marca')
# 7 posicion
pg(t(80,76,1440,84,'Somos la agencia de Portoviejo que acepta una sola empresa por nicho y cada mes le cuenta cuánto entró.',N,'line-height:1.02')+cols([('Nuestra palabra','Trabajo. No «creatividad», no «pasión». Todo lo que decimos se puede hacer un lunes.'),('Lo que cambió','Cualquiera puede producir contenido. Lo escaso es el criterio para decidir qué hacer y la honestidad para contar cómo fue.'),('La prueba','Si una frase la puede firmar otra agencia, no es nuestra. Se reescribe.')],y=500,h1=38,h2=23,c=N),L,N,'La marca')
# 8 personalidad
pg(T1('Cómo somos',B,96)+''.join(S(r(80,250+i*110,1440,2,'#3A3A42'))+t(80,268+i*110,420,48,a,L)+p(520,276+i*110,480,24,b,B)+p(1040,276+i*110,480,24,c,'#B9B9C2') for i,(a,b,c) in enumerate([('Directos','Decimos lo que pensamos, con motivo.','No somos bruscos.'),('Trabajadores','Mostramos el proceso, no solo el final.','No presumimos de no dormir.'),('Precisos','Un número vale más que un adjetivo.','No llenamos la reunión de siglas.'),('Cercanos','Escuchamos antes de proponer.','No fingimos ser familia.'),('Con aplomo','Sabemos decir que no.','No despreciamos a otras agencias.')])),N,B,'La marca')
# 9 voz
de=[('¿Tu nicho está libre?','¡Contáctanos ya!'),('Este mes entraron 14 mensajes y 5 compraron.','Logramos un engagement increíble.'),('Te lo entregamos el jueves.','Lo antes posible.'),('No encajamos si solo buscas quien publique.','Trabajamos con todo tipo de empresas.'),('Un anuncio sin oferta es ruido.','Soluciones integrales 360.')]
pg(T1('Cómo hablamos',N,84)+t(80,200,700,34,'Decimos',V)+t(820,200,700,34,'No decimos',X)+''.join(S(r(80,250+i*96,700,2,N),r(820,250+i*96,700,2,'#B9B9C2'))+t(80,270+i*96,700,32,a,N,'line-height:1.05')+p(820,270+i*96,700,26,b,X,'','text-decoration:line-through') for i,(a,b) in enumerate(de))+p(80,742,1440,22,'Tuteamos siempre. Frases de menos de 20 palabras. Un signo de exclamación al mes, si hace falta. Los servicios conservan su nombre en inglés, pero se explican en español. Las cifras del ejemplo son ilustrativas.',N),B,N,'La marca')
# 10 mensajes
pg(T1('Qué decimos en\ncada momento',N,84)+cols([('Lema','La fortuna se trabaja.'),('Descriptor','Agencia de comunicación, marketing y negocios.'),('Llamado a la acción','¿Tu nicho está libre?'),('Marketing Digital','Que te sigan.'),('Branding','Que te recuerden.'),('Paid Media','Que te encuentren.'),('Graphic Production','Que te vean.'),('Método','Escuchar, definir, hacer, contar.'),('Al cerrar un contrato','Nicho cerrado.')],y=300,h1=30,h2=30,alt=170,c=N),G,N,'La marca')
# 11 idea del signo
pg(S(I_(B,L,.76,80,70))+''.join(p(x,y,200,22,s,N,'d',e) for x,y,s,e in((104,92,'Marketing\nDigital',''),(530,92,'Branding',''),(104,436,'Paid\nMedia',''),(616,436,'Graphic\nProduction','text-align:right')))+p(360,790,200,24,'Tu empresa',N,'d','text-align:center')+t(930,72,600,84,'Cuatro piezas nuestras. La quinta es tuya.')+p(930,440,580,26,'El signo son cinco piezas. Cuatro representan los servicios. La punta, en lima, es la empresa del cliente: lo que sube cuando las otras cuatro están en su lugar.\n\nEl espacio entre las piezas dibuja 大, «grande», la primera letra de Daikoku.'),V,B,'El logo')
# 12 principal
pg(S(logo(330,250,940,N,V))+t(80,690,700,44,'Logo principal',N)+p(80,744,1200,24,'Isotipo, nombre y «Agency». Es la primera opción siempre que el ancho pase de 35 mm o 140 px.',N),B,N,'El logo')
# 13 construccion
k=.56;x0,y0=110,240
g=I_('#D9CCFB','#C6FF34',k,x0,y0)+''.join(r(x0+v*k-.75,y0-34,1.5,1000*k+68,V) for v in(0,438,562,1000))+''.join(r(x0-34,y0+v*k-.75,1000*k+68,1.5,V) for v in(0,330,454,1000))
pg(T1('Construcción',N,84)+S(g)+''.join(p(x0+a*k-60,y0-66,120,18,s,N,'m','text-align:center') for a,s in((219,'438'),(500,'124'),(781,'438')))+''.join(p(x0+1000*k+44,y0+a*k-12,90,18,s,N,'m') for a,s in((165,'330'),(392,'124'),(727,'546')))+cols([('El corte','El canal mide siempre 124 de 1000: vertical y horizontal iguales. Ese ancho es la unidad de la marca.'),('La cruz','El brazo horizontal cae más arriba del centro. Así el signo se lee como 大 y no como una ventana.'),('La punta','Nace en el eje y se abre hasta la base. No cambia de proporción ni se separa del resto en el logo.'),('El nombre','Dibujo propio en curvas. No se escribe con ninguna fuente: se usa el archivo.')],860,240,660,2,40,N,h1=32,h2=22,alt=280),B,N,'El logo')
# 14 versiones
def cel(x,y,w,h,fo,cu,ti,tc): return S(r(x,y,w,h,fo),cu)+p(x,y+h+12,w,20,ti,N)
from kit import CAJA
def enc(cap,cj,x,y,w): kk=w/cj[2]; return ''.join(d(a,b,kk,x-cj[0]*kk,y-cj[1]*kk) for a,b in cap)
import importlib.util
def vert(c,q):
    k_=1.7; dx=(4059.4-1000*k_)/2; return iso(c,q,k_,dx,0)+[(mover(NOMBRE,1,-1190,2050),c),(mover(AGENCY,1,-1188+(4059.4-1251.3)/2,2110),c)]
def descr(c,q):
    s='Comunicación, marketing y negocios'; a=texto(s,0,0,100,'medio')[1]; return iso(c,q)+[(mover(NOMBRE),c),(texto(s,1190,1000,100*4059.4/a,'medio')[0],c)]
pg(T1('Cinco versiones',N,84)+cel(80,220,680,250,N,logo(190,280,460,B,L),'Principal: web, documentos, rótulos',B)+cel(800,220,340,250,G,enc(vert(N,V),(0,0,4059.4,3175),880,263,205),'Vertical: sellos, bolsas, uniformes',N)+cel(1180,220,340,250,V,I_(B,L,.17,1265,260),'Isotipo: perfil, favicon, firma de posts',B)+cel(80,540,680,230,G,enc(descr(N,V),(0,-11,5249.4,1072),190,600,460),'Con descriptor: donde aún no nos conocen',N)+cel(800,540,720,230,N,nombre(950,617,420,B),'Nombre: cuando el isotipo ya aparece grande en la pieza',B),B,N,'El logo')
# 15 fondos
fo=[(N,B,L,'Negro: el fondo natural'),(V,B,L,'Violeta: fondo pleno'),(D,B,L,'Violeta profundo'),(B,N,V,'Blanco: la punta pasa a violeta'),(L,N,N,'Lima: una tinta, en negro'),(G,N,V,'Gris claro')]
pg(T1('Sobre qué fondo va',N,84)+''.join(S(r(80+(i%3)*490,220+(i//3)*300,460,230,a),logo(80+(i%3)*490+95,220+(i//3)*300+88,270,b,q),r(80+(i%3)*490+.5,220+(i//3)*300+.5,459,229,'none','stroke="#D0CFD6"') if a in(B,) else '')+p(80+(i%3)*490,460+(i//3)*300,460,20,s) for i,(a,b,q,s) in enumerate(fo)),B,N,'El logo')
# 16 espacio y minimos
k=.13; lw=5249.4*k; X_,Y_=190,330; m=330*k
pg(T1('Espacio y tamaño mínimo',N,84)+S(r(X_-m,Y_-m,lw+2*m,1000*k+2*m,'#EAE2FD'),r(X_,Y_,lw,1000*k,B),''.join(d(a,b,k,X_,Y_) for a,b in principal(N,V)),*[r(a,b,438*k,m,'#B79BF5') for a,b in((X_,Y_-m),(X_,Y_+1000*k))])+p(80,590,800,24,'Alrededor se deja libre, como mínimo, la altura del bloque superior del signo. Nada entra ahí: ni texto, ni borde, ni otro logo.')
 +S(logo(1010,250,140,N,V),nombre(1010,400,60,N),I_(N,V,.016,1010,520),I_(N,V,.024,1050,516),I_(N,V,.032,1098,512))+p(1200,250,330,22,'Principal\n140 px o 35 mm de ancho')+p(1200,384,330,22,'Nombre\n60 px o 15 mm de ancho')+p(1200,500,330,22,'Isotipo\n16 px o 5 mm de lado')+p(1010,640,510,22,'Los ejemplos de esta columna están al mínimo en píxeles. Debajo de eso, se cambia de versión; no se encoge.',X),B,N,'El logo')
# 17 usos incorrectos
def mal(i,cu,s,fo=G):
    x=80+(i%4)*365;y=210+(i//4)*310
    return S(f'<svg x="{x}" y="{y}" width="335" height="210" viewBox="0 0 335 210">{r(0,0,335,210,fo)}{cu}</svg>',f'<path d="M{x+301} {y+14}l20 20m0 -20l-20 20" stroke="#D11E3A" stroke-width="5"/>')+p(x,y+220,335,20,s)
lg=lambda c=N,q=V,a='':f'<g {a}>'+logo(47,78,240,c,q)+'</g>'
pg(T1('Lo que no se hace',N,84)
 +mal(0,lg(a='transform="translate(60 0) scale(.64 1)"'),'Estirar o aplastar')+mal(1,lg('#E0457B','#F5A623'),'Cambiar los colores')
 +mal(2,I_(N,V,.13,100,40).replace(f'fill="{V}"',f'fill="{L}"'),'Punta lima sobre fondo claro')
 +mal(3,lg(B,L),'Fondo con foto o aurora detrás del logo','#000').replace(r(0,0,335,210,'#000'),aur(1,0,0,335,210))
 +mal(4,lg(a='transform="rotate(-12 167 105)"'),'Inclinarlo')+mal(5,'<g opacity=".25" transform="translate(5 6)">'+logo(47,78,240,N,N)+'</g>'+lg(),'Sombras, brillos o relieve')
 +mal(6,''.join(d(b,N,.13,100+a,40+c_) for b,a,c_ in zip(BL,(-12,14,-12,14),(-10,-10,8,8)))+d(PUNTA,V,.13,100,56),'Separar o mover las piezas en el logo')
 +mal(7,f'<rect x="60" y="45" width="215" height="120" rx="60" fill="none" stroke="{X}" stroke-width="3" stroke-dasharray="9 7"/>','Agregar mascotas, dioses o personajes'),B,N,'El logo')
PG[-1]=PG[-1].replace('</section>',p(80+3*365+66,210+310+90,203,20,'Aquí no va nadie',X,'m','text-align:center')+'</section>')
# 18 color
pal=[('Negro',N,2.2),('Violeta',V,1.7),('Violeta profundo',D,1),('Lima',L,.75),('Gris claro',G,.75),('Blanco',B,.75)]
o='';y=0;tt=sum(a[2] for a in pal)
x=0
for a,c,w_ in pal:
    ww=1600*w_/tt; tc=B if c in(N,V,D) else N; rg=', '.join(str(int(c[i:i+2],16)) for i in(1,3,5)); cm=' / '.join(map(str,CMYK[c]))
    o+=S(r(x,0,ww+1,820,c))+p(x+24,560,ww-30,18,f'<b style="font-size:26px;font-stretch:84%">{a}</b>\nHEX {c}\nRGB {rg}\nCMYK\n{cm}',tc,'','line-height:1.45'); x+=ww
pg(o+t(48,56,900,96,'Negro, violeta y\nun punto de lima',B)+p(80,842,1300,18,'Gris de texto secundario: #5E5E66, RGB 94, 94, 102, CMYK 20 / 15 / 10 / 65. Los CMYK son punto de partida: se confirman con la prueba de la imprenta.',N),B,N,None)
# 19 pares
par=[(B,N),(L,N),(B,V),(L,V),(B,D),(L,D),(N,L),(N,B),(V,B),(X,B),(N,G),(V,G)]
pg(T1('Qué color se lee\nsobre cuál',N,84)+''.join(S(r(80+(i%6)*243,290+(i//6)*230,223,170,b),r(80+(i%6)*243+.5,290+(i//6)*230+.5,222,169,'none','stroke="#D0CFD6"') if b==B else '')+t(100+(i%6)*243,306+(i//6)*230,180,64,'Aa',a)+p(100+(i%6)*243,414+(i//6)*230,190,22,f'{contraste(a,b):.2f}'.replace('.',',')+' a 1',a,'m') for i,(a,b) in enumerate(par))+p(80,752,1440,22,'Contraste medido con la fórmula WCAG 2.2. Todos pasan de 4,5 a 1, el mínimo para texto normal. No se usan para texto: violeta sobre negro (3,73), violeta sobre violeta profundo (2,72) ni lima sobre blanco (1,18).',N),B,N,'El sistema')
# 20 regla lima
pg(t(80,72,900,150,'La lima es\ndel cliente.',N)+p(80,400,640,28,'Va en lo que le pertenece: su empresa, su resultado, el dato que le importa o el botón que lo trae.\n\nSi en una pieza hay dos cosas en lima, sobra una. La excepción es el fondo lima pleno, que se usa como máximo en una de cada seis piezas del feed.',N)+S(r(860,0,740,540,N),r(860,540,740,270,V),r(860,810,740,90,B))+t(900,60,500,110,'60 %',B)+t(900,590,500,110,'30 %',B)+t(900,822,500,60,'10 %',N)+p(1200,72,340,24,'Un color domina: negro, violeta, violeta profundo o blanco',B)+p(1200,604,340,24,'El segundo color arma los bloques',B)+p(1120,836,440,22,'Acento y detalles',N),L,N,None)
# 21 tipografia
pg(t(80,40,1500,360,'Archivo',B,'letter-spacing:-.035em')+cols([('Titulares','Bold, ancho 84 %. Interletra −2,5 %. Interlínea 96 %. Siempre en mayúscula y minúscula normal, nunca todo en mayúsculas.'),('Texto','Regular, ancho 100 %. Interletra 0. Interlínea 132 %. Entre 45 y 75 letras por línea.'),('Por qué esta','Es firme y angosta: deja decir una frase corta muy grande. Una sola familia variable resuelve todo. Es libre (licencia OFL).')],y=500,c=B,h1=36,h2=23)+p(80,770,1440,20,'Si no está instalada, por ejemplo en un correo: Arial. En Canva: Archivo Narrow Bold para titulares y Archivo para texto.',B),V,B,'El sistema')
# 22 jerarquia
pg(T1('Tres tamaños, no más',N,84)+S(r(80,220,440,550,D))+t(110,250,380,92,'Un titular de seis palabras máximo.',B)+p(110,600,380,24,'Una línea de apoyo, solo si agrega algo.',B)+p(110,720,380,16,'Un dato o una acción',L,'d')+''.join(S(r(600,220+i*92,920,2,N))+p(600,236+i*92,330,22,a,N,'d')+p(940,236+i*92,190,22,b)+p(1130,236+i*92,190,22,c)+p(1320,236+i*92,200,22,e) for i,(a,b,c,e) in enumerate([('Formato','Titular','Apoyo','Mínimo'),('Post 1080 × 1350','72 a 250 px','40 px','32 px'),('Historia 1080 × 1920','130 a 220 px','46 px','40 px'),('Hoja A4','32 a 72 pt','11 pt','9 pt'),('Tarjeta 90 × 50 mm','13 pt','9 pt','9 pt'),('Presentación 16:9','48 a 88 pt','20 pt','14 pt')])),B,N,'El sistema')
# 23 el corte
pg(T1('El corte ordena\ncada pieza',B,84)+S(*[f'<svg x="{80+i*290}" y="310" width="250" height="312" viewBox="0 0 1080 1350">{c}</svg>' for i,c in enumerate([r(0,0,1080,1350,V)+d(BLOQUES,N,1.62,-270,-330)+d(PUNTA,L,1.62,-270,-330),r(0,0,1080,1350,B)+r(0,0,473,520,V)+r(607,0,473,520,D)+r(0,654,1080,696,'#2A2A2E'),r(0,0,1080,675,L)+r(0,675,1080,675,V),r(0,0,1080,1350,D)+d(PUNTA,L,1.3,-110,40),r(0,0,1080,1350,V)+d(BLOQUES,B,.936,72,340)+d(PUNTA,L,.936,72,340)])])+''.join(p(80+i*290,640,250,21,s,B) for i,s in enumerate(['Ventana: el signo muy grande, cortado por el borde','Cuadrantes: comparar o calcular','Mitades: sí y no, antes y después','La punta sola: una idea sube','El signo entero: explicar los servicios']))+p(80,770,1400,22,'El canal entre bloques es siempre 12,4 % del ancho del signo. Los bordes son rectos: la única curva es la de la punta.',B),N,B,'El sistema')
# 24 aurora
pg(S(aur(4,0,0,1600,900,v='h'),r(0,0,760,900,N))+T1('La aurora',B,96,640)+p(80,220,560,26,'Es la luz que aparece dentro del corte cuando las piezas están en su lugar. Violeta, negro y un hilo de lima, con grano fino.\n\nVive dentro de una forma: el corte, un ícono, una letra. A sangre completa solo en portadas y separadores.\n\nNunca lleva texto encima sin un bloque sólido debajo. Una por pieza, como mucho una de cada cinco piezas.',B)+p(80,700,560,20,'Hay 12 auroras listas en 05_recursos/aurora. Se generan con código: no salen de un banco de imágenes.','#B9B9C2'),N,B,'El sistema')
# 25 iconos
ks=['s1','s2','s3','s4']+[f'{i:02d}' for i in range(1,13)]; nm=['Marketing Digital','Branding','Paid Media','Graphic Production','Mensaje','Calendario','Resultados','Video','Ciudad','Propuesta','Cotización','Reunión','Edición','Tiempo','Investigación','Anuncio']
pg(T1('Dieciséis íconos,\nun mismo corte',N,84)+S(''.join(ico(a,N,V,.088,96+(i%8)*182,300+(i//8)*230) for i,a in enumerate(ks)))+''.join(p(60+(i%8)*182,404+(i//8)*230,160,18,s,N,'','text-align:center') for i,s in enumerate(nm))+p(80,752,1440,22,'Dos mitades negras, un canal y un núcleo de color. Se dibujan sobre 1000 unidades con canal de 124. El núcleo es violeta sobre claro y lima sobre oscuro. Mínimo 24 px. No se mezclan con íconos de otras colecciones ni con emojis.'),G,N,'El sistema')
# 26 patrón
pt=lambda c,ac,ks_=.142:''.join(d(BLOQUES,c,ks_,860+i*160,-10+j*160)+d(PUNTA,ac if (i,j)==(2,3) else c,ks_,860+i*160,-10+j*160) for i in range(5) for j in range(6))
pg(S(pt('#6D2BDA',L))+T1('Patrón y\ncuentas',B,96,700)+p(80,320,640,26,'El patrón repite el signo tono sobre tono, con una sola punta en lima. Va en reversos, bolsas, fondos de video y separadores.\n\nLa punta y el bloque también sirven para contar: una punta es un cliente, un bloque es una pieza publicada. Así un dato se vuelve dibujo sin inventar otro estilo.',B),V,B,'El sistema')
# 27 foto
pg(T1('Cómo se fotografía',N,84)+cols([('Gente trabajando','Manos, herramientas, mostradores, cocina, taller. El cliente en lo suyo, no posando con los brazos cruzados.'),('Luz de verdad','Luz lateral o de ventana. Sombras con detalle. Sin flash directo ni filtros.'),('Un fondo con aire','Se deja un tercio libre para el titular. Plano medio o detalle, a la altura de los ojos.'),('Color contenido','Se baja la saturación general. Si algo destaca, que sea el producto. Nunca se tiñe todo de violeta.'),('Lo real primero','Local, equipo y producto reales. Una imagen generada nunca se presenta como si fuera el producto.'),('Permiso por escrito','Toda persona reconocible firma autorización antes de publicar.')],y=230,h1=34,h2=23,alt=270),B,N,'El sistema')
# 28 movimiento y sonido
def cua(i,m,pu): 
    x=80+i*290; return S(f'<svg x="{x}" y="250" width="262" height="262" viewBox="-140 -140 1280 1280">{r(-140,-140,1280,1280,"#1B1B1F")}{"".join(d(BL[j],B) for j in range(m))}{d(PUNTA,L) if pu else ""}</svg>')
pg(T1('Cuatro golpes y una nota',B,84)+''.join(cua(i,m,pu) for i,(m,pu) in enumerate([(1,0),(2,0),(3,0),(4,0),(4,1)]))+''.join(p(80+i*290,524,262,20,s,'#B9B9C2') for i,s in enumerate(['0,20 s, golpe grave','0,42 s, golpe grave','0,64 s, golpe medio','0,86 s, golpe medio','1,12 s, la nota sube']))+cols([('Movimiento','Las piezas entran rápido y frenan en seco. Nada rebota, gira ni se desvanece. La punta siempre sube.'),('Sonido','Cada pieza es un golpe de madera. La punta es una nota que sube a re. Dura 3 segundos y es original.'),('Dónde','Al cierre de cada video. En transiciones se usa el corte sin sonido. Nunca dos veces en la misma pieza.')],y=600,c=B,h1=30,h2=21),N,B,'El sistema')
# 29 cinco señales
pg(T1('Tápale el logo.\nCinco señales de que es nuestra.',N,84,1440)+''.join(S(r(80+i*292,300,272,272,[N,V,B,L,D][i]),c)+t(80+i*292,592,272,32,a,N,'line-height:1.02')+p(80+i*292,672,265,20,b) for i,(a,b,c) in enumerate([('El corte','El canal de 大 separa los bloques.',d(BLOQUES,V,.272,80,300)),('La punta','Una forma que sube desde abajo.',d(PUNTA,L,.272,372,300)),('La frase corta','Punto final incluido.',''),('Un punto de lima','Lo que es del cliente.',''),('La cuenta','Un dato convertido en dibujo.',''.join(r(1268+(i%6)*40,320+(i//6)*40,30,30,L if i==22 else '#6A4BC4') for i in range(36))) ]))+t(688,392,220,58,'Se\ntrabaja.',N)+S(r(956+100,300+100,72,72,V)),G,N,'El sistema')
PG[-1]=PG[-1].replace(r(1056,400,72,72,V),r(956,300,272,272,N)+d(PUNTA,L,.09,1047,392))
# 30 feed
import glob
ps=sorted(glob.glob(RAIZ+'/07_redes/posts/*.png')); od=[0,8,2,3,9,14,25,17,24,27,15,12]
pg(T1('Redes',B,96,420)+p(80,200,400,24,'Treinta posts listos, tres carruseles, ocho historias, cuatro portadas de Reel, seis destacadas y dos anuncios.\n\nAl armar la semana:\n\nNunca dos fondos iguales seguidos.\n\nCada fila de tres lleva un negro, un violeta y uno claro o lima.\n\nUna idea por pieza. El dibujo es la idea, no un adorno.',B)+''.join(IMG('file://'+ps[j],560+(i%4)*262,-50+(i//4)*324,254,317.5) for i,j in enumerate(od)),N,B,'En uso')
# 31 anatomia
pg(T1('Anatomía de un post',N,84)+IMG('file://'+ps[1],80,220,448,560)+cols([('Margen','72 px por lado. En historias, además, 250 px libres arriba y 340 abajo.'),('Idea','Se tiene que entender sin leer el texto de la publicación.'),('Titular','De dos a seis palabras. Termina en punto.'),('Firma','Isotipo de 56 px abajo a la derecha. Si el signo ya es el dibujo, no se repite.'),('Texto de la publicación','La primera línea repite la idea. Luego un porqué y una acción.'),('Etiquetas','De tres a cinco, sobre el tema y la ciudad. Nunca en la imagen.')],600,220,920,2,40,N,h1=32,h2=23,alt=190),B,N,'En uso')
# 32-35 maquetas
pg(IMG(MQ+'papeleria.jpg',0,0,1600,900)+S(r(80,742,620,98,N))+t(106,762,580,54,'Papelería',B),V,B,None)
pg(IMG(MQ+'tarjetas.jpg',0,0,1100,900)+T1('Tarjeta',B,72,360,72,1160)+p(1160,180,370,24,'90 × 50 mm, 3 mm de sangrado.\n\nPapel mate de 350 g o más. Texto desde 9 pt.\n\nFrente: el corte a sangre. Dorso: datos y nada más.',B)+p(1160,760,370,18,'Maqueta en 3D. Muestra la intención, no el producto impreso.','#B9B9C2'),N,B,None)
pg(IMG(MQ+'rotulo.jpg',0,0,1600,900)+S(r(80,742,760,98,N))+t(106,762,720,54,'Letras con luz de fondo',B),N,B,None)
pg(IMG(MQ+'valla.jpg',500,0,1100,900)+T1('En la calle',B,72,380)+p(80,180,360,24,'Una frase, un signo, nada más.\n\nAltura de letra: la distancia de lectura dividida para cien. A 20 metros, 20 cm.\n\nMáximo siete palabras.\n\nAntes de colocar, revisar la ordenanza municipal.',B)+p(80,760,360,18,'Maqueta en 3D. Muestra la intención.','#B9B9C2'),N,B,None)
pg(IMG(MQ+'celular.jpg',0,0,1100,900)+T1('En el celular',N,72,380,72,1160)+p(1160,180,370,24,'Así se ve el perfil con los primeros posts.\n\nFoto de perfil: isotipo sobre violeta o negro.\n\nBiografía: qué hacemos, dónde y el llamado a la acción.',N),L,N,None)
# 36 archivos
tb=[('Web, correo, redes','SVG o PNG, versión de color'),('Imprenta','PDF en CMYK'),('Rótulo, vinil, bordado, grabado','PDF o SVG a una tinta'),('Sobre foto','PNG con fondo o isotipo dentro de un bloque'),('Foto de perfil','06_avatar-y-favicon'),('Video','MP4 del logo animado y MOV transparente'),('Una IA','13_guia-para-ia.md')]
pg(T1('Qué archivo uso',N,84)+''.join(S(r(80,220+i*76,1440,2,N))+p(80,238+i*76,700,28,a,N,'d')+p(800,238+i*76,720,28,b) for i,(a,b) in enumerate(tb)),B,N,'Trabajar con esto')
# 37 imprenta
pg(T1('Qué decirle a\nla imprenta',N,84)+cols([('Antes de imprimir','Pedir perfil de color, cobertura máxima de tinta y sangrado. Los archivos traen 3 mm y marcas de corte.'),('El negro','Fondos: C40 M30 Y30 K100, si la imprenta lo acepta. Texto pequeño: solo K100.'),('El violeta y la lima','CMYK los apaga. Si el trabajo lo merece, pedir tinta directa y elegirla en una guía física, no en pantalla.'),('Papel','Mate, sin brillo. El negro mate marca huellas: conviene laminado antihuella.'),('Bordado y vinil','Versión a una tinta. En bordado, isotipo de 25 mm o más y sin «Agency».'),('Prueba','Nada se imprime en cantidad sin una prueba firmada.')],y=310,h1=32,h2=22,alt=240),B,N,'Trabajar con esto')
# 38 aprobacion
ch=['¿Se entiende en dos segundos, a 360 px de ancho?','¿Hay un solo protagonista?','¿La lima marca lo del cliente y nada más?','Con el logo tapado, ¿se reconoce?','¿La podría firmar otra agencia? Entonces falta idea.','¿Cada dato es cierto y tiene fuente?','¿Tildes, precios, fechas y teléfono revisados por otra persona?']
pg(T1('Antes de publicar',B,96)+''.join(S(f'<rect x="80" y="{226+i*76}" width="34" height="34" fill="none" stroke="{L}" stroke-width="4"/>')+p(140,222+i*76,820,28,s,B) for i,s in enumerate(ch))+t(1060,226,460,36,'Quién aprueba',L)+p(1060,280,460,24,'Posts del calendario: [responsable de diseño].\n\nAnuncios con precio u oferta: [responsable de cuentas].\n\nCambios al logo, al color o a este manual: solo la dirección de Daikoku.',B)+p(1060,640,460,20,'Pendiente de registro: hacer la búsqueda en SENADI antes de imprimir en cantidad o registrar la marca.','#CFC4F2'),D,B,'Trabajar con esto')
# 39 cierre
pg(S(corteaurora(3,1.28,520,-300,N,L))+t(80,600,700,110,'La fortuna\nse trabaja.',B),N,B,None)
css='@page{size:1600px 900px;margin:0}body{overflow:visible!important;width:1600px!important;height:auto!important}.pag{position:relative;width:1600px;height:900px;overflow:hidden;break-after:page}'
h=pag(1600,900,'#fff',''.join(PG)).replace('</style>',css+'</style>').replace('<html lang="es">','<html lang="es"><title>Daikoku Agency, manual de marca</title>')
s=escribir('_fuente/tmp/manual.html',h); json.dump([dict(html=s,out=RAIZ+'/03_manual/2026-12-26_daikoku_manual-de-marca_v01.pdf',w=1600,h=900,pdf=1)],open('tmp/manual.json','w')); print(len(PG),'páginas')
