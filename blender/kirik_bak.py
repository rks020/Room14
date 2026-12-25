import bpy,sys,math,glob,os
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; x=0; i=0
for f in a[1:]:
    E=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f); Y=[o for o in bpy.data.objects if o not in E and o.type=='MESH']; t=next(o for o in Y if o.name.split('.')[0]=='tam'); r=max(t.dimensions); k=.8/r; cx,cy=(i%7)*2.1,-(i//7)*1.35; i+=1
    for o in Y:
        o.parent=None; g=0 if o==t else 1; p=o.location.copy(); c=Vector((0,0,t.dimensions.z/2)); q=(p-c)*1.35+c if g else p; o.scale*=k; o.location=q*k+Vector((cx+g*1.0,0,cy))
S.render.engine='BLENDER_WORKBENCH' if 0 else 'BLENDER_EEVEE'; S.render.resolution_x=1900; S.render.resolution_y=int(1900*1.35*((i+6)//7)/14.7); c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=14.7; co=bpy.data.objects.new('c',c); S.collection.objects.link(co); n=(i+6)//7; co.location=(6.6,-30,-(n-1)*.675+.35+3); co.rotation_euler=(math.radians(90-5.7),0,0); S.camera=co
s=bpy.data.lights.new('s','SUN'); s.energy=4; so=bpy.data.objects.new('s',s); so.rotation_euler=(.9,.2,.5); S.collection.objects.link(so); w=bpy.data.worlds.new('w'); w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.36,.38,1); S.world=w; S.render.filepath=out; bpy.ops.render.render(write_still=True)
