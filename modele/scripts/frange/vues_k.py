import os,bpy,sys
s=bpy.context.scene
d=sys.argv[sys.argv.index('--')+1:]
s.render.resolution_x=s.render.resolution_y=int(d[1])
s.render.resolution_percentage=100
s.cycles.samples=6
for f in map(int,d[2:]):
 s.frame_set(f)
 s.render.filepath=os.path.abspath(d[0]+str(f)+'.png')
 bpy.ops.render.render(write_still=True)
