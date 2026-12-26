from lienzo import *
import glob
ps=sorted(glob.glob(RAIZ+'/07_redes/posts/*.png'))
orden=[0,8,2,3,9,14,25,17,24,27,16,1]
g=''.join(f'<img src="file://{ps[j]}" style="left:{(i%3)*392}px;top:{1010+(i//3)*490}px;width:386px;height:483px">' for i,j in enumerate(orden))
c=p(60,70,300,44,'9:41',B,'d')+f(f'<circle cx="190" cy="360" r="130" fill="{V}"/>',I_(B,L,.135,122.5,290),w=1170,h=2532)+t(370,270,760,76,'Daikoku Agency')+p(370,362,760,40,'Agencia de comunicación,\nmarketing y negocios','#C9C9D1')+p(60,560,1050,42,'La fortuna se trabaja.\nPortoviejo, Manabí',B)+f(r(60,720,1050,110,L),w=1170,h=2532)+p(60,748,1050,44,'¿Tu nicho está libre?',N,'d','text-align:center')
for i,ic in enumerate(['s1','s2','03','01','05']): pass
c+=f(r(0,1006,1170,3,'#2A2A2E'),w=1170,h=2532)
pieza('_fuente/tmp/pantalla',1170,2532,N,c+g); cerrar('pant')
