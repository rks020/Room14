#include "iskelet.h"
Basis cerceve(Vector3 d,Vector3 n){ Vector3 y=d.normalized(); n-=y*n.dot(y); if(n.length_squared()<1e-8f) n=y.cross(Math::abs(y.y)<.9f?Vector3(0,1,0):Vector3(1,0,0)); Vector3 x=n.normalized(),z=x.cross(y); Basis b; b.set_column(0,x); b.set_column(1,y); b.set_column(2,z); return b; }
void KolVeri::hazirla(Skeleton3D *s,const char *yan){ String o=String("Bip01 ")+yan+" "; auto B=[&](const String &n){ int i=s->find_bone(o+n); if(i<0) UtilityFunctions::printerr("KEMIK YOK ",o+n); return i; };
  ua=B("UpperArm"); la=B("Forearm"); h=B("Hand"); static const char *son[3]={"","1","2"}; for(int i=0;i<5;i++) for(int j=0;j<3;j++) f[i][j]=B(String("Finger")+String::num_int64(i)+son[j]);
  auto P=[&](int b){ return s->get_bone_global_rest(b).origin; }; auto R=[&](int b){ return s->get_bone_global_rest(b).basis; };
  Vector3 u=P(la)-P(ua),l=P(h)-P(la),d=(P(f[2][0])-P(h)),y=P(f[1][0])-P(f[4][0]),n=u.cross(l).normalized(); L1=u.length(); L2=l.length();
  Basis H=cerceve(d,y); pn=d.normalized().cross(H.get_column(0)).normalized(); if((P(f[0][2])-P(h)).dot(pn)<0) pn=-pn;
  ruaT=cerceve(u,n).transposed(); rlaT=cerceve(l,n).transposed(); rhT=H.transposed(); bua=R(ua); bla=R(la); bh=R(h); avuc=d*.80f+pn*.024f;
  for(int i=0;i<5;i++) for(int j=0;j<3;j++){ Vector3 fd=j<2?P(f[i][j+1])-P(f[i][j]):P(f[i][2])-P(f[i][1]); Vector3 hd=i?pn:(P(f[1][0])+pn*.05f-P(f[0][0])).normalized(); eksen[i][j]=fd.normalized().cross(hd).normalized(); } }
void kolCoz(Skeleton3D *s,const KolVeri &k,const KolHedef &h){
  Basis Rh=cerceve(h.yon,h.yan)*k.rhT; Vector3 bilek=h.avuc-Rh.xform(k.avuc),o=h.omuz,e=bilek-o; float d=e.length(),mx=(k.L1+k.L2)*.995f; if(d>mx){ o+=e*((d-mx)/d); d=mx; } e.normalize();
  Vector3 p=(h.dirsek-e*h.dirsek.dot(e)).normalized(); float x=(k.L1*k.L1-k.L2*k.L2+d*d)/(2*d),y=std::sqrt(std::max(0.f,k.L1*k.L1-x*x)); Vector3 dr=o+e*x+p*y,u=dr-o,l=bilek-dr,n=u.cross(l).normalized();
  s->set_bone_global_pose(k.ua,Transform3D(cerceve(u,n)*k.ruaT*k.bua,o)); s->set_bone_global_pose(k.la,Transform3D(cerceve(l,n)*k.rlaT*k.bla,dr)); s->set_bone_global_pose(k.h,Transform3D(Rh*k.bh,bilek));
  for(int i=0;i<5;i++){ Basis R=Rh; Vector3 q; for(int j=0;j<3;j++){ Transform3D r=s->get_bone_global_rest(k.f[i][j]); Vector3 on=j?s->get_bone_global_rest(k.f[i][j-1]).origin:s->get_bone_global_rest(k.h).origin; q=(j?q:bilek)+R.xform(r.origin-on); R=R*Basis(k.eksen[i][j],h.parmak[i]*(j==1?1.25f:j==2?.8f:1.f)); s->set_bone_global_pose(k.f[i][j],Transform3D(R*r.basis,q)); } } }
