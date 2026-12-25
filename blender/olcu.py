import bpy,sys,os
from mathutils import Vector
u=sys.argv[-1]; K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=f'{K}/kaynak/objaverse/glb/{u}.glb'); S.frame_set(0)
for o in S.objects:
    if o.type!='MESH' or 'Ico' in o.name: continue
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg); m=e.to_mesh(); p=[e.matrix_world@v.co for v in m.vertices]; f=lambda q:[round(x,3) for x in q]
    print('O',o.name,'min',f([min(q[i] for q in p) for i in range(3)]),'max',f([max(q[i] for q in p) for i in range(3)]))
    if o.name.startswith(('base','slide','muzzle','scope')):
        y0=min(q.y for q in p); L=max(q.y for q in p)-y0; n=[q for q in p if q.y<y0+L*.02]; print('   NAMLU ucu',f(sum(n,Vector())/len(n)))
        for a in range(10):
            z=[q for q in p if y0+L*a/10<=q.y<=y0+L*(a+1)/10]; 
            if z: t=max(z,key=lambda q:q.z); print('   dilim',a,'y',round(y0+L*(a+.5)/10,2),'ust',f(t),'x orta',round((min(q.x for q in z)+max(q.x for q in z))/2,3))
arm=next(o for o in S.objects if o.type=='ARMATURE')
for b in arm.pose.bones:
    if any(k in b.name for k in ('_arm','_elbow','_wrist')): print('K',b.name,[round(x,2) for x in arm.matrix_world@b.head])
