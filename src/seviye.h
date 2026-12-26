#pragma once
#include <godot_cpp/classes/shader_material.hpp>
#include <godot_cpp/classes/omni_light3d.hpp>
#include <godot_cpp/classes/spot_light3d.hpp>
#include <godot_cpp/classes/gpu_particles3d.hpp>
#include <godot_cpp/classes/particle_process_material.hpp>
#include <godot_cpp/classes/cylinder_mesh.hpp>
#include <godot_cpp/classes/cylinder_shape3d.hpp>
#include <godot_cpp/classes/quad_mesh.hpp>
#include <godot_cpp/classes/curve.hpp>
#include <godot_cpp/classes/curve_texture.hpp>
#include <godot_cpp/classes/environment.hpp>
#include <godot_cpp/classes/rigid_body3d.hpp>
#include "ortak.h"
#include "kapi.h"
struct Siper{ Vector3 yer, yon; bool alcak; };
enum OdaTip{ O_ASANSOR,O_KORIDOR,O_OFIS,O_ARSIV,O_SUNUCU,O_LAB,O_KAFE,O_MAKINE,O_YONETICI,O_MERB,O_MERS,O_GIRIS,O_CEKIRDEK,O_LOBI,O_SONASANSOR,
  O_SOKAK,O_GUVENLIK,O_HUCRE,O_KUTUPHANE,O_MUTFAK,O_KAZAN,O_TOPLANTI,O_STUDYO,O_ZIGZAG,O_KLINIK,O_GALERI,O_DEPO, O_XYUK,O_XSAFT,O_XGONDOL,O_XCOKUK,O_XGORKEM, O_BYUK,O_BSAFT,O_BGONDOL,O_BCOKUK,O_BGORKEM };
