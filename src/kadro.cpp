#include "kadro.h"
#include "yuz.h"
#include "dusman.h"
#include "denge.h"
#include <random>
#include <set>
#include <godot_cpp/classes/file_access.hpp>
#include <godot_cpp/classes/json.hpp>
#include <godot_cpp/classes/resource_loader.hpp>
using namespace godot;
std::vector<Kisi> Kadro::liste; bool Kadro::gercek=false; int Kadro::tohum=1,Kadro::tekrar=0,Kadro::sesHata=0;
namespace{ std::vector<int> sira[2]; /* 0 erkek, 1 kadin: bu katin sirasi */ std::set<int> kul; std::vector<int64_t> son; int64_t say=0; int verE=0,verK=0;
  std::string yz(const Variant &v){ return v.get_type()==Variant::STRING?std::string(String(v).utf8().get_data()):std::string(); }
  Color rk(const Variant &v,Color y){ if(v.get_type()!=Variant::ARRAY) return y; Array a=v; return a.size()<3?y:Color(a[0],a[1],a[2]); }
  int govdeNo(const std::string &g){ if(g=="operator") return 0; size_t i=g.find('_'); if(i==std::string::npos) return -1; bool k=g[i+1]=='k'; int n=std::atoi(g.c_str()+i+1+(k?1:0)); return k?3+n:n; }
  bool dosya(const std::string &a){ return ResourceLoader::get_singleton()->exists(String("res://karakter/")+a.c_str()+".glb"); } }
void Kadro::yukle_(){ if(!liste.empty()) return; Dictionary Y; { const char *y="res://karakter/yuzler.json"; if(FileAccess::file_exists(y)){ Variant v=JSON::parse_string(FileAccess::get_file_as_string(y)); if(v.get_type()==Variant::DICTIONARY) Y=v; } }
  Array a=Y.get("kisi",Array()); for(int i=0;i<a.size();i++){ if(a[i].get_type()!=Variant::DICTIONARY) continue; Dictionary d=a[i]; Kisi k; k.ad=yz(d.get("ad","")); k.govde=govdeNo(yz(d.get("govde",""))); k.yuz=yz(d.get("yuz","")); k.kadin=yz(d.get("cinsiyet",""))=="kadin"; k.boy=Math::clamp((float)(double)d.get("boy",1.0),.9f,1.1f); k.en=Math::clamp((float)(double)d.get("en",1.0),.9f,1.1f); { Variant t=d.get("ton",Variant()); if(t.get_type()==Variant::DICTIONARY){ Dictionary q=t; static const char *A[3]={"uniform","pouch","helmet"}; for(int j=0;j<3;j++) k.ton[j]=rk(q.get(A[j],Variant()),k.ton[j]); } }
    { Variant t=d.get("donanim",Variant()); if(t.get_type()==Variant::ARRAY){ Array q=t; for(int j=0;j<q.size();j++){ if(q[j].get_type()!=Variant::DICTIONARY) continue; Dictionary e=q[j]; Kisi::Parca p; p.ad=yz(e.get("ad","")); p.kemik=yz(e.get("kemik","")); p.renk=rk(e.get("renk",Variant()),p.renk); Variant y=e.get("yer",Variant()); if(y.get_type()!=Variant::ARRAY||((Array)y).size()!=12) continue; Array m=y; auto v=[&](int i){ return Vector3(m[i],m[i+1],m[i+2]); }; p.T.basis.set_column(0,v(0)); p.T.basis.set_column(1,v(3)); p.T.basis.set_column(2,v(6)); p.T.origin=v(9); k.donanim.push_back(p); } } }
    if(k.govde<0||k.ad.empty()||(!k.yuz.empty()&&!dosya(k.yuz))){ UtilityFunctions::printerr("KADRO kisi kullanilmadi: ",k.ad.c_str()); continue; } liste.push_back(k); }
  gercek=!liste.empty(); if(!gercek){ // liste gelene kadar: her yuz bir kisi
    static const Color R[5]={{1.1f,1.1f,1.12f},{1.2f,1.15f,1},{1,1.08f,1.18f},{.92f,.94f,.9f},{1.15f,1.05f,.95f}}; int n=0; auto ekle=[&](const std::string &y,int g,bool kad){ if(!dosya(y)) return; Kisi k; k.ad=y; k.yuz=y; k.govde=g; k.kadin=kad; k.boy=1+((n*7)%9-4)*.01f; k.en=.96f+((n*5)%8)*.0125f; k.ton[0]=k.ton[1]=k.ton[2]=R[n%5]; n++; liste.push_back(k); };
    std::set<std::string> v; Dictionary g=Y.get("govde",Dictionary()); Array l=g.keys(); std::vector<std::vector<std::string>> L; std::vector<int> G; for(int i=0;i<l.size();i++){ std::vector<std::string> q; Array b=g[l[i]]; for(int j=0;j<b.size();j++) if(!yz(b[j]).empty()) q.push_back(yz(b[j])); L.push_back(q); G.push_back(govdeNo(yz(l[i]))); }
    for(size_t j=0;j<40;j++) for(size_t i=0;i<L.size();i++) if(j<L[i].size()&&v.insert(L[i][j]).second) ekle(L[i][j],G[i],false); for(int i=15;i<=28;i++) ekle("yuz_"+std::to_string(i),1+i%3,false); for(int i=1;i<=10;i++) ekle(i<10?"yuz_k0"+std::to_string(i):"yuz_k10",4+i%2,true); }
  int n[2]={0,0},t[2]={0,0}; for(auto &k:liste) n[k.kadin]++; for(auto &k:liste){ int j=t[k.kadin]++; k.perde=k.kadin?.96f+.0133f*std::min(j,9):.90f+.14f*((j*7)%std::max(1,n[0]))/std::max(1,n[0]-1); } son.assign(liste.size(),0); UtilityFunctions::print("KADRO kisi ",(int)liste.size()," kadin ",n[1],gercek?"":" (gecici liste)"); }
