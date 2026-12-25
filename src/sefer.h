#pragma once
// Sefer: katlar arasi ilerleme, kayit noktasi ve kayit dosyasi. Sahne yeniden yuklenirken degerler korunur.
#include "oyuncu.h"
struct Sefer{ enum Mod{ MENU,OYUN,GIRIS }; static int kat,oda,acik; static int mod; static Tasima tas,bas; static std::vector<char> tet; static int gorK,tanK; static bool korK; static const char *yol;
  static void yukle_(); static void kaydet(); static void basla(int kat,bool sifir); static void olum(); static void sonraki(const Oyuncu *o); static bool var(){ return kat>1||acik>1||oda>0; } };
