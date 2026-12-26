// Yagmur: tek cizimlik cogul ag, konum golgelendiricide hesaplanir (islemci ve parcacik benzetimi yok).
#include "seviye.h"
#include "ortak.h"
#include <godot_cpp/classes/multi_mesh.hpp>
#include <godot_cpp/classes/multi_mesh_instance3d.hpp>
#include <godot_cpp/classes/quad_mesh.hpp>
#include <godot_cpp/classes/plane_mesh.hpp>
#include <godot_cpp/classes/shader.hpp>
#include <godot_cpp/classes/shader_material.hpp>
#include <godot_cpp/classes/noise_texture2d.hpp>
#include <godot_cpp/classes/fast_noise_lite.hpp>
using namespace godot;
static Ref<ShaderMaterial> golge(const char *ad){ Ref<ShaderMaterial> m; m.instantiate(); m->set_shader(yukle<Shader>(String("res://efekt/")+ad+".gdshader")); return m; }
void Seviye::yagmur(Node *ata,Vector3 alt,Vector3 ust,int n,Vector3 hucre,const std::vector<YagIsik> &isik,bool sicra){
  for(int k=0;k<(sicra?2:1);k++){ Ref<ShaderMaterial> m=golge(k?"sicrama":"yagmur"); m->set_shader_parameter("alt",alt); m->set_shader_parameter("ust",ust); m->set_shader_parameter("hucre",hucre); PackedVector4Array a,b; for(size_t i=0;i<isik.size()&&i<6;i++){ a.push_back(Vector4(isik[i].p.x,isik[i].p.y,isik[i].p.z,isik[i].sonme)); b.push_back(Vector4(isik[i].c.r,isik[i].c.g,isik[i].c.b,isik[i].guc)); } m->set_shader_parameter("isikN",(int)a.size()); if(a.size()){ m->set_shader_parameter("isik",a); m->set_shader_parameter("renk",b); }
    Ref<QuadMesh> q; q.instantiate(); q->set_material(m); Ref<MultiMesh> c; c.instantiate(); c->set_transform_format(MultiMesh::TRANSFORM_3D); c->set_use_custom_data(true); c->set_mesh(q); int s=k?n/4:n; c->set_instance_count(s); PackedFloat32Array v; v.resize(s*16); float *w=v.ptrw(); for(int i=0;i<s;i++,w+=16){ for(int j=0;j<12;j++) w[j]=j==0||j==5||j==10?1:0; for(int j=12;j<16;j++) w[j]=rasgele(0,1); } c->set_buffer(v); c->set_custom_aabb(AABB(alt,ust-alt));
    MultiMeshInstance3D *g=memnew(MultiMeshInstance3D); g->set_name(k?"sicrama":"yagmur"); g->set_multimesh(c); g->set_cast_shadows_setting(GeometryInstance3D::SHADOW_CASTING_SETTING_OFF); g->set_gi_mode(GeometryInstance3D::GI_MODE_DISABLED); ata->add_child(g); } }
void Seviye::islakZemin(Node *ata,Vector3 a,Vector3 b,float birikinti){ static const char *AD="islak"; Ref<ShaderMaterial> m=golge(AD); Ref<FastNoiseLite> f; f.instantiate(); f->set_frequency(.012f); f->set_seed(14); Ref<NoiseTexture2D> t; t.instantiate(); t->set_width(256); t->set_height(256); t->set_seamless(true); t->set_noise(f); m->set_shader_parameter("gur",t); m->set_shader_parameter("birikinti",birikinti); Ref<PlaneMesh> p; p.instantiate(); p->set_size({std::abs(b.x-a.x),std::abs(b.z-a.z)}); p->set_material(m); MeshInstance3D *g=memnew(MeshInstance3D); g->set_name("islak"); g->set_mesh(p); g->set_position((a+b)*.5f); g->set_cast_shadows_setting(GeometryInstance3D::SHADOW_CASTING_SETTING_OFF); ata->add_child(g); }
void Seviye::camDamla(Node *ata,Vector3 a,Vector3 b){ Vector3 d=(b-a).abs(); bool x=d.x>d.z; Ref<QuadMesh> q; q.instantiate(); q->set_size({x?d.x:d.z,d.y}); q->set_material(golge("camdamla")); MeshInstance3D *g=memnew(MeshInstance3D); g->set_name("camdamla"); g->set_mesh(q); g->set_position((a+b)*.5f); if(!x) g->set_rotation({0,float(Math::PI)*.5f,0}); g->set_cast_shadows_setting(GeometryInstance3D::SHADOW_CASTING_SETTING_OFF); ata->add_child(g); }
