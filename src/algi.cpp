// Dusman algisi ve takim isleri. Kural: asker oyuncunun yerini ancak gorurse bilir; ses ve telsiz yalniz yaklasik yer verir.
#include "dusman.h"
#include "oyuncu.h"
#include "efekt.h"
#include "denge.h"
#include "kapi.h"
#include <godot_cpp/classes/navigation_server3d.hpp>
#include <godot_cpp/classes/world3d.hpp>
#include <godot_cpp/classes/physics_direct_space_state3d.hpp>
#include <godot_cpp/classes/physics_ray_query_parameters3d.hpp>
std::vector<Dusman::Haber> Dusman::haberler; std::vector<Dusman::Soz> Dusman::sozler; float Dusman::sozT=9; int Dusman::sonSay=0; float Dusman::kusAra=0;
static Vector3 sapma(float h){ float a=rasgele(0,float(Math::PI)*2),r=h*std::sqrt(rasgele(0,1)); return Vector3(std::sin(a)*r,0,std::cos(a)*r); }
static Dusman *bulKim(uint64_t id){ for(auto z:Dusman::hepsi) if(z->get_instance_id()==id) return z->savasan()?z:nullptr; return nullptr; }
float Dusman::elitCani(){ return Denge::d.elitCan; }
void Dusman::sifirla(){ haberler.clear(); sozler.clear(); engeller.clear(); engeller.reserve(16); haberler.reserve(32); sozler.reserve(8); sozT=9; sonSay=0; kusAra=0; }

// --- algi
std::vector<Dusman::Engel> Dusman::engeller;
bool Dusman::engelli(Vector3 a,Vector3 b){ Vector3 u=b-a; float l2=u.length_squared(); for(auto &e:engeller){ float k=l2>1e-6f?Math::clamp((float)((e.p-a).dot(u)/l2),0.f,1.f):0.f; if((a+u*k).distance_to(e.p)<e.r) return true; } return false; }
float Dusman::sisIci(Vector3 p){ float k=0; for(auto &e:engeller) if(e.id) k=std::max(k,Math::clamp((1-(float)p.distance_to(e.p)/e.r)*2.2f,0.f,1.f)); return k; }
bool Dusman::oyuncuyuGorur(Vector3 goz){ if(korSure>0||!oyuncu||oyuncu->oldu) return false; Vector3 h=oyuncu->goz(); return (!engelli(goz,h)||goz.distance_to(h)<Denge::d.sisYakin)&&gorur(goz,h); }
void Dusman::uyan(){ if(kukla||uyanik||!savasan()||bolge>aktif) return; uyanik=true; if(oyuncu&&bilT>20){ bilY=oyuncu->get_global_position()+sapma(Denge::d.haberHata); bilH=Denge::d.haberHata; bilT=.2f; bilK=SOZ; } /* cagrilan takviye: yer kabaca soylenmistir */ if(!donuk) siperSec(false); }
void Dusman::duy(Vector3 p,float hata,int kaynak,bool sert){ if(kukla||!savasan()||bolge>aktif||(uyanik&&goruyor)) return; if(uyanik&&bilT<.8f&&bilH<=hata) return; // elindeki bilgi daha taze ve kesin
  bilY=p+(hata>0?sapma(hata):Vector3()); bilY.y=p.y; bilT=0; bilH=hata; bilK=kaynak; gezV=false; if(donuk){ uyanik=true; return; }
  if(!uyanik){ if(kaynak==GOZ){ ilkSoz=true; habT=0; } if(sert||cesit){ uyan(); return; } uyanik=true; soyle(this,"ara2",3); /* hafif ses: catismaya degil bakmaya gider */ }
  else if(!(d==ARA||(d==GIT&&arar))||cesit) return; git(bilY,true); arar=true; nisanliGit=true; }
void Dusman::ses(Vector3 p,float menzil,bool yuksek){ if(donuk) return; for(size_t i=0;i<hepsi.size();i++){ Dusman *z=hepsi[i]; if(!z->savasan()||z->korSure>0||z->bolge>aktif||(z->uyanik&&(z->goruyor||z->bilT<.3f))) continue; Vector3 b=z->get_global_position(); float m=b.distance_to(p); if(m>=menzil) continue;
    bool kapali=!z->get_world_3d()->get_direct_space_state()->intersect_ray(PhysicsRayQueryParameters3D::create(b+Vector3(0,1.5f,0),p+Vector3(0,1.2f,0),K_DUNYA|K_KAPI)).is_empty(); if(kapali&&m>=menzil*(yuksek?Denge::d.engelYuksek:Denge::d.engelAlcak)) continue; z->duy(p,.4f+m*Denge::d.sesHata+(kapali?1.f:0.f),SES,yuksek); } }
