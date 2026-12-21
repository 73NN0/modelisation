from rendu import *
S=setup((10,10));L=np.array((-.42,-.60,.68));L/=np.linalg.norm(L)
m=bpy.data.materials.new('Mira pigment');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();c=nt.nodes.new('ShaderNodeVertexColor');c.layer_name='Pigment';e=nt.nodes.new('ShaderNodeEmission');o=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(c.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],o.inputs[0])
ST=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
groups={}
for k,(v,f,mat,sm,tip,line) in M.items():
    b=k.split('.')[0];G_=('Tete' if b in('Visage','Oreille','Cou','Oeil blanc','Oeil ombre','Iris','Eclat','Paupiere','Cil','Cil bas','Bas oeil','Pli','Sourcil','Bouche','Nez eclat','Narine','Levre haut','Levre bas','Levre eclat','Levre ombre') else 'Cheveux' if mat in('cheveux','calotte','goutte','meche_c') or b in('Attache','Barrette') or (b=='Trou' and v[0][2]>1.5) else 'Corps' if b in('Corps','Main','Sillon','Doigt','Pli aine','Pli fessier','Reflet fesse','Nombril','Ventre','Cotes','Reflet ventre','Reflet cuisse') else 'Foulard' if mat=='rouge' and b!='Doublure' else 'Cape' if b in('Cape','Doublure','Galon cape') else 'Bottes' if mat=='botte' or b in('Jonc genou','Genouillere','Ourlet') else 'Armure')
    me=bpy.data.meshes.new(k);me.from_pydata([tuple(p) for p in v],[],f);me.update();fixn(me,b in NAPPES)
    for p in me.polygons:p.use_smooth=sm
    n=np.array([q.vector for q in me.corner_normals]);vi=np.array([l.vertex_index for l in me.loops])
    if mat in FLAT:C=np.tile(h(FLAT[mat]),(len(vi),1))
    else:
        if mat=='visage':
            w=(v[vi]-np.array((0,.02,1.6)))*np.array((.8,1.1,.35));n=w/np.linalg.norm(w,axis=1,keepdims=True)
        d=(n@L)[:,None];T=lambda A:(lambda a,b,c:a+(b-a)*ST(d,-.12,.12)+(c-b)*ST(d,.70,.90))(*[np.array(h(x)) for x in A])
        C=T(PAL[mat][:3])
        if tip is not None:t=tip[vi][:,None];C=C*(1-t)+T(TIP)*t
    a=me.color_attributes.new('Pigment','FLOAT_COLOR','CORNER');a.data.foreach_set('color',np.c_[C,(1-.35*tip[vi]) if (tip is not None and mat=='cheveux') else np.ones(len(C))].astype('f').ravel())
    me.materials.append(m);ob=bpy.data.objects.new(k,me);S.collection.objects.link(ob);groups.setdefault(G_,[]).append(ob)
for g,l in groups.items():
    bpy.ops.object.select_all(action='DESELECT')
    for q in l:q.select_set(True)
    bpy.context.view_layer.objects.active=l[0]
    if len(l)>1:bpy.ops.object.join()
    l[0].name=g;l[0].data.name=g;l[0].data.calc_loop_triangles();print(g,len(l[0].data.loop_triangles))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/work/v15/Mira-V15.blend')
bpy.ops.export_scene.gltf(filepath='/home/claude/work/v15/Mira-V15.glb',export_vertex_color='ACTIVE',export_all_vertex_colors=True)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='/home/claude/work/v15/Mira-V15.glb')
t=0
for q in bpy.context.scene.objects:
    if q.type=='MESH':q.data.calc_loop_triangles();t+=len(q.data.loop_triangles);print(q.name,[c.name for c in q.data.color_attributes])
print('TRIANGLES GLB',t)
