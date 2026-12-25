#include "muzik.h"
#include <godot_cpp/classes/audio_stream_wav.hpp>
#include <godot_cpp/classes/scene_tree.hpp>
#include <godot_cpp/classes/window.hpp>
#include <godot_cpp/classes/time.hpp>
Muzik *Muzik::i=nullptr;
void Muzik::hazir(Node *n){ if(i) return; i=memnew(Muzik); i->set_name("Muzik"); i->set_process_mode(Node::PROCESS_MODE_ALWAYS); n->get_tree()->get_root()->call_deferred("add_child",i); }
Ref<AudioStream> Muzik::dongu(const std::string &a){ Ref<AudioStreamWAV> w=ResourceLoader::get_singleton()->load(String("res://ses/")+a.c_str()+".wav"); if(w.is_null()){ UtilityFunctions::printerr("SES YOK ",a.c_str()); return w; } w->set_loop_mode(AudioStreamWAV::LOOP_FORWARD); w->set_loop_begin(0); w->set_loop_end((int)std::lround(w->get_length()*w->get_mix_rate())); return w; }
static float db(float g){ return g<.0008f?-70.f:20*std::log10(g); }
void Muzik::_process(double){ uint64_t n=Time::get_singleton()->get_ticks_usec(); float dt=son?std::min(.1f,(n-son)*1e-6f):.016f; son=n; // agir cekim muzigin gecislerini yavaslatmaz
  if(hedef>=duzey_){ duzey_=Math::move_toward(duzey_,hedef,dt*2.2f); tut=5; } else if((tut-=dt)<0) duzey_=Math::move_toward(duzey_,hedef,dt*.45f); // hizli yukselir, bir sure tutar, yavas iner
  if(m[am].ad!=set){ am^=1; Kanal &c=m[am]; if(c.o) c.o->queue_free(); c=Kanal(); c.ad=set; c.s.instantiate(); if(set=="menu"){ c.s->set_stream_count(1); c.s->set_sync_stream(0,dongu("muzik/menu")); } else { static const char *K[4]={"taban","gerilim","savas","zirve"}; c.s->set_stream_count(4); for(int k=0;k<4;k++){ c.s->set_sync_stream(k,dongu("muzik/"+set+"_"+K[k])); c.s->set_sync_stream_volume(k,-70); } } c.o=memnew(AudioStreamPlayer); c.o->set_stream(c.s); c.o->set_bus("Muzik"); c.o->set_volume_db(-70); add_child(c.o); c.o->play(); }
  for(int j=0;j<2;j++){ Kanal &c=m[j]; if(!c.o) continue; c.g=Math::move_toward(c.g,j==am?ana:0.f,dt*(j==am?.7f:.8f)); c.o->set_volume_db(db(c.g)); c.o->set_pitch_scale(std::max(.3f,perde)); if(j!=am&&c.g<=0){ c.o->queue_free(); c=Kanal(); continue; } if(c.ad!="menu"){ float h[4]={1-.25f*Math::clamp(duzey_-1,0.f,1.f),Math::clamp(duzey_,0.f,1.f)*(1-.35f*Math::clamp(duzey_-2,0.f,1.f)),Math::clamp(duzey_-1,0.f,1.f),Math::clamp(duzey_-2,0.f,1.f)}; for(int k=0;k<4;k++){ c.k[k]=Math::move_toward(c.k[k],h[k],dt*1.6f); c.s->set_sync_stream_volume(k,db(c.k[k])); } } }
  if(r[ar].ad!=ort){ ar^=1; Ort &c=r[ar]; if(c.o) c.o->queue_free(); c=Ort(); c.ad=ort; c.o=memnew(AudioStreamPlayer); c.o->set_stream(dongu("ortam/"+ort)); c.o->set_bus("Efekt"); c.o->set_volume_db(-70); add_child(c.o); c.o->play((float)rasgele(0,8)); }
  for(int j=0;j<2;j++){ Ort &c=r[j]; if(!c.o) continue; c.g=Math::move_toward(c.g,j==ar?ortG:0.f,dt*.8f); c.o->set_volume_db(db(c.g)+4); c.o->set_pitch_scale(std::max(.3f,perde)); if(j!=ar&&c.g<=0){ c.o->queue_free(); c=Ort(); } } }
String Muzik::durum() const{ return String("set ")+m[am].ad.c_str()+" duzey "+String::num(duzey_,2)+" ana "+String::num(m[am].g,2)+" ortam "+r[ar].ad.c_str()+" caliyor "+(m[am].o&&m[am].o->is_playing()?"evet":"hayir")+" konum "+String::num(m[am].o?m[am].o->get_playback_position():0,1); }
