#pragma once
// Birinci sahis silah + kol modeli: tek kliplik GLB animasyonunu kare araliklariyla, karisimla oynatir
#include "ortak.h"
#include <godot_cpp/classes/skeleton3d.hpp>
#include <godot_cpp/classes/animation.hpp>
struct ElModel{
  struct Iz{ int no,tip,kemik=-1; Node3D *n=nullptr; Vector3 v,v0,kv[2]; Quaternion q,q0,kq[2]; bool kilitli=false; };
  std::vector<Iz> iz; Ref<Animation> an; Skeleton3D *isk=nullptr; Node3D *kok=nullptr,*govde=nullptr; std::vector<Ref<StandardMaterial3D>> mat; Transform3D govde0;
  float t=0,son=0,ilk=0,hiz=1,kT=1,kS=0; bool dongu=false,bitti=false; int kilit=-1; // kilit: -1 animasyon, 0 surgu kapali, 1 surgu geride
  void kur(Node3D *ata,const String &yol,float olcek,const char *govdeAd,std::vector<const char*> kilitAd,float kareKapali,float kareKilit);
  void oyna(float a,float b,float h,float karisim,bool don=false); // kareler 30 fps
  void adim(float dt); void uygula(); Node3D *parca(const char *ad) const; void fov(float f);
  Transform3D govdeKok() const; // govdenin kok uzayindaki durusu
};
