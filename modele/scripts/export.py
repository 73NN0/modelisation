from rendu import *
S=setup((10,10));L=np.array((-.42,-.60,.68));L/=np.linalg.norm(L)
m=bpy.data.materials.new('Mira pigment');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();c=nt.nodes.new('ShaderNodeVertexColor');c.layer_name='Pigment';e=nt.nodes.new('ShaderNodeEmission');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(c.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],o.inputs[0])
ST=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
CLE=pickle.load(open('cles.pkl','rb')) # cles de forme « profil » : objets separes, un par cote
TETE_={'Visage','Oreille','Pli oreille','Cou ombre','Cou trait','Blanc','Blanc ombre','Paupiere bord','Cil avant','Fond oeil'}
groups={}
for k,(v,f,mat,sm,tip,line) in M.items():
    b=k.split('.')[0];G_=(k if k.startswith(('Sourcil_','Aile_')) else 'Tete' if b in TETE_ or b in('Visage','Oreille','Cou','Oeil blanc','Oeil ombre','Iris','Eclat','Paupiere','Cil','Cil bas','Bas oeil','Pli','Sourcil','Bouche','Nez eclat','Narine','Levre haut','Levre bas','Levre eclat','Levre ombre') else 'Cheveux' if mat in('cheveux','calotte','goutte','meche_c') or b in('Attache','Barrette') or (b=='Trou' and v[0][2]>1.5) else 'Corps' if b in('Corps','Main','Sillon','Doigt','Pli aine','Pli fessier','Reflet fesse','Nombril','Ventre','Cotes','Reflet ventre','Reflet cuisse') else 'Foulard' if mat=='rouge' and b!='Doublure' else 'Cape' if b in('Cape','Doublure','Galon cape') else 'Bottes' if mat=='botte' or b in('Jonc genou','Genouillere','Ourlet') else 'Armure')
    me=bpy.data.meshes.new(k);me.from_pydata([tuple(p) for p in v],[],f);me.update();fixn(me,b in NAPPES)
    for p in me.polygons:p.use_smooth=sm
    n=np.array([q.vector for q in me.corner_normals]);vi=np.array([l.vertex_index for l in me.loops])
    if mat in FLAT:C=np.tile(h(FLAT[mat]),(len(vi),1))
    else:
        if mat=='visage':
            w=(v[vi]-np.array((0,.02,1.6)))*np.array((.8,1.1,.35));n=w/np.linalg.norm(w,axis=1,keepdims=True)
        d=(n@L)[:,None]
        if mat=='visage' and tip is not None:d=d*(1-tip[vi][:,None])+.3*tip[vi][:,None] # cou : ton constant
        T=lambda A:(lambda a,b,c:a+(b-a)*ST(d,-.12,.12)+(c-b)*ST(d,.70,.90))(*[np.array(h(x)) for x in A])
        C=T(PAL[mat][:3])
        if tip is not None and mat=='cheveux':t=tip[vi][:,None];C=C*(1-t)+T(TIP)*t
    a=me.color_attributes.new('Pigment','FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.c_[C,(1-.35*tip[vi]) if (tip is not None and mat=='cheveux') else np.ones(len(C))].astype('f').ravel())
    groups.setdefault(G_,[]).append((k,np.array(v),[tuple(p.vertices) for p in me.polygons],np.c_[C,np.ones(len(C))],sm));bpy.data.meshes.remove(me)
# un maillage par groupe, assemble ici pour garder l'ordre des sommets et porter les cles
OB={}
for g,l in groups.items():
    V=np.concatenate([q[1] for q in l]);n0=np.cumsum([0]+[len(q[1]) for q in l]);F=[tuple(i+a for i in t) for q,a in zip(l,n0) for t in q[2]]
    me=bpy.data.meshes.new(g);me.from_pydata([tuple(p) for p in V],[],F);me.update();me.polygons.foreach_set('use_smooth',np.concatenate([np.full(len(q[2]),q[4]) for q in l]))
    a=me.color_attributes.new('Pigment','FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.concatenate([q[3] for q in l]).astype('f').ravel());me.materials.append(m);ob=bpy.data.objects.new(g,me);S.collection.objects.link(ob);OB[g]=ob
    noms=[n for n in('profil','trois_quarts','lointain','profil_G','profil_D','trois_quarts_G','trois_quarts_D') if any(n in CLE.get(q[0],{}) for q in l)]
    if noms:
        ob.shape_key_add(name='Basis')
        for n in noms:
            kb=ob.shape_key_add(name=n,from_mix=False);kb.data.foreach_set('co',np.concatenate([CLE.get(q[0],{}).get(n,q[1]) for q in l]).astype('f').ravel());kb.value=0
    print(g,sum(len(t)-2 for t in F),noms)
import os
OUT=os.getcwd()+'/'
bpy.ops.export_scene.gltf(filepath=OUT+'Mira-V21.glb',export_vertex_color='ACTIVE',export_all_vertex_colors=True,export_morph=True,export_morph_normal=False)
exec(open('scene.py').read())
