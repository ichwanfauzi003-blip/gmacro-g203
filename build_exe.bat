@echo off
setlocal
py -m pip install --upgrade pyinstaller
py -m PyInstaller --noconfirm --onefile --windowed --name GMacro_G203 gmacro_g203.pyw
echo.
echo Selesai. File EXE ada di folder dist.
pause
