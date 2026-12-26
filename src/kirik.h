#pragma once
// Kirilabilir dunya: Voronoi ile onceden parcalanmis esyalar, calisirken kirilan camlar, sonen tavan isiklari
#include "ortak.h"
#include <godot_cpp/classes/rigid_body3d.hpp>
#include <godot_cpp/classes/convex_polygon_shape3d.hpp>
class Kirik{
public: enum Tur{ SERAMIK,CAM,ELEKTRONIK,AHSAP,KITAP,METAL,TAS };
private: struct Tanim{ const char *ad; Tur tur; float can,kutle; bool buyuk; };
  struct Model{ Ref<Mesh> tam; AABB kutu; Ref<Shape3D> sekil; struct P{ Ref<Mesh> m; Transform3D t; Ref<Shape3D> s; float boy; }; std::vector<P> p; const Tanim *t=nullptr; };
  struct Esya{ RigidBody3D *g; Model *m; float can; bool serbest=false,sonuk=false; Vector3 v; float yas=0; Node3D *ekran=nullptr; Node3D *isik=nullptr; uint64_t alt=0; Vector3 altP; int taban=0; /* 0 bakilmadi, 1 altinda carpisma govdesi var, -1 yok (duvar esyasi) */ };
  struct Moloz{ RigidBody3D *r; float t; bool durdu; }; static size_t molozSira; static void molozDestek(); static size_t esyaSira; static bool altinda(Esya &e,Node3D **kim=nullptr); static void esyaDestek();
  static std::map<std::string,Model> modeller; static std::vector<Esya> hepsi; static std::vector<Moloz> moloz; static Model *model(const std::string &ad); static void serbest(Esya &e); static void kir(size_t i,Vector3 p,Vector3 d,float guc); static int bul(Node *c); static Ref<StandardMaterial3D> camM;
public: static RigidBody3D *parca(Node *ata,Ref<Mesh> m,Ref<Shape3D> s,Transform3D t,float kutle); static int kirilan; static RigidBody3D *koy(Node *ata,const char *ad,Vector3 p,float aci,float egim=0); static void ekranTak(RigidBody3D *g,Ref<Material> m); static void isikTak(RigidBody3D *g,Node3D *l);
  static bool vur(Node *c,Vector3 p,Vector3 d,float h,bool sessiz=false); // true: mermi delip gecer
  static void camKir(Node3D *g,Vector3 p,Vector3 d,float guc=1); static void patla(Node *ata,Vector3 p,float r); static void adim(float dt); static void temizle(); static int sayi(){ return (int)hepsi.size(); } static std::vector<std::pair<RigidBody3D*,const char*>> liste(){ std::vector<std::pair<RigidBody3D*,const char*>> l; for(auto &e:hepsi) l.push_back({e.g,e.m->t->ad}); return l; } static int desteksiz(){ int n=0; for(auto &e:hepsi) if(e.taban!=-1&&(!e.serbest||e.g->is_sleeping())&&!altinda(e)) n++; return n; } static Node *ustunde(Node *g){ int i=bul(g); if(i<0) return nullptr; return Object::cast_to<Node>(ObjectDB::get_instance(hepsi[i].alt)); } static bool serbestMi(Node *g){ int i=bul(g); return i<0||hepsi[i].serbest; } static int molozSay(){ return (int)moloz.size(); } };
