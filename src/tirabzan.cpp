// Korkuluk: egime paralel tek parca boru tirabzan, dikme, orta ve alt ray, taban pulu, duvar baglantisi.
#include "seviye.h"
#include "ortak.h"
#include <godot_cpp/classes/array_mesh.hpp>
#include <godot_cpp/classes/surface_tool.hpp>
#include <godot_cpp/classes/mesh_instance3d.hpp>
#include <godot_cpp/classes/static_body3d.hpp>
#include <godot_cpp/classes/collision_shape3d.hpp>
#include <godot_cpp/classes/box_shape3d.hpp>
#include <godot_cpp/classes/standard_material3d.hpp>
#include <godot_cpp/classes/texture2d.hpp>
#include <godot_cpp/classes/packed_scene.hpp>
#include <godot_cpp/classes/decal.hpp>
#include <cmath>
using namespace godot;
namespace {
// Yol boyunca kesintisiz boru; koselerde gonyeli birlesir, uclari kapali
void boruAg(SurfaceTool *st,const std::vector<Vector3> &yol,float r,int dilim){
  const int n=(int)yol.size(); if(n<2) return; std::vector<std::vector<Vector3>> hal(n),nor(n); std::vector<float> u(n,0);
  Vector3 d0=(yol[1]-yol[0]).normalized(),yan=std::fabs(d0.y)>.95f?Vector3(1,0,0):d0.cross(Vector3(0,1,0)).normalized();
  for(int i=0;i<n;i++){ Vector3 a=i?(yol[i]-yol[i-1]).normalized():d0,b=i<n-1?(yol[i+1]-yol[i]).normalized():a,o=(a+b).normalized(); if(i) u[i]=u[i-1]+yol[i].distance_to(yol[i-1]);
    yan=(yan-a*yan.dot(a)).normalized(); Vector3 ust=yan.cross(a).normalized(); float k=std::max(.35f,(float)o.dot(a));
    for(int j=0;j<=dilim;j++){ float t=float(Math::TAU)*j/dilim; Vector3 m=yan*std::cos(t)+ust*std::sin(t),q=m*r; q-=a*(q.dot(o)/k); hal[i].push_back(yol[i]+q); nor[i].push_back((m-o*m.dot(o)).normalized()); } yan=(yan-b*yan.dot(b)).normalized(); }
  auto ko=[&](int i,int j){ st->set_normal(nor[i][j]); st->set_uv(Vector2(float(j)/dilim*r*6.283f,u[i])); st->add_vertex(hal[i][j]); };
  for(int i=0;i<n-1;i++) for(int j=0;j<dilim;j++){ ko(i,j); ko(i,j+1); ko(i+1,j); ko(i+1,j); ko(i,j+1); ko(i+1,j+1); }
  for(int s=0;s<2;s++){ int i=s?n-1:0; Vector3 N=s?(yol[n-1]-yol[n-2]).normalized():-d0; for(int j=0;j<dilim;j++){ Vector3 p[3]={yol[i],hal[i][s?j:j+1],hal[i][s?j+1:j]}; if((p[1]-p[0]).cross(p[2]-p[0]).dot(N)>0) std::swap(p[1],p[2]); for(auto &q:p){ st->set_normal(N); st->set_uv(Vector2(q.x,q.z)); st->add_vertex(q); } } } }
}
// yol: korkulugun taban cizgisi (yerel, basamak burnu hizasi). duvar: yolun ucu duvara dayaniyorsa pul konur (1 bas, 2 son)
void Seviye::tirabzan(const std::vector<Vector3> &yol,float yuk,float aralik,int duvar,const std::function<float(Vector3)> &zemin){
  if(yol.size()<2) return; std::vector<Vector3> g; for(auto &p:yol) g.push_back(T(p)-ofs);
  Ref<SurfaceTool> st; st.instantiate(); st->begin(Mesh::PRIMITIVE_TRIANGLES);
  for(auto q:{Vector2(yuk,.024f),Vector2(yuk*.56f,.011f),Vector2(.16f,.011f)}){ std::vector<Vector3> h; for(auto &p:g) h.push_back(p+Vector3(0,q.x,0)); boruAg(st.ptr(),h,q.y,q.y>.02f?14:8); }
  for(size_t i=0;i+1<g.size();i++){ Vector3 a=yol[i],b=yol[i+1]; float yt=Vector2(b.x-a.x,b.z-a.z).length(); int n=std::max(1,(int)std::lround(yt/aralik));
    for(int j=i?1:0;j<=n;j++){ if((duvar&1)&&!i&&!j) continue; if((duvar&2)&&i+2==g.size()&&j==n) continue; Vector3 p=a.lerp(b,(float)j/n); float z=zemin?zemin(p):p.y; Vector3 u=T(p)-ofs,t(u.x,z,u.z); boruAg(st.ptr(),{t,u+Vector3(0,yuk,0)},.018f,10); boruAg(st.ptr(),{t,t+Vector3(0,.012f,0)},.052f,14); } }
  for(int s=0;s<2;s++) if(duvar&(1<<s)){ Vector3 p=s?g.back():g.front(),d=(s?p-g[g.size()-2]:p-g[1]).normalized(); d.y=0; d=d.normalized(); p.y+=yuk; boruAg(st.ptr(),{p-d*.014f,p},.05f,14); }
  st->generate_tangents(); MeshInstance3D *m=memnew(MeshInstance3D); m->set_name("tirabzan"); m->set_mesh(st->commit()); { Ref<Resource> &r=Depo::k["tirabzan"]; if(r.is_null()){ Ref<StandardMaterial3D> x; x.instantiate(); auto d=[](const char *a){ return yukle<Texture2D>(String("res://doku/tirabzan_")+a+".jpg"); }; x->set_texture(BaseMaterial3D::TEXTURE_ALBEDO,d("Color")); x->set_feature(BaseMaterial3D::FEATURE_NORMAL_MAPPING,true); x->set_texture(BaseMaterial3D::TEXTURE_NORMAL,d("NormalGL")); x->set_texture(BaseMaterial3D::TEXTURE_ROUGHNESS,d("Roughness")); x->set_metallic(.55f); x->set_uv1_scale(Vector3(3,3,1)); r=x; } m->set_material_override(r); } m->set_position(ofs); kok->add_child(m);
  // yalniz karakter govdesini tutar; mermi ve bakis gecer
  StaticBody3D *k=memnew(StaticBody3D); k->set_collision_layer(K_KGOV); k->set_collision_mask(0); kok->add_child(k);
  for(size_t i=0;i+1<g.size();i++){ Vector3 a=g[i],b=g[i+1],d=b-a; Ref<BoxShape3D> s; s.instantiate(); s->set_size({.05f,yuk,d.length()}); CollisionShape3D *c=memnew(CollisionShape3D); c->set_shape(s); Vector3 z=d.normalized(),x=Vector3(0,1,0).cross(z).normalized(); c->set_transform(Transform3D(Basis(x,z.cross(x),z),ofs+(a+b)*.5f+Vector3(0,yuk*.5f,0))); k->add_child(c); } }

