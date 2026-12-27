"""Étude K. Matériaux Cycles, sur la scène J ou sur la coupe modifiée."""
import bpy,sys,numpy as np
from pathlib import Path
from math import sin,cos,pi
from mathutils import Vector
sc=bpy.context.scene
sc.frame_set(2)
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()

def fil(o):
    m=o.data
    for p in m.polygons:p.use_smooth=True
    pos=np.array([o.matrix_world@p.co for p in m.vertices])*1000
    n=o.name
    r={373:12,1441:32,10241:64,801:20,961:20,641:16,769:16}.get(len(pos),16)
    if n=='Couche':
        lignes=np.tile([0.,0.,-1.],(len(pos),1))
        w=pos[:,0]/60
    else:
        section=pos[:-1].reshape(-1,r,3)
        centre=section.mean(1)
        grad=np.gradient(centre,axis=0)
        grad/=np.maximum(np.linalg.norm(grad,axis=1)[:,None],1e-8)
        lignes=np.vstack([np.repeat(grad,r,axis=0),grad[-1]])
        # Coordonnée continue de bord à bord ou sur la circonférence de la queue.
        a=np.arange(r)*2*pi/r
        w=np.append(np.tile(np.cos(a),len(centre)),0.)
    g=np.clip((1624-pos[:,2])/60,0,1)
    if n.startswith('Queue') or n in ('Liseré','Sillage'):
        g=np.clip((1730-pos[:,2])/195,0,1)
    if n=="Couche":g*=.43
    if n in ('C','C2','A4','Voile','Rappel'):g*=.55
    def add(key,kind,values):
        a=m.attributes.new(key,kind,'POINT')
        a.data.foreach_set('vector' if kind=='FLOAT_VECTOR' else 'value',np.array(values,dtype='f').ravel())
    # Les départs proches utilisent la lumière moyenne du volume. Les extrémités
    # conservent leurs propres normales. Les rubans tirés suivent le point de lien.
    def soft(a,b,u):
        k=np.clip((u-a)/(b-a),0,1)
        return k*k*(3-2*k)
    def unit(vv):return vv/np.maximum(np.linalg.norm(vv,axis=1)[:,None],1e-8)
    extra=n.startswith(('Queue','Liseré','Sillage'))
    radial=unit((pos-[0,-8,1617])/[1.,1.05,1.30])
    fondu=soft(1618,1745,pos[:,2])*.80
    if n.startswith('Reprise'):
        fondu=soft(.80,.12,np.linspace(0,1,len(pos)))*.89
    if n.startswith('Échappée'):
        fondu=soft(.47,0,np.linspace(0,1,len(pos)))*.87
    if extra:fondu*=0
    e=pos-[54,42,1745]
    prox=soft(116,34,np.linalg.norm(e,axis=1))*soft(1648,1725,pos[:,2])
    if not extra:
        towards=unit(e-radial*(radial*e).sum(1)[:,None])
        towards*=np.where((lignes*towards).sum(1)>0,1.,-1.)[:,None]
        lignes=unit(lignes*(1-prox[:,None])+towards*prox[:,None])
    if n in ("A2",'A3','A4','Rappel','Voile','Sommet 11','Sommet 12','Sommet 13','Raie','Boucle','C','C2'):
        g*=.59
    lustre=np.ones(len(pos)) if extra else 1-.85*soft(121,49,np.linalg.norm(e,axis=1))*soft(1640,1710,pos[:,2])
    fondu=1-(1-fondu)*lustre
    if n.startswith(("Carre","Échappée")):
        g=np.clip((1641-pos[:,2])/82,0,1)
    add("Lustre","FLOAT",lustre)
    if n.startswith(("Carre","Échappée")):
        g=np.clip(g+.16*np.sin(3.2*sum(map(ord,n)))*soft(1665,1590,pos[:,2])-.135*w*w+.05*w,0,1)
    add('Dôme','FLOAT_VECTOR',radial)
    add('Lissage','FLOAT',fondu)
    add('Satin','FLOAT',np.full(len(pos),1. if extra else 0.))
    add('Sens','FLOAT_VECTOR',lignes)
    add('Longueur','FLOAT',g*g*(3-2*g))
    add('Ruban','FLOAT',w)
    add('Latitude','FLOAT',np.linspace(0,1,len(pos)))
    add('Nuance','FLOAT',np.full(len(pos),.52 if n=='Couche' else 1+.074*sin(sum(map(ord,n))*5.2)))

