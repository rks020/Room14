# DJMaesen "Skeleton gore model" (CC-BY): askerin icine kas/kemik govdesi (ic.glb) ve kopan et parcalari (parca.glb)
import bpy,os,bmesh,math,random
from mathutils import Vector,Matrix,Quaternion
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
random.seed(14); K=os.path.expanduser('~/Desktop/apps/fear-oyun'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=K+'/oyun/karakter/operator.glb'); arm=next(o for o in S.objects if o.type=='ARMATURE'); arm.data.pose_position='REST'; bpy.context.view_layer.update(); dis=[o for o in S.objects if o.type=='MESH' and o.vertex_groups]
B={b.name[6:]:arm.matrix_world@b.head_local for b in arm.data.bones}; E=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=K+'/kaynak/objaverse/glb/f80e5110.glb'); P={}
for o in list(bpy.data.objects):
    if o in E: continue
    if o.type=='MESH' and '_meshbase' in o.name:
        o.data.transform(Matrix.Scale(.01,4)@o.matrix_world); P[o.name.split('_meshbase')[0]]=o
for o in P.values(): o.parent=None; o.matrix_world=Matrix.Identity(4)
for o in list(bpy.data.objects):
    if o not in E and o not in P.values(): bpy.data.objects.remove(o)
m=next(iter(P.values())).data.materials[0]; m.name='ic'; nt=m.node_tree; nt.nodes.clear(); out=nt.nodes.new('ShaderNodeOutputMaterial'); bs=nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(bs.outputs[0],out.inputs[0]); bs.inputs['Roughness'].default_value=.38; bs.inputs['Metallic'].default_value=0
for f,cs in ((0,'sRGB'),(2,'Non-Color')):
    i=bpy.data.images.load(K+f'/kaynak/objaverse/et/{f}.png'); i.colorspace_settings.name=cs; i.scale(1024,1024); i.pack(); t=nt.nodes.new('ShaderNodeTexImage'); t.image=i
    if f==0: nt.links.new(t.outputs[0],bs.inputs['Base Color'])
    else: n=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(t.outputs[0],n.inputs['Color']); nt.links.new(n.outputs[0],bs.inputs['Normal'])
