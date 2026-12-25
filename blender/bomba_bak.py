# el bombasi + firlatma kollari -> oyun/silah/bomba.glb, oyun/silah/firlatma.glb
import bpy,os,math
from mathutils import Vector,Matrix
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); S=bpy.context.scene
def temiz(): bpy.ops.wm.read_factory_settings(use_empty=True); return bpy.context.scene
S=temiz(); bpy.ops.import_scene.gltf(filepath=K+'/kaynak/objaverse/glb/0d3ae94a.glb'); bpy.context.view_layer.update(); ms=[o for o in S.objects if o.type=='MESH' and len(o.data.polygons)>20 and not o.name.startswith('Icos')]; print('BOMBA',[(o.name,len(o.data.polygons)) for o in ms])
for o in ms: o.data=o.data.copy(); o.data.transform(o.matrix_world); o.parent=None; o.matrix_world=Matrix.Identity(4)
for o in list(S.objects):
    if o not in ms: bpy.data.objects.remove(o)
v=[x.co for o in ms for x in o.data.vertices]; lo=Vector([min(c[i] for c in v) for i in range(3)]); hi=Vector([max(c[i] for c in v) for i in range(3)]); k=.098/(hi.z-lo.z); c=(lo+hi)/2; print('BOYUT',hi-lo)
for o in ms: o.data.transform(Matrix.Scale(k,4)@Matrix.Translation(-c)); o.name='halka' if 'ring' in o.name else 'govde'
for im in bpy.data.images:
    if im.size[0]>1024: im.scale(1024,1024)
bpy.ops.export_scene.gltf(filepath=K+'/oyun/silah/bomba.glb',export_animations=False,export_image_format='AUTO')
S=temiz(); bpy.ops.import_scene.gltf(filepath=K+'/kaynak/objaverse/glb/1f9a5c71.glb')
for o in list(S.objects):
    if o.name.startswith('Icos'): bpy.data.objects.remove(o)
arm=next(o for o in S.objects if o.type=='ARMATURE'); print('KEMIK',[b.name for b in arm.data.bones]); print('EYLEM',[(a.name,a.frame_range[:]) for a in bpy.data.actions],'fps',S.render.fps,[o.name for o in S.objects])
for f in range(0,26,2):
    S.frame_set(f); bpy.context.view_layer.update(); print('KARE',f,[(n,[round(x,2) for x in (arm.matrix_world@arm.pose.bones[n].head)]) for n in [b.name for b in arm.data.bones] if 'wrist' in n.lower() or 'hand' in n.lower()][:4])
import numpy as np
for im in bpy.data.images: # ciplak on kol -> ceket kumasi (yuzey deseni ayni dokunun kol yamasindan)
    w,h=im.size
    if not w: continue
    a=np.empty(w*h*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(h,w,4); c=a[...,:3]
    if im.colorspace_settings.name=='Non-Color': continue
    m=(c[...,0]>c[...,2]*1.55)&(c[...,0]>.30)
    if m.mean()<.05: continue
    Y,X=np.nonzero(np.ones((h,w),bool)); Y=Y.reshape(h,w); X=X.reshape(h,w); x0,x1,y0,y1=int(.64*w),int(.93*w),int(.09*h),int(.46*h) # alttan
    tri=lambda v,n: np.abs((v%(2*n))-n).clip(0,n-1); P=a[y0:y1,x0:x1,:3]; S_=P[tri(Y,y1-y0),tri(X,x1-x0)]; yay=m.astype(np.float32)
    for _ in range(6): yay=np.maximum(yay,np.maximum.reduce([np.roll(yay,1,0),np.roll(yay,-1,0),np.roll(yay,1,1),np.roll(yay,-1,1)]))
    a[...,:3]=np.where(yay[...,None]>0,S_,c); im.pixels.foreach_set(a.ravel()); im.update(); im.pack(); print('KEMIK kumas',im.name,round(float(m.mean()),3))
for im in bpy.data.images:
    if im.size[0]>1024: im.scale(1024,1024)
bpy.ops.export_scene.gltf(filepath=K+'/oyun/silah/firlatma.glb',export_animations=True,export_image_format='AUTO')