void Dusman::haberAdim(float dt){ habT-=dt; if(!goruyor||habT>0||oyuncu->oldu) return; Vector3 b=get_global_position(); auto gerek=[&](Dusman *z){ return z!=this&&z->savasan()&&!z->kukla&&z->bolge<=aktif&&!z->goruyor&&(!z->uyanik||z->bilT>1.5f)&&z->get_global_position().distance_to(b)<Denge::d.haberMenzil; };
  bool var=ilkSoz; for(auto z:hepsi) var=var||gerek(z); if(!var){ habT=.4f; return; } if(!konus("gordu",3,b,2.2f,ilkSoz&&sozT>1.8f)){ habT=.25f; return; } // soz cikmadan haber gitmez
  ilkSoz=false; habT=Denge::d.haberAra*rasgele(.8f,1.2f); Vector3 o=oyuncu->get_global_position(); for(auto z:hepsi) if(gerek(z)) haberler.push_back({z->get_instance_id(),Denge::d.haberGecikme*rasgele(.8f,1.35f),o}); }

// --- telsiz. Eldeki kayitlar: ara0 "No visual", ara1 "Where did he go?", ara2 "Sweep the area", gordu1 "I see him"
bool Dusman::soyle(Dusman *z,const char *ad,float bekle,bool zorla){ if(konusT>0&&!zorla) return false; konusT=bekle; sozT=0; Vector3 p=z->get_global_position(); std::string y=std::string("telsiz/")+ad; if(z->kadin) y.insert(y.size()-1,"_k"); Efekt::i->cal(y,p,3,z->sesPerde*rasgele(.99f,1.01f),9); z->yuz.konus(Efekt::i->calinan); z->sesDenet();
  if(std::string_view(ad)=="ara1"){ Dusman *y=nullptr; float en=18; for(auto k:hepsi) if(k!=z&&k->savasan()&&k->uyanik&&!k->cesit){ float m=k->get_global_position().distance_to(p); if(m<en){ en=m; y=k; } } if(y) sozler.push_back({y->get_instance_id(),1.24f+rasgele(.25f,.6f),"ara0",true}); } return true; }

// --- takim
int Dusman::atesSiniri(){ return Denge::d.atesSinir+(guc>Denge::d.sinirGuc1)+(guc>Denge::d.sinirGuc2); }
int Dusman::atesEden(const Dusman *haric){ int n=0; for(auto z:hepsi) n+=z!=haric&&z->savasan()&&z->uyanik&&!z->cesit&&z->atSon<.6f; return n; }
int Dusman::kusatSay(){ int n=0; for(auto z:hepsi) n+=z->savasan()&&z->kusatan; return n; }
void Dusman::kusatBirak(){ if(!kusatan) return; kusatan=false; if(Dusman *e=bulKim(kusEs)) e->bastiran=false; kusEs=0; }
// Kusatan, bildigi oyuncu yerine uzak olan kapidan dolanir. Hedef siper gecisin ote yanindaysa git()'in kurdugu yol o kapidan gecen yolla degisir
std::vector<Dusman::Gecit> Dusman::gecitler;
void Dusman::kapiSec(){ if(Denge::d.kusatDolan<=0||d!=GIT||yol.size()<2) return; const Vector3 b=get_global_position(),o=tehdit(); for(auto &g:gecitler){ if((b.z-g.z)*(siperP.z-g.z)>=0||Math::abs(b.z-g.z)<.7f) continue; int u=Vector2(g.x[0]-o.x,g.z-o.z).length()>Vector2(g.x[1]-o.x,g.z-o.z).length()?0:1;
    bool kilit=false; for(auto k:Kapi::hepsi) if(k->kilitli&&Math::abs(k->merkez.z-g.z)<.3f&&Math::abs(k->merkez.x-g.x[u])<1.1f) kilit=true; if(kilit) return;
    const float yn=b.z>g.z?1.f:-1.f; auto *n=NavigationServer3D::get_singleton(); RID h=get_world_3d()->get_navigation_map(); PackedVector3Array y1=n->map_get_path(h,b,Vector3(g.x[u],0,g.z+yn*.5f),true),y2=n->map_get_path(h,Vector3(g.x[u],0,g.z-yn*.5f),siperP,true); if(y1.size()<1||y2.size()<1||y2[y2.size()-1].distance_to(siperP)>.6f||y1[y1.size()-1].distance_to(y2[0])>1.4f) return;
    y1.append_array(y2); auto uz=[](const PackedVector3Array &y){ float l=0; for(int i=1;i<y.size();i++) l+=y[i].distance_to(y[i-1]); return l; }; if(uz(y1)>uz(yol)+Denge::d.kusatDolan) return; yol=y1; yolN=1; return; } }
