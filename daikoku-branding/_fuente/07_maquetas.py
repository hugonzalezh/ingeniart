"""Maquetas 3D (Blender como módulo de Python). Uso: python3 07_maquetas.py escena [muestras] [escala%]"""
import bpy,math,sys,os; from mathutils import Vector
from kit import *
E=sys.argv[1]; MU=int(sys.argv[2]) if len(sys.argv)>2 else 48; ES=int(sys.argv[3]) if len(sys.argv)>3 else 100
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
s.render.engine='CYCLES'; s.cycles.samples=MU; s.cycles.use_denoising=True; s.render.resolution_x=1920; s.render.resolution_y=1280; s.render.resolution_percentage=ES
s.view_settings.view_transform='Standard'; s.cycles.max_bounces=6
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True
def mundo(c,f): n=w.node_tree.nodes.get('Background'); n.inputs[0].default_value=(*c,1); n.inputs[1].default_value=f
def L3(h): return tuple((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in (int(h[i:i+2],16)/255 for i in(1,3,5)))
def mat(c='#FFFFFF',ru=.6,em=0,img=None,bump=0,sp=.2,esc=8,me=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*L3(c),1); b.inputs['Roughness'].default_value=ru; b.inputs['Specular IOR Level'].default_value=sp; b.inputs['Metallic'].default_value=me
    if img:
        t=n.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True); t.extension='EXTEND'; n.links.new(t.outputs[0],b.inputs['Base Color'])
        if em: n.links.new(t.outputs[0],b.inputs['Emission Color'])
    if em:
        if not img: b.inputs['Emission Color'].default_value=(*L3(c),1)
        b.inputs['Emission Strength'].default_value=em
    if bump:
        z=n.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=esc; z.inputs['Detail'].default_value=10; u=n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump
        co=n.nodes.new('ShaderNodeTexCoord'); n.links.new(co.outputs['Object'],z.inputs['Vector']); n.links.new(z.outputs[0],u.inputs['Height']); n.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def malla(v,c,m,uv=None):
    d=bpy.data.meshes.new('o'); d.from_pydata(v,[],c); o=bpy.data.objects.new('o',d); s.collection.objects.link(o); d.materials.append(m)
    if uv:
        l=d.uv_layers.new()
        for i,a in enumerate(uv): l.data[i].uv=a
    return o
def caja(x,y,z,m,r=0):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(x,y,z); bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m)
    if r:
        b=o.modifiers.new('b','BEVEL'); b.width=r; b.segments=6; b.limit_method='ANGLE'
        for f in o.data.polygons:f.use_smooth=True
    return o
def lamina(W,H,img,g=.04,borde='#FFFFFF',pos=(0,0,0),rot=0,em=0,ru=.55):
    """hoja con espesor: arte arriba, canto liso"""
    c=caja(W,H,g,mat(borde,.7)); a=malla([(-W/2,-H/2,g/2+.002),(W/2,-H/2,g/2+.002),(W/2,H/2,g/2+.002),(-W/2,H/2,g/2+.002)],[(0,1,2,3)],mat(img=img,ru=ru,em=em),[(0,0),(1,0),(1,1),(0,1)])
    p=bpy.data.objects.new('p',None); s.collection.objects.link(p); c.parent=p; a.parent=p; p.location=(pos[0],pos[1],pos[2]+g/2); p.rotation_euler=(0,0,math.radians(rot)); return p
def luz(pos,obj,W,tam,c='#FFFFFF',tam2=None):
    l=bpy.data.lights.new('l','AREA'); l.energy=W; l.size=tam; l.color=L3(c)
    if tam2: l.shape='RECTANGLE'; l.size_y=tam2
    o=bpy.data.objects.new('l',l); s.collection.objects.link(o); o.location=pos; o.rotation_euler=(Vector(obj)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); return o
