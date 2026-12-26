# DJMaesen silahlarinin farkli kollarini, oyundaki ortak kolla (ak.glb) degistirir; hareket kare kare aktarilir
# blender -b -P kol_nakli.py -- <uid8> <cikti.glb> <olcek|0=avuca gore>
import bpy,sys,os,re,math
from mathutils import Vector,Matrix,Quaternion
K=os.path.expanduser('~/Desktop/apps/fear-oyun')
def ad(n): # L_thumb_2_05 / L_thumb2_05 / L_thumb_04 -> L_thumb2 / L_thumb1
    n=re.sub(r'\.\d+$','',n); n=re.sub(r'_0?\d+$','',n) if re.search(r'_\d{2,3}$',n) else n; m=re.match(r'([LR])_([a-z]+)_?(\d?)$',n)
    if not m: return None
    g=m.group(2); return f'{m.group(1)}_{g}'+(m.group(3) or '1' if g in('thumb','point','middle','ring','pink') else '')
def yukle(p): a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p); return [o for o in bpy.data.objects if o not in a]
def harita(arm): 
    r={}
    for b in arm.data.bones:
        q=ad(b.name)
        if q and q not in r: r[q]=b.name
    return r
def cerceve(arm,H): # dinlenme pozundan anatomik eksenler (dunya)
    W=arm.matrix_world; P={k:W@arm.data.bones[n].head_local for k,n in H.items()}; F={}
    for s in 'LR':
        r=(P[s+'_point1']-P[s+'_pink1']).normalized(); Z={'arm':'elbow','elbow':'wrist','wrist':'middle1','palm':'ring1'}
        for g in('thumb','point','middle','ring','pink'): Z.update({g+'1':g+'2',g+'2':g+'3'}); 
        for a in list(Z)+[g+'3' for g in('thumb','point','middle','ring','pink')]:
            if s+'_'+a not in P: continue
            d=(P[s+'_'+Z[a]]-P[s+'_'+a]) if a in Z else P[s+'_'+a]-P[s+'_'+a[:-1]+'2']; x=d.normalized(); y=(r-x*r.dot(x)).normalized(); F[s+'_'+a]=Matrix((x,y,x.cross(y))).transposed()
    return P,F
def nakil(uid,olcek=0):
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.fps=30; eski=yukle(f'{K}/kaynak/objaverse/glb/{uid}.glb'); N=int(max(a.frame_range[1] for a in bpy.data.actions)); S.frame_start=0; S.frame_end=N
    T=next(o for o in eski if o.type=='ARMATURE'); HT=harita(T); yeni=yukle(K+'/oyun/silah/ak.glb'); A=next(o for o in yeni if o.type=='ARMATURE'); kol=next(o for o in yeni if o.type=='MESH' and any(m.type=='ARMATURE' for m in o.modifiers)); HN=harita(A)
    S.frame_set(0); bpy.context.view_layer.update(); mw=A.matrix_world.copy(); kw=kol.matrix_world.copy(); A.parent=None; A.animation_data_clear(); A.matrix_world=mw; kol.parent=A; kol.matrix_world=kw
    for o in yeni:
        if o not in(A,kol): bpy.data.objects.remove(o)
    PT,FT=cerceve(T,HT); PN,FN=cerceve(A,HN); av=lambda P:sum((P[s+'_middle1']-P[s+'_wrist']).length for s in 'LR')/2; ol=olcek or av(PN)/av(PT); print('OLCEK',uid,round(ol,4),'avuc',round(av(PT),2),round(av(PN),2),'eksik',[k for k in HN if k not in HT])
    if abs(ol-1)>1e-4:
        for o in eski:
            if o.parent is None: o.matrix_world=Matrix.Scale(ol,4)@o.matrix_world
        bpy.context.view_layer.update(); PT,FT=cerceve(T,HT)
    r3=lambda M:M.to_quaternion().to_matrix(); RT={k:r3(T.matrix_world@T.data.bones[n].matrix_local) for k,n in HT.items()}; RN={k:r3(mw@A.data.bones[n].matrix_local) for k,n in HN.items()}
    C={k:RT[k].inverted()@FT[k]@FN[k].inverted()@RN[k] for k in HN if k in FT and k in FN}; sira=[b.name for b in A.data.bones]; ters={n:k for k,n in HN.items()}; mwi=mw.inverted(); sc=mw.to_scale()[0]
    for b in A.pose.bones: b.rotation_mode='QUATERNION'
    len_=lambda a,b:(PN[a]-PN[b]).length; son={}; hata=[]
    for f in range(N+1):
        S.frame_set(f); D={}; G={}
        for k,n in HT.items(): m=T.matrix_world@T.pose.bones[n].matrix; D[k]=(m.translation.copy(),r3(m))
        for k in C: G[k]=D[k][1]@C[k]
        for n in sira:
            b=A.data.bones[n]; k=ters.get(n); pb=A.pose.bones[n]; yer=(son[b.parent.name]@(b.parent.matrix_local.inverted()@b.matrix_local)) if b.parent else b.matrix_local.copy()
            if k in G:
                R=(mwi.to_quaternion()@G[k].to_quaternion()).to_matrix().to_4x4(); p=yer.translation.copy()
                if k[2:]=='arm':
                    s=k[:2]; ku=D[s+'middle1'][0]; bil=ku-(G[s+'wrist']@(RN[s+'wrist'].inverted()@(PN[s+'middle1']-PN[s+'wrist']))); dir_=lambda a,c:(G[s+a]@(RN[s+a].inverted()@(PN[s+c]-PN[s+a]))); om=bil-dir_('elbow','wrist')-dir_('arm','elbow'); p=mwi@om; hata.append((bil-D[s+'wrist'][0]).length)
                M=Matrix.Translation(p)@R
            else: M=yer
            son[n]=M; L=(b.matrix_local.inverted()@M) if not b.parent else ((son[b.parent.name]@(b.parent.matrix_local.inverted()@b.matrix_local)).inverted()@M); q=L.to_quaternion()
            if f and pb.rotation_quaternion.dot(q)<0: q=-q
            pb.location=L.translation; pb.rotation_quaternion=q
            if k: pb.keyframe_insert('rotation_quaternion',frame=f); (k[2:]=='arm') and pb.keyframe_insert('location',frame=f)
    print('BILEK kaymasi',round(max(hata),2)); 
    sil=[o for o in bpy.data.objects if o==T or (o.type=='MESH' and o!=kol and any(m.type=='ARMATURE' for m in o.modifiers)) or 'Ico' in o.name or (o.type=='EMPTY' and o.name.startswith('armMesh'))]
    for o in sil: bpy.data.objects.remove(o)
    A.name='Kollar_iskelet'; kol.name='Kollar'; return N,A,kol
def cikar(p):
    for n,i in enumerate([i for i in bpy.data.images if i.size[0]]): i.name=f'd{n}'
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=p,export_animations=True,export_animation_mode='ACTIVE_ACTIONS',export_force_sampling=True,export_frame_range=False,export_optimize_animation_size=True,export_image_format='AUTO',export_skins=True,export_def_bones=False); print('YAZILDI',p,os.path.getsize(p)//1024,'KB')
if __name__=='__main__': a=sys.argv[sys.argv.index('--')+1:]; nakil(a[0],float(a[2])); cikar(a[1])
