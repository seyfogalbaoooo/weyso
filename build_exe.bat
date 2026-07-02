@echo off
title Puantaj Sistemi EXE Olusturucu

echo Paketler kuruluyor...
py -m pip install --upgrade pip
py -m pip install pyinstaller customtkinter openpyxl pillow

echo Eski build dosyalari temizleniyor...
rmdir /s /q build
rmdir /s /q dist
del /q PuantajSistemi.spec

echo EXE olusturuluyor...
py -m PyInstaller --noconfirm --onedir --windowed --name PuantajSistemi main.py

echo Gerekli klasorler kopyalaniyor...
xcopy assets dist\PuantajSistemi\assets\ /E /I /Y
mkdir dist\PuantajSistemi\database
mkdir dist\PuantajSistemi\exports
mkdir dist\PuantajSistemi\exports\excel
mkdir dist\PuantajSistemi\exports\pdf
mkdir dist\PuantajSistemi\backups

echo.
echo TAMAMLANDI.
echo EXE burada:
echo dist\PuantajSistemi\PuantajSistemi.exe
echo.
echo seyfullah saygilarla sunar...
pause