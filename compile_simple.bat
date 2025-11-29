@echo off
echo Compiling Red Team Implant...
pyinstaller --onefile --noconsole test_implant.py
echo Done! Check dist/test_implant.exe
