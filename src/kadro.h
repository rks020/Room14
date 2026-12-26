#pragma once
// Kadro: karakter/yuzler.json "kisi" listesindeki askerler. Bir katta ayni kisi iki kez cikmaz; liste biterse en uzun suredir gorulmeyen gelir
#include "ortak.h"
struct Kisi{ std::string ad,yuz; int govde=1; bool kadin=false; float boy=1,en=1,perde=1; Color ton[3]={{1,1,1},{1,1,1},{1,1,1}}; /* uniforma, techizat, baslik */ struct Parca{ std::string ad,kemik; Transform3D T; Color renk{1,1,1}; }; std::vector<Parca> donanim; };
struct Kadro{ static std::vector<Kisi> liste; static bool gercek; /* false: json'da liste yok, yuzlerden kuruldu */ static int tohum; // kayda yazilir: kat sirasi her oyunda baska
  static void yukle_(); static void katBasla(int kat,const std::vector<std::string> &gorulen); // gorulen: kayit noktasindan once olenler
  static int sec(int cesit,int govde=-1); static void ver(int k); // sec yalniz bakar, ver katta gorulmus sayar
  static std::vector<int> beklenen(int kat); static std::vector<std::string> olenler(const std::vector<int> &yasayan); static int gorulenSay(); static int tekrar,sesHata; };
