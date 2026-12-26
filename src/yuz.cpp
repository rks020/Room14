#include "yuz.h"
#include <godot_cpp/classes/file_access.hpp>
#include <godot_cpp/classes/json.hpp>
#include <godot_cpp/classes/packed_scene.hpp>
#include <godot_cpp/classes/skin.hpp>
#include <godot_cpp/classes/resource_loader.hpp>
using namespace godot;
namespace{ struct Fark{ int k; Vector3 p; Quaternion q; }; struct Kemik{ int b; };
  static const char *const AD[Yuz::N]={"goz_kirp","goz_kis","bak_sol","bak_sag","bak_yukari","bak_asagi","cene_ac","kas_cat","kas_kaldir","aci","bagir","korku","dis_sik","gevsek"};
  std::vector<Fark> fark[Yuz::N]; std::vector<std::string> kemAd; std::map<int,std::vector<std::string>> liste; std::map<std::string,std::vector<float>> zarflar; std::map<std::string,int> sonKul; int sayac=0; bool hazir=false;
  std::vector<Vector3> tp; std::vector<Quaternion> tq; /* gecici toplam, her karede yeniden ayrilmaz */ }
static Dictionary oku(const char *y){ if(!FileAccess::file_exists(y)) return Dictionary(); Variant v=JSON::parse_string(FileAccess::get_file_as_string(y)); return v.get_type()==Variant::DICTIONARY?Dictionary(v):Dictionary(); }
static String yol(const std::string &a){ return String("res://karakter/")+a.c_str()+".glb"; }
void Yuz::yukle_(){ if(hazir) return; hazir=true; Dictionary J=oku("res://karakter/mimik.json"),Y=oku("res://karakter/yuzler.json"),A=oku("res://ses/agiz.json");
  for(int m=0;m<N;m++){ if(!J.has(AD[m])){ if(!J.is_empty()) UtilityFunctions::printerr("MIMIK yok ",AD[m]); continue; } Dictionary d=J[AD[m]]; Array k=d.keys(); for(int i=0;i<k.size();i++){ std::string n=String(k[i]).utf8().get_data(); Array v=d[k[i]]; if(v.size()<7) continue; int b=-1; for(int j=0;j<(int)kemAd.size();j++) if(kemAd[j]==n) b=j; if(b<0){ b=(int)kemAd.size(); kemAd.push_back(n); } fark[m].push_back({b,Vector3(v[0],v[1],v[2]),Quaternion(v[3],v[4],v[5],v[6]).normalized()}); } }
  tp.resize(kemAd.size()); tq.resize(kemAd.size()); Dictionary g=Y.get("govde",Dictionary()); Array k=g.keys(); for(int i=0;i<k.size();i++){ int no=String(k[i]).get_slice("_",1).to_int(); Array l=g[k[i]]; for(int j=0;j<l.size();j++){ std::string n=String(l[j]).utf8().get_data(); if(n.empty()||ResourceLoader::get_singleton()->exists(yol(n))) liste[no].push_back(n); } }
  k=A.keys(); for(int i=0;i<k.size();i++){ Array v=A[k[i]]; auto &z=zarflar[String(k[i]).utf8().get_data()]; for(int j=0;j<v.size();j++) z.push_back((float)v[j]/99.f); }
  UtilityFunctions::print("YUZ govde ",(int)liste.size()," mimik kemigi ",(int)kemAd.size()," konusma ",(int)zarflar.size()); }
