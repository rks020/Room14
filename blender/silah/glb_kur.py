# tabanca_agir: kol dokulari ortak eldivenle degisir; cift_namlu ve tufek_uclu ayni kolu zaten tasiyor
import json,struct,shutil
K='/Users/kerem.sari/Desktop/apps/fear-oyun/'; G=K+'kaynak/objaverse/glb/'
def oku(p): b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; return json.loads(b[20:20+n]),bytearray(b[28+n:])
def yaz(p,j,d): j['buffers'][0]['byteLength']=len(d); s=json.dumps(j,separators=(',',':')).encode(); s+=b' '*(-len(s)%4); d=bytes(d)+b'\0'*(-len(d)%4); open(p,'wb').write(b'glTF'+struct.pack('<II',2,28+len(s)+len(d))+struct.pack('<I4s',len(s),b'JSON')+s+struct.pack('<I4s',len(d),b'BIN\0')+d)
def kolres(j): m=next(m for m in j['materials'] if m['name']=='arms'); p=m['pbrMetallicRoughness']; t=lambda q:j['textures'][q['index']]['source']; return dict(r=t(p['baseColorTexture']),o=t(p['metallicRoughnessTexture']),n=t(m['normalTexture']))
j,d=oku(G+'b7c78c53.glb'); k,e=oku(K+'oyun/silah/ak.glb'); a,b=kolres(j),kolres(k); print(a,b)
yeni=bytearray(); esle={a[q]:b[q] for q in a}; bv=j['bufferViews']; eski={j['images'][i]['bufferView']:i for i in esle}; out=bytearray()
for n,v in enumerate(bv): # tampon bastan dizilir: eski kol resimleri atilir
    if n in eski: w=k['bufferViews'][k['images'][esle[eski[n]]]['bufferView']]; x=e[w.get('byteOffset',0):w.get('byteOffset',0)+w['byteLength']]; j['images'][eski[n]]['mimeType']=k['images'][esle[eski[n]]]['mimeType']
    else: x=d[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
    out+=b'\0'*(-len(out)%4); v['byteOffset']=len(out); v['byteLength']=len(x); out+=x
yaz(K+'oyun/silah/tabanca_agir.glb',j,out); shutil.copy(G+'806f8327.glb',K+'oyun/silah/cift_namlu.glb'); shutil.copy(G+'ea3dad74.glb',K+'oyun/silah/tufek_uclu.glb')
