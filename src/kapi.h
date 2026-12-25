#pragma once
// Acilan, tekmelenen ve hucre hucre parcalanan kapilar
#include "ortak.h"
#include <godot_cpp/classes/animatable_body3d.hpp>
class Kapi : public AnimatableBody3D{ GDCLASS(Kapi,AnimatableBody3D)
public: enum Tur{ AHSAP,CELIK };
private: static const int NX=6,NY=13; bool yok[NX*NY]={}; float hp[NX*NY]; Vector2 k[(NX+1)*(NY+1)]; float w=1,h=2.2f,kal=.05f,yan=1,hiz=0,hedefH=3; bool kirli=false,hareket=false,tekmeli=false,carpti=false,oyuncuActi=false; Ref<Material> yuz; MeshInstance3D *ag=nullptr; Node3D *kol=nullptr; struct Parca3{ Node3D *n; int c0,c1; }; std::vector<Parca3> takim; std::vector<Vector3> delik; std::vector<char> dvuruldu;
  void ag_(); void hucreKir(int i,Vector3 d,float guc,bool ses); void kopuk(Vector3 d); int hucre(Vector3 yer) const; void parca(int i,Vector3 d,float guc); void supur();
protected: static void _bind_methods(){}
public: static std::vector<Kapi*> hepsi; static int kirilan; Tur tur=AHSAP; bool kilitli=false,kirik=false,ozel=false; static bool ozelIste; float aci=0,hedef=0; Kapi *es=nullptr; int oda=-1; Vector3 merkez; // merkez: kapali kapi boslugunun ortasi
  static Kapi *koy(Node *ata,Vector3 mentese,float yan,float w,float h,Tur t,Ref<Material> m,float yaw=0); static void temizle(){ hepsi.clear(); kirilan=0; }
  bool acik() const{ return kirik||Math::abs(aci)>.35f; } bool gorunur() const{ return kirik||Math::abs(aci)>.02f||doluluk()<1; } float doluluk() const; bool delikMi(Vector3 p) const; // dunya noktasi kopmus hucrede mi
  bool vur(Vector3 p,Vector3 d,float has,int tip); void ac(Vector3 kim,bool tekme=false); void kapat(); void dagit(Vector3 d,float guc); void _physics_process(double dt) override; ~Kapi();
  static Kapi *bak(Vector3 a,Vector3 d,float m,Node3D *dunya); static Kapi *yolda(Vector3 b,Vector3 yon,float m); static void patla(Vector3 p,float r); };
// kapi deliklerini hesaba katan gorus
bool gorusAcik(Node3D *n,Vector3 a,Vector3 b,uint32_t maske=K_DUNYA|K_KAPI);