for o in P.values(): o.data.materials.clear(); o.data.materials.append(m)
m2=m.copy(); m2.name='kemik'
ham={k:o.data.copy() for k,o in P.items()} # parcalar icin
def uc(ad,ust): # kemik ucunun ortasi
    v=sorted((x.co for x in P[ad].data.vertices),key=lambda c:c.z); n=max(4,len(v)//8); q=v[-n:] if ust else v[:n]; return sum(q,Vector())/n
R=.0088/.01; T={}
def seg(ad,a,b,A,C,r=R): # kaynak a->b, hedef A->C
    d=(b-a); t=C-A; q=d.normalized().rotation_difference(t.normalized()).to_matrix(); u=d.normalized(); k=t.length/d.length; st=Matrix([[u[i]*u[j]*(k-r)+(r if i==j else 0) for j in range(3)] for i in range(3)]); M=Matrix.Translation(A)@(q@st).to_4x4()@Matrix.Translation(-a)
    for x in ad: P[x].data.transform(M)
    return M
bag={}
for s,L in (('L',('Leftarm','LarmBone','LeftForearm','LforearmBone','lefthand','L_leg','L_legbone','L_lowerleg','L_leglowerBone','L_foot')),('R',('Rightarm','RarmBone','RightForearm','RforearmBone','Righthand','Rleg','Rlegbone','Rlowerleg','RlowerlegBone','R_foot'))):
    om,di,bi=uc(L[1],1),(uc(L[1],0)+uc(L[3],1))/2,uc(L[3],0); ka,dz,ay=uc(L[6],1),(uc(L[6],0)+uc(L[8],1))/2,uc(L[8],0); par=sorted((x.co for x in P[L[4]].data.vertices),key=lambda c:c.z)[:12]; par=sum(par,Vector())/12
    ka.x=(ka.x*.45+dz.x*.55); b=lambda n:B[s+' '+n]
    seg(L[:2],om,di,b('UpperArm'),b('Forearm'),R*1.02); seg(L[2:4],di,bi,b('Forearm'),b('Hand'),R*1.0); seg(L[4:5],bi,par,b('Hand'),b('Hand')+(b('Finger2')-b('Hand'))*1.75,R*.85); seg(L[5:7],ka,dz,b('Thigh'),b('Calf'),R*1.05); seg(L[7:9],dz,ay,b('Calf'),b('Foot'),R)
    P[L[9]].data.transform(Matrix.Translation(b('Foot'))@Matrix.Scale(R,4)@Matrix.Translation(-Vector((ay.x,ay.y,ay.z))))
    for x,k in zip(L,('UpperArm','UpperArm','Forearm','Forearm','Hand','Thigh','Thigh','Calf','Calf','Foot')): bag[x]='Bip01 '+s+' '+k
g=(B['L UpperArm'].z-B['L Thigh'].z)/(1.57-.97)
for x in ('backmuscles','brain','brestmuscles','buttocks','L_eye','R_eye','neckmuscles','skull','torso1low','torso1up'): P[x].data.transform(Matrix.Translation((0,.018,B['L Thigh'].z))@Matrix.Scale(g,4)@Matrix.Translation((0,-.02,-.97)))
for x in ('skull','brain','L_eye','R_eye'): P[x].data.transform(Matrix.Translation((0,-.012,.072)))
yz=[v.co for o in dis for v in o.data.vertices if any(o.vertex_groups[q.group].name=='Bip01 Head' and q.weight>.9 for q in v.groups)]; print('KAFA',[(round(min(c[i] for c in yz),3),round(max(c[i] for c in yz),3)) for i in range(3)],'KAFATASI',[(round(min(v.co[i] for v in P['skull'].data.vertices),3),round(max(v.co[i] for v in P['skull'].data.vertices),3)) for i in range(3)])
for x in ('skull','brain','L_eye','R_eye'): bag[x]='Bip01 Head'
# dis govde: en yakin nokta ve agirlik
V=[];N=[];F=[];W=[]
for o in dis:
    KI={i for i,q in enumerate(o.data.materials) if q.name.split('.')[0] in('uniform','boots','gloves')}
    k=len(V); M=o.matrix_world; ad={g_.index:g_.name for g_ in o.vertex_groups}
    for v in o.data.vertices: V.append(M@v.co); N.append(v.normal.copy()); W.append({ad[q.group]:q.weight for q in v.groups})
    for f in o.data.polygons:
        if f.material_index in KI: F.append([k+i for i in f.vertices])
bv=BVHTree.FromPolygons(V,F); kd=KDTree(len(V)); [kd.insert(c,i) for i,c in enumerate(V)]; kd.balance(); GOV={'Bip01 '+x for x in ('Pelvis','Spine','Spine1','Spine2','Neck','Head','L Clavicle','R Clavicle')}; it=0
for x,o in P.items():
    if x in ('L_eye','R_eye'): continue
    for v in (o.data.vertices if x in bag and x not in('skull','brain') else ()):
        h=bv.find_nearest(v.co)
        if h[0] and (v.co-h[0]).dot(h[1])>-.005 and h[3]<.05: v.co=h[0]-h[1]*.007; it+=1
    o.vertex_groups.clear(); G={}
    for v in o.data.vertices:
        if x in bag: w={bag[x]:1}
        else:
            w={}
            for c,i,d in kd.find_n(v.co,6):
                for n,a in W[i].items():
                    if n in GOV: w[n]=w.get(n,0)+a/(d+.01)
            t=sum(w.values()); w={n:a/t for n,a in w.items()} if t else {'Bip01 Spine1':1}; w=dict(sorted(w.items(),key=lambda q:-q[1])[:4]); t=sum(w.values()); w={n:a/t for n,a in w.items()}
        for n,a in w.items():
            if n not in G: G[n]=o.vertex_groups.new(name=n)
            G[n].add([v.index],a,'REPLACE')
print('ICERI ITILEN',it)
for x in ('L_eye','R_eye','L_foot','R_foot','lefthand','Righthand'): bpy.data.objects.remove(P.pop(x)) # ELAYAK: bot ve eldivenden tasiyordu
for f,o in P.items():
    if 'one' in f or f in('skull','L_foot','R_foot','lefthand','Righthand'): o.data.materials.clear(); o.data.materials.append(m2)
    for q in o.data.polygons: q.use_smooth=True
bpy.ops.object.select_all(action='DESELECT')
for o in P.values(): o.select_set(True)
bpy.context.view_layer.objects.active=P['skull']; bpy.ops.object.join(); ic=bpy.context.object; ic.name='Ic'; ic.parent=arm; d=ic.modifiers.new('Armature','ARMATURE'); d.object=arm
# goruntu: ic govde + saydam olmayan yarim uniforma
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.5,.55,1); l=bpy.data.lights.new('l','SUN'); l.energy=3; lo=bpy.data.objects.new('l',l); S.collection.objects.link(lo); lo.rotation_euler=(.7,.5,0)
cd=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; S.render.engine='BLENDER_EEVEE'; S.eevee.taa_render_samples=8; S.render.resolution_x=600; S.render.resolution_y=700; cd.lens=50
for i,(h,p) in enumerate(((True,(.6,-3.2,1.2)),(False,(.6,-3.2,1.2)),(False,(-1.5,2.8,1.3)))):
    for o in dis: o.hide_render=h
    co.location=p; co.rotation_euler=(Vector((0,0,.95))-co.location).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'{K}/blender/kontrol/pompa/ic_{i}.png'; bpy.ops.render.render(write_still=True)
