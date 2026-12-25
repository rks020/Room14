#pragma once
#include "ortak.h"
#include <godot_cpp/classes/skeleton3d.hpp>
Basis cerceve(Vector3 d,Vector3 n); // y=d, x=n (dik)
struct KolVeri{ int ua=-1,la=-1,h=-1,f[5][3]; Basis ruaT,rlaT,rhT,bua,bla,bh; Vector3 avuc,pn; float L1=0,L2=0; Vector3 eksen[5][3];
  void hazirla(Skeleton3D *s,const char *yan); };
struct KolHedef{ Vector3 omuz,avuc,yon,yan,dirsek; float parmak[5]={.35f,.5f,.8f,.85f,.9f}; };
void kolCoz(Skeleton3D *s,const KolVeri &k,const KolHedef &h); // hedefler iskelet uzayinda
