#pragma once
// Lambalar: tavana gomulu olanlar kirilir, sarkanlar vurulunca ve patlamada isigiyla birlikte sarkac gibi sallanir.
#include "ortak.h"
#include <godot_cpp/classes/light3d.hpp>
class Lamba{
  struct L{ Node3D *g=nullptr,*oda=nullptr; StaticBody3D *govde=nullptr; MeshInstance3D *mi=nullptr; Light3D *isik=nullptr,*dolgu=nullptr,*ek=nullptr; std::vector<int> camY; Ref<Material> sonuk; AABB cam; Basis b0; Vector2 s,v; float bur=0,burV=0,boy=1,esnek=1,can=1,kiv=0,kivA=0; int kademe=1,kalan=1; bool sarkan=false,uyanik=false,kirik=false; };
  struct Acil{ Light3D *l; float t,g; }; static std::vector<L> hepsi; static std::vector<Acil> acil; static int uyanikSay;
  static void it(L &q,Vector3 p,Vector3 d,float g); static void camKir(L &q,Vector3 p,bool tum); static void oturt(L &q); static void acilYak(Node3D *oda); static Vector3 yer(const L &q);
public: static int kirilan; static bool karardi; /* bir odanin son lambasi da sondu: fener hatirlatilir */
  static void gomme(Node3D *levha,Light3D *isik,Ref<Material> sonuk); static void sarkan(Node3D *g,const char *ad,float olcek,Light3D *isik,Light3D *ek=nullptr);
  static bool vur(Node *c,Vector3 p,Vector3 d,float h); static void patla(Node3D *dunya,Vector3 p,float r); static void adim(float dt); static void temizle(); static int sayi(){ return (int)hepsi.size(); } static int hareketli(){ return uyanikSay; }
  struct Bilgi{ Vector3 p; bool kirik,sarkan,yanik; float aci; }; static Bilgi bilgi(int i); /* denemeler icin */ };
