# Proje

Proje klasörü: `/Users/kerem.sari/Desktop/apps/fear-oyun` (aşağıdaki yollar ve komutlar buna göredir). Bütün ajanlar bu dosyayı okur.

- Oyun: birinci şahıs aksiyon, F.E.A.R. tarzı yakın mesafe çatışma, gerçekçi görünüm
- Motor ve sürüm: Godot 4.8 + C++ GDExtension (godot-cpp, Jolt Physics)
- Hedef: macOS, MacBook Pro M1 (16 GB), 60 FPS
- Şu anki kapsam: mevcut 14 kat (`src/katlar.inc`). Bunlar iyi olmadan yeni kat açılmaz.

## Komutlar
- Derleme: `./derle.sh` (hata ayıklama sürümü; hatada da 0 döner, çıktıda `error` olmadığına bak). Dağıtım paketi: `./paketle.sh`
- Oyunu çalıştırma: `godot --path oyun` (son derleme), `open "Kat 14.app"` (son paket)
- Test: `./botlar.sh 1` (penceresiz bot, kat numaraları verilir), `./hepsi.sh 1` (pencereli, FPS özeti). Günlükler: `blender/kontrol/`

## Klasörler ve sahipleri
Bir dosyayı yalnızca sahibi değiştirir. Başkasının dosyasında değişiklik gerekiyorsa raporuna yaz.

| Klasör | Sahibi |
|---|---|
| `src/` (aşağıda başka sahibi yazılı dosyalar hariç) | oynanis-programcisi |
| `src/katlar.inc`, `src/odalar.inc` (kat planları ve odalar) | level-designer |
| `oyun/silah/`, `oyun/esya/`, `oyun/mob/`, `oyun/karakter/`, `oyun/doku/`, `blender/` (hareket dosyaları hariç) | model-uzmani |
| `oyun/karakter/hareket.*`, `blender/hareket.py`, `oyun/efekt/`, `oyun/ses/`, `src/efekt.*`, `src/elmodel.*`, `src/yuruyus.*`, `src/muzik.*` | animasyon-efekt |
| `blender/kontrol/` (test çıktıları) ve kökteki test betikleri: `botlar.sh`, `hepsi.sh`, `kat.sh`, `mod.sh`, `olc.sh`, `silah.sh`, `tur.sh`, `vurbak.sh` | test-performans |

## Ortak kurallar
- Ölçü birimi metre. Karakter boyu 1.80, göz hizası 1.65.
- İnternetten alınan her varlığın kaynağı ve lisansı LISANSLAR.txt dosyasına yazılır. Lisansı belirsiz varlık kullanılmaz.
- "Bitti" demek: derlendi, oyunda çalıştırıldı, sonucu görüldü. Denenmeyen şey "denenmedi" diye yazılır.
- Kullanıcıya Türkçe cevap ver.
