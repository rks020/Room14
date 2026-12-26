#pragma once
#include "ortak.h"
#include "ayar.h"
inline bool kanYok(const std::string &t){ bool k=t.rfind("kan",0)==0||t=="fiskir"; return k&&(Ayar::a.kan==0||(Ayar::a.kan==1&&rasgele(0,1)<.6f)); }
#include <godot_cpp/classes/audio_stream.hpp>
#include <godot_cpp/classes/multi_mesh.hpp>
#include <godot_cpp/classes/multi_mesh_instance3d.hpp>
#include <godot_cpp/classes/box_shape3d.hpp>
#include <godot_cpp/classes/decal.hpp>
#include <godot_cpp/classes/rigid_body3d.hpp>
#include <godot_cpp/classes/omni_light3d.hpp>
#include <godot_cpp/classes/audio_stream_player3d.hpp>
class Efekt : public Node3D{ GDCLASS(Efekt,Node3D)
  // Parcaciklar islemcide yurutulur, tur basina tek MultiMesh cizilir: her sacilma icin ayri GPUParticles3D dugumu catismada 3-4 ms ekran karti suresi aliyordu
  struct Zer{ Vector3 p,v; float y,w,aci,boy,sur,bek; }; struct Tur{ Ref<Mesh> ag; int adet=0,kap=0; float omur=1,pat=1,h0=0,h1=0,yay=0,yer=0,b0=1,b1=1,buy=1,sur=0; bool hizala=false; Color c; Ref<MultiMesh> mm; MultiMeshInstance3D *g=nullptr; std::vector<Zer> z; PackedFloat32Array ver; }; void zerAdim(float dt);
  struct Alev{ Node3D *k; float t; }; std::vector<Alev> alevler; struct Par{ OmniLight3D *l; float t; }; std::vector<Par> parlar; std::vector<MeshInstance3D*> izBos; size_t kovanS=0; Ref<BoxShape3D> kovanSek; /* yeniden kullanilan dugumler */ std::map<std::string,Tur> turler; std::map<std::string,Ref<AudioStream>> sesler; std::map<std::string,Ref<Texture2D>> doku;
  struct Iz{ MeshInstance3D *m; Vector3 p,d; float kalan; }; std::vector<Iz> izler; std::vector<Decal*> lekeler; std::vector<RigidBody3D*> kovanlar; struct KovD{ float yas=9; Vector3 v; int ses=0,tip=0; }; std::vector<KovD> kovD; /* kovanin ilk ve ikinci temasi */ std::map<std::string,int> cesitN,sonNo; /* ses ailesi: kayit sayisi, son calan */ float yanB=.42f,yanI=.13f,yanS=.55f,yanT=0; void yanki(float dt); struct Gec{ float t; std::string s; Vector3 p; float db; }; std::vector<Gec> gec; struct Isik{ Node3D *l; float t; }; std::vector<Isik> isiklar;
  Ref<Mesh> izAg,kovanAg,fisekAg; Ref<StandardMaterial3D> catlakM; Ref<StandardMaterial3D> parca(const char *d,Color c,bool ekle,bool isikli); void tur(const char *ad,int adet,float omur,float hiz0,float hiz1,float yayilma,float yercekim,float b0,float b1,float buyume,Color c,Ref<Mesh> ag,bool hizala,float surtunme,float patlama=1);
protected: static void _bind_methods(){}
public:
  static Efekt *i; float sesHiz=1,saat=0; void kur(); void _process(double dt) override;
  Ref<AudioStream> ses(const std::string &a); std::string calinan; /* en son secilen kayit */ std::string sec(const std::string &a); /* ayni kayit art arda calmaz; "x" ailesi x0,x1.. ise birini secer */ int calan=0,ayni=0; std::map<std::string,std::string> calSon; class AudioStreamPlayer3D *cal(const std::string &a,Vector3 p,float db=0,float perde=1,float birim=6,const char *yol=nullptr); class AudioStreamPlayer3D *calVarsa(const std::string &a,Vector3 p,float db=0,float perde=1,float birim=6); /* kaydi henuz olmayan olay: sessizce gecer */ std::map<std::string,bool> varMi; bool kayitVar(const std::string &a); void silahSes(const std::string &a,Vector3 p,float db,float perde,float birim,bool agir); /* gorus kapaliysa boguk + uzak yanki */ void cal2(const std::string &a,float db=0,float perde=1);
  void sac(const std::string &t,Vector3 p,Vector3 n); void isit(Vector3 p){ for(auto &q:turler) sac(q.first,p,Vector3(0,0,-1)); } /* butun parcacik gorunumleri acilista derlensin */ void carp(Vector3 p,Vector3 n,const String &yuzey,Node *kime,bool hafif=false); void leke(const std::string &d,Vector3 p,Vector3 n,float boy,Node *kime=nullptr); void kan(Vector3 p,Vector3 d); void lekeSil(Vector3 p,float r); Node3D *alevDugum(bool el,std::vector<Ref<StandardMaterial3D>> &mat); void alev(Vector3 p,Vector3 v,float boy); bool camVur(Node *c,Vector3 p,Vector3 n,Vector3 d); void patlama(Vector3 p); void surtme(Vector3 a,Vector3 b,float en); void iz(Vector3 a,Vector3 b); void kovan(Vector3 p,Vector3 v,int tip); void parla(Vector3 p,float g,float t,Color renk=Color(1,.72f,.38f),float menzil=9); void gecici(Node3D *n,float t){ isiklar.push_back({n,t}); } void sonra(float t,const std::string &s,Vector3 p,float db); };
