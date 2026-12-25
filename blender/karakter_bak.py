import bpy,sys,os
from mathutils import Vector
u=sys.argv[-1]; K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=f'{K}/kaynak/objaverse/glb/{u}.glb'); S.frame_set(0)
for o in [o for o in S.objects if o.name.startswith('Icosphere')]: bpy.data.objects.remove(o)
P=[]
for o in S.objects:
    if o.type=='ARMATURE': print('ARM',len(o.data.bones),[b.name for b in o.data.bones][:90])
    if o.type=='MESH':
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m=e.to_mesh(); q=[e.matrix_world@v.co for v in list(m.vertices)[::7]]; P+=q; print('M',o.name,len(o.data.polygons),[x.name for x in o.data.materials],[round(min(v[i] for v in q),2) for i in range(3)],[round(max(v[i] for v in q),2) for i in range(3)])
print('ANIM',[(a.name,a.frame_range[:]) for a in bpy.data.actions])
a=Vector([min(v[i] for v in P) for i in range(3)]); b=Vector([max(v[i] for v in P) for i in range(3)]); c=(a+b)/2; L=(b-a).length
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.38,.42,1)
l=bpy.data.lights.new('l','AREA'); l.energy=60*L*L; l.size=L*.5; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=c+Vector((-1,-1.2,1))*L; o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; cd.clip_start=L*.01; cd.clip_end=L*50; S.render.engine='BLENDER_EEVEE'; S.eevee.taa_render_samples=12; S.render.resolution_x=600; S.render.resolution_y=800
for i,d in enumerate(((-.3,-1,.1),(.5,1,.1))):
    co.location=c+Vector(d)*L*1.35; co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'{K}/blender/kontrol/yeni/k_{u}_{i}.png'; bpy.ops.render.render(write_still=True)
