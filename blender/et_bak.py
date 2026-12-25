import bpy,sys,os,math
from mathutils import Vector
K=os.path.expanduser('~/Desktop/apps/fear-oyun')
for u in sys.argv[sys.argv.index('--')+1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=f'{K}/kaynak/objaverse/glb/{u}.glb'); p=[]
    for o in S.objects:
        if o.type=='MESH' and 'Icos' not in o.name: q=[o.matrix_world@Vector(c) for c in o.bound_box]; p+=q; print('M',u,o.name[:40],len(o.data.polygons),[round(max(x[i] for x in q)-min(x[i] for x in q),2) for i in range(3)],[m.name for m in o.data.materials if m])
    a=Vector([min(x[i] for x in p) for i in range(3)]); b=Vector([max(x[i] for x in p) for i in range(3)]); c=(a+b)/2; L=(b-a).length
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.8,.85,1); l=bpy.data.lights.new('l','SUN'); l.energy=3; o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.rotation_euler=(.7,.5,0)
    cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; cd.clip_start=L*.01; cd.clip_end=L*50; cd.lens=50; S.render.engine='BLENDER_EEVEE'; S.eevee.taa_render_samples=8; S.render.resolution_x=520; S.render.resolution_y=400; co.location=c+Vector((.7,-1,.45))*L*1.15; co.rotation_euler=(c-co.location).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'{K}/blender/kontrol/pompa/et_{u}.png'; bpy.ops.render.render(write_still=True)