struct KatTanim{ const char *tr,*en,*saat; std::vector<int> oda; int tema; int karanlik; }; // karanlik: 0 normal, 1 los, 2 zifiri
struct Dogus{ Vector3 p; float yaw; };
struct Oda{ float h=0; const char *duv=nullptr; int tip=0; float z0=0,z1=0,en=5; bool tas=false; Node3D *kok=nullptr; std::vector<Dogus> dogus; std::vector<Kapi*> cikis; Vector3 kapi2; float kapi2G=0; }; // kapi2: sonraki odaya acilan ikinci kapi, kapi2G 0: yok
struct Alinan{ Node3D *g; int tur; bool alindi=false; }; // 0 saglik, 1 muhimmat, 2 can ignesi (tasinan doluysa saglik)
extern const KatTanim KATLAR[15];
class Seviye : public Node3D{ GDCLASS(Seviye,Node3D)
  struct Yapi{ const char *yuzey="beton"; Ref<SurfaceTool> st; Ref<StandardMaterial3D> mat; StaticBody3D *govde=nullptr; float olcek=2; bool carp=true,dolu=false; };
  std::map<std::string,Yapi> y; std::map<std::string,AABB> kutular;
  void malzeme(const char *ad,const char *doku,float olcek,Color renk,float purluz,float metal,const char *yuzey,bool carp=true);
  std::map<std::string,Ref<ShaderMaterial>> gm; Ref<Material> gor(const std::string &ad,int tur=0,const char *model=nullptr);
  Node3D *kok=nullptr; bool ayna=false; int tema=0,karanlik=0; float hx(float x) const{ return ayna?-x:x; } Vector3 T(Vector3 p) const{ return Vector3(hx(p.x),p.y,p.z)+ofs; }
  void odaBasla(int tip,float yerelZ,float boy,float en,bool tas); void ara(float z,float W,float H,Kapi::Tur t,bool cift,int oda,float x2=0,float g2=0); void dogusKoy(float x,float z,float yaw=0); RigidBody3D *koy(const char *ad,float x,float y,float z,float a);
  Node3D *parca(const char *ad,Vector3 p,float aci); /* cok dugumlu glb: sahne olarak */ void sokakDuvar(float s,float W,float L); void tirabzan(const std::vector<Vector3> &yol,float yuk,float aralik,int duvar=0,const std::function<float(Vector3)> &zemin=nullptr); void merdiven(bool son); void giris(); void lobi(bool yeni); void asansor(); void koridor(bool yeni); void koridorOdalar(); void ofis(bool yeni,bool yanik); void arsiv(); void sunucu(); void lab(bool kapsul); void kafe(); void makine(); void yonetici(); void cekirdek(); void malzemeler(); void yangin(float x,float z,float boy); void tup(float x,float z); void varil(float x,float z); void silindir(const char *m,Vector3 p,float r,float h,int kat,const char *yuzey,Vector3 don=Vector3()); void al(int tur,float x,float y,float z); void kapsul(float x,float z,bool acik);
  bool sonukMob=false; Node3D *mob(const char *ad,Vector3 p,float aci=0,float olcek=1,bool carp=true,const char *yuzey="metal"); void mobMalzemeler(int kat); void kabuk(const char *yer,const char *duvar,const char *tav,float W,float H,float L); SpotLight3D *isikKoy(Vector3 p,float g,bool golge,Color c=Color(.9f,.95f,1),float menzil=7.5f,float ac=66); OmniLight3D *nokta(Vector3 p,float g,Color c,float r); void gomLamba(Vector3 a,Vector3 b,Light3D *l); void sarkit(float x,float z,float H,bool ux,float g,bool golge); void kure_(float x,float z,float H,float g,bool golge); void acikTavan(float W,float H,float L); void citaDuvar(float x,float z0,float z1,float H,float yon); void rampa(float x0,float x1,float z0,float z1,float Y,const char *yz); void engel(Vector3 a,Vector3 b); void bantKoy(float x,float yy,float z); void sehir(float z,float yon);
  void sokak(); void guvenlik(); void hucre(); void kutuphane(); void mutfak(); void kazan(); void toplanti(); void studyo(); void zigzag(); void klinik(); void galeri(); void depo(); void xYuk(); void xSaft(); void xGondol(); void xCokuk(); void xGorkem(); void bYuk(); void bSaft(); void bGondol(); void bCokuk(); void bGorkem();
  void kutu(const char *m,Vector3 a,Vector3 b); Node3D *kirKutu(const char *m,std::initializer_list<std::pair<Vector3,Vector3>> L,int tur); // tek parca, kirilabilir
  void duvarX(const char *m,float x0,float x1,float z,float kal,float h);
  void duvarZ(const char *m,float z0,float z1,float x,float kal,float h);
  void panel(Vector3 p,bool uzunX,float guc,bool golge,bool bozuk=false);
  void masaustu(float x,float z,int no); Node3D *kapiIsik(Vector3 p,const char *ad); Node3D *levha(const char *m,Vector3 a,Vector3 b,const char *yuzey,int katman);  void ortam(); void bitir();
protected: static void _bind_methods(){}
public:
  Node3D *plat=nullptr,*platKapi=nullptr; Vector3 platA,platB,merdP,cikisNok; float merdUst=0; int cikisTur=0; // 0 merdiven/yok 1 yuk platformu 2 servis merdiveni 3 cephe asansoru 4 cokuk 5 buyuk merdiven
  std::vector<Siper> siperler; std::vector<Node3D*> bozukIsik; Node3D *kapiSol=nullptr,*kapiSag=nullptr;
  Node3D *esya(const String &ad,Vector3 p,float aci=0,float olcek=1,bool carp=true,const char *yuzey="metal");
  void kur(int kat=0); int katNo=0,cesitS[3]={}; Vector3 ofs; std::vector<Oda> odalar; std::vector<Alinan> alinanlar; std::vector<Node3D*> dugumler; Node3D *cekirdekG=nullptr; std::vector<Kapi*> kilitliler; Vector3 basYer{0,.05f,1.3f},bant{0,0,0}; float boy=38; Ref<Environment> cevre; Node3D *bantG=nullptr;
  struct KutuK{ AABB k; std::string m; }; static bool kayitAcik; static std::vector<KutuK> kutuKay; struct BoruK{ Vector3 a,b; float r; Node *n; }; static std::vector<BoruK> boruKay; /* yalniz --dz destek */ static Seviye *su; ~Seviye(){ if(su==this) su=nullptr; } void gorevEsya(int kat,int tip); Node3D *donat(Node3D *ata,const char *ad,const char *kemik); std::vector<Node3D*> salterler; Node3D *terminalG=nullptr; float sebeke=1;
  static std::vector<Vector3> zeminler; static bool tasMi(float z); int odaBul(float z) const; void gorunurluk(int oda); Ref<StandardMaterial3D> mat(const char *a){ return y[a].mat; } void raf(float x,float z); void boruX(float x,float yy,float z0,float z1,float r); void kizil(float x,float yy,float z); void sonAsansor(); void malzemelerKur(int kat); struct YagIsik{ Vector3 p; Color c; float guc,sonme; }; static void yagmur(Node *ata,Vector3 alt,Vector3 ust,int n,Vector3 hucre,const std::vector<YagIsik> &isik={},bool sicra=true); static void islakZemin(Node *ata,Vector3 a,Vector3 b,float birikinti); static void camDamla(Node *ata,Vector3 a,Vector3 b); void adim(float dt); std::vector<OmniLight3D*> atesler; std::vector<SpotLight3D*> donenler; bool bantVar=false; float saat=0; void isikMalzeme(const char *a,Color c,float g); void sahneKutu(Node3D *k,const char *m,Vector3 a,Vector3 b); // sinema dekoru
};
