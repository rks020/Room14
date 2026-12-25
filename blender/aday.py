import bpy,sys,os,math
from mathutils import Vector
u=sys.argv[-1]; K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{K}/kaynak/objaverse/glb/{u}.glb'); S=bpy.context.scene
M=[o for o in S.objects if o.type=='MESH']; A=[a for a in bpy.data.actions]; fps=S.render.fps; r=[a.frame_range[:] for a in A]; print('AKS',u,fps,r)
def sinir(sec):
    dg=bpy.context.evaluated_depsgraph_get(); p=[]
    for o in sec:
        e=o.evaluated_get(dg); m=e.to_mesh(); p+=[e.matrix_world@v.co for v in list(m.vertices)[::5]]; e.to_mesh_clear()
    return Vector([min(q[i] for q in p) for i in range(3)]),Vector([max(q[i] for q in p) for i in range(3)])
son=r[0][1]; S.frame_set(int(son*.5))
for o in M: a,b=sinir([o]); print('M',o.name,len(o.data.polygons),[round(x,2) for x in a],[round(x,2) for x in b])
kol=[o for o in M if 'arm' in o.name.lower() or 'hand' in o.name.lower() or 'sleeve' in o.name.lower()]; si=[o for o in M if o not in kol]
a,b=sinir(si); c=(a+b)/2; L=(b-a).length
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.38,.42,1)
def isik(p,e):
    l=bpy.data.lights.new('l','AREA'); l.energy=e*L*L; l.size=L*.6; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=c+Vector(p)*L; o.rotation_euler=(c-o.location).to_track_quat('-Z','Y').to_euler()
isik((-1,-.8,1.2),60); isik((1,.6,1),45)
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; cd.clip_start=L*.01; cd.clip_end=L*50; S.render.engine='BLENDER_EEVEE'; S.eevee.taa_render_samples=12; S.render.resolution_x=640; S.render.resolution_y=400; S.view_settings.view_transform='AgX'
for i,d in enumerate(((1,0,.15),(-1,0,.15),(0,1,.25),(0,-1,.25))):
    co.location=c+Vector(d)*L*1.5; co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'{K}/blender/kontrol/yeni/{u}_{i}.png'; bpy.ops.render.render(write_still=True)
