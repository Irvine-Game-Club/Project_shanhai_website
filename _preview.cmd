@echo off
cd /d "%~dp0"
set "PATH=%~dp0..\Python;%PATH%"
python _studio\build_site.py && python _studio\check_site.py && start "" "%~dp0index-zh-Hans.html"
if errorlevel 1 pause
