#pragma once
// Oyuncu ayarlari: user://ayarlar.cfg icinde saklanir. Testler varsayilanlarla calisir.
#include "ortak.h"
#include <godot_cpp/classes/environment.hpp>
#include <godot_cpp/classes/viewport.hpp>
#include <godot_cpp/classes/font_file.hpp>
struct Ayar{
  int kalite=1,olcek=0,fps=0,vsync=1,tam=1,dil=0,kan=2,uzuv=1,zorluk=1,fpsGoster=0,tersY=0; float ses=1,efekt=1,telsiz=1,muzik=.8f,duyar=1,nisanDuyar=1,fov=66,sarsinti=1,flas=.85f; /* flas: flas bombasinin beyazlama parlakligi */
  static Ayar a; static const char *yol; static bool sessizTest; static void yukle_(); static void kaydet(); static void varsayilan();
  static void uygula(Viewport *v,Environment *e); static void tasarruf(Viewport *v,Environment *e,int t); /* Yuksek kalitede kademeli kisma: 0 tam, 1 ince ayar, 2 yansima da kapali */ static void goruntu(Viewport *v,Environment *e); static void sesler(); static void pencere();
  static float zor(){ return a.zorluk==0?.6f:a.zorluk==2?1.45f:1.f; } };
inline String L(const char *tr,const char *en){ return String::utf8(Ayar::a.dil==0?tr:en); }
Ref<Font> yazi(int kalin); // 0 normal, 1 orta, 2 kalin
// Ekran karti suresine gore cizim yuksekligini secer
struct Olcekle{ struct Basamak{ int s,t; }; static const Basamak B[11]; int i=2,tas=0; /* i: basamak, tas: su anki tasarruf kademesi */ float g=0,k=0,iyi=0,kotu=0,yasak=0; uint64_t son=0; float adim(Viewport *v,bool acik); static float boy(Viewport *v); static const float S[9]; };
