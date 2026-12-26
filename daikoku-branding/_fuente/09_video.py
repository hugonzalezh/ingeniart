from kit import *
V=RAIZ+'/10_video/'; os.makedirs(V+'transparentes',exist_ok=True); S=V+'sonido/daikoku_firma-sonora_3s.wav'
b=dict(punta=PUNTA,nombre=NOMBRE,agency=AGENCY)
J=[dict(b,modo='logo',w=w,h=h,dur=3.5,fondo=f,c=c,p=p,audio=S,out=f'{V}daikoku_logo-animado_{n}_{w}x{h}.mp4') for w,h,n,f,c,p in((1920,1080,'negro','#000000','#FFFFFF','#C6FF34'),(1080,1920,'negro','#000000','#FFFFFF','#C6FF34'),(1080,1080,'violeta','#7F3AED','#FFFFFF','#C6FF34'))]
J+=[dict(b,modo='cierre',w=w,h=h,dur=4.5,cta='¿Tu nicho está libre? Escríbenos.',audio=S,out=f'{V}daikoku_cierre-de-video_{w}x{h}.mp4') for w,h in((1080,1920),(1920,1080))]
J+=[dict(b,modo='rotulo',w=1080,h=1920,dur=4,n='[Nombre]',g='[Cargo o empresa]',alfa=1,out=V+'transparentes/daikoku_rotulo-nombre_1080x1920.mov'),dict(b,modo='transicion',w=1080,h=1920,dur=1,alfa=1,out=V+'transparentes/daikoku_transicion-corte_1080x1920.mov')]
json.dump(J,open('tmp/anim.json','w'))
