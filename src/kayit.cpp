#include "oyun.h"
#include "efekt.h"
#include "bomba.h"
#include "bagirsak.h"
#include "menu.h"
#include "hikaye.h"
#include "muzik.h"
#include "figur.h"
#include <gdextension_interface.h>
#include <godot_cpp/core/class_db.hpp>
static void ac(ModuleInitializationLevel l){ if(l!=MODULE_INITIALIZATION_LEVEL_SCENE) return; GDREGISTER_CLASS(Muzik); GDREGISTER_CLASS(Figur); GDREGISTER_CLASS(Kapi); GDREGISTER_CLASS(Sinema); GDREGISTER_CLASS(Seviye); GDREGISTER_CLASS(Efekt); GDREGISTER_CLASS(Bomba); GDREGISTER_CLASS(Bagirsak); GDREGISTER_CLASS(Menu); GDREGISTER_CLASS(IskeletPoz); GDREGISTER_CLASS(Dusman); GDREGISTER_CLASS(Oyuncu); GDREGISTER_CLASS(Arayuz); GDREGISTER_CLASS(Oyun); }
static void kapa(ModuleInitializationLevel){}
extern "C" GDExtensionBool GDE_EXPORT fear_init(GDExtensionInterfaceGetProcAddress a,GDExtensionClassLibraryPtr b,GDExtensionInitialization *c){ GDExtensionBinding::InitObject i(a,b,c); i.register_initializer(ac); i.register_terminator(kapa); i.set_minimum_library_initialization_level(MODULE_INITIALIZATION_LEVEL_SCENE); return i.init(); }
