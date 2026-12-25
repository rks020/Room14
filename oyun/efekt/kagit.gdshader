shader_type spatial;
render_mode cull_disabled;
// Ucusan evrak: ornek verisi = (sayfa, bukulme, yirtik siniri, tohum)
uniform sampler2D evrak:source_color,filter_linear_mipmap_anisotropic;
varying flat vec4 ck;
void vertex(){ ck=INSTANCE_CUSTOM; float a=VERTEX.x/.105,b=VERTEX.z/.1485; float s=ck.w*6.28; float k=a*cos(s)*.8+b*sin(s); VERTEX.y+=ck.y*.45*k*k+ck.y*.08*sin(k*5.+s); NORMAL=normalize(vec3(-ck.y*8.*k*cos(s),1.,-ck.y*6.*k*sin(s))); }
void fragment(){ float y=UV.y+.035*sin(UV.x*23.+ck.w*40.)+.02*sin(UV.x*61.+ck.w*9.)+(UV.x-.5)*(ck.w-.5)*.7; if(y>ck.z) discard; float t=floor(ck.x+.5); vec2 h=vec2(mod(t,2.),floor(t/2.)); vec3 k=texture(evrak,(h+UV)*.5).rgb; vec3 bos=vec3(.70,.68,.61); ALBEDO=(FRONT_FACING?k:mix(bos,texture(evrak,(h+vec2(1.-UV.x,UV.y))*.5).rgb*bos,.12))*mix(.50,.62,fract(ck.w*7.3)); ALBEDO=mix(ALBEDO,vec3(.66,.65,.60),smoothstep(ck.z-.018,ck.z-.004,y)); ROUGHNESS=.95; SPECULAR=.25; }
