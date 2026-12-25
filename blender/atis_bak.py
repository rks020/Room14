# fps kol animasyonu kareleri: -- uid cikti
import bpy,sys,os
from mathutils import Vector
u,out=sys.argv[-2:]; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=u)
A=bpy.data.actions; print('AKS',[(a.name,a.frame_range[:]) for a in A]); N=int(max(a.frame_range[1] for a in A))
for o in S.objects:
    if o.type=='MESH': p=[o.matrix_world@Vector(c) for c in o.bound_box]; print('M',o.name,len(o.data.polygons),[m.name for m in o.data.materials],[round(min(q[i] for q in p),2) for i in range(3)],[round(max(q[i] for q in p),2) for i in range(3)])
    if o.type=='ARMATURE': print('ISK',o.name,len(o.data.bones),[b.name for b in o.data.bones][:70],o.matrix_world.to_scale()[:])
ms=[o for o in S.objects if o.type=='MESH' and len(o.data.polygons)>100]; dg=bpy.context.evaluated_depsgraph_get()
def kut():
    p=[]
    for o in ms:
        e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m=e.to_mesh(); p+=[o.matrix_world@v.co for v in list(m.vertices)[::9]]; e.to_mesh_clear()
    return Vector([min(q[i] for q in p) for i in range(3)]),Vector([max(q[i] for q in p) for i in range(3)])
lo=hi=None
for f in range(0,N+1,max(1,N//10)):
    S.frame_set(f); a,b=kut(); lo=a if lo is None else Vector(map(min,lo,a)); hi=b if hi is None else Vector(map(max,hi,b)); print('K',f,[round(x,2) for x in a],[round(x,2) for x in b])
c=(lo+hi)/2; L=max(hi-lo); cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; cd.type='ORTHO'; cd.ortho_scale=L*1.1; cd.clip_end=L*20; cd.clip_start=.0001
for o in S.objects:
    if o.name.startswith('Icos'): o.hide_render=True
S.render.engine='BLENDER_WORKBENCH'; S.display.shading.color_type='TEXTURE'; S.render.resolution_x=230; S.render.resolution_y=230; w=bpy.data.worlds.new('w'); S.world=w
for j,d in enumerate((Vector((0,-1,.15)),Vector((1,0,.15)))):
    co.location=c+d*L*3; co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler()
    for i in range(8): S.frame_set(int(N*i/7)); S.render.filepath=f'{out}_{j}{i}.png'; bpy.ops.render.render(write_still=True)
