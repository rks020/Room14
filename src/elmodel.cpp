#include "elmodel.h"
#include <godot_cpp/classes/animation_player.hpp>
#include <godot_cpp/classes/animation_library.hpp>
static Node *ara(Node *n,const String &ad){ if(String(n->get_name())==ad) return n; for(int i=0;i<n->get_child_count();i++) if(Node *r=ara(n->get_child(i),ad)) return r; return nullptr; }
Node3D *ElModel::parca(const char *ad) const{ return Object::cast_to<Node3D>(ara(kok,ad)); }
void ElModel::kur(Node3D *ata,const String &yol,float olcek,const char *govdeAd,std::vector<const char*> kilitAd,float kKapali,float kKilit){
  kok=memnew(Node3D); ata->add_child(kok);
  Node3D *r=Object::cast_to<Node3D>(yukle<PackedScene>(yol)->instantiate()); kok->add_child(r);
  r->set_transform(Transform3D(Basis(Vector3(0,1,0),float(Math::PI)).scaled(Vector3(olcek,olcek,olcek)),Vector3()));
  TypedArray<Node> ap=r->find_children("*","AnimationPlayer",true,false); if(ap.is_empty()){ UtilityFunctions::printerr("ANIMASYON YOK ",yol); return; }
  AnimationPlayer *p=Object::cast_to<AnimationPlayer>(ap[0]); PackedStringArray l=p->get_animation_list(); an=p->get_animation(l[0]); Node *ak=p->get_node<Node>(p->get_root_node());
  TypedArray<Node> sk=r->find_children("*","Skeleton3D",true,false); if(!sk.is_empty()) isk=Object::cast_to<Skeleton3D>(sk[0]);
  for(int i=0;i<an->get_track_count();i++){ Iz z; z.no=i; z.tip=an->track_get_type(i); if(z.tip!=Animation::TYPE_POSITION_3D&&z.tip!=Animation::TYPE_ROTATION_3D) continue;
    NodePath y=an->track_get_path(i); if(y.get_subname_count()>0){ z.kemik=isk?isk->find_bone(y.get_concatenated_subnames()):-1; if(z.kemik<0) continue; }
    else { z.n=Object::cast_to<Node3D>(ak->get_node_or_null(y)); if(!z.n) continue; for(const char *k:kilitAd) if(String(z.n->get_name())==k) z.kilitli=true; }
    for(int k=0;k<2;k++){ float s=(k?kKilit:kKapali)/30.f; if(z.tip==Animation::TYPE_POSITION_3D) z.kv[k]=an->position_track_interpolate(i,s); else z.kq[k]=an->rotation_track_interpolate(i,s); }
    iz.push_back(z); }
  memdelete(p); govde=parca(govdeAd); if(!govde) UtilityFunctions::printerr("GOVDE YOK ",govdeAd);
  TypedArray<Node> ml=r->find_children("*","MeshInstance3D",true,false);
  for(int i=0;i<ml.size();i++){ MeshInstance3D *m=Object::cast_to<MeshInstance3D>(ml[i]); m->set_cast_shadows_setting(GeometryInstance3D::SHADOW_CASTING_SETTING_OFF); m->set_layer_mask(2); m->set_extra_cull_margin(8); m->set_ignore_occlusion_culling(true);
    for(int s=0;s<m->get_mesh()->get_surface_count();s++){ Ref<StandardMaterial3D> x=m->get_mesh()->surface_get_material(s); if(x.is_null()) continue; x=x->duplicate(); x->set_flag(BaseMaterial3D::FLAG_USE_FOV_OVERRIDE,true); x->set_flag(BaseMaterial3D::FLAG_USE_Z_CLIP_SCALE,true); x->set_z_clip_scale(.4f); mat.push_back(x); m->set_surface_override_material(s,x); } }
  UtilityFunctions::print("EL MODEL ",yol," iz ",(int)iz.size()," sure ",an->get_length()," malzeme ",(int)mat.size());
  oyna(0,0,1,0); kT=1; kS=0; uygula(); govde0=govdeKok(); }
void ElModel::fov(float f){ for(auto &m:mat) m->set_fov_override(f); }
Transform3D ElModel::govdeKok() const{ Transform3D g; Node3D *n=govde; while(n&&n!=kok){ g=n->get_transform()*g; n=Object::cast_to<Node3D>(n->get_parent()); } g.basis=g.basis.orthonormalized(); return g; }
void ElModel::oyna(float a,float b,float h,float karisim,bool d){ for(auto &z:iz){ z.v0=z.v; z.q0=z.q; } ilk=t=a; son=b; hiz=h; kT=0; kS=karisim; dongu=d; bitti=false; }
void ElModel::adim(float dt){ kT+=dt; if(!bitti){ t+=dt*30*hiz; if(t>=son){ if(dongu) t=ilk+std::fmod(t-ilk,std::max(1.f,son-ilk)); else { t=son; bitti=true; } } } uygula(); }
void ElModel::uygula(){ float w=kS<=0?1:Math::clamp(kT/kS,0.f,1.f); w=w*w*(3-2*w); double s=t/30.0;
  for(auto &z:iz){ bool kl=kilit>=0&&z.kilitli;
    if(z.tip==Animation::TYPE_POSITION_3D){ Vector3 v=kl?z.kv[kilit]:an->position_track_interpolate(z.no,s); if(w<1) v=z.v0.lerp(v,w); z.v=v; if(z.n) z.n->set_position(v); else isk->set_bone_pose_position(z.kemik,v); }
    else { Quaternion q=kl?z.kq[kilit]:an->rotation_track_interpolate(z.no,s); if(w<1) q=z.q0.slerp(q,w); z.q=q; if(z.n) z.n->set_quaternion(q); else isk->set_bone_pose_rotation(z.kemik,q); } } }
