#pragma once
// Parcalanma: askerin agini vurulan noktadan keser (uniforma, kas, kemik ayri ayri), kesige et kapagi koyar, delik acar
#include "ortak.h"
#include <godot_cpp/classes/skeleton3d.hpp>
#include <godot_cpp/classes/skin.hpp>
struct Yuzey{ std::vector<Vector3> v,n; std::vector<float> tg; std::vector<Vector2> u; std::vector<int> b; std::vector<float> w; std::vector<int> i; Ref<Material> m; int tur=0; std::string ad; }; // tur 0 dis, 1 kas, 2 kemik, 3 kapak
struct Kesik{ int kemik; int govde; std::vector<char> uzak; Vector3 c,d; float egri=1,bosluk=0; bool bel=false,at=false; int sabitYakin,sabitUzak; }; // uzak: kopan tarafin kemikleri
class Et{ struct Kaynak{ std::vector<Yuzey> asil; std::vector<Transform3D> bagA; }; static std::map<int,Kaynak> kaynak; static std::map<int,Yuzey> yuzler; int yuzK=-1; /* asker modeli basina kesilecek ag */ static void topla(Node *n,Skeleton3D *s,bool ic,Kaynak &K);
  std::vector<Yuzey> y; std::vector<int> bagK,asK; std::vector<Transform3D> bag; Skeleton3D *isk=nullptr; MeshInstance3D *mi=nullptr; Ref<Skin> skin; bool acik=false; bool bolge[6]={false}; int bolgeBul(int kemik) const;
  int esle(std::map<int,int> &h,int b,int hedef,const std::vector<Transform3D> &gp); void kapak(const Kesik &k,const std::vector<Vector3> &nk,float yon,std::map<int,int> &h,int hedef,const std::vector<Transform3D> &gp,bool uzakMi);
public: static Ref<StandardMaterial3D> etM; static std::map<std::string,Ref<Mesh>> gib; static void yukle_(Node *model,Skeleton3D *s,int no=0); static void temizle(){ kaynak.clear(); yuzler.clear(); etM.unref(); gib.clear(); }
  bool kirli=false; int no=0; void yuzVer(Node *model,Skeleton3D *s,int no,int yuz); /* degisen yuz yuzeyi */ void baslat(Skeleton3D *s,MeshInstance3D *m,int no=0); bool basladi() const{ return acik; } Ref<ArrayMesh> kes(const Kesik &k,const std::vector<Transform3D> &gp); void sil(const std::vector<char> &gov); void delik(Vector3 p,Vector3 n,float r,int kemik); void uygula(); };
