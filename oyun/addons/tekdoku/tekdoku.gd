@tool
extends EditorPlugin
# Godot'nun macOS disa aktarimi "s3tc" ozelligini her zaman ekler; on ayardaki s3tc_bptc=false
# bunu kapatmaz ve her doku pakete iki kez (S3TC + ETC2) girer. Bu eklenti ETC2 kopyasi olan
# dokularda S3TC kopyasini ve .import icindeki yolunu paketten cikarir. Kaynak dosyalara dokunmaz.
class Cikar extends EditorExportPlugin:
	var n := 0
	var mac := false # Windows/Linux paketi S3TC ister, orada dokunma
	func _get_name() -> String: return "tekdoku"
	func _export_begin(o: PackedStringArray, _d: bool, _p: String, _b: int) -> void: n = 0; mac = o.has("macos")
	func _export_file(path: String, _t: String, _o: PackedStringArray) -> void:
		if not mac: return
		var c := ConfigFile.new()
		if not FileAccess.file_exists(path + ".import") or c.load(path + ".import") != OK: return
		if not (c.has_section_key("remap", "path.s3tc") and c.has_section_key("remap", "path.etc2")): return
		var e: String = c.get_value("remap", "path.etc2")
		var veri := FileAccess.get_file_as_bytes(e)
		if veri.is_empty(): push_error("tekdoku: okunamadi " + e); return
		var r := ConfigFile.new() # motorun yaptigi gibi yalnizca [remap] bolumu
		for k in c.get_section_keys("remap"):
			if k != "path.s3tc": r.set_value("remap", k, c.get_value("remap", k))
		add_file(e, veri, false)
		add_file(path + ".import", r.encode_to_text().to_utf8_buffer(), false)
		n += 1
		skip()
	func _export_end() -> void: print("tekdoku: ", n, " dokuda S3TC kopyasi cikarildi")
var x := Cikar.new()
func _enter_tree() -> void: add_export_plugin(x)
func _exit_tree() -> void: remove_export_plugin(x)
