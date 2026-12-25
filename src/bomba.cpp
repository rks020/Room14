#include "bomba.h"
#include "efekt.h"
#include "kirik.h"
#include "kapi.h"
#include "dusman.h"
#include "oyuncu.h"
#include <godot_cpp/classes/sphere_shape3d.hpp>
#include <godot_cpp/classes/physics_material.hpp>
#include <godot_cpp/classes/world3d.hpp>
#include <godot_cpp/classes/physics_direct_space_state3d.hpp>
#include <godot_cpp/classes/physics_ray_query_parameters3d.hpp>
#include <godot_cpp/classes/scene_tree.hpp>
#include <algorithm>
#include "denge.h"
std::vector<Bomba*> Bomba::hepsi; Ref<PackedScene> Bomba::model; int Bomba::patlayan=0;
Bomba::~Bomba(){ hepsi.erase(std::remove(hepsi.begin(),hepsi.end(),this),hepsi.end()); }
Vector3 Bomba::hizBul(Vector3 a,Vector3 b,float s){ Vector3 d=b-a; return Vector3(d.x/s,d.y/s+4.9f*s,d.z/s); }
Bomba *Bomba::at(Node *ata,Vector3 p,Vector3 v,float f,bool dus){ Bomba *b=memnew(Bomba); b->fitil=f; b->dusmanin=dus; b->set_mass(.4f); b->set_collision_layer(0); b->set_collision_mask(K_DUNYA|K_CAM|K_KAPI); b->set_use_continuous_collision_detection(true); Ref<PhysicsMaterial> m; m.instantiate(); m->set_bounce(.34f); m->set_friction(.75f); b->set_physics_material_override(m); b->set("angular_damp",1.6f); b->set("linear_damp",.12f); Ref<SphereShape3D> s; s.instantiate(); s->set_radius(.034f); CollisionShape3D *c=memnew(CollisionShape3D); c->set_shape(s); b->add_child(c); if(model.is_null()) model=yukle<PackedScene>("res://silah/bomba.glb"); Node3D *g=Object::cast_to<Node3D>(model->instantiate()); b->add_child(g); if(Node *h=g->find_child("halka",true,false)) Object::cast_to<Node3D>(h)->set_visible(false); b->set_position(p); ata->add_child(b); b->set_linear_velocity(v); b->set_angular_velocity({rasgele(-9,9),rasgele(-4,4),rasgele(-9,9)}); b->onV=v; hepsi.push_back(b); return b; }
void Bomba::_physics_process(double dt_){ float dt=dt_; if(patladi) return; fitil-=dt; sesT-=dt; Vector3 v=get_linear_velocity(); if((v-onV).length()>1.1f+9.8f*dt&&sesT<=0){ sesT=.09f; Efekt::i->cal("bomba/sek"+std::to_string(UtilityFunctions::randi_range(0,2)),get_global_position(),std::min(2.f,-10+(float)(v-onV).length()*2),rasgele(.92f,1.08f),5); } onV=v; if(fitil<=0) patla(); }
void Bomba::patla(){ patladi=true; patlayan++; Efekt *E=Efekt::i; Vector3 p=get_global_position()+Vector3(0,.12f,0); auto s=get_world_3d()->get_direct_space_state(); auto acik=[&](Vector3 q){ return s->intersect_ray(PhysicsRayQueryParameters3D::create(p,q,K_DUNYA|K_KAPI)).is_empty(); }; { TypedArray<Node> l=get_tree()->get_nodes_in_group("canli_hedef"); for(int i=0;i<l.size();i++){ Node3D *g=Object::cast_to<Node3D>(l[i]); if(!g||g->has_meta("kilit")) continue; float m=g->get_global_position().distance_to(p); if(m<5.5f) g->set_meta("can",(float)(double)g->get_meta("can")-300*(1-m/5.5f)); } }
  E->patlama(p); { Dictionary r=s->intersect_ray(PhysicsRayQueryParameters3D::create(p,p-Vector3(0,.9f,0),K_DUNYA)); if(!r.is_empty()) E->leke("yanik",r["position"],r["normal"],rasgele(2.4f,2.9f)); for(int i=0;i<9;i++){ Vector3 d=Vector3(rasgele(-1,1),rasgele(-.1f,.6f),rasgele(-1,1)).normalized(); Dictionary q=s->intersect_ray(PhysicsRayQueryParameters3D::create(p,p+d*6,K_DUNYA)); if(!q.is_empty()&&(float)((Vector3)q["position"]-p).length()>.5f) E->leke("delik_beton",q["position"],q["normal"],rasgele(.06f,.15f)); } }
  for(auto z:std::vector<Dusman*>(Dusman::hepsi)) z->patlama(p,acik); if(Oyuncu *o=Dusman::oyuncu){ float m=o->goz().distance_to(p); bool a=acik(o->goz()-Vector3(0,.3f,0))||acik(o->goz()); o->patlama(p,m,a); }
  Kapi::patla(p,4.6f); { TypedArray<Node> l=get_tree()->get_nodes_in_group("patlar"); for(int i=0;i<l.size();i++) if(auto n=Object::cast_to<Node3D>(l[i])) if(n->get_global_position().distance_to(p)<3.4f) tup(n); } Kirik::patla(get_parent(),p,5.2f); if(!dusmanin) Dusman::ses(p,Denge::d.sesPatlama,true); queue_free(); }

void Bomba::tup(Node *n){ if(!n->has_meta("patlar")) return; n->remove_meta("patlar"); Node3D *g=Object::cast_to<Node3D>(n); Vector3 p=g->get_global_position()+Vector3(0,.35f,0); Efekt::i->sac("ates",p,Vector3(0,1,0)); at(Dusman::oyuncu->get_parent(),p,Vector3(),.10f,false); if(auto c=Object::cast_to<CollisionObject3D>(n)) c->set_collision_layer(0); g->set_visible(false); }
