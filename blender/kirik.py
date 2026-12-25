# Kirilabilir esya: kirik.py ad dosya boy(m, en uzun kenar; 0=oldugu gibi) parca maxucgen r,g,b,purluz [sadece=isim parcasi] [don=x,y,z]
# cikti: oyun/esya/kirik/<ad>.glb -> "tam" + "p0..pn" (taban ortasi baslangic noktasi, Voronoi parcalar, kapali kesit)
import bpy,bmesh,os,sys,math,random
from mathutils import Vector,Matrix
from mathutils.kdtree import KDTree
a=sys.argv[sys.argv.index('--')+1:]; ad,dosya,boy,N,MX=a[0],a[1],float(a[2]),int(a[3]),int(a[4]); renk=[float(x) for x in a[5].split(',')]; opt=dict(x.split('=') for x in a[6:]); random.seed(ad)
K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=K+'/kaynak/'+dosya); bpy.context.view_layer.update()
ms=[o for o in S.objects if o.type=='MESH' and len(o.data.polygons) and not o.name.startswith('Icos')]
if 'sadece' in opt: ms=[o for o in ms if opt['sadece'] in o.name]
if 'haric' in opt: ms=[o for o in ms if opt['haric'] not in o.name]
print('NESNE',ad,[(o.name,len(o.data.polygons)) for o in ms][:14])
for o in ms:
    o.data=o.data.copy(); o.data.transform(o.matrix_world); o.modifiers.clear(); o.parent=None; o.matrix_world=Matrix.Identity(4)
for o in list(S.objects):
    if o not in ms: bpy.data.objects.remove(o)
bpy.ops.object.select_all(action='DESELECT')
for o in ms: o.select_set(True)
bpy.context.view_layer.objects.active=ms[0]
if len(ms)>1: bpy.ops.object.join()
T=bpy.context.view_layer.objects.active
if 'don' in opt: T.data.transform(Matrix.Rotation(math.radians(float(opt['don'])),4,'Z'))
uc=sum(len(p.vertices)-2 for p in T.data.polygons)
if uc>MX: m=T.modifiers.new('d','DECIMATE'); m.ratio=MX/uc; bpy.ops.object.modifier_apply(modifier='d')
def kutu(o): v=[x.co for x in o.data.vertices]; return Vector([min(c[i] for c in v) for i in range(3)]),Vector([max(c[i] for c in v) for i in range(3)])
lo,hi=kutu(T); k=boy/max(hi-lo) if boy>0 else 1; c=(lo+hi)/2; T.data.transform(Matrix.Scale(k,4)@Matrix.Translation(-Vector((c.x,c.y,lo.z)))); T.name='tam'; lo,hi=kutu(T)
for im in bpy.data.images:
    if im.size[0]>1024: im.scale(1024,int(1024*im.size[1]/im.size[0]))
for m in T.data.materials:
    if m: m.use_backface_culling=False
if len(T.data.materials)>1: # kullanilmayan malzemeleri at
    bpy.ops.object.material_slot_remove_unused()
print('BOYUT',ad,[round(x,3) for x in hi-lo],'ucgen',sum(len(p.vertices)-2 for p in T.data.polygons),'malzeme',[m.name for m in T.data.materials if m])
if N>1:
    ic=bpy.data.materials.new('ic_'+ad); ic.use_nodes=True; p=ic.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*renk[:3],1); p.inputs['Roughness'].default_value=renk[3]; T.data.materials.append(ic); im=len(T.data.materials)-1
    # tohumlar: yuzey ornekleri (ince kabuklar da dengeli bolunsun)
    ar=[p_.area for p_ in T.data.polygons]; toh=[]
    for p_ in random.choices(list(T.data.polygons),ar,k=N*6):
        q=p_.center+Vector([random.gauss(0,.04*max(hi-lo)) for _ in range(3)])
        if len(toh)<N and all((q-s).length>.32*max(hi-lo)/N**.5 for s in toh): toh.append(q)
    kd=KDTree(len(toh)); [kd.insert(q,i) for i,q in enumerate(toh)]; kd.balance(); say=0
    for i,s in enumerate(toh):
        bm=bmesh.new(); bm.from_mesh(T.data)
        for co,j,d in kd.find_n(s,min(18,len(toh)))[1:]:
            if not bm.verts: break
            n=(co-s).normalized(); r=bmesh.ops.bisect_plane(bm,geom=list(bm.verts)+list(bm.edges)+list(bm.faces),plane_co=(co+s)/2,plane_no=n,clear_outer=True,dist=1e-6)
            e=[x for x in r['geom_cut'] if isinstance(x,bmesh.types.BMEdge) and x.is_valid and len(x.link_faces)==1]
            if e:
                f=bmesh.ops.holes_fill(bm,edges=e,sides=0)['faces']
                for x in f: x.material_index=im; x.smooth=False
        if len(bm.faces)<2: bm.free(); continue
        b=[v.co for v in bm.verts]; g=max(max(v[z] for v in b)-min(v[z] for v in b) for z in range(3))
        if g<.012*max(hi-lo): bm.free(); continue
        bmesh.ops.triangulate(bm,faces=bm.faces); me=bpy.data.meshes.new(f'p{say}'); bm.to_mesh(me); bm.free()
        for m in T.data.materials: me.materials.append(m)
        o=bpy.data.objects.new(f'p{say}',me); S.collection.objects.link(o); c=sum((v.co for v in me.vertices),Vector())/len(me.vertices); me.transform(Matrix.Translation(-c)); o.location=c; say+=1
    print('PARCA',ad,say,'toplam ucgen',sum(len(o.data.polygons) for o in S.objects if o.name!='tam'))
os.makedirs(K+'/oyun/esya/kirik',exist_ok=True); bpy.ops.export_scene.gltf(filepath=K+f'/oyun/esya/kirik/{ad}.glb',export_animations=False,export_image_format='AUTO',export_jpeg_quality=88)
