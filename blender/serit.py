# animasyon seridi: parcalarin govdeye gore hareketi + birinci sahis kareleri
import bpy,sys,os
from mathutils import Vector
u=sys.argv[-1]; K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=f'{K}/kaynak/objaverse/glb/{u}.glb')
for o in [o for o in S.objects if o.name.startswith('Icosphere')]: bpy.data.objects.remove(o)
arm=next(o for o in S.objects if o.type=='ARMATURE'); print('ARM',[round(x,3) for x in arm.matrix_world.to_scale()],'KEMIK',[b.name for b in arm.data.bones])
M=[o for o in S.objects if o.type=='MESH']; base=next(o for o in M if o.name.startswith('base')); par=[o for o in M if o is not base and 'Object' not in o.name]
son=int(round(bpy.data.actions[0].frame_range[1])); 
for o in M: print('BAG',o.name,o.parent and o.parent.name,o.parent_type,o.parent_bone,[m.type for m in o.modifiers],len(o.vertex_groups))
S.frame_set(0); L=(base.matrix_world@Vector(base.bound_box[6])-base.matrix_world@Vector(base.bound_box[0])).length; bi=base.matrix_world.copy(); ref={}
el=[b for b in arm.pose.bones if any(k in b.name.lower() for k in ('hand','wrist'))]; print('EL',[b.name for b in el])
for f in range(0,son+1):
    S.frame_set(f); R=base.matrix_world.inverted(); r=[]
    for o in par:
        q=(R@o.matrix_world); q0=ref.setdefault(o.name,q.copy()); r.append(f'{o.name.split("_")[0][:6]}:{((q.translation-q0.translation).length*base.matrix_world.to_scale()[0]/L*100):.0f}')
    g=(base.matrix_world.translation-bi.translation).length/L*100
    if f%2==0: print('F',f,f'govde:{g:.0f}',' '.join(x for x in r if not x.endswith(':0')))
