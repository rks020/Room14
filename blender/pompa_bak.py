# pompali adaylari: yandan + goz hizasindan kareler
import bpy,sys,os,math
from mathutils import Vector
u,N=sys.argv[-2],int(sys.argv[-1]); K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=f'{K}/kaynak/objaverse/glb/{u}.glb')
for o in S.objects:
    if o.type=='MESH':
        p=[o.matrix_world@Vector(c) for c in o.bound_box]; print('M',o.name,len(o.data.polygons),[round(min(q[i] for q in p),2) for i in range(3)],[round(max(q[i] for q in p),2) for i in range(3)])
print('ARALIK',[a.frame_range[:] for a in bpy.data.actions][:2])
def eg(o,ad):
    r=[]
    for f in range(0,N+1): S.frame_set(f); m=o.matrix_world; r.append((m.translation.copy(),m.to_quaternion()))
    return r
par=[o for o in S.objects if o.type=='MESH' and 'arm' not in o.name.lower()]
b=next(o for o in par if 'base' in o.name); T={}
for f in range(0,N+1):
    S.frame_set(f); bi=b.matrix_world.inverted()
    for o in par: T.setdefault(o.name,[]).append((bi@o.matrix_world).translation.copy())
for k,v in T.items():
    if k!=b.name: print('YOL',k,' '.join(f'{f}:{(v[f]-v[0]).length:.2f}' for f in range(0,N+1,3)))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.63,.68,1)
S.frame_set(0); c=b.matrix_world@(sum((Vector(q) for q in b.bound_box),Vector())/8); L=max(b.dimensions)
l=bpy.data.lights.new('l','SUN'); l.energy=3; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.rotation_euler=(.6,.4,0)
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; cd.clip_start=L*.005; cd.clip_end=L*50; S.render.engine='BLENDER_WORKBENCH'; S.display.shading.color_type='TEXTURE'; S.display.shading.light='STUDIO'; S.render.resolution_x=320; S.render.resolution_y=220; cd.lens=30
co.location=c+Vector((1,.9,.55))*L*1.0; co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); d=f'{K}/blender/kontrol/pompa/{u}_'; os.makedirs(os.path.dirname(d),exist_ok=True)
for i,f in enumerate(range(0,N+1,5)): S.frame_set(f); S.render.filepath=f'{d}{i:03d}.png'; bpy.ops.render.render(write_still=True)
