# Başka bir bilgisayarda kurulum

Etkin dal: `gelistirme`. Kurallar ve klasör sahipleri: `CLAUDE.md`.

## Gerekenler
- Godot 4.8 (standart sürüm), PATH'te `godot` adıyla
- Python 3 ve `pip install scons`
- Windows: Visual Studio Build Tools, "Desktop development with C++"
- Git

## Adımlar
```
git clone -b gelistirme https://github.com/rks020/Room14.git
cd Room14
git clone https://github.com/godotengine/godot-cpp
git -C godot-cpp checkout 7d69bf2
derle.bat                          (macOS: ./derle.sh)
godot --path oyun --import         (ilk açılış, dokuları işler, uzun sürer)
godot --path oyun
```
godot-cpp proje klasörünün içinde durmalı.

## Bilinmesi gerekenler
- **Windows derlemesi hiç denenmedi.** Kod bugüne kadar yalnız macOS'ta (clang) derlendi; MSVC ilk derlemede hata verebilir.
- Depodaki hazır kitaplıklar yalnız macOS arm64 içindir. Diğer sistemlerde önce derlemek şart.
- `.sh` test betikleri zsh ve perl ister (Windows'ta WSL ya da Git Bash'e zsh kurulumu). Betiksiz deneme: `godot --headless --path oyun --fixed-fps 60 -- --kat 1 --hizli`
- `paketle.sh` yalnız macOS içindir. Windows paketi için Godot'da yeni bir dışa aktarma ön ayarı eklenmeli.
- Görüntü ayarları MacBook Pro M1'e göre seçildi; RTX'te yükseltilebilir.

## Depoda olmayanlar
- `kaynak/` (9,3 GB): modellerin, dokuların ve seslerin indirilen özgün dosyaları. Oyunu derlemek ve oynamak için gerekmez; `blender/` betikleriyle modelleri yeniden üretmek için gerekir.
- Kayıtlar ve ayarlar: macOS'ta `~/Library/Application Support/Godot/app_userdata/Kat 14/`, Windows'ta `%APPDATA%\Godot\app_userdata\Kat 14\`.
- Claude ajan tanımları: `~/.claude/agents/`.
