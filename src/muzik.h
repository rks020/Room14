#pragma once
// Uyarlanan muzik ve ortam sesi. Agacin kokunde yasar; bolum yeniden yuklenince calmaya devam eder.
#include "ortak.h"
#include <godot_cpp/classes/audio_stream_player.hpp>
#include <godot_cpp/classes/audio_stream_synchronized.hpp>
class Muzik : public Node{ GDCLASS(Muzik,Node)
  struct Kanal{ AudioStreamPlayer *o=nullptr; Ref<AudioStreamSynchronized> s; std::string ad; float k[4]={0,0,0,0},g=0; } m[2]; struct Ort{ AudioStreamPlayer *o=nullptr; std::string ad; float g=0; } r[2]; int am=0,ar=0; float duzey_=0,tut=0; uint64_t son=0;
  Ref<AudioStream> dongu(const std::string &a);
protected: static void _bind_methods(){}
public: static Muzik *i; static void hazir(Node *n); // yoksa kurar
  std::string set="menu",ort="hava"; float hedef=0,ana=1,perde=1,ortG=1; // hedef: 0 taban 1 gerilim 2 savas 3 zirve; ana: genel seviye
  float duzey() const{ return duzey_; } String durum() const; void _process(double dt) override; ~Muzik(){ if(i==this) i=nullptr; } };
