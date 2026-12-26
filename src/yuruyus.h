#pragma once
// Yuruyus sistemi: mocap dongulerini hiz ve yone gore ayni fazda karistirir, ayaklari yere kilitler, bacaklari IK ile cozer
#include "iskelet.h"
struct HarKlip{ int n=0; float vx=0,vz=0,sure=1; std::vector<Vector3> kal; std::vector<Quaternion> q; std::vector<float> bas; float hiz() const{ return std::sqrt(vx*vx+vz*vz); } };
struct Yuruyus{
  static std::map<std::string,HarKlip> kl; static std::vector<std::string> ad; static bool yukle_();
  // girdiler
  Vector3 hiz; float comel=0,diz=0,hazir=0; float donV=0; const char *zorla=nullptr; // model uzayinda hiz (+z ileri, +x sol); comelme, diz cokme, savas durusu
  // ciktilar
  float faz=0,yur=0,adimSes=0,egilme=0; bool bastiR=false,bastiL=false; Vector3 kalca; float boy=1; /* kemik uzunlugu carpani: kalca yuksekligi buna uyar */
  void hazirla(Skeleton3D *s); void adim(float dt,const Transform3D &dunya);
  void tekil(const char *k,float K,float w,const Transform3D &W); void ustTekil(const char *k,float K,float w); // bacaklara dokunmaz
  Vector3 kok(const char *k,float K) const; // tum vucut klibi (atis) ve kalcanin yatay yolu
  struct Surun{ float yuk=.15f,itR=0,itL=0,sal=0,bak=0,kalk=0; bool yokR=false,yokL=false; }; void surun(const Surun &s); // yuzustu surunme durusu (bacak itisi, govde salinimi)
  const std::vector<int> &kemikler() const{ return kem; }
private:
  struct Ayak{ int uy,ba,ay; float L1,L2,ayY; bool kilit=true,ilk=true; Vector3 P,ofs; float yk=0,yofs=0,at=-1; Vector3 bas0; float yaw0=0; bool once=false,deg=false; Vector3 uc[2],son[2]; float kal=0; } a[2];
  Skeleton3D *isk=nullptr; std::vector<int> kem,ata; std::vector<Vector3> yer; int pel=-1,om0=-1,om1=-1,om2=-1; std::vector<Quaternion> q; std::vector<Basis> gB; std::vector<Vector3> gO; Vector3 vs,onceV,iv; float zaman=0,cS=0,cV=0,hS=0,dS=0,alc=0,sonAt=0,donS=0;
  struct Kat{ const HarKlip *k; float w,f; }; std::vector<Kat> l; void fk(int bas); };
