@echo off
python -m pip install --upgrade pip
python -m pip install pyinstaller
pyinstaller --noconfirm --clean --onefile --windowed --name CS16_Demo_Loader cs16_loader.py
echo.
echo Build finished. EXE is in the dist folder.
pause