def color(x):
    return tuple((int(x[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1.,)
def setup(n):
    global m,t
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear()
def node(id,**kw):
    q=t.nodes.new('ShaderNode'+id)
    for k,v in kw.items():setattr(q,k,v)
    return q
def inp(n,k,v):
    if isinstance(v,bpy.types.NodeSocket):t.links.new(v,n.inputs[k])
    else:n.inputs[k].default_value=color(v) if type(v)==str else v
def attr(n,idx=2):return node('Attribute',attribute_name=n,label=n).outputs[idx]
def op(id,a,b=0):
    q=node('Math',operation=id);inp(q,0,a);inp(q,1,b);return q.outputs[0]
def add(x,y):return op('ADD',x,y)
def mul(*args):
    a=args[0]
    for b in args[1:]:a=op('MULTIPLY',a,b)
    return a
def vop(id,a,b=None):
    q=node('VectorMath',operation=id);inp(q,0,a)
    if b is not None:inp(q,1,b)
    return q.outputs[1 if id=='DOT_PRODUCT' else 0]
def norm(a):return vop('NORMALIZE',a)
def dot(a,b):return vop('DOT_PRODUCT',a,b)
def remap(a,x,y,lo=0.,hi=1.):
    q=node('MapRange',interpolation_type='SMOOTHSTEP')
    for k,v in enumerate((a,x,y,lo,hi)):inp(q,k,v)
    return q.outputs[0]
def mix(a,b,f,mode='MIX'):
    q=node('MixRGB',blend_type=mode)
    for k,v in enumerate([f,a,b]):inp(q,k,v)
    return q.outputs[0]
def ao(d):
    q=node('AmbientOcclusion',samples=4,label="Ombre de contact")
    inp(q,'Distance',d);return q.outputs[1]
def finish(c):
    q=node('Emission');inp(q,0,c)
    z=node('OutputMaterial');inp(z,0,q.outputs[0])
    dep={}
    def arrange(n,k):
        if dep.get(n,-1)>=k:return
        dep[n]=k
        for ip in n.inputs:
            for l in ip.links:arrange(l.from_node,k+1)
    arrange(z,0)
    for k in set(dep.values()):
        rows=[n for n in dep if dep[n]==k]
        for j,n in enumerate(rows):n.location=(500-245*k,360*(len(rows)/2-j))
    return m

setup("Mira K  •  Soie de jade")
geom=node('NewGeometry')
N=geom.outputs['Normal'];V=geom.outputs['Incoming']
N=norm(mix(N,attr('Dôme',1),attr('Lissage')))
satin=attr('Satin')
T=norm(attr('Sens',1));u=attr('Ruban');v=attr('Latitude')
L=(.32,-.53,.783)
H=norm(vop('ADD',V,L))
ndl=dot(N,L)
fres=remap(dot(N,V),.58,.015)
day=remap(ndl,-.78,.96)
tip=attr('Longueur')
oc=ao(.018)
ombre=mix('142740','164751',day)
base=mix(ombre,'388371',mul(.66,remap(ndl,.12,1)))
base=mix(base,mix('14deaf','8bffdd',day),tip)
# Les stries suivent le ruban. Un seul lobe soyeux varie avec la caméra.
seq=add(mul(u,49.),mul(v,3.8))
stri=add(.98,add(mul(.042,op('SINE',seq)),mul(.041,op('SINE',add(mul(seq,2.4),mul(v,5))))))
shade=mul(attr('Nuance'),stri,add(.64,mul(.36,oc)))
lustre=attr("Lustre")
shade=add(mul(shade,lustre),op("SUBTRACT",1,lustre))
shade=mul(shade,add(1,mul(-.23,lustre,remap(op("ABSOLUTE",u),.68,1.),remap(v,.37,.85))))
base=mix(base,shade,1.,'MULTIPLY')
back=mul(remap(dot(N,(-.28,.97,.18)),.12,.92),remap(dot(N,V),.15,.62),oc,remap(tip,.75,.0))
base=mix(base,"53a698",mul(back,.21))
spec=add(dot(T,H),add(.088,mul(.009,op('SINE',mul(u,15.)))))
spec=op('ABSOLUTE',spec)
wide=remap(spec,.38,0)
fine=remap(spec,.080,.003)
light=mul(lustre,remap(dot(N,H),.1,.94),oc,add(mul(wide,.165),mul(fine,.18)))
base=mix(base,'a6ecda',light)
glint=mul(lustre,oc,remap(dot(N,H),.5,.9),remap(spec,.038,.007),remap(op("SINE",add(add(mul(u,8),mul(1.35,op("SINE",mul(u,16)))),mul(v,9))),-.3,.5))
base=mix(base,"cefff3",mul(.30,glint))
base=mix(base,'76dcce',mul(fres,.32,oc,add(.27,mul(day,.73))))
# Deux reflets de largeurs différentes pour la queue liquide.
lateral=dot(N,(-.63,-.52,.57))
stripe=mul(satin,oc,remap(op('ABSOLUTE',add(lateral,-.28)),.115,.018),remap(dot(N,V),.17,.54),remap(ndl,-.4,.74))
base=mix(base,'c3fff4',mul(.65,stripe))
base=mix(base,'76f4dc',mul(satin,.48,remap(dot(N,V),.47,.05),oc))
hair=finish(base)
for o in sc.objects:
    if o.type=='MESH' and o.users_collection[0].name[:2] in ('02','03','05','06','08') and o.name!='Lien':
        fil(o);o.active_material=hair

# Garder l'encrage des yeux et des lèvres. Moduler doucement la carnation.
setup('Mira K  •  Menthe')
g=node('NewGeometry');N=g.outputs['Normal']
c=node('VertexColor',layer_name='Color').outputs[0]
q=node('SeparateRGB');inp(q,0,c)
a=mul(remap(q.outputs[1],.11,.40),remap(q.outputs[0],.52,.215))
day=remap(dot(N,(.45,-.58,.68)),-1.,.96)
lumi=mix('50bba7','97eccb',day)
tint=mix(c,lumi,mul(a,.56))
oc=ao(.016)
skin=finish(mix(tint,add(.75,mul(oc,.25)),1.,'MULTIPLY'))
sc.objects['Tete'].active_material=skin
for ls in sc.view_layers[0].freestyle_settings.linesets:
    ls.linestyle.thickness=1.7
    ls.linestyle.color=color('172c38')[:3]
sc.cycles.samples=12
sc.cycles.use_denoising=False
if sc.objects.get("Reprise • avant"):
    sc.objects["Coupe • Volume"].id_properties_ui("Volume J").update(description="Étude K. Garder à 1 avec les mèches de la collection 08.")
    for name in ("volume_j.py","coupe_k.py","soie_k.py","test_k.py","tour_k.py"):
        bpy.data.texts.load(str(Path(__file__).parent/name),internal=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
