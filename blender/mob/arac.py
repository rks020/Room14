# Mobilya kiti araclari: parca parca govde kurar, kenar pahlari ve metrik UV ekler; malzeme yuvasi adi = oyundaki malzeme adi
import bpy,bmesh,math,random,os
from mathutils import Vector,Matrix,Euler,noise
KOK=os.path.expanduser('~/Desktop/apps/fear-oyun')
OL=dict(ahsap=1.2,panelahsap=1.6,kapi_ahsap=1.1,celik=1.5,cerceve=1.5,siyah=1.4,boru=1,kapi_celik=1.1,mermer=2.5,koyumermer=2,beton=2.4,beton2=1.6,kumas=.7,karo=3.2,izgara=1.6,oluklu=3,hali=1.6,siva=2.4,siva2=2.6)
MODEL={}; s_ince=set()
def pisir(O,ad): # ikinci UV + maske dokusu: R=ortam kapanmasi, G=disbukey kenar (asinma), B=ic kose (kir)
    S=bpy.context.scene; bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=O; O.select_set(True); bpy.ops.object.convert(target='MESH'); O=bpy.context.view_layer.objects.active; me=O.data
    u=me.uv_layers.new(name='Pis'); me.uv_layers.active=u; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.004,area_weight=.3,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
    n=len(me.polygons); B=1024 if max(O.dimensions)>1.1 or n>3000 else 512; im=bpy.data.images.new('pis',B,B); im.colorspace_settings.name='Non-Color'; t=bpy.data.materials.new('_pis'); t.use_nodes=True; N=t.node_tree.nodes; K=t.node_tree.links; N.clear()
    y=lambda k,**d: (lambda x:([setattr(x,a,b) for a,b in d.items()],x)[1])(N.new(k)); ai=y('ShaderNodeAmbientOcclusion',samples=10); ai.inputs['Distance'].default_value=.45; ak=y('ShaderNodeAmbientOcclusion',samples=10); ak.inputs['Distance'].default_value=.035
    ic=y('ShaderNodeAmbientOcclusion',samples=16,inside=True); ic.inputs['Distance'].default_value=.022; b=y('ShaderNodeBevel',samples=8); b.inputs['Radius'].default_value=.011; g=y('ShaderNodeNewGeometry'); d=y('ShaderNodeVectorMath',operation='DOT_PRODUCT'); K.new(b.outputs[0],d.inputs[0]); K.new(g.outputs['Normal'],d.inputs[1])
    def M(op,p,q=None,sab=None):
        x=y('ShaderNodeMath',operation=op,use_clamp=True); K.new(p,x.inputs[0]); 
        if q is not None: K.new(q,x.inputs[1])
        elif sab is not None: x.inputs[1].default_value=sab
        return x.outputs[0]
    ters=lambda p:(lambda x:(x.inputs.__getitem__(0).__setattr__('default_value',1.0),K.new(p,x.inputs[1]),x.outputs[0])[2])(y('ShaderNodeMath',operation='SUBTRACT',use_clamp=True))
    sap=M('MULTIPLY',ters(d.outputs['Value']),sab=7.0); kap=ak.outputs['AO']; dis=M('MULTIPLY',sap,M('POWER',kap,sab=3.0)); c=y('ShaderNodeCombineColor'); K.new(ai.outputs['AO'],c.inputs[0]); K.new(dis,c.inputs[1]); K.new(ters(kap),c.inputs[2]); N.remove(ic)
    e=y('ShaderNodeEmission'); K.new(c.outputs[0],e.inputs[0]); o=y('ShaderNodeOutputMaterial'); K.new(e.outputs[0],o.inputs[0]); r=y('ShaderNodeTexImage',image=im); N.active=r
    es=[m for m in me.materials]
    for i in range(len(es)): me.materials[i]=t
    ince={i for i,m in enumerate(es) if m and m.name in s_ince}; kay={v for f in me.polygons if f.material_index in ince for v in f.vertices} # yuzeye yapisik etiketler alttaki yuzeye golge pisirmesin
    for v in kay: me.vertices[v].co.z+=500
    S.render.engine='CYCLES'; S.cycles.samples=4; S.cycles.use_denoising=False; S.render.bake.margin=6
    S.cycles.device='CPU'
    bpy.ops.object.bake(type='EMIT',use_clear=True); [me.vertices[v].co.__setattr__('z',me.vertices[v].co.z-500) for v in kay]; os.makedirs(KOK+'/oyun/mob/pis',exist_ok=True); im.filepath_raw=f'{KOK}/oyun/mob/pis/{ad}.png'; im.file_format='PNG'; im.save()
    for i,m in enumerate(es): me.materials[i]=m
    me.uv_layers.active=me.uv_layers[0]; me.uv_layers[0].active_render=True; bpy.data.images.remove(im); bpy.data.materials.remove(t); return O
