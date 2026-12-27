"""Étude G. Blender 4.3.2 -b Mira-Coiffure-F.blend -P encre_g.py -- dossier"""
from pathlib import Path
import bpy, hashlib, sys
import numpy as np

sc = bpy.context.scene
out = Path(sys.argv[sys.argv.index("--")+1]).resolve()
out.mkdir(parents=True, exist_ok=True)
sc.frame_set(2)


def shape():
    h = hashlib.sha256()
    for o in sorted(sc.objects, key=lambda x: x.name):
        if o.type != "MESH":
            continue
        h.update(o.name.encode())
        h.update(str(o.matrix_world[:]).encode())
        for v in o.data.vertices:
            h.update(str(v.co[:]).encode())
        for p in o.data.polygons:
            h.update(str(p.vertices[:]).encode())
    return h.hexdigest()


def smooth(x):
    a = np.clip(x, 0, 1)
    return a*a*(3-2*a)


def paint(o, idx):
    # Coordonnées de repos. Conserver les couleurs sur le ruban quand il se soulève.
    me = o.data
    x,y,z = np.asarray([v.co[:] for v in me.vertices]).T * 1000
    size = 32 if o.name.startswith("Sommet") else (12 if len(x)==373 else 16)
    assert (len(x)-1)%size == 0
    j = np.arange(len(x))
    u = np.cos(2*np.pi*(j%size)/size)
    u[-1] = 0
    t = (j//size)*size/(len(x)-1)
    phase = idx*2.39996
    # Une lumière large traverse toutes les pièces du carré. Le bord sombre est décentré.
    outer = np.stack((x/119,(y+8)/131,(z-1620)/145),axis=1)
    outer /= np.maximum(0.01,np.linalg.norm(outer,axis=1)[:,None])
    sun = outer @ [-.57,-.46,.68]
    bounce = smooth((y-10)/82)
    value = .225 + .37*sun + .23*bounce + .025*np.sin(phase)
    value += .038*u + .038*np.sin(phase+t*4+u*1.6)
    value -= .078*smooth((-u-.68)/.31)
    if o.name.startswith("Sommet"):
        value -= .135*np.exp(-((t-.03)/.12)**2)
    if o.name in ("C","C2","Boucle"):
        value -= .12
    # Découpes de lumière dans une bande à cheval sur plusieurs pans.
    offset = z - (1699+.18*x-.002*(x+50)**2-.055*(y+80))
    shift = np.sin(phase+u*5+t*2)
    line = offset + 3*np.sin(phase) + 7.5*u + 3*shift
    width = 7.6*smooth((sun-.54)/.25) - 12*abs(u)**3 + 3.2*shift - 1.8*np.cos(u*11+phase)
    width -= 20*smooth((y-6)/35)
    if o.name.startswith("Carre"):
        line = z - 1664 - .0025*x*x + 5*np.sin(phase) + 8*u + 3*shift
        width = 4.2 + 3.2*shift - 11*abs(u)**3 - 25*(1-smooth((y-30)/50))
    if o.name in ("Raie","C","C2","Boucle","D"):
        width[:] = -20
    if o.name=="Sommet 2":
        # Éclat oblique près du haut du front.
        leaf = 5.4 - abs(u-.60+.79*t)*29-((t-.385)/.115)**2
        leaf -= 26*(1-smooth((-y-6)/58))
        use = (offset > 18) & (sun>.67)
        width[use] = leaf[use]
        line[use] = 0
    # Une empreinte effilée occasionnelle, indépendante du liseré des pointes.
    detail = u + .36*np.sin(phase) + .21*np.sin(t*5+phase)
    stroke = 1 - abs(detail)*6.5 - ((t-.42-.13*np.cos(phase))/.26)**2
    stroke -= 3*(1-smooth((sun+.24)/.78))
    if idx % 3 == 0:
        stroke[:] = -4
    for name, a in [('Masse', value),('Eclair A', width-line),
                    ('Eclair B', width+line),('Pinceau',stroke)]:
        att = me.attributes.new(name, 'FLOAT', 'POINT')
        att.data.foreach_set("value", a.astype('f'))


before = shape()
base = sc.objects["Raie"].active_material
assert base.name == 'Mira • Relief des mèches'
m = base.copy()
m.name = "Mira • Encre par masses"
locks = sorted((o for o in sc.objects if o.type=='MESH' and o.active_material==base),key=lambda ob:ob.name)
for idx,o in enumerate(locks):
    paint(o,idx)
    o.active_material = m
nt = m.node_tree
nodes = nt.nodes
link = nt.links.new
for name,attr in [('Attribute','Masse'),('Attribute.002','Eclair A'),('Attribute.003','Eclair B')]:
    nodes[name].attribute_name = nodes[name].label = attr
nodes["Ambient Occlusion"].inputs["Distance"].default_value = .005
for i,val in [(11,.25),(13,.03),(14,.93),(15,.012),(4,2.1)]:
    nodes[f"Math.{i:03d}"].inputs[1].default_value=val
nodes['Math.017'].label = "Valeur commune G"
nodes['Math.014'].label = "Éclairage par masses"
nodes['Math.015'].label = "Exposition"
r = nodes['Color Ramp'].color_ramp
for el,(pos,col) in zip(list(r.elements),[(0,'081421'),(.12,'0a1823'),(.16,'0c232a'),(.33,'0d282b'),(.36,'103735'),(.54,'12403b'),(.58,'165047'),(1,'29745e')]):
    el.position=pos
    el.color=tuple(((v/255+.055)/1.055)**2.4 for v in bytes.fromhex(col))+(1,)
a = nodes.new('ShaderNodeAttribute')
a.attribute_name = a.label = 'Pinceau'
a.location=(-740,-1370)
r = nodes.new('ShaderNodeMapRange')
r.location=(-500,-1370)
r.label = "Pointe de pinceau"
link(a.outputs['Fac'],r.inputs[0])
r.inputs[1].default_value=.18
r.inputs[2].default_value=.48
r.inputs[4].default_value=.42
mix=nodes.new("ShaderNodeMixRGB")
mix.label="Accent local"
mix.location=(-225,-1370)
mix.inputs[2].default_value=(.023,.18,.145,1)
link(r.outputs[0],mix.inputs[0])
link(nodes['Mix (Legacy)'].outputs[0],mix.inputs[1])
link(mix.outputs[0],nodes['Mix (Legacy).001'].inputs[1])
assert shape()==before
print("Maillage F/G",before,len(locks),flush=True)
if "--test" in sys.argv:
    sc.render.resolution_percentage=48
    sc.cycles.samples=4
    views=[2,9,4,6,3]
else:
    note=bpy.data.texts.new("00 • Étude G")
    note.write("G • Éclairage peint par masses, ombre de proximité locale. F12 dans Cycles. Images 1 à 9 pour les vues fixes. Attributs au repos, à recalculer depuis F si les guides sont reconstruits. Les scènes E et F restent les témoins.")
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"Mira-Coiffure-G.blend"),compress=True)
    views=[2,9,4,6,3,1,7,5,8]
for i in views:
    sc.frame_set(i)
    sc.render.filepath=str(out/f"vue{i}.png")
    bpy.ops.render.render(write_still=True)