def cam(pos,obj,lente=50,f=0,foco=None):
    c=bpy.data.cameras.new('c'); c.lens=lente; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=pos; o.rotation_euler=(Vector(obj)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); s.camera=o
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.focus_distance=(Vector(foco or obj)-Vector(pos)).length
def trazo(d,k,ox,oy,prof,m,bisel=0):
    """curva de la marca a volumen; y hacia arriba"""
    from fontTools.pens.basePen import BasePen
    S=[]
    class Q(BasePen):
        def __init__(z): super().__init__(None)
        def _moveTo(z,p): S.append([p])
        def _lineTo(z,p): S[-1].append(p)
        def _curveToOne(z,a,b,c):
            p=S[-1][-1]
            for i in range(1,17):
                t=i/16; S[-1].append(tuple((1-t)**3*p[j]+3*(1-t)**2*t*a[j]+3*(1-t)*t*t*b[j]+t**3*c[j] for j in(0,1)))
        def _closePath(z): pass
    parse_path(d,Q()); cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=prof/2; cu.bevel_depth=bisel
    for a in S:
        b=[a[0]]
        for q in a[1:]:
            if math.dist(q,b[-1])>.5: b.append(q)
        if math.dist(b[0],b[-1])<.5: b.pop()
        sp=cu.splines.new('POLY'); sp.points.add(len(b)-1); sp.use_cyclic_u=True
        for i,(x,y) in enumerate(b): sp.points[i].co=((x+ox)*k,-(y+oy)*k,0,1)
    o=bpy.data.objects.new('t',cu); s.collection.objects.link(o); cu.materials.append(m); return o
VI=RAIZ+'/06_papeleria/vista/daikoku_'; R=math.radians
if E=='tarjetas':
    mundo((.5,.5,.55),.35); caja(200,200,1,mat('#0B0B0D',.55,bump=.08,esc=2)).location=(0,0,-.5)
    for i in range(9): lamina(9,5,VI+'tarjeta_1.png',.045,'#B08D3E',(-2.6+.02*(i%3),.4,i*.047),18+(.6*(i%2)))
    lamina(9,5,VI+'tarjeta_2.png',.045,'#FFFFFF',(4.6,-3.0,0),18); lamina(9,5,VI+'tarjeta_2.png',.045,'#FFFFFF',(4.55,-3.05,.047),19)
    luz((-10,12,14),(0,0,0),2600,9); luz((14,2,8),(2,0,0),700,4,'#FFFFFF'); cam((3.6,-17,16.5),(1.3,-1.2,0),50,5,(0,-1,0))
if E=='papeleria':
    mundo((.5,.5,.55),.45); caja(400,400,1,mat('#CFC6B2',.8,bump=.05,esc=3)).location=(0,0,-.5)
    lamina(22,31,VI+'carpeta-abierta.png',.12,'#000000',(-19,3,0),0)
    # frente de la carpeta: mitad derecha del arte
    for o in [a for a in s.objects if a.type=='MESH' and a.data.uv_layers]:
        u=o.data.uv_layers[0]
        for i,a in enumerate([(.5,0),(1,0),(1,1),(.5,1)]): u.data[i].uv=a
    lamina(21,29.7,VI+'hoja-A4_1.png',.03,'#FFFFFF',(7.5,2.5,0),0); lamina(22,11,VI+'sobre-DL_2.png',.06,'#000000',(28.5,12,0),90)
    lamina(9,5,VI+'tarjeta_2.png',.05,'#FFFFFF',(10,1.2,.05),0); lamina(9,5,VI+'tarjeta_1.png',.05,'#000000',(10,-4.8,.05),0); lamina(14.8,10.5,VI+'tarjeta-gracias_1.png',.05,'#F4EFE4',(30.4,-7.5,0),0)
    luz((-34,34,40),(0,0,0),46000,20); cam((2.6,-10,86),(2.6,1.3,0),42)
if E=='rotulo':
    mundo((.16,.14,.12),.35); pared=caja(24,.4,14,mat('#4B4740',.85,bump=.35,esc=3)); pared.location=(0,.2,4)
    caja(24,10,.3,mat('#1A1A1D',.35,bump=.2,esc=5,sp=.5)).location=(0,-5,-3.0)
    k=.00165; g=[]
    for d,c,e in ((BLOQUES,'#FFFFFF',.95),(PUNTA,'#D4AF5A',.95),(NOMBRE,'#FFFFFF',.95),(AGENCY,'#D4AF5A',.95)):
        a=trazo(d,k,-2625,-500,.14,mat('#101012',.4)); b=trazo(d,k,-2625,-500,.012,mat(c,.5,em=e))
        for o,y in((a,-.22),(b,-.31)): o.rotation_euler=(R(90),0,0); o.location=(0,y,1.6)
        h=trazo(d,k,-2625,-500,.01,mat('#FFD9A0' if c=='#FFFFFF' else '#E0A93C',.5,em=6.0)); h.rotation_euler=(R(90),0,0); h.location=(0,-.12,1.6)
    luz((-7,-8,9),(0,0,1),420,5,'#FFE9CC'); cam((-4.6,-11.2,-.6),(-.15,0,1.25),40)
