#pragma once
// Karindan sarkan bagirsak: verlet zinciri + her karede guncellenen boru agi
#include "ortak.h"
#include <godot_cpp/classes/immediate_mesh.hpp>
class Bagirsak : public MeshInstance3D{ GDCLASS(Bagirsak,MeshInstance3D)
  static const int N=15; Vector3 p[N],o[N]; uint64_t ata=0; Vector3 yer,cik; float boy=.05f,r=.0135f,t=0,taban=0; int dur=0; Ref<ImmediateMesh> ag; Ref<Material> mat; void ciz();
protected: static void _bind_methods(){}
public: void kur(Node3D *govde,Vector3 p,Vector3 yon,float uzunluk,Ref<Material> m); void _physics_process(double dt) override; };
