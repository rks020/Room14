#pragma once
#include "elmodel.h"
#include "yuruyus.h"
#include "ayar.h"
#include <godot_cpp/classes/character_body3d.hpp>
#include <godot_cpp/classes/camera3d.hpp>
#include <godot_cpp/classes/spot_light3d.hpp>
#include <godot_cpp/classes/omni_light3d.hpp>
#include <godot_cpp/classes/input_event.hpp>
#include <godot_cpp/classes/capsule_shape3d.hpp>
struct Kare{ float a,b; }; struct DolumK{ float a,cik,tak,kilit,b; };
struct Silah{ ElModel m; Node3D *alev=nullptr; std::vector<Ref<StandardMaterial3D>> alevMat; Vector3 namlu,kovan,kalca,nisan,eksen; Kare ates,dur,indir,cek,cekTam,dipcik; DolumK bos,tak;
  int mermi=0,kap=0,yedek=0; float aralik=.1f,hasar=30,sacilma=.02f,tepme=1,atesHiz=2; bool oto=true,tabanca=false,pompa=false; int sacma=1; const char *ses,*sesT; SilahTip tip=S_TUFEK; float nisanHiz=13,donusHiz=1; float alevB=.62f,alevYan=1,alevS=.055f,alevIs=3.5f,yakin=12,kaldir=0,delme=.45f; Color alevR{3.6f,2.9f,2.3f}; bool nokta=false,durbun=false,surgu=false,tambur=false; int azami=100,alinan=30; const char *tr="",*en=""; };
const int SN=7;
struct Yay{ Vector3 x,v; void adim(float dt,float k,float c){ int n=std::max(1,(int)std::ceil(dt/.004f)); float h=dt/n; for(int i=0;i<n;i++){ v+=(-x*k-v*c)*h; x+=v*h; } } };
struct Tasima{ bool var=false; float can=100; int mermi[SN]={8,30,15,6,32,30,5},yedek[SN]={40,90,60,0,0,0,0},bomba=3,secili=0; bool sahip[SN]={1,1,1,0,0,0,0}; };
class Kapi;
class Oyuncu : public CharacterBody3D{ GDCLASS(Oyuncu,CharacterBody3D)
  enum Klip{ DUR,ATIS,DOLUM,INDIR,CEK,DIPCIK }; Klip klip=DUR; ElModel firlat; Node3D *bombaEl=nullptr,*bombaK=nullptr; int bombaKem=-1; float bombaT=-1,cinT=0; bool bombaCik=false; Vector3 ayniP; int bombaPar[3]={0,0,0}; void bombaAt(); void bombaAdim(float dt); Silah s[SN]; bool tamKes=false; int tamK=0; void tamburDolum(float dt); void yerdenAl(); Node3D *kolKok=nullptr; SpotLight3D *fener=nullptr; OmniLight3D *alevIsik=nullptr; CapsuleShape3D *kapsul=nullptr; Vector2 fare; Yay geri,don,bas; Yuruyus yur; Node3D *bedenK=nullptr; Skeleton3D *bedenI=nullptr; int pompaAs=9; bool fisek=false,yerde=true; float comelG=0,comelV=0,dusHiz=0; static int atisSay; void beden(); void sacmaAt(Vector3 nam,Vector3 ileri); void isinAt(Vector3 a0,Vector3 d,float kalan,Vector3 nam,int no,std::vector<class Dusman*> *vur); void pompaDolum(float dt); int alevNo=0; bool alevIlk=false;
  float bob=0,adimT=0,atesT=0,alevT=0,dolum=-1,degis=-1,comel=0,ads=0,geriCek=0,kos=0,tekmeT=9,sallan=0,kalpT=0,kuruT=0,sars=0,fovK=0,fovT=66,vmFov=54,sonAtes=9,isi=0,tutT=0,tirY=0; int secili=0,istenen=0,yanlis=0; float tamT=0,gec=0,yanT=0; bool tikG=false; /* tamT: tetik tamponu, gec: atis araligindan artan sure, tikG: bu karede gelen basma olayi */ bool oncekiAtes=false,bosDolum=false,dipVurdu=true; int dolumAsama=0; Vector2 gecik; std::map<int,bool> onceki;
  bool bas1(int tus); void ates(); void silahKur(); void el(float dt); void tekme(); void dipcikVur(); void durus(float karisim); void alevGuncelle(float dt); Vector3 dunya(Vector3 p) const;
protected: static void _bind_methods(){}
public: Camera3D *kam=nullptr; bool sahip[SN]={1,1,1,0,0,0,0}; int yakinSil=-1,yakinIx=-1; float bilT=0; String bil; Silah &sil(int i){ return s[i]; } int seciliNo() const{ return secili; } bool durbunde() const{ return s[secili].durbun&&ads>.86f&&!oldu; } void ver(int i,int mermi); bool dokunulmaz=false; /* kat gecisi ve final: hasar islemez */ bool egilK=false; int sipT=0,sipKilit=0; float egL=0,egHiz=0; float yakinK=0; void sarsinti(float k){ sars=std::max(sars,k); } Vector3 merdP; float merdUst=0,merdS=0; bool merdVar=false,tirmanir=false,tetikKilit=true; /* tetik birakilmadan ates yok */ float kapT=-1; bool kapVurdu=false; Vector3 kapH; float kapYaw=0; void kapiTekme(Vector3 yer,float yw){ if(kapT>=0) return; kapT=0; kapVurdu=false; kapH=yer; kapYaw=yw; } void elBirak(); Kapi *bakilan=nullptr; bool kilitliBak=false; void kaydet(Tasima &t) const; void al(const Tasima &t); void kapiAc(bool tekme); void siperBak(bool nis); bool botEgil=false,botNisanSip=false; /* sipT: 1 alcak siper, 2 sol kose, 3 sag kose */ float yaw=0,pitch=0,can=100,yavas=1,sonHasar=9,isabet=9,sesIzi=0,tirP=0; int bomba=3; float ayniYer=0,sagir=0; bool bombada() const{ return bombaT>=0; } void bombaAl(int n){ bomba=std::min(5,bomba+n); } void patlama(Vector3 p,float m,bool acik); void bombaBas(){ bombaAt(); } bool yavasAcik=false,oldurdu=false,oldu=false,bot=false,botAtes=false,botNisan=false,botComel=false,botKos=false,bedenGor=false; Vector2 botYuru; float hasarT=0,hasarYon=0,oluT=0;
  Silah &silah(){ return s[secili]; } float adsOran() const{ return ads; } bool dolduruyor() const{ return dolum>=0; } float genis() const{ return kos; }
  Vector3 goz() const{ return kam->get_global_position(); } void doldur(); void hasarAl(float h,Vector3 nereden); void mermiAl(); void secil(int n); void dipcik(){ tekme(); } void kur(); void _input(const Ref<InputEvent> &e) override; void guncelle(double dt); };