void Yuz::temizle(){ sonKul.clear(); sayac=0; }
int Yuz::sayi(int m){ auto i=liste.find(m); return i==liste.end()?1:std::max<int>(1,(int)i->second.size()); }
static std::string anahtar(int m,int y){ auto i=liste.find(m); if(i==liste.end()||y<0||y>=(int)i->second.size()||i->second[y].empty()) return "govde"+std::to_string(m); return i->second[y]; }
String Yuz::ad(int m,int y){ return anahtar(m,y).c_str(); }
int Yuz::kimlik(int m,int y){ std::string a=anahtar(m,y); if(a[0]=='g') return m; const bool h=a[4]=='m'||a[4]=='k'; int n=std::atoi(a.c_str()+(h?5:4)); return (a[4]=='m'?200:a[4]=='k'?300:100)+n; }
int Yuz::sira(int m,const std::string &a){ auto &l=liste[m]; if(l.empty()) l.push_back(""); for(int i=0;i<(int)l.size();i++) if(l[i]==a) return i; l.push_back(a); return (int)l.size()-1; }
void Yuz::birak(const std::vector<std::string> &kal){ int n=0; for(auto i=Depo::k.begin();i!=Depo::k.end();){ const std::string &a=i->first; std::string y; if(a.rfind("yuz/",0)==0) y=a.substr(a.rfind('/')+1); else if(a.rfind("res://karakter/yuz_",0)==0) y=a.substr(15,a.size()-19); if(!y.empty()&&std::find(kal.begin(),kal.end(),y)==kal.end()){ i=Depo::k.erase(i); n++; } else ++i; } if(n) UtilityFunctions::print("YUZ bellekten atilan ",n); }
bool Yuz::bosVar(int m,const std::vector<int> &d){ for(int i=0;i<sayi(m);i++) if(std::find(d.begin(),d.end(),kimlik(m,i))==d.end()) return true; return false; }
int Yuz::sec(int m,const std::vector<int> &d){ int n=sayi(m),en=0; float ep=1e9f; for(int i=0;i<n;i++){ float p=(float)std::count(d.begin(),d.end(),kimlik(m,i))*1000; auto s=sonKul.find(anahtar(m,i)); if(s!=sonKul.end()) p+=std::max(0.f,30.f-(sayac-s->second))*2; p+=rasgele(0,20); if(n>1&&kimlik(m,i)==m) p+=m==2?45:20; /* govdenin ozgun yuzu seyrek */ if(p<ep){ ep=p; en=i; } } sonKul[anahtar(m,en)]=++sayac; return en; }
bool Yuz::tak(MeshInstance3D *m,int model,int yuz){ if(!m||m->get_mesh().is_null()) return false; std::string a=anahtar(model,yuz); if(a[0]=='g') return true; Ref<Resource> &r=Depo::k["yuz/"+std::to_string(model)+"/"+a]; Ref<ArrayMesh> z=r; if(z.is_null()){ Ref<PackedScene> s=yukle<PackedScene>(yol(a)); if(s.is_null()) return false; Node *n=s->instantiate(); MeshInstance3D *q=tara<MeshInstance3D>(n); Ref<ArrayMesh> g=m->get_mesh(),f=q?Ref<ArrayMesh>(q->get_mesh()):Ref<ArrayMesh>(); String e; Ref<Skin> s0=m->get_skin(),s1=q?q->get_skin():Ref<Skin>(); if(g.is_null()||f.is_null()||s0.is_null()||s1.is_null()) e="ag yok"; else if(s1->get_bind_count()<s0->get_bind_count()) e="kemik sayisi farkli"; else for(int i=0;i<s0->get_bind_count();i++) if(s0->get_bind_name(i)!=s1->get_bind_name(i)) e="kemik sirasi farkli";
    if(e.is_empty()&&s1->get_bind_count()>s0->get_bind_count()){ // agirliksiz noktalar disa aktarimda ek "neutral_bone"a baglanir: basa baglanir
      int kb=-1,nb=s0->get_bind_count(); for(int i=0;i<nb;i++) if(String(s0->get_bind_name(i)).ends_with("Head")) kb=i; Array a_=f->surface_get_arrays(0); PackedInt32Array b=a_[Mesh::ARRAY_BONES]; int say=0; for(int i=0;i<b.size();i++) if(b[i]>=nb){ b.set(i,std::max(0,kb)); say++; } if(say){ a_[Mesh::ARRAY_BONES]=b; Ref<ArrayMesh> f2; f2.instantiate(); f2->add_surface_from_arrays(Mesh::PRIMITIVE_TRIANGLES,a_,Array(),Dictionary(),f->surface_get_format(0)&Mesh::ARRAY_FLAG_USE_8_BONE_WEIGHTS); f2->surface_set_material(0,f->surface_get_material(0)); f=f2; } if(say) UtilityFunctions::print("YUZ ",a.c_str()," basa baglanan nokta ",say); }
    int y=-1; if(e.is_empty()) for(int i=0;i<g->get_surface_count();i++) if(g->surface_get_material(i).is_valid()&&String(g->surface_get_material(i)->get_name())=="face") y=i; if(e.is_empty()&&y<0) e="face yuzeyi yok";
    if(e.is_empty()){ Array l=((Array)g->get("_surfaces")).duplicate(),l1=f->get("_surfaces"); if(l.size()!=g->get_surface_count()||l1.is_empty()) e="yuzey okunamadi"; else { Dictionary d=((Dictionary)l1[0]).duplicate(); d["name"]="face"; Ref<Material> mt=f->surface_get_material(0); if(mt.is_valid()) mt->set_name("face"); l[y]=d; z.instantiate(); z->set("_surfaces",l); if(z->get_surface_count()!=g->get_surface_count()){ e="birlesmedi"; z.unref(); } } }
    n->queue_free(); if(!e.is_empty()){ UtilityFunctions::printerr("YUZ ",a.c_str()," govde ",model," kullanilmadi: ",e); return false; } r=z; }
  m->set_mesh(z); return true; }
