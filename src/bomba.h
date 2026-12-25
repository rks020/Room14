#pragma once
// Parcacikli el bombasi: sekerek yuvarlanir, fitil bitince patlar; uzuv koparir, cevreyi dagitir
#include "ortak.h"
#include <godot_cpp/classes/rigid_body3d.hpp>
class Bomba : public RigidBody3D{ GDCLASS(Bomba,RigidBody3D)
  float fitil=3,sesT=0; Vector3 onV; bool patladi=false;
protected: static void _bind_methods(){}
public: static std::vector<Bomba*> hepsi; static Ref<PackedScene> model; static int patlayan; bool dusmanin=false; float kalan() const{ return fitil; }
  static Bomba *at(Node *ata,Vector3 p,Vector3 v,float fitil,bool dusmanin); static void tup(Node *n); static Vector3 hizBul(Vector3 a,Vector3 b,float sure); void patla(); void _physics_process(double dt) override; ~Bomba(); static void temizle(){ hepsi.clear(); model.unref(); patlayan=0; } };
