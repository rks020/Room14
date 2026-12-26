# hafif makineli ve karabina optigi: saydam cam + kendi kirmizi noktasi (cam merkezinde); hafif makinelinin optigi 1,3 kat genisler
import json,struct,zlib,math
K='/Users/kerem.sari/Desktop/apps/fear-oyun/'; G=K+'kaynak/objaverse/glb/'
def oku(p): b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; return json.loads(b[20:20+n]),bytearray(b[28+n:])
def yaz(p,j,d): d=bytes(d)+b'\0'*(-len(d)%4); j['buffers'][0]['byteLength']=len(d); s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4); open(p,'wb').write(b'glTF'+struct.pack('<II',2,28+len(s)+len(d))+struct.pack('<I4s',len(s),b'JSON')+s+struct.pack('<I4s',len(d),b'BIN\0')+d)
def png(f,N=512):
    s=bytearray()
    for y in range(N):
        s.append(0)
        for x in range(N): s+=bytes(max(0,min(255,round(v*255))) for v in f((x+.5)/N*2-1,(y+.5)/N*2-1))
    c=lambda t,b:struct.pack('>I',len(b))+t+b+struct.pack('>I',zlib.crc32(t+b)); return b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',N,N,8,6,0,0,0))+c(b'IDAT',zlib.compress(bytes(s),9))+c(b'IEND',b'')
yum=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def cam(x,y): r=math.hypot(x,y); n=1-yum(.022,.042,r); h=max(0,1-r/.11)**2*.45; k=yum(.80,1,r)*.30+.035+.03*yum(.2,1,(x+y)/1.4); t=max(n,h); return (.55*t+.10*(1-t),.02*t+.20*(1-t),.01*t+.22*(1-t),max(k,n,h))
def par(x,y): r=math.hypot(x,y); n=1-yum(.022,.042,r); h=max(0,1-r/.11)**2*.22; v=max(n,h); return (v,v*.03,v*.02,1)
A,B=png(cam),png(par)
def matris(j,i): # dugumun dunya donusumu (kare 0 degil, dinlenme: yalniz yerel olcek yonu icin gerekmiyor)
    return None
def ara(k,x): # kirik cizgi: k [(x,y)]
    if x<=k[0][0]: return k[0][1]
    for (a,c),(b,d) in zip(k,k[1:]):
        if x<=b: return c+(d-c)*(x-a)/(b-a)
    return x+k[-1][1]-k[-1][0]
def genislet(V,ad,cy): # nisan eksenine (0,cy) gore: delik acilir, halka incelir, tepe dugmesi ve alt govde kisilir; eksen yerinde kalir
    H=dict(smg=[(0,0),(1.1,2.02),(1.25,2.06),(1.7,2.24),(2.2,2.30),(2.6,2.55),(3.3,2.80)],karabina=[(0,0),(1.2,2.04),(1.35,2.08),(1.8,2.30),(2.2,2.38),(2.9,2.72)])[ad]; z0=min(v[2] for v in V); z1=max(v[2] for v in V); C=[]
    for x,y,z in V:
        dy=y-cy; R=math.hypot(x,dy); t=(z-z0)/(z1-z0)
        if ad=='smg' and dy>1.5 and abs(x)>.7 and R>1.9 and not(-2.42<z<-.38 and dy>2.2 and abs(x)<1.021 and dy>2.5): # govde ust koseleri: delige girmesin
            X=x*1.6; C.append((X,cy+max(dy,math.sqrt(max(0,(2.62+(dy-1.69)*.1)**2-X*X))),z)); continue
        if dy<-1.9 or R>3.4: # alt govde: daralir, alt yuzu raya oturur
            k=yum(1.9,2.8,-dy); n=ara(H,R) if R<2.6 else R; f=n/R; C.append((x*f*(1-.16*k),cy+dy*f,z)); continue
        n=ara(H,R); n+=((.10*t if R<1.45 else .04*t if R<1.75 else 0) if ad=='smg' else (.26*t if R<1.45 else .20*t if R<2.1 else 0)); f=n/R if R>1e-6 else 1; g=1.13 if ad=='karabina' and z>.05 and 1.72<R<2.1 and -.9<dy<1.6 and abs(x)>1 else 1; C.append((x*f*g,cy+dy*f,z)) # g: seyrek kopru yuzleri delige girmesin
    return C
