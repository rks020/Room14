#pragma once
// Sefer: katlar arasi ilerleme, kayit noktasi ve kayit dosyasi. Sahne yeniden yuklenirken degerler korunur.
#include "oyuncu.h"
struct Sefer{ enum Mod{ MENU,OYUN,GIRIS }; static int kat,oda,acik; static int mod; static Tasima tas,bas; static std::vector<char> tet; static int gorK,tanK,tohum; static std::vector<std::string> kisi; /* bu katta kayit noktasindan once olen askerler */ static void kadroKur(int kat); static bool korK; static const char *yol;
  static void yukle_(); static void kaydet(); static void basla(int kat,bool sifir); static void olum(); static void sonraki(const Oyuncu *o); static bool var(){ return yuva>0&&yuvalar[yuva-1].var; }
  // Kayit yuvalari: <yol>_1..6.cfg ve ortak bilgiler icin <yol>_genel.cfg. yuva 0: kayitsiz oynama (yalniz acik kat ilerler)
  static const int YUVA_N=6; struct Yuva{ bool var=false,bozuk=false,bitti=false; int kat=1,oda=0,zor=1; int64_t tarih=0; double sure=-1; }; static Yuva yuvalar[YUVA_N]; static int yuva; static double sure; static bool bitti;
  static int bosYuva(); static void sec(int y); static void tara(); static void sil(int y); static String yuvaYol(const String &ek); static String ozet(int y,int sutun); };