bpy.ops.object.select_all(action='DESELECT'); arm.select_set(True); ic.select_set(True); arm.data.pose_position='POSE'; bpy.ops.export_scene.gltf(filepath=K+'/oyun/karakter/ic.glb',use_selection=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=90); print('IC yuz',len(ic.data.polygons),os.path.getsize(K+'/oyun/karakter/ic.glb')//1000,'KB')
# parcalar
for o in list(bpy.data.objects):
    if o.type in('MESH','ARMATURE'): bpy.data.objects.remove(o)
UV=(.615,1-.45)
def parca(ad,kay,duz): # duz: (nokta cm, normal) listesi; normal yonundeki taraf atilir
    bm=bmesh.new()
    for k in kay: bm.from_mesh(ham[k])
    bm.normal_update(); u=bm.loops.layers.uv.active
    q=[v.co for v in bm.verts]; mz=[(min(v[i] for v in q)+max(v[i] for v in q))*50 for i in range(3)]
    for c,n in duz:
        c=[a or b for a,b in zip(c,mz)]
        n=Vector(n).normalized(); n=(n+Vector([random.uniform(-.25,.25) for _ in range(3)])).normalized(); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=Vector(c)*.01,plane_no=n,clear_outer=True); ke=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]; f=bmesh.ops.holes_fill(bm,edges=ke,sides=0)['faces']; f=bmesh.ops.triangulate(bm,faces=f)['faces']; f=bmesh.ops.poke(bm,faces=f)['faces']; a=n.orthogonal().normalized(); b=n.cross(a)
        for v in {v for q in f for v in q.verts if all(e.other_vert(v) for e in v.link_edges) and all(x in f for x in v.link_faces)}: v.co+=n*random.uniform(-.012,.006)
        for q in f:
            for lp in q.loops: lp[u].uv=(UV[0]+lp.vert.co.dot(a)*.7%.09-.045,UV[1]+lp.vert.co.dot(b)*.7%.09-.045)
    if not bm.faces: print('BOS',ad); return
    c=sum((v.co for v in bm.verts),Vector())/len(bm.verts); s=.92
    for v in bm.verts: v.co=(v.co-c)*s
    d=bpy.data.meshes.new(ad); bm.to_mesh(d); bm.free(); d.materials.clear(); d.materials.append(m)
    for q in d.polygons: q.use_smooth=True
    o=bpy.data.objects.new(ad,d); S.collection.objects.link(o); PL.append(o); print('PARCA',ad,len(d.polygons),[round(x,3) for x in o.dimensions])
PL=[]
parca('g_kol1',('Leftarm','LarmBone'),(((0,0,152),(0,0,1)),((0,0,140),(0,0,-1)))); parca('g_kol2',('Leftarm','LarmBone'),(((0,0,139),(0,.2,1)),((0,0,129),(0,0,-1)),((21,5,0),(-1,.4,0))))
parca('g_but1',('L_leg','L_legbone'),(((0,0,88),(0,0,1)),((0,0,75),(0,0,-1)),((11,0,0),(1,.3,0)))); parca('g_but2',('L_leg','L_legbone'),(((0,0,72),(0,0,1)),((0,0,62),(0,0,-1)),((0,0,0),(0,-1,0))))
parca('g_kaburga',('torso1up','brestmuscles'),(((0,0,152),(0,0,1)),((0,0,137),(0,0,-1)),((3,0,0),(-1,0,0)),((0,1,0),(0,1,0)))); parca('g_bagirsak',('torso1low',),(((0,0,121),(0,0,1)),((0,0,106),(0,0,-1)),((0,1,0),(0,1,0)),((9,0,0),(1,0,0)),((-7,0,0),(-1,0,0))))
parca('g_kafa1',('skull',),(((0,0,182),(0,-.3,-1)),((0,0,0),(-1,0,0)))); parca('g_kafa2',('skull',),(((0,0,183),(0,.2,-1)),((0,0,0),(1,0,0)))); parca('g_cene',('skull',),(((0,0,177),(0,0,1)),((0,0,0),(0,1,0)))); parca('g_beyin1',('brain',),(((0,0,0),(1,0,0)),)); parca('g_beyin2',('brain',),(((0,0,0),(-1,0,0)),((0,0,0),(0,1,0))))
parca('g_sirt',('backmuscles',),(((0,0,150),(0,0,1)),((0,0,136),(0,0,-1)),((2,0,0),(-1,0,0))))
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in PL]; bpy.ops.export_scene.gltf(filepath=K+'/oyun/karakter/parca.glb',use_selection=True,export_animations=False,export_image_format='JPEG',export_jpeg_quality=88)
for i,o in enumerate(PL): o.location=((i%4-1.5)*.3,0,(1-i//4)*.3)
co.location=(.3,-2.2,.5); co.rotation_euler=(-co.location).to_track_quat('-Z','Y').to_euler(); S.render.filepath=K+'/blender/kontrol/pompa/ic_3.png'; bpy.ops.render.render(write_still=True); print('TAMAM')
