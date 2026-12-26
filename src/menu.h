#pragma once
#include "ayar.h"
#include <godot_cpp/classes/control.hpp>
#include <godot_cpp/classes/input_event.hpp>
#include <functional>
// Ana menu ve duraklatma menusu: fare ve klavyeyle gezilir
class Menu : public Control{ GDCLASS(Menu,Control)
public: enum Sayfa{ ANA,DURAK,HIKAYE,AYAR,GORUNTU,SES,OYNANIS,KONTROL,YAPIM,EMIN,KATSEC,KAYITLAR,KAYIT,KATNASIL }; enum Is{ BASLA,DEVAM,YENIDEN,ANAMENU,CIK,GOR,PENCERE,YENI,KATTAN,YUKLE,SIL }; int secKat=1,secYuva=0; /* 0: kayitsiz */ Is amac=YUKLE; /* kayit listesi ne icin acildi */
  std::function<void(Is)> is; bool acik=false; Sayfa sayfa=ANA; int sec=0; float kaydir=0;
  void ac(Sayfa s); void kapat(); bool girdi(const Ref<InputEvent> &e); void geri(); Vector2 yer(int i) const; void _draw() override; void _process(double dt) override;
protected: static void _bind_methods(){}
friend class Oyun; private: struct Oge{ String ad,not_,sut[4]; std::function<void()> bas; std::function<String()> deger; std::function<void(int)> degis; std::function<float()> oran; std::function<void(float)> oranla; float kayma=0; Rect2 r; }; std::vector<Oge> o; std::vector<std::pair<Sayfa,int>> iz; Sayfa kok=ANA; Is bekleyen=CIK; int surukle=-1; uint64_t son=0; float t=0,olc=1,yaziBoy=0;
  void kurul(Sayfa s); void git(Sayfa s); void sor(Is i); void yeniKayit(Is i); void ses(bool bas); Rect2 cubuk(int i) const; };
