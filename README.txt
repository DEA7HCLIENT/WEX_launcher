CS 1.6 Demo Loader

Files:
- cs16_loader.py: Python GUI launcher
- build_exe.bat: builds a Windows .exe with PyInstaller

Build on Windows:
1. Install Python 3.10+ from python.org and enable "Add Python to PATH".
2. Put cs16_loader.py and build_exe.bat in the same folder.
3. Double-click build_exe.bat.
4. Find dist\CS16_Demo_Loader.exe.

The AIM and WH switches are interface-only demo toggles. This project does not
inject into the game, read game memory, aim at players, or reveal players through walls.
The Launch button only starts the executable you select (for example, hl.exe).
