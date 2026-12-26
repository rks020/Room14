#pragma once
// Dusman ve silah ayar degerleri. Gecerli degerler oyun/denge.cfg dosyasindan okunur; buradakiler yalniz dosya ya da anahtar yoksa kullanilir.
#include "ortak.h"
struct Denge{
  // algi: metre ve saniye. Koni degerleri kosinustur (1 tam karsi, 0 yan, -1 arka)
  float gorusMenzil=15,gorusKoni=.25f,uyanikKoni=-.35f,yakinSezgi=2.5f; float sesSilah=20,sesPatlama=24,sesTekme=14,sesKapi=7,sesKos=9,sesYuru=5,sesComel=1.3f,sesSarjor=5,engelYuksek=.8f,engelAlcak=.5f,sesHata=.16f;
  float haberGecikme=1.1f,haberMenzil=16,haberHata=2,haberAra=4; // gorenin sozu bu kadar sonra, bu kadar hatayla ulasir
  // takim
  int atesSinir=2; float sinirGuc1=.45f,sinirGuc2=.8f; float kusatSure=9,kusatAci=40,kusatDolan=9,kusatAra=2.5f,bastirSure=6,yalnizSure=8;
  // dusman
  float can=100,elitCan=260,agirCan=430,kosucuCan=78,kalkanliCan=110,kalkanDayanim=440; float tepkiTaban=.50f,tepkiGuc=.30f; float yumrukAz=15,yumrukCok=21,palaAz=11,palaCok=15; float hasarKat[14]={.56f,.56f,.56f,.42f,.52f,.52f,.46f,.56f,.43f,.47f,.56f,.56f,.63f,.56f}; /* katta oyuncuya islenen hasar orani */ float gucTaban=.24f,gucArtis=.52f; float bombaAz=9,bombaCok=14;
  // itilen, devrilen esya: patlamada yakin parcalanir, orta savrulur, uzakta tekerlekliler kayar (metre, m/sn)
  float esyaParca=1.9f,esyaSavrul=4.5f,esyaKay=7.5f,esyaDuvar=.25f,esyaSavrulHiz=5.6f,esyaKayHiz=3.2f,esyaMermi=.30f,esyaItme=1,esyaYuvar=.45f,esyaSikis=.6f; int esyaUyanik=8;
  // lambalar: sarsma hizi (radyan/sn), sonum, butun lambalari sonen odadaki acil isik
  float lambaHiz=3.2f,lambaMermi=.050f,lambaPatlama=1.7f,lambaSonum=.42f,acilGuc=.55f,acilMenzil=8.5f;
  // kapilar: ahsapta 10 cm lik yere biriken hasar bu degeri asinca yirtilir; doluluk bunun altindayken tekmeyle dagilir; celikte patlama gocugu (m)
  /* can ignesi */ int igneAzami=2; float igneMiktar=60,igneDolum=1,igneHiz=1.12f,igneBatir=21,igneBas=24,igneCikar=44; /* nisan boncugu */ float boncuk=.0024f; // kapilar
  float kapiDayan=62,kapiTekme=.86f,kapiDagil=.45f,kapiGoc=.24f;
  // bomba turleri: yeni tur icin B_N'den once bir ad, denge.cpp BAD tablosuna bolum adi ve cfg'ye [bomba_<ad>] eklenir
  enum BombaAd{ B_PARCA,B_YAPISKAN,B_FLAS,B_SIS,B_N }; struct BombaTur{ float fitil=2.7f,yaricap=6,hasar=128,yaricapDusman=7,hasarDusman=190; int adet=5; float sure=0; /* yapiskan: yapistiktan sonra fitil, flas: en uzun korluk, sis: suresi */ int ilkKat=1; /* bu kattan sonra kutulardan cikar */ }; BombaTur bomba[B_N]={{},{5,5.2f,120,6,230,3,2,2},{1.5f,11,0,12,0,3,4.5f,3},{1.5f,3.2f,0,3.2f,0,3,12,4}};
  float dusFlas=.20f,dusSis=.15f,sisYakin=1.8f; int dusOzelKat=4; float dusOyMes=.74f,boyFark=.04f,kadinOran=.28f; int askerModel[4]={-1,0,0,-1},askerIlk[4]={1,1,1,1},askerSon[4]={14,14,14,14}; /* dusman oyuncuya bundan cok sokulmaz: duran oyuncuyu surukleyip esyaya sikistirirdi */
  struct SilahOz{ int ilkKat=1,kap=1,yedek=0,azami=0; bool var=false; char model[40]={0}; }; static const int SILAH_N=13; SilahOz oz[SILAH_N]; /* oyuncu kurulmadan bilinmesi gerekenler: yeni oyun, katta bulunan silah */
  static Denge d; static void yukle_(); static void silahlar(struct Silah *s,class Oyuncu *o); static void yaz(); };
