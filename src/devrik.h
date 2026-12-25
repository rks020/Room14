#pragma once
// Itilen, kayan ve devrilen esyalar. Gezinti agi kurulana kadar duragan govdedirler; sonra RigidBody3D olur ve dokunulana dek donuk (yuksuz) kalirlar.
// Parcalanma Dagil'de surer: ayni dugum, ayni parcalar. Dusman bu esyalara takilmaz (yanindan gecerken iter), oyuncu iterek gecer.
#include "ortak.h"
#include <godot_cpp/classes/rigid_body3d.hpp>
#include <godot_cpp/classes/physics_material.hpp>
class Devrik{
  struct N{ RigidBody3D *g; uint64_t id; std::string ad; bool teker,uyanik=false,gecir=false,dokuldu=false,kaygan=false,devrildi=false; float dur=0,itS=0,sesT=0,odaT=0,uyT=0,tr=1,temas=9,gecT=0,tekDb=-60; uint64_t tekS=0; Vector3 v,ilk,itP; Vector3 boy; std::vector<Node3D*> tek; };
  static std::vector<N> hepsi; static float yakT; static N *bul(const Node *c); static bool uyandir(N &n,bool zorla); static void dondur(N &n); static void odaya(N &n); static void yuzey(N &n); static void birak(N &n); static float kap(N &n); static void tekerSes(N &n,float dt); static void sus(N &n);
public: static int patlamaDuvar; // deneme: son patlamada duvar arkasinda kalan esya sayisi
  static void kur(); static void temizle(){ for(auto &n:hepsi) sus(n); hepsi.clear(); } static bool bizim(const Node *c){ return bul(c)!=nullptr; }
  static void darbe(Node *c,Vector3 p,Vector3 v,float h); // mermi, tekme: h hasar birimi
  static void patla(Vector3 p); static bool parcalar(const Node *c,Vector3 p,float &r); // yakin patlamada kopma yaricapi; duvar arkasinda false
  static void ayir(Vector3 oyuncu); /* oyuncu hareketinden hemen once */ static void ustunde(Node *c,Vector3 oyuncu,bool yurumek,float dt); /* devrik ya da hareketli esyanin ustunde durulmaz */ static void yuru(Node *c,Vector3 oyuncu,Vector3 yon,float hiz,float dt); // oyuncu yuruyerek iter
  static void kapi(Vector3 merkez,Vector3 kim); // acilan kapi onundekini iter
  static void adim(float dt); static int sayi(){ return (int)hepsi.size(); } static int uyanik(){ int k=0; for(auto &n:hepsi) k+=n.uyanik; return k; } static void yerles(Node *c){ if(N *n=bul(c)) odaya(*n); } static Node3D *ilk(const std::string &ad,int k=0); };
