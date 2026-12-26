#pragma once
#include <godot_cpp/godot.hpp>
#include <godot_cpp/classes/node3d.hpp>
#include <godot_cpp/classes/standard_material3d.hpp>
#include <godot_cpp/classes/surface_tool.hpp>
#include <godot_cpp/classes/mesh_instance3d.hpp>
#include <godot_cpp/classes/static_body3d.hpp>
#include <godot_cpp/classes/collision_shape3d.hpp>
#include <godot_cpp/classes/box_shape3d.hpp>
#include <godot_cpp/classes/resource_loader.hpp>
#include <godot_cpp/classes/packed_scene.hpp>
#include <godot_cpp/classes/texture2d.hpp>
#include <godot_cpp/classes/array_mesh.hpp>
#include <godot_cpp/variant/utility_functions.hpp>
#include <vector>
#include <map>
#include <string>
#include <cmath>
using namespace godot;
struct Depo{ static std::map<std::string,Ref<Resource>> k; static bool yeniden; }; // yuklenenler bolum yeniden baslarken bellekte kalir; oyun kapanirken bosaltilir
template<class T> Ref<T> yukle(const String &p){ Ref<Resource> &r=Depo::k[p.utf8().get_data()]; if(r.is_null()) r=ResourceLoader::get_singleton()->load(p); return r; }
inline float rasgele(float a,float b){ return (float)UtilityFunctions::randf_range(a,b); }
enum Katman{ K_DUNYA=1, K_OYUNCU=2, K_DUSMAN=4, K_PARCA=8, K_CAM=16, K_ESYA=32, K_BUYUK=64, K_KAPI=128, K_KGOV=256, K_DEVRIK=512 }; // K_KAPI: isinlar gorur, K_KGOV: kapali kapi govdesi yurumeyi keser, K_DEVRIK: itilen esya, yalniz oyuncu ve ceset carpar
enum SilahTip{ S_POMPA,S_TUFEK,S_TABANCA,S_DIPCIK,S_BOMBA,S_MAGNUM,S_SMG,S_AK,S_KESKIN };
inline bool agirMermi(int t){ return t==S_MAGNUM||t==S_KESKIN; }
template<class T> inline T *tara(Node *n){ if(T *s=Object::cast_to<T>(n)) return s; for(int i=0;i<n->get_child_count();i++) if(T *r=tara<T>(n->get_child(i))) return r; return nullptr; }
