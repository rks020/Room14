#pragma once
// Metal disindaki her esya: gurultulu Voronoi hucrelerine bolunur (yirtik kenar), vuruldugu yerden kopar, desteksiz kalan duser, icinden kagit sacilir
#include "ortak.h"
#include <godot_cpp/classes/rigid_body3d.hpp>
#include <godot_cpp/classes/multi_mesh.hpp>
#include <godot_cpp/classes/multi_mesh_instance3d.hpp>
#include <godot_cpp/classes/convex_polygon_shape3d.hpp>
#include <atomic>
#include <memory>
#include <unordered_map>
namespace dgl{ struct V{ Vector3 p,w,n; float t[4]; Vector2 u,u2; Color c; }; struct Uc{ V v[3]; int s; }; }
class Dagil{
public: enum Tur{ KARTON,KAGIT,AHSAP,KUMAS,PLASTIK,CAM,TAS,BITKI };
  struct Hucre{ std::vector<dgl::Uc> u; AABB k; std::vector<Vector3> kab; Vector3 mer,s; std::vector<int> kom; bool day=false; std::string tip; Tur tur=KARTON; Ref<ArrayMesh> m; Ref<ConvexPolygonShape3D> sek; std::vector<Hucre> alt; bool altHazir=false; };
  struct Model{ std::string ad; Tur tur=AHSAP; bool oge=false,duvar=false,kitap=false,su=false; std::vector<dgl::Uc> ham,metal; std::vector<std::string> yuzAd; std::vector<Hucre> h; std::vector<dgl::Uc> gov; Ref<ArrayMesh> gm; std::vector<AABB> govK; std::vector<Ref<Material>> mal; std::atomic<int> durum{0}; size_t yapilan=0; AABB kutu; Vector3 olcu{1,1,1}; float cs=.3f; };
private: struct Nesne{ PhysicsBody3D *g; Model *m; std::vector<uint64_t> gorsel; std::vector<int> ogeNo; std::vector<CollisionShape3D*> cs; std::vector<MeshInstance3D*> mi; std::vector<float> can; std::vector<char> var; bool acik=false; int kalan=0; };
  struct Serbest{ uint64_t id; Model *m; int i; float can,yas; Vector3 v; }; struct Bekle{ uint64_t id; int i; float t,h; Vector3 p,d; };
  struct Yaprak{ Vector3 p,v,w; Basis b; float yas=0,ray=0,egri=.1f; bool dur=true; int tip=0; };
  static std::map<std::string,std::unique_ptr<Model>> modeller; static std::unordered_map<uint64_t,Nesne> hepsi; static std::vector<Serbest> serb; static std::vector<Bekle> kuyruk; static std::vector<Yaprak> yap; static size_t yapSira; static MultiMeshInstance3D *yapG; static Ref<MultiMesh> yapM; static int hak;
  static void isle(Model *m); static void bekleHazir(Model *m); static Ref<ArrayMesh> ag(const std::vector<dgl::Uc> &u,Vector3 mer,const Model *m,Tur t); static void hazirMesh(Model *m,Hucre &h); static void ac(Nesne &n); static void kopar(Nesne &n,int i,Vector3 p,Vector3 d,float guc,bool toplu=false); static void birak(Nesne &n,int i,Vector3 v,bool mermi); static void destek(Nesne &n); static void parcala(Node *ata,Model *m,Hucre &h,Transform3D T,Vector3 v0,Vector3 p,Vector3 d,float guc); static void efekt(Tur t,Vector3 p,Vector3 d,bool buyuk,const Model *m); static float canOf(const Hucre &h);
public: static int kopan;
  static bool tanimli(const std::string &ad); static void ekle(StaticBody3D *g,const std::string &ad,const std::vector<MeshInstance3D*> &mi,const std::vector<Ref<Material>> &mal,const std::vector<std::string> &yuzAd,bool duvar,const std::vector<int> &ogeNo={},const std::vector<std::pair<int,std::string>> &tipler={},int turZor=-1);
  static bool bizim(Node *c); static float vur(Node *c,Vector3 p,Vector3 d,float h,bool sessiz=false); // donus: merminin kalan gucu orani (0 durdu)
  static void patla(Vector3 p,float r); static void adim(float dt); static void temizle(); static void kagitSac(Vector3 p,Vector3 d,int n,float guc,Vector3 yari=Vector3(.1f,.05f,.1f)); static int sayi(){ return (int)hepsi.size(); } static int yaprakSay(){ return (int)yap.size(); } static bool hazirMi(); static std::vector<std::pair<Node3D*,std::string>> liste(); static void tasi(Node *eski,PhysicsBody3D *yeni); /* duragan govdeden hareketliye */ static float oran(Node *g); /* yerinde kalan parca orani */ static bool bos(Node *g); /* butun parcalari gitti */ static void dok(Node *g,Vector3 v); /* devrilen arabanin yuku dokulur */ static Node3D *bulAd(const std::string &ad); };
