#pragma once
#include "seviye.h"
#include "oyuncu.h"
#include "dusman.h"
#include "efekt.h"
#include <godot_cpp/classes/control.hpp>
#include <godot_cpp/classes/color_rect.hpp>
#include <godot_cpp/classes/environment.hpp>
#include <godot_cpp/classes/shader_material.hpp>
#include "menu.h"
#include "hikaye.h"
#include "sefer.h"
#include "figur.h"
#include <godot_cpp/classes/reflection_probe.hpp>
#include <godot_cpp/classes/omni_light3d.hpp>
#include <deque>
#include <functional>
class Oyun;
class Arayuz : public Control{ GDCLASS(Arayuz,Control)
protected: static void _bind_methods(){}
public: Oyun *o=nullptr; void katCiz(Vector2 b); void ogretCiz(Vector2 b,const std::function<void(const Ref<Font>&,Vector2,const String&,int,Color,HorizontalAlignment,float)> &Y); void _draw() override; };
class Oyun : public Node3D{ GDCLASS(Oyun,Node3D)
  int tasU=0,tasK=-1; /* uygulanan tasarruf kademesi ve kalite */ Seviye *sev=nullptr; Camera3D *cekKam=nullptr; Ref<ShaderMaterial> son; class ColorRect *sonR=nullptr,*inceR=nullptr; bool cek=false,test=false,sahne=false,navHazir=false,resimdi=false; float takil=0,sonZ=0; int sonOlen=0; void sahneAkis(float ham); void deney(); void isabetAkis(); void yaraAkis(); void kirAkis(); void dengeAkis(); void yeniSilahAkis(); bool yniT=false; bool yarT=false,kirT=false,denT=false; bool isaT=false; void silahAkis(float dt); void parcaAkis(); void hareketAkis(float dt); void tepkiAkis(); bool tepT=false; void donusAkis(); void karinAkis(); bool donT=false,karT=false; bool parcaT=false,harT=false; bool dny=false,silahT=false,menu=false,girdi=false; void girdiTest(); String dz; void duzeltTest(float ham); Ref<Environment> cevre; void siperTopla(); int kare=0,sira=0,tsira=0; double ms=0; int say=0; float yz=0,kapi=0,bitT=0,enkotu=0; int asama=0,dogan=0,dalga=0; float satir=660; Olcekle olcekle; Camera3D *menuKam=nullptr; ColorRect *perde=nullptr; float menuT=0,perdeA=1,fpsO=60; int basIs=-1; void menuIs(Menu::Is i); void menuAdim(float h); void menuTest(); void yenidenYukle(bool dogrudan); void oyunaGir(); bool alcak=false; 
  struct Kuy{ Vector3 p; float yaw; bool uyanik; int oda,sil; bool elit; int cesit=0; };
  struct IsK{ Light3D *l; float g; bool s; }; std::vector<IsK> isL; struct YaK{ ReflectionProbe *r; float a,g; }; std::vector<YaK> yanL; std::vector<std::pair<Ref<StandardMaterial3D>,float>> parL; float isikK=1,sebK=1,isS=-1,seS=-1,cevA=0; void isikKur(); void isikUygula(); void gorevKur(); void gorevAdim(float dt,float ham); bool gorevTamam() const; String gorevSatir() const; void korkuAdim(float dt,float ham); void korkuBitir(bool vurus); void muzikAdim(); bool yerSec(float mes,float ac,Vector3 &c); bool gorevYer(Vector3 &h); class Figur *figurKoy(const char *yol,int tip,bool komur,const char *maske,Vector3 p,float yaw); void isikAn(Vector3 p,Color c,float g,float r); friend class Arayuz;
  float kacP=0,kacB=0,eT=0,ucT=0; bool kacS=false; OmniLight3D *kizilI=nullptr,*korI=nullptr; std::vector<float> salA; int salN=0; int denA=0,denD=0; float denZ=0,denCan=100,denS=9; Figur *den=nullptr; int korA=-1,korN=0; float korT=0,temT=0; std::vector<Figur*> korF; bool korTest=false; std::deque<Kuy> kuyruk; std::vector<char> temiz,dogdu,dalgaO; float kuyT=0,gorT=0,sonOlT=0,cekT=0; int oda=0,cekA=0,cekD=0,cekEk=0,sinTur=0; bool kilitAcik=false,magVer=false,cekKonus=false,sinBitti=false,sefT=false,sinT=false; void katKur(); void silahKoy(); void odaDogur(int i); void takviye(int i,int n); void kapilariAc(); void tetikle(int o); void katGec(); void akisKat(float dt,float ham); void cekirdekAkis(float dt,float ham); int dugumSay() const; void sinemaAdim(float ham); void botKat(float dt); void navDenet(); PackedVector3Array botYol; void sefTest(float ham); void sinTest();
  int bas_=-1,basN=0; float basT=0,basH=0,basOl=0,flas=0,platY=0,platT=0,yavZ=1; bool basVar=false,basQ=false; struct BasK{ Dusman *d; int rol; float t=-1; bool bit=false; }; std::vector<BasK> basL; void baskinKur(); void turAdim(); void baskinAdim(float dt,float ham); void platformAdim(float dt);
  int destekDenetle(); void navKur(); void dogur(int tip,Vector3 p,float yaw,bool uyanik,int bolge=0); void uzaktaDogur(int n); void akis(float dt); void bot(float dt); void resim(const String &ad); void uzunKare(); void askerTest(float ham); void kadroTest(float ham); void kapiTest(float ham); void yeniTest(float ham); int ilkKare=0,isinT=0; void esyaTest(float ham); void bombaTest(float ham); void sisOlcum(float ham); void mesajla(const String &m,float s=3){ mesaj=m; mesajT=s; }
protected: static void _bind_methods(){}
public: float sure=0; int kat=0; Sinema *sin=nullptr; float kartT=99,kayitT=0,gecis=-1,final_=0; String hedefS; float kacT=-1; void gorevCiz(Arayuz *a,Vector2 b,const std::function<void(const Ref<Font>&,Vector2,const String&,int,Color,HorizontalAlignment,float)> &Y); String cikisAd(int k) const; int ogretAsama() const{ return bas_; } float ogretT() const{ return basT; }  Oyuncu *oy=nullptr; Arayuz *ar=nullptr; Menu *mn=nullptr; String mesaj; float mesajT=0; bool basladi=false,bitti=false; float yavasG() const{ return yz; } float fpsHiz() const{ return fpsO; } void _ready() override; void _exit_tree() override; RID navBolge; void _process(double dt) override; void _input(const Ref<InputEvent> &e) override; };
