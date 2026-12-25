#pragma once
// Savasmayan insan figuru: korku sahnelerindeki siluetler ve 11. kattaki teknisyen
#include "yuruyus.h"
class Figur : public Node3D{ GDCLASS(Figur,Node3D)
  Skeleton3D *isk=nullptr; Node3D *model=nullptr; Yuruyus yur; KolVeri R,L; float yt=0; int bas=-1; float bakA=0; const char *kl=nullptr; float kf=0,kw=0;
protected: static void _bind_methods(){}
public: bool yaz=false; Vector3 hiz; float comel=0,diz=0,bakH=0; void kur(const char *yol,int tip,bool komur,const char *maske); void klip(const char *k){ if(!k){ kl=nullptr; kw=0; return; } if(kl!=k){ kl=k; kf=rasgele(0,60); kw=0; } } void don(Vector3 p,float hizli,float dt); float yon() const{ return get_rotation().y; } void adim(float dt); };
