@echo off
rem derle.bat : Windows hata ayiklama surumu (derle.sh karsiligi). Surum icin: derle.bat template_release
cd /d "%~dp0"
set HEDEF=%1
if "%HEDEF%"=="" set HEDEF=template_debug
scons platform=windows arch=x86_64 target=%HEDEF% api_version=4.8
