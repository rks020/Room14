# modelleri yan yana ciz: blender -b --python esya_kont.py -- cikti.png dosya...
import bpy,sys,os,math
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; x=0
for f in a[1:]:
    b=set(S.objects); bpy.ops.import_scene.gltf(filepath=f); n=[o for o in S.objects if o not in b]; bpy.context.view_layer.update()
    m=[o for o in n if o.type=='MESH']; p=[o.matrix_world@Vector(c) for o in m for c in o.bound_box]; lo=Vector([min(q[i] for q in p) for i in range(3)]); hi=Vector([max(q[i] for q in p) for i in range(3)]); d=hi-lo; k=1/max(d); print('BOY',os.path.basename(f),[round(v,3) for v in d],'ucgen',sum(len(o.data.polygons) for o in m),[(o.name,len(o.data.polygons)) for o in m][:12])
    r=bpy.data.objects.new('r',None); S.collection.objects.link(r)
    for o in n:
        if o.parent is None and o is not r: o.parent=r
    r.scale=(k,)*3; r.location=Vector((x,0,0))-Vector(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z))*k; x+=1.15
w=bpy.data.worlds.new('w'); S.world=w; S.render.engine='BLENDER_WORKBENCH'; S.display.shading.color_type='TEXTURE'; S.display.shading.light='STUDIO'
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); S.camera=o; c.type='ORTHO'; c.ortho_scale=x+.1; t=Vector((x/2-.57,0,.45)); o.location=t+Vector((.0,-9,4)); o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); S.render.resolution_x=1900; S.render.resolution_y=int(1900*1.25/(x+.1)); S.render.filepath=a[0]; bpy.ops.render.render(write_still=True)
