#pragma once
// Acilan, tekmelenen ve hucre hucre parcalanan kapilar
#include "ortak.h"
#include <godot_cpp/classes/animatable_body3d.hpp>
class Kapi : public AnimatableBody3D{ GDCLASS(Kapi,AnimatableBody3D)
public: enum Tur{ AHSAP,CELIK };
private: // Ahsap govde damar yonunde seritlerden kurulur; serit, dolu araliklardan olusur. Delik, seritlerden aralik eksiltmektir: kenari kendiliginden lif lif olur
  struct Uc{ float o[3],a[3]; float ort() const{ return (o[0]+o[1]+o[2]+a[0]+a[1]+a[2])/6; } }; struct Par{ Uc alt,ust; }; // Uc: aralik sonunun on ve arka yuzde sol, orta, sag yuksekligi
  struct Levha{ std::vector<float> x,m; std::vector<std::vector<Par>> s; float alan() const; AABB kutu(float yan,float kal) const; };
  Levha L; std::vector<float> yor; /* serit x 10 cm: biriken hasar */ std::vector<Vector3> goc; /* celik: x, y, derinlik */ std::vector<float> gocR; float alan0=1;
  float w=1,h=2.2f,kal=.05f,yan=1,hiz=0,hedefH=3; bool kirli=false,hareket=false,tekmeli=false,carpti=false,oyuncuActi=false; Ref<Material> yuz; MeshInstance3D *ag=nullptr; Node3D *kol=nullptr; struct Parca3{ Node3D *n; float x0,x1,y; }; std::vector<Parca3> takim; std::vector<Vector3> delik; std::vector<char> dvuruldu;
  MeshInstance3D *asili=nullptr; float asY=0,asA=0,asV=0,asD=0,asB=0,asW=0; /* menteseye asili kalan parca: sarkma ve savrulma */
  void ag_(); Ref<ArrayMesh> levhaAg(const Levha &l,Vector3 o) const; void agCelik(Ref<ArrayMesh> m); int serit(float x) const; bool dolu(float x,float y) const; Par tam() const; Uc uc(float y,float j,int yon,float d) const; void oy(int i,float y0,float y1,float j,float d,std::vector<Par> &cikan); Levha al(int i0,int i1,float y0,float y1,float j,float d); void yirt(float x,float y,int en,float boy,Vector3 d,float guc,bool ses); void dus(Levha &p,Vector3 d,float guc,float savur); void kopuk(Vector3 d); void gocur(float x,float y,float r,float der); void supur(); void asiliAdim(float dt);
protected: static void _bind_methods(){}
public: static std::vector<Kapi*> hepsi; static int kirilan; Tur tur=AHSAP; bool kilitli=false,kirik=false,ozel=false; static bool ozelIste; float aci=0,hedef=0; Kapi *es=nullptr; int oda=-1; Vector3 merkez; // merkez: kapali kapi boslugunun ortasi
  static Kapi *koy(Node *ata,Vector3 mentese,float yan,float w,float h,Tur t,Ref<Material> m,float yaw=0); static void temizle(){ hepsi.clear(); kirilan=0; }
  bool acik() const{ return kirik||Math::abs(aci)>.35f; } bool gorunur() const{ return kirik||Math::abs(aci)>.02f||doluluk()<.9999f; } /* serit toplami yuvarlanir: saglam kapi tam 1 cikmaz */ float doluluk() const; bool delikMi(Vector3 p) const; // dunya noktasi kopmus hucrede mi
  bool vur(Vector3 p,Vector3 d,float has,int tip); void ac(Vector3 kim,bool tekme=false); void kapat(); void dagit(Vector3 d,float guc); void _physics_process(double dt) override; ~Kapi();
  static Kapi *bak(Vector3 a,Vector3 d,float m,Node3D *dunya); static Kapi *yolda(Vector3 b,Vector3 yon,float m); static void patla(Vector3 p,float r); };
// kapi deliklerini hesaba katan gorus
bool gorusAcik(Node3D *n,Vector3 a,Vector3 b,uint32_t maske=K_DUNYA|K_KAPI);
