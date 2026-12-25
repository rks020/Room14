#pragma once
// El bombalari. Parcacikli: sekerek yuvarlanir, fitil bitince patlar. Yapiskan: degdigine tutunur, onunla tasinir. Flas: gorus hattina ve bakisa gore kor ve sagir eder. Sis: gorusu keser.
#include "ortak.h"
#include <godot_cpp/classes/rigid_body3d.hpp>
#include <godot_cpp/classes/fog_volume.hpp>
#include <godot_cpp/classes/fog_material.hpp>
#include <godot_cpp/classes/multi_mesh.hpp>
#include <godot_cpp/classes/multi_mesh_instance3d.hpp>
class Bomba : public RigidBody3D{ GDCLASS(Bomba,RigidBody3D)
  float fitil=3,sesT=0,yas=0,bipT=0,sisR=0,sisIc=0; Vector3 onV,yn{0,1,0},sisB{1,1,1}; bool patladi=false,yapisti=false,basladi=false,yayiyor=false; uint64_t kim=0,donS=0; Transform3D yerel; Node3D *isik=nullptr; FogVolume *sis=nullptr; Ref<FogMaterial> sisM; MultiMeshInstance3D *bulut=nullptr; Ref<StandardMaterial3D> bulM;
  void yapisBak(float dt); void yapisAdim(float dt); void flasla(); void sisBasla(); void sisAdim(float dt);
protected: static void _bind_methods(){}
public: static std::vector<Bomba*> hepsi; static int patlayan; bool dusmanin=false; int tur=0; float kalan() const{ return fitil; } bool tehlikeli() const{ return !yayiyor&&tur<2; } /* kacilacak bomba: parcacikli ve yapiskan */ bool yapisikMi() const{ return yapisti; } bool sisMi() const{ return yayiyor; } uint64_t tutan() const{ return kim; }
  static Node3D *gorsel(int tur); /* modeli yoksa parcacikli bombaninki */ static Bomba *at(Node *ata,Vector3 p,Vector3 v,float fitil,bool dusmanin,int tur=0); static void tup(Node *n); static Vector3 hizBul(Vector3 a,Vector3 b,float sure); void patla(); void _physics_process(double dt) override; ~Bomba(); static void temizle(){ hepsi.clear(); patlayan=0; } };