if E=='valla':
    n=w.node_tree; bg=n.nodes['Background']; co=n.nodes.new('ShaderNodeTexCoord'); se=n.nodes.new('ShaderNodeSeparateXYZ'); ra=n.nodes.new('ShaderNodeValToRGB'); n.links.new(co.outputs['Generated'],se.inputs[0]); n.links.new(se.outputs[2],ra.inputs[0]); n.links.new(ra.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1
    ra.color_ramp.elements[0].position=0; ra.color_ramp.elements[0].color=(*L3('#E9B27C'),1); ra.color_ramp.elements[1].position=.62; ra.color_ramp.elements[1].color=(*L3('#0F1420'),1); a=ra.color_ramp.elements.new(.22); a.color=(*L3('#6F5A5E'),1)
    caja(300,300,1,mat('#101014',.9,bump=.3,esc=.6)).location=(0,0,-.5)
    me=mat('#0E0E10',.5)
    q=lamina(12,6,VI+'valla-8x4m_escala-1-40.png',.18,'#0E0E10',(0,0,0),0,em=.5); q.rotation_euler=(R(90),0,0); q.location=(0,0,8.2)
    for x in(-3.6,3.6): caja(.32,.32,7,me).location=(x,.35,3.0)
    caja(12.2,.6,.12,me).location=(0,-.4,5.05)
    for x in(-4.5,-1.5,1.5,4.5): caja(.05,1.3,.05,me).location=(x,-.7,5.0); luz((x,-1.5,4.95),(x,0,7.4),14,.35)
    import random; random.seed(3)
    for i in range(46):
        h=random.uniform(2,7); caja(random.uniform(4,9),4,h,mat('#0C0B0D',.9)).location=(-110+i*5,random.uniform(55,75),h/2)
    luz((-20,-30,25),(0,0,5),2500,15,'#FFD9B0'); cam((-5.6,-15.5,1.5),(.2,0,6.3),28)
if E=='celular':
    mundo((.5,.5,.55),.4); caja(200,200,1,mat('#D8CFBB',.8,bump=.05,esc=2)).location=(0,0,-.5)
    c=caja(7.4,15.9,.8,mat('#08080A',.25,sp=.6),.38)
    import bmesh
    W,H,rr=6.95,15.04,.75; P=[]
    for cx,cy,a0 in((W/2-rr,H/2-rr,0),(-W/2+rr,H/2-rr,90),(-W/2+rr,-H/2+rr,180),(W/2-rr,-H/2+rr,270)):
        for i in range(13): a=R(a0+i*7.5); P.append((cx+rr*math.cos(a),cy+rr*math.sin(a),.404))
    a=malla(P,[tuple(range(len(P)))],mat(img=RAIZ+'/_fuente/tmp/pantalla.png',ru=.5,em=.75,sp=.1),[(x/W+.5,y/H+.5) for x,y,_ in P])
    p=bpy.data.objects.new('p',None); s.collection.objects.link(p); c.parent=p;a.parent=p; p.location=(0,0,.55); p.rotation_euler=(R(0),R(0),R(-24))
    luz((-12,10,16),(0,0,0),2600,5); cam((0,-15.5,25.5),(0,-.45,0),50)
if E=='caja':
    mundo((.5,.5,.52),.45); caja(300,300,1,mat('#CFC6B2',.8,bump=.05,esc=2)).location=(0,0,-.5)
    c=caja(30,22,8,mat('#0A0A0A',.55),.12); c.location=(0,0,4)
    a=malla([(-14.9,-10.9,8.01),(14.9,-10.9,8.01),(14.9,10.9,8.01),(-14.9,10.9,8.01)],[(0,1,2,3)],mat(img=VI+'caja-M-tapa_300x220mm.png',ru=.5),[(0,0),(1,0),(1,1),(0,1)])
    p=bpy.data.objects.new('p',None); s.collection.objects.link(p)
    n=trazo(LOGOTIPO,.0024,-2220,-362,.01,mat('#FFFFFF',.5)); n.rotation_euler=(R(90),0,0); n.location=(0,-11.02,4)
    for o in(c,a,n): o.parent=p
    p.rotation_euler=(0,0,R(24)); lamina(14.8,10.5,VI+'tarjeta-gracias_1.png',.05,'#F4EFE4',(27,-6,0),12)
    luz((-24,18,34),(0,0,0),26000,9); luz((26,-26,20),(0,0,3),4500,8); cam((9,-54,48),(6.5,-1,1),50)
s.render.filepath=f'{RAIZ}/11_maquetas/daikoku_maqueta_{E}.jpg'; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=93
bpy.ops.render.render(write_still=True)