float Yuz::zarf(const std::string &k,float t,bool &bitti){ auto i=zarflar.find(k); bitti=true; if(i==zarflar.end()||i->second.empty()) return 0; float u=t*30; int j=(int)u; if(j+1>=(int)i->second.size()) return 0; bitti=false; float f=u-j; return i->second[j]*(1-f)+i->second[j+1]*f; }
void Yuz::kur(Skeleton3D *s){ yukle_(); isk=s; bas=s->find_bone("Bip01 Head"); if(bas>=0) basR=s->get_bone_global_rest(bas).basis.orthonormalized(); kirT=rasgele(.3f,4); nab=rasgele(0,9); }
// Uzaklik basamaklari: 9 m'ye kadar her kare, 20 m'ye kadar uc karede bir, otesi kapali (son bir kez dinlenmeye doner)
void Yuz::adim(float dt,const Girdi &g,float uzak){ if(!isk||kemAd.empty()) return; if(uzak>20){ if(acik){ for(float &x:w) x=0; uygula(); acik=false; } soz.clear(); return; } birik+=dt; bool az=uzak>9&&(++kare%3); if(az) { uygula(); return; } dt=birik; birik=0; acik=true; nab+=dt; float h[N]={0};
  aciT=std::max(0.f,aciT-dt); bagT=std::max(0.f,bagT-dt); atT=g.ates?.22f:std::max(0.f,atT-dt);
  if(g.olu){ float k=Math::clamp(g.oluT/1.3f,0.f,1.f); h[GEVSEK]=k; h[KIRP]=.42f; h[ACI]=(1-k)*.8f; h[ASAGI]=.25f*k; }
  else { // bakis: gordugune ya da bildigi yere; bosken goz gezdirir
    gozT-=dt; if(g.bakVar&&bas>=0){ Transform3D B=isk->get_bone_global_pose(bas); Vector3 y=(B.basis.orthonormalized()*basR.transposed()).xform_inv(g.bak-B.origin-Vector3(0,.09f,0)).normalized(); if(gozT<0){ gozT=rasgele(.25f,1.1f); gozH=Vector2(rasgele(-.05f,.05f),rasgele(-.04f,.04f)); } Vector2 q(std::atan2(y.x,y.z),std::asin(Math::clamp((float)y.y,-1.f,1.f))); goz+=(q+gozH-goz)*(1-std::exp(-dt*22)); } else { if(gozT<0){ gozT=rasgele(.5f,2.4f); gozH=Vector2(rasgele(-.20f,.20f),rasgele(-.10f,.06f)); } goz+=(gozH-goz)*(1-std::exp(-dt*26)); }
    h[SOL]=Math::clamp((float)goz.x/.21f,0.f,1.f); h[SAG]=Math::clamp((float)-goz.x/.21f,0.f,1.f); h[YUKARI]=Math::clamp((float)goz.y/.28f,0.f,1.f); h[ASAGI]=Math::clamp((float)-goz.y/.31f,0.f,1.f);
    if(g.dikkat){ h[CAT]=.35f; h[KIS]=.15f; } if(g.nisan){ h[CAT]=.75f; h[KIS]=.45f; } if(atT>0){ h[DIS]=.55f; h[KIS]=.65f; h[CAT]=.9f; } if(g.baski>.25f){ float k=std::min(1.f,(g.baski-.25f)*1.4f); h[KORKU]=k*.8f; h[CAT]*=1-k; h[DIS]*=1-k; }
    if(g.sersem) h[ACI]=.75f; if(g.yarali){ h[ACI]=.62f+.25f*std::sin(nab*1.7f)*std::sin(nab*.61f); h[CENE]=.18f+.12f*std::sin(nab*2.3f); h[CAT]=h[DIS]=h[KIS]=0; } if(aciT>0){ float k=std::min(1.f,aciT*4); h[ACI]=std::max(h[ACI],k); h[KORKU]*=1-k; h[CAT]*=1-k; } if(g.kor){ h[KIS]=1; h[ACI]=std::max(h[ACI],.45f); }
    // agiz: kaydin ses zarfi; bagirma yuksek sesle birlikte
    if(!soz.empty()){ bool son; float z=zarf(soz,sozT,son); sozT+=dt; if(son) soz.clear(); else { h[CENE]=std::max(h[CENE],z*.75f); h[BAGIR]=z*z*.45f; h[DIS]*=.2f; } } if(bagT>0) h[BAGIR]=std::max(h[BAGIR],.8f*std::min(1.f,bagT*5)); if(h[ACI]>.5f) h[BAGIR]*=.7f; h[CENE]*=1-h[BAGIR]*.6f;
    // goz kirpma: kapanma hizli, acilma yavas
    if((kirT-=dt)<=0){ if(kir<=0) kir=.24f; kirT=cift?rasgele(.18f,.26f):rasgele(3,6)*(g.nisan?1.4f:1); cift=!cift&&rasgele(0,1)<.18f; } if(kir>0){ kir-=dt; float u=.24f-kir; h[KIRP]=std::max(h[KIRP],u<.07f?u/.07f:u<.10f?1.f:std::max(0.f,1-(u-.10f)/.14f)); h[KIS]*=1-h[KIRP]; }
    if(g.kor) h[KIRP]=.95f; }
  if(zorla>=0){ for(float &x:h) x=0; if(zorla<N) h[zorla]=1; }
  static const float HZ[N]={60,9,60,60,60,60,24,7,8,13,18,6,14,5}; for(int i=0;i<N;i++) w[i]+=(h[i]-w[i])*(1-std::exp(-dt*HZ[i])); uygula(); }
void Yuz::uygula(){ const int n=(int)kemAd.size(); for(int i=0;i<n;i++){ tp[i]=Vector3(); tq[i]=Quaternion(); } for(int m=0;m<N;m++) if(w[m]>.004f) for(auto &f:fark[m]){ tp[f.k]+=f.p*w[m]; tq[f.k]=tq[f.k]*Quaternion().slerp(f.q,std::min(1.f,w[m])); }
  static std::vector<Kemik> K; if(K.empty()) for(auto &a:kemAd){ int b=isk->find_bone(a.c_str()); K.push_back({b}); } // kemik sirasi butun govdelerde ayni (modelSec denetler)
  for(int i=0;i<n;i++){ int b=K[i].b; if(b<0) continue; Transform3D r=isk->get_bone_rest(b); isk->set_bone_pose_position(b,r.origin+tp[i]); isk->set_bone_pose_rotation(b,r.basis.get_rotation_quaternion()*tq[i]); } }