class Mob:
    def __init__(s,ad,tohum=0): s.ad=ad; s.p={}; s.kol=[]; random.seed(ad if not tohum else tohum); MODEL[ad]=s; s.M=Matrix.Identity(4); s.o=255; s.no=0; s.tip=''; s.ek=[]
    def _bm(s,m):
        if m not in s.p: s.p[m]=bmesh.new(); s.p[m].loops.layers.uv.new('UV'); s.p[m].loops.layers.color.new('Renk')
        return s.p[m]
    def ekle(s,m,bm,pah=0,seg=2,uv=True,renk=None,yumusak=None,M=None):
        if pah>0:
            e=[x for x in bm.edges if len(x.link_faces)==2 and x.calc_face_angle(0)>.6]
            if e: bmesh.ops.bevel(bm,geom=e,offset=pah,segments=seg,profile=.6,affect='EDGES',clamp_overlap=True)
        if M is not None: bm.transform(M)
        for kt,ad_ in((bm.loops.layers.uv,'UV'),(bm.loops.layers.color,'Renk')): # yazi agindan gelen fazla katman maskeyi ve koseyi kaydirir
            for q in [k for k in kt.keys() if k!=ad_]: kt.remove(kt[q])
        for kt in (bm.loops.layers.float_color,bm.verts.layers.float_color,bm.verts.layers.color): [kt.remove(kt[q]) for q in list(kt.keys())]
        bm.normal_update(); u=bm.loops.layers.uv.get('UV') or bm.loops.layers.uv.new('UV'); c=bm.loops.layers.color.get('Renk') or bm.loops.layers.color.new('Renk'); o=OL.get(m,1)
        for f in bm.faces:
            f.smooth=True if yumusak is None else yumusak; n=f.normal; a=max(range(3),key=lambda i:abs(n[i]))
            for l in f.loops:
                v=l.vert.co
                if uv: l[u].uv=((v.y if a==0 else v.x)/o,(v.z if a<2 else v.y)/o)
                l[c]=(*(renk or (1,1,1)),s.o/255) # alfa = parca kimligi, 255 govde
        bm.transform(s.M); me=bpy.data.meshes.new('t'); bm.to_mesh(me); bm.free(); s._bm(m).from_mesh(me); bpy.data.meshes.remove(me)
    def K(s,m,a,b,pah=.006,don=None,renk=None,seg=2): # kutu a..b; don=(x,y,z derece) merkezden
        a,b=Vector(a),Vector(b); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); d=b-a; bm.transform(Matrix.Diagonal((abs(d.x),abs(d.y),abs(d.z),1)))
        R=Matrix.Translation((a+b)/2)@(Euler([math.radians(q) for q in don]).to_matrix().to_4x4() if don else Matrix.Identity(4)); s.ekle(m,bm,min(pah,min(abs(d.x),abs(d.y),abs(d.z))*.3),seg,renk=renk,M=R)
    def C(s,m,p,r,h,eks='z',r2=None,n=24,pah=0,renk=None,kapak=True): # silindir: taban merkezi p, eksen boyunca h
        bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=kapak,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h); h<0 and bmesh.ops.reverse_faces(bm,faces=bm.faces); bm.transform(Matrix.Translation((0,0,h/2)))
        R=dict(z=Matrix.Identity(4),x=Matrix.Rotation(math.pi/2,4,'Y'),y=Matrix.Rotation(-math.pi/2,4,'X'))[eks]
        if pah: 
            e=[x for x in bm.edges if len(x.link_faces)==2 and x.calc_face_angle(0)>1]; bmesh.ops.bevel(bm,geom=e,offset=pah,segments=2,profile=.6,affect='EDGES',clamp_overlap=True)
        s.ekle(m,bm,renk=renk,M=Matrix.Translation(Vector(p))@R)
    def S(s,m,p,r,ol=(1,1,1),n=20,renk=None):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n//2,radius=r); bm.transform(Matrix.Diagonal((*ol,1))); s.ekle(m,bm,renk=renk,M=Matrix.Translation(Vector(p)))
    def L(s,m,p,prof,n=28,renk=None,eks='z'): # torna: [(r,z),...]
        bm=bmesh.new(); H=[]
        for r,z in prof: H.append([bm.verts.new((max(r,1e-4)*math.cos(i*2*math.pi/n),max(r,1e-4)*math.sin(i*2*math.pi/n),z)) for i in range(n)])
        for a,b in zip(H,H[1:]):
            for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
        for h,t in((H[0],1),(H[-1],0)):
            bm.faces.new(h[::-1] if t else h)
        bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=5e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); R=dict(z=Matrix.Identity(4),x=Matrix.Rotation(math.pi/2,4,'Y'),y=Matrix.Rotation(-math.pi/2,4,'X'))[eks]; s.ekle(m,bm,renk=renk,M=Matrix.Translation(Vector(p))@R)
    def T(s,m,nok,r,n=10,renk=None,yay=0): # boru: noktalardan gecer; yay>0 koseleri yuvarlar
        P=[Vector(q) for q in nok]
        if yay and len(P)>2:
            Q=[P[0]]
            for a,b,c in zip(P,P[1:],P[2:]):
                u,v=(a-b),(c-b); k=min(yay,u.length*.49,v.length*.49); A,B=b+u.normalized()*k,b+v.normalized()*k
                for i in range(7): t=i/6; Q.append(A*(1-t)**2+b*2*t*(1-t)+B*t*t)
            P=Q+[P[-1]]
        bm=bmesh.new(); H=[]; up=None
        for i,q in enumerate(P):
            t=((P[min(i+1,len(P)-1)]-P[max(i-1,0)])).normalized()
            if up is None: up=Vector((0,0,1)) if abs(t.z)<.9 else Vector((1,0,0))
            x=t.cross(up).normalized(); up=x.cross(t).normalized(); H.append([bm.verts.new(q+(x*math.cos(j*2*math.pi/n)+up*math.sin(j*2*math.pi/n))*r) for j in range(n)])
        for a,b in zip(H,H[1:]):
            for j in range(n): bm.faces.new((a[j],a[(j+1)%n],b[(j+1)%n],b[j]))
        bm.faces.new(H[0][::-1]); bm.faces.new(H[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); s.ekle(m,bm,renk=renk)
    def F(s,m,nok,z0,h,pah=.006,renk=None): # cokgen (x,y) yukari cekilir
        bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,y,z0)) for x,y in nok]); r=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,0,h),verts=[v for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); s.ekle(m,bm,pah,renk=renk)
    def R(s,m,p,w,h,yon='-y',ters=False): # tek yuzlu resim levhasi, UV 0..1; p=orta
        bm=bmesh.new(); u=bm.loops.layers.uv.new('UV'); bm.loops.layers.color.new('Renk'); V=[bm.verts.new(q) for q in((-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2))]; f=bm.faces.new(V)
        for l,q in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l[u].uv=q
        A={'-y':0,'x':90,'y':180,'-x':270}.get(yon,0) if isinstance(yon,str) else 0; X=Matrix.Rotation(math.radians(A),4,'Z') if yon!='z' else Matrix.Rotation(math.radians(-90),4,'X'); s.ekle(m,bm,uv=False,M=Matrix.Translation(Vector(p))@X)
    def Y(s,m,p,t,boy,kal=.01,don=(90,0,0),renk=None): # yazi
        c=bpy.data.curves.new('y','FONT'); c.body=t; c.size=boy; c.extrude=kal; c.align_x='CENTER'; c.align_y='CENTER'; c.resolution_u=2
        try: c.font=bpy.data.fonts.load([os.path.join(KOK,'oyun/yazi',f) for f in sorted(os.listdir(KOK+'/oyun/yazi')) if f.lower().endswith(('.ttf','.otf'))][-1],check_existing=True)
        except Exception as e: print('YAZI',e)
        o=bpy.data.objects.new('y',c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); bm=bmesh.new(); bm.from_mesh(me); bpy.data.objects.remove(o); s.ekle(m,bm,renk=renk,yumusak=False,M=Matrix.Translation(Vector(p))@Euler([math.radians(q) for q in don]).to_matrix().to_4x4())
    def P(s,a,b): # carpisma kutusu
        q=[s.M@Vector((x,y,z)) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(a[2],b[2])] if s.o!=255 else [s.M@Vector(a),s.M@Vector(b)]; s.kol.append((Vector([min(v[i] for v in q) for i in range(3)]),Vector([max(v[i] for v in q) for i in range(3)]),s.o,s.tip) if s.o!=255 else (q[0],q[1],255,''))
    def bitir(s): # oyun 'kol' ile baslayan agi carpisma sayar: govde adi oyle baslamamali
        os_=[]; bm0=bpy.data.meshes.new(s.ad); O=bpy.data.objects.new(s.ad if not s.ad.startswith(('kol','teker')) else 'karton'+s.ad[4:],bm0); bpy.context.collection.objects.link(O); T=bmesh.new(); T.loops.layers.uv.new('UV'); T.loops.layers.color.new('Renk')
        for i,(m,b) in enumerate(s.p.items()):
            mt=bpy.data.materials.get(m) or bpy.data.materials.new(m); bm0.materials.append(mt)
            for f in b.faces: f.material_index=i
            me=bpy.data.meshes.new('t'); b.to_mesh(me); T.from_mesh(me); bpy.data.meshes.remove(me); b.free()
        T.to_mesh(bm0); T.free(); 
        for e in bm0.edges: pass
        bm0.set_sharp_from_angle(angle=math.radians(38)); m=O.modifiers.new('w','WEIGHTED_NORMAL'); m.keep_sharp=True; m.weight=60; os_.append(O)
        if os.environ.get('PISIR'): O=os_[0]=pisir(O,s.ad); bm0=O.data
        for i,(a,b,o_,t_) in enumerate(s.kol):
            me=bpy.data.meshes.new('k'); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); d=b-a; bm.transform(Matrix.Translation((a+b)/2)@Matrix.Diagonal((max(.02,abs(d.x)),max(.02,abs(d.y)),max(.02,abs(d.z)),1))); bm.to_mesh(me); bm.free(); k=bpy.data.objects.new(f'kol{i}'+(f'_o{o_}_{t_}' if o_!=255 else ''),me); bpy.context.collection.objects.link(k); os_.append(k)
        os_+=s.ek # ayri dugum olarak cikan parcalar (isik gibi)
        bpy.ops.object.select_all(action='DESELECT')
        for o in os_: o.select_set(True)
        bpy.context.view_layer.objects.active=O; bpy.ops.export_scene.gltf(filepath=f'{KOK}/oyun/mob/{s.ad}.glb',use_selection=True,export_apply=True,export_yup=True,export_materials='EXPORT',export_animations=False,export_vertex_color='NAME',export_vertex_color_name='Renk',export_all_vertex_colors=False)
        for o in os_[1:]: bpy.data.objects.remove(o)
        v=[x.co for x in bm0.vertices]; return O,len(bm0.polygons),[round(max(c[i] for c in v)-min(c[i] for c in v),2) for i in range(3)]

class oge: # ayri kirilabilen parca
    def __init__(s,m,tip): s.m=m; s.t=tip
    def __enter__(s): s.e=(s.m.o,s.m.tip); s.m.no+=1; assert s.m.no<250; s.m.o=s.m.no; s.m.tip=s.t; return s.m
    def __exit__(s,*k): s.m.o,s.m.tip=s.e
