env = SConscript("godot-cpp/SConstruct")
env.Append(CPPPATH=["src"])
lib = env.SharedLibrary("oyun/bin/libfear{}{}".format(env["suffix"], env["SHLIBSUFFIX"]), source=Glob("src/*.cpp"))
Default(lib)