bool Dusman::kusatDene(){ if(cesit||donuk||kusatan||bastiran||yalniz||kusAra>0||bilT>6||dolT>=0) return false; int n=0; for(auto z:hepsi) n+=z->savasan()&&z->uyanik&&!z->cesit; if(n<2||kusatSay()>=(n>=5?2:1)) return false;
  Dusman *es=nullptr; float en=1e9f; for(auto z:hepsi){ if(z==this||!z->savasan()||!z->uyanik||z->cesit||z->kusatan||z->bastiran||z->yalniz||z->dolT>=0||!z->siperVar||!(z->d==SIPER||z->d==ATES)||z->bilT>6) continue; float p=z->bilT+(z->rol==0?0:3)+(z->sarjor<8?4:0); if(p<en){ en=p; es=z; } } if(!es) return false; // bastiracak kimse yoksa sarilmaz
  Vector3 b=get_global_position(),o=tehdit(); siperSec(true); kusAra=Denge::d.kusatAra; Vector3 x=b-o,y=siperP-o; x.y=y.y=0; if(!siperVar||d!=GIT||x.length()<.5f||y.length()<.5f||x.angle_to(y)<Math::deg_to_rad(Denge::d.kusatAci)) return true; // yandan gecis yok: siradan yer degistirme, soz soylenmez
  kapiSec(); sayac[6]++; kusatan=true; kusT=0; kusEs=es->get_instance_id(); es->bastiran=true; es->basT=0; Vector3 f=o-b,g=siperP-b; bool sag=(-f.z*g.x+f.x*g.z)>0; soyle(this,rasgele(0,1)<.35f?"kusat2":sag?"kusat0":"kusat1",2.4f,sozT>1.5f); return true; }
void Dusman::takimAdim(float dt){ for(size_t i=0;i<engeller.size();){ if((engeller[i].kalan-=dt)>0) i++; else engeller.erase(engeller.begin()+i); } if(donuk) return; sozT+=dt; kusAra-=dt;
  for(size_t i=0;i<haberler.size();){ if((haberler[i].t-=dt)>0){ i++; continue; } Haber h=haberler[i]; haberler.erase(haberler.begin()+i); if(Dusman *z=bulKim(h.kim)) if(z->korSure<=0) z->duy(h.p,Denge::d.haberHata,SOZ); }
  for(size_t i=0;i<sozler.size();){ if((sozler[i].t-=dt)>0){ i++; continue; } Soz s=sozler[i]; sozler.erase(sozler.begin()+i); Dusman *z=bulKim(s.kim); if(!z||z->kukla) continue; if(z->goruyor&&s.gormeden){ z->ilkSoz=true; z->habT=0; } /* goruyorsa haberi de verir */ else soyle(z,s.ad,2.2f,true); }
  int n=0; Dusman *son=nullptr; for(size_t i=0;i<hepsi.size();i++){ Dusman *z=hepsi[i]; if(!z->savasan()){ if(z->kusatan) z->kusatBirak(); continue; } if(z->bolge<=aktif&&!z->kukla){ n++; son=z; }
    if(z->kusatan&&((z->kusT+=dt)>Denge::d.kusatSure||z->d!=GIT||!bulKim(z->kusEs))) z->kusatBirak(); if(z->bastiran&&(z->basT+=dt)>Denge::d.bastirSure) z->bastiran=false; }
  if(n!=1&&n>0) for(auto z:hepsi) z->yalniz=false; // takviye geldi
  if(n==1&&son){ if(sonSay>1&&son->uyanik&&!son->cesit&&!son->yalBit&&!son->yalniz){ son->yalniz=true; son->yalT=0; son->hucum=false; if(son->d==SIPER||son->d==ATES||son->d==GIT||son->d==ARA) son->siperSec(false); } if(son->yalniz&&(son->yalT+=dt)>Denge::d.yalnizSure){ son->yalniz=false; son->yalBit=true; } /* sure dolunca yeniden savasir */ } sonSay=n; }