def isle(ad,kay,mat,olc,cam_,opt,taban):
    j,d=oku(kay); m=next(x for x in j['materials'] if x['name']==mat)
    def ekle(b,n): d.extend(b'\0'*(-len(d)%4)); j['bufferViews'].append(dict(buffer=0,byteOffset=len(d),byteLength=len(b))); d.extend(b); j['images'].append(dict(bufferView=len(j['bufferViews'])-1,mimeType='image/png',name=n)); j['textures'].append(dict(sampler=0,source=len(j['images'])-1)); return len(j['textures'])-1
    t1,t2=ekle(A,'mercek'),ekle(B,'mercek_nokta'); i=j['materials'].index(m); j['materials'][i]=dict(name=mat,alphaMode='BLEND',doubleSided=True,emissiveFactor=[1,1,1],emissiveTexture=dict(index=t2),extensions=dict(KHR_materials_emissive_strength=dict(emissiveStrength=1.5)),pbrMetallicRoughness=dict(baseColorTexture=dict(index=t1),metallicFactor=0,roughnessFactor=.12)); j['extensionsUsed']=sorted(set(j.get('extensionsUsed',[]))|{'KHR_materials_emissive_strength'})
    def acc(k): a=j['accessors'][k]; v=j['bufferViews'][a['bufferView']]; n=dict(VEC2=2,VEC3=3)[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',4*n); return a,n,o,st
    def al(k): a,n,o,st=acc(k); return [struct.unpack_from('<%df'%n,d,o+q*st) for q in range(a['count'])]
    def koy(k,V):
        a,n,o,st=acc(k)
        for q,v in enumerate(V): struct.pack_into('<%df'%n,d,o+q*st,*v)
        if 'min' in a: a['min']=[min(v[c] for v in V) for c in range(n)]; a['max']=[max(v[c] for v in V) for c in range(n)]; a['min']=[struct.unpack('<f',struct.pack('<f',x))[0] for x in a['min']]; a['max']=[struct.unpack('<f',struct.pack('<f',x))[0] for x in a['max']]
    mesh=lambda n:next(j['meshes'][x['mesh']]['primitives'][0]['attributes'] for x in j['nodes'] if x['name']==n)
    c=mesh(cam_); s=mesh(opt); P=al(c['POSITION']); print(ad,'cam',[[round(f(v[q] for v in P),3) for q in range(3)] for f in(min,max)],'optik',[[round(f(v[q] for v in al(s['POSITION'])),3) for q in range(3)] for f in(min,max)])
    if olc!=1:
        T=al(s['POSITION']); p=(0,min(v[1] for v in T),0); koy(s['POSITION'],[tuple(p[a]+(v[a]-p[a])*olc for a in range(3)) for v in T])
        koy(c['POSITION'],[tuple(v[a]*olc+(0,.906,-.25)[a] for a in range(3)) for v in P]) # cam kendi dugumunde: merkez 3,02 yukarida, .82 arkada
        P=al(c['POSITION'])
    dy=dict(smg=2.1672110557556152,karabina=3.576000690460205)[ad]; my=(min(v[1] for v in P)+max(v[1] for v in P))/2; koy(s['POSITION'],genislet(al(s['POSITION']),ad,my+dy)); f=2.09/((max(v[0] for v in P)-min(v[0] for v in P))/2); koy(c['POSITION'],[(v[0]*f,my+(v[1]-my)*f,v[2]) for v in P]); P=al(c['POSITION'])
    lo=[min(v[q] for v in P) for q in range(3)]; hi=[max(v[q] for v in P) for q in range(3)]; e=min(range(3),key=lambda q:hi[q]-lo[q]); u,w=[q for q in range(3) if q!=e]; koy(c['TEXCOORD_0'],[(.5+(v[u]-(lo[u]+hi[u])/2)/(hi[u]-lo[u]),.5+(v[w]-(lo[w]+hi[w])/2)/(hi[w]-lo[w])) for v in P]); yaz(K+f'oyun/silah/{ad}.glb',j,d)
import sys
isle('smg',G+'e77e2cd8.glb','lens2',1.3,'lens_lens2_0','scope_smg9_0',(1,-1)); isle('karabina',G+'62977bb4.glb','lens',1,'lens_lens_0','scope_carbine_0',(2,-1))
