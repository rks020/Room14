#pragma once
// Asker yuzleri: govde aginin "face" yuzeyi karakter/yuz_*.glb ile degisir; yuz kemikleriyle mimik (goz kirpma, bakis, cene, kas, aci, gevseme)
#include "ortak.h"
#include <godot_cpp/classes/skeleton3d.hpp>
#include <godot_cpp/classes/array_mesh.hpp>
#include <godot_cpp/classes/mesh_instance3d.hpp>
struct Yuz{
  enum M{ KIRP,KIS,SOL,SAG,YUKARI,ASAGI,CENE,CAT,KALDIR,ACI,BAGIR,KORKU,DIS,GEVSEK,N };
  struct Girdi{ bool dikkat=false,nisan=false,ates=false,kor=false,olu=false,yarali=false,sersem=false,bakVar=false; float baski=0,oluT=0; Vector3 bak; }; // bak: iskelet uzayinda bakilan nokta
  static void yukle_(); static void temizle(); static int sayi(int model); // dosyadan okunan yuz sayisi (govdenin kendi yuzu dahil)
  static int kimlik(int model,int yuz); // ayni gorunen yuzler ayni kimlik
  static int sec(int model,const std::vector<int> &dolu); // dolu: sahnedeki kimlikler. Bos yuz yoksa en eski kullanilan
  static bool bosVar(int model,const std::vector<int> &dolu); static String ad(int model,int yuz);
  static int sira(int model,const std::string &ad); /* listede yoksa ekler */ static void birak(const std::vector<std::string> &kalan); /* bu katta gerekmeyen yuzleri bellekten atar */ static bool tak(MeshInstance3D *m,int model,int yuz); // birlesik ag onbellekte
  static float zarf(const std::string &kayit,float t,bool &bitti); // konusma kaydinin o andaki sesi 0..1
  void kur(Skeleton3D *s); void adim(float dt,const Girdi &g,float uzak); void konus(const std::string &kayit){ soz=kayit; sozT=0; } void vuruldu(float g){ aciT=std::max(aciT,.35f+g*.5f); } void bagirsin(float sn){ bagT=std::max(bagT,sn); }
  float agirlik(int m) const{ return w[m]; } bool acikMi() const{ return acik; } int zorla=-1; /* deneme: tek mimik */
private: Skeleton3D *isk=nullptr; bool acik=false; int bas=-1; Basis basR; float w[N]={0},kirT=1,kir=0,aciT=0,bagT=0,sozT=0,gozT=0,atT=0,nab=0; bool cift=false; Vector2 goz,gozH; std::string soz; int kare=0; float birik=0; void uygula(); };
