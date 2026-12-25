# nisan hatti ve namlu olculeri (.0088 olcekli oyun koordinati: x,yukari,-ileri)
import bpy,sys,os
u=sys.argv[-1]; K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; bpy.ops.import_scene.gltf(filepath=f'{K}/kaynak/objaverse/glb/{u}.glb'); S.frame_set(0); k=.0088
for o in S.objects:
    if o.type!='MESH' or 'Object' in o.name or 'Ico' in o.name: continue
    v=[o.matrix_world@q.co for q in o.data.vertices]; c=[(-q.x*k,q.z*k,q.y*k) for q in v]; f=lambda i:(round(min(q[i] for q in c),3),round(max(q[i] for q in c),3)); print('PRC',o.name,f(0),f(1),f(2))
    if 'base' in o.name or 'scope' in o.name:
        z0=min(q[2] for q in c); z1=max(q[2] for q in c); n=22; r=[]
        for i in range(n):
            a=z0+(z1-z0)*i/n; b=a+(z1-z0)/n; w=[q for q in c if a<=q[2]<=b and abs(q[0])<.006]
            if w: r.append(f'{a:.3f}:{max(q[1] for q in w):.4f}')
        print('UST',o.name,' '.join(r)); m=[q for q in c if q[2]<z0+.012]; print('NAMLU',o.name,[round(sum(q[i] for q in m)/len(m),4) for i in range(3)])
