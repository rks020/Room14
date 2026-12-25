shader_type spatial;
render_mode blend_mix,depth_draw_opaque,specular_schlick_ggx/*KESME*/;
// Butun opak yuzeyler: taban malzeme + kenar asinmasi, cizik, boya soyulmasi, pas, toz ve sizinti izi
uniform sampler2D doku:source_color,filter_linear_mipmap_anisotropic,repeat_enable,hint_default_white;
uniform sampler2D nor:hint_normal,filter_linear_mipmap_anisotropic,repeat_enable;
uniform sampler2D pur:filter_linear_mipmap,repeat_enable,hint_default_white;
uniform sampler2D as1:filter_linear_mipmap,repeat_enable;
uniform sampler2D as2:filter_linear_mipmap,repeat_enable;
uniform sampler2D maske:filter_linear_mipmap,hint_default_white;
uniform vec4 renk:source_color=vec4(1.);
uniform vec3 ciplak:source_color=vec3(.42,.43,.44); // boya altindaki malzeme
uniform vec3 pasr:source_color=vec3(.20,.075,.03);
uniform float olcek=1.; uniform float purluz=.6; uniform float metal=0.; uniform float ciplakM=.85; uniform float soyul=.5; uniform float pas=.3; uniform float kir=.5; uniform float nguc=1.; uniform float kose=0.; // kose: 0 yok 1 kutu 2 model
uniform bool kosergi=false;
varying vec3 yer; varying flat vec2 yari; varying flat float ofs;
void vertex(){ yer=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz; yari=CUSTOM0.xy; vec3 o=MODEL_MATRIX[3].xyz; ofs=kose>1.5?fract(sin(dot(floor(o.xz*4.),vec2(12.99,78.23)))*437.5):0.; }
void fragment(){
  vec2 m=UV*olcek+vec2(ofs*7.3,ofs*3.1); vec4 t=texture(doku,UV); vec3 a=t.rgb*renk.rgb; if(kosergi) a*=COLOR.rgb;
  vec3 g=texture(as1,m*.62).rgb,h=texture(as2,m*.5).rgb; float b=texture(as1,m*.13+.37).r; // iri lekeler
  float ao=1.,ke=0.,ic=0.; vec2 egim=vec2(0.);
  if(kose>1.5){ vec3 q=texture(maske,UV2).rgb; ao=q.r; ke=q.g; ic=q.b*(1.-q.g); }
  else if(kose>.5){ vec2 u=yari-abs(UV2); float d=min(u.x,u.y); float px=fwidth(d)+.0005; ke=1.-smoothstep(.0,.012+px,d); ke*=clamp(.02/px,0.,1.); vec2 k=(1.-smoothstep(vec2(0.),vec2(.007),u))*clamp(.006/px,0.,1.); egim=sign(UV2)*k*.75; }
  float y=yer.y; vec3 N=normalize((INV_VIEW_MATRIX*vec4(NORMAL,0.)).xyz); float dik=1.-smoothstep(.3,.6,abs(N.y));
  // asinma: once kenarlar, sonra dagilmis kabuklar ve cizikler
  float kab=1.-g.b; float w=smoothstep(.42,.70,ke*(.35+.85*kab)+ke*b*.25)*soyul; w=max(w,smoothstep(.0,.07,kab*.7+b*.42-(1.02-.24*soyul))*step(.45,soyul)*.9); float cz=smoothstep(.25,.9,g.g)*soyul*(.35+.65*b); 
  float pk=smoothstep(.12,.55,w)*(1.-smoothstep(.62,1.,w)*.6)*pas+smoothstep(.62,.95,b*kab*1.35)*pas*pas*.4;
  float r=purluz*texture(pur,UV).r; r=clamp(r*mix(.72,1.30,h.g)+(b-.5)*.10,.06,1.); float me=metal;
  a*=mix(.86,1.10,b); a=mix(a,ciplak*mix(.7,1.15,g.r),clamp(w+cz*.55,0.,1.)); me=mix(me,ciplakM,clamp(w+cz*.4,0.,1.)); r=mix(r,ciplakM>.5?.38:.92,w);
  a=mix(a,pasr*mix(.5,1.5,g.r),clamp(pk,0.,1.)); me*=1.-clamp(pk,0.,1.); r=mix(r,.95,clamp(pk,0.,1.));
  // kir: ic koseler, yere yakin duvar dipleri, yatay yuzeylerde toz, yukaridan sizan izler
  float dip=dik*(1.-smoothstep(.0,.55,y+(b-.5)*.5))*step(-.2,y); float si=texture(as2,vec2(m.x*.31,m.y*.23)).r*dik*smoothstep(.45,.75,b);
  float d=clamp(ic*.75*(.4+g.r)+(1.-ao)*.55+dip*.55+si*.55+smoothstep(.5,1.,g.r*b*1.7)*.45,0.,1.)*kir;
  a*=mix(vec3(1.),vec3(.30,.25,.20),d); r=mix(r,max(r,.88),d*.8); me*=1.-d*.5;
  float toz=smoothstep(.55,.95,N.y)*(.10+.30*b*g.r)*kir*(kose>1.5?1.:0.); a=mix(a,vec3(.33,.31,.28),toz); r=mix(r,1.,toz*.8);
  ALBEDO=a*mix(1.,ao,.45); METALLIC=me; ROUGHNESS=r; SPECULAR=.5; AO=mix(1.,ao,.85); AO_LIGHT_AFFECT=.35;
  vec3 n=texture(nor,UV).rgb; n.xy=mix(vec2(.5),n.xy,nguc); n.xy+=egim*vec2(.5,-.5); NORMAL_MAP=n; 
}