Node3D *Seviye::parca(const char *ad,Vector3 p,float aci){ Ref<PackedScene> s=yukle<PackedScene>(String("res://mob/")+ad+".glb"); if(s.is_null()) return nullptr; Node3D *n=Object::cast_to<Node3D>(s->instantiate()); if(!n) return nullptr; n->set_position(T(p)); n->set_rotation_degrees({0,aci,0}); kok->add_child(n); return n; }
// Sokagin yan duvari: pencere bosluklari, gercek pencereler, yagmur olugu, silme, klima ve su izleri
void Seviye::sokakDuvar(float s,float W,float L){ const float x=s*W,a=3.4f,b=5.f; auto dv=[&](float y0,float y1,float z0,float z1){ kutu("tugla",{x-.15f,y0,z0},{x+.15f,y1,z1}); }; kutu("supurgelik",{x-.162f,0,-L},{x+.162f,.1f,3}); dv(0,a,-L,3); dv(b,7,-L,3); float z=-L; for(int i=2;i>=-1;i--){ float o=i<0?3:-2.f-i*3.2f-.6f; dv(a,b,z,o); z=o+1.2f; }
  const float yuz=T(Vector3(x,0,0)).x>ofs.x?-90:90; auto yer=[&](float y_,float z_){ return Vector3(s*(W-.15f),y_,z_); }; static const char *AD[2][3]={{"pencere_sokak_jaluzi","pencere_sokak_perde","pencere_sokak_kirik"},{"pencere_sokak_perde","pencere_sokak_jaluzi","pencere_sokak_perde"}};
  for(int i=0;i<3;i++){ const float zc=-2.f-i*3.2f; if(Node3D *p=parca(AD[s>0][i],yer(4.2f,zc),yuz)){ const bool yanik=i==1; for(const char *q:{"isik","sonuk"}) if(auto n=Object::cast_to<Node3D>(p->find_child(q,true,false))) n->set_visible((q[0]=='i')==yanik); if(yanik){ OmniLight3D *l=memnew(OmniLight3D); l->set_position(T(Vector3(s*(W-.75f),4.1f,zc))); l->set_color(Color(1,.72f,.40f)); l->set_param(Light3D::PARAM_RANGE,3.2f); l->set_param(Light3D::PARAM_ENERGY,.7f); kok->add_child(l); } }
    StaticBody3D *g=memnew(StaticBody3D); g->set_collision_layer(K_DUNYA); g->set_collision_mask(0); g->set_meta("yuzey","cam"); Ref<BoxShape3D> k; k.instantiate(); k->set_size({.2f,1.6f,1.2f}); CollisionShape3D *c=memnew(CollisionShape3D); c->set_shape(k); g->add_child(c); g->set_position(T(Vector3(x,4.2f,zc))); kok->add_child(g);
    Decal *d=memnew(Decal); d->set_texture(Decal::TEXTURE_ALBEDO,yukle<Texture2D>(String("res://doku/kir_akma_")+String::num_int64(i+1)+".png")); d->set_size({1.5f,.5f,2.2f}); d->set_position(T(yer(2.15f,zc))); d->set_basis(Basis(Vector3(0,1,0),Math::deg_to_rad(yuz))*Basis(Vector3(1,0,0),float(Math::PI)*.5f)); d->set_modulate(Color(1,1,1,.8f)); d->set_enable_distance_fade(true); d->set_distance_fade_begin(22); kok->add_child(d); }
  parca("duvar_oluk",yer(0,-3.6f),yuz); parca("duvar_oluk",yer(0,.6f),yuz); parca("duvar_klima",yer(3.0f,-6.75f),yuz); parca("duvar_kutu",yer(0,1.6f),yuz); for(int i=0;i<14;i++) parca("duvar_silme",yer(6.35f,-L+.5f+i),yuz); }