void Kadro::katBasla(int kat,const std::vector<std::string> &g){ yukle_(); kul.clear(); verE=verK=0; for(int i=0;i<(int)liste.size();i++) if(std::find(g.begin(),g.end(),liste[i].ad)!=g.end()){ kul.insert(i); (liste[i].kadin?verK:verE)++; }
  for(int c=0;c<2;c++){ auto &s=sira[c]; s.clear(); for(int i=0;i<(int)liste.size();i++) if(liste[i].kadin==(c==1)) s.push_back(i); std::mt19937 r((unsigned)tohum*2654435761u+c); for(int i=(int)s.size()-1;i>0;i--) std::swap(s[i],s[r()%(i+1)]); if(!s.empty()) std::rotate(s.begin(),s.begin()+((kat-1)*(c?4:9))%s.size(),s.end()); } } // sira kattan kata kayar: uc katta butun kadinlar gorulur
int Kadro::sec(int cesit,int govde){ yukle_(); auto uygun=[&](int i){ const Kisi &k=liste[i]; if(govde>=0) return k.govde==govde; if(cesit==Dusman::KOSUCU) return !k.kadin&&k.govde>=1&&k.govde<=3; return Dusman::govdeIzin(k.govde); };
  auto yasar=[&](int i){ for(auto z:Dusman::hepsi) if(z->kisi==i&&z->canli()) return true; return false; }; const float o=Denge::d.kadinOran; bool kad=(int)(o*(verE+verK+1)+.5f)>verK; for(int t=0;t<2;t++,kad=!kad) for(int i:sira[kad]) if(!kul.count(i)&&uygun(i)) return i;
  int en=-1; for(int t=0;t<2&&en<0;t++) for(int i=0;i<(int)liste.size();i++) if(uygun(i)&&(t||!yasar(i))&&(en<0||son[i]<son[en])) en=i; return en; }
void Kadro::ver(int k){ if(k<0) return; if(!kul.insert(k).second){ tekrar++; } else (liste[k].kadin?verK:verE)++; son[k]=++say; }
int Kadro::gorulenSay(){ return (int)kul.size(); }
std::vector<int> Kadro::beklenen(int kat){ static const int N[15]={12,23,18,16,25,20,29,28,35,33,33,37,38,10,43}; /* bot kosularinda dogan asker + pay */ std::vector<int> l; auto k0=kul; auto s0=son; int64_t y0=say; int e0=verE,f0=verK,t0=tekrar; for(int i=0;i<N[Math::clamp(kat,0,14)]&&kul.size()<liste.size();i++){ int k=sec(0); if(k<0||kul.count(k)) break; ver(k); l.push_back(k); } kul=k0; son=s0; say=y0; verE=e0; verK=f0; tekrar=t0; return l; }
std::vector<std::string> Kadro::olenler(const std::vector<int> &yas){ std::vector<std::string> l; for(int i:kul) if(std::find(yas.begin(),yas.end(),i)==yas.end()) l.push_back(liste[i].ad); return l; }
