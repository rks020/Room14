#pragma once
// Hikaye: telsiz replikleri, altyazi, giris ve bitis sinematigi
#include "ortak.h"
#include "ayar.h"
#include <godot_cpp/classes/camera3d.hpp>
#include <godot_cpp/classes/omni_light3d.hpp>
#include <godot_cpp/classes/audio_stream_player.hpp>
class Seviye; class Dusman; class Oyuncu;
struct Replik{ const char *id,*kim,*tr,*en; };
struct Telsiz{ static std::vector<const Replik*> sira; static const Replik *simdi; static float kalan,bosluk; static uint64_t calan; static Node *ata;
  static const Replik *bul(const char *id); static void oynat(const char *id); static void sustur(); static void duraklat(bool d); static void adim(float ham); static float sure(const char *id); static bool bos(){ return !simdi&&sira.empty(); } static String kim(const Replik *r); static Color renk(const Replik *r); };
class Sinema : public Node3D{ GDCLASS(Sinema,Node3D)
  Camera3D *kam=nullptr; Seviye *sev=nullptr; int cekim=-1,tur=0; float t=0,T=0,boy=0; bool soyledi=false,yandi=false,atesli=false; std::vector<Dusman*> tim; std::vector<Node3D*> katIsik; Node3D *flas=nullptr; OmniLight3D *simsek=nullptr,*kizil=nullptr; float simT=1.5f,atT=0; int sonuk=0; void kule(); void salon(); void gec(int c); void yanipSon(float dt);
protected: static void _bind_methods(){}
public: bool bitti=false; float karart=1,rec=0,parazit=0,bant=1; String baslik,alt; float baslikA=0; void kur(Seviye *s,int tur); void adim(float ham); void atla(); int cekimNo() const{ return cekim; } void cekimeGit(int c){ gec(c); } };
struct Tetik{ int kat,oda; const char *id[3]; }; extern const Tetik TETIK[]; extern const int TETIK_N; // oda: -1 kapi acilinca, -2 bant kaydi
