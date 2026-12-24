@echo off
rem Writes home_alone.bin to the board
setlocal
cd /d "%~dp0"
if not exist home_alone.bin goto nobin
if defined IDF_PATH where cmake >nul 2>&1 && goto ready
set IDF=C:\Espressif\frameworks\esp-idf-v5.5.6-2
set IDF_TOOLS_PATH=C:\Espressif
set IDF_PYTHON_ENV_PATH=C:\Espressif\python_env\idf5.5_py3.11_env
if not exist "%IDF%\export.bat" goto noidf
set "PATH=%IDF_PYTHON_ENV_PATH%\Scripts;C:\Espressif\tools\idf-git\2.44.0\cmd;%PATH%"
call "%IDF%\export.bat"
if not defined IDF_PATH goto noidf
:ready
set PORT=%1
if "%PORT%"=="" set /p PORT=Board port, for example COM5: 
if "%PORT%"=="" goto end
python -m esptool --chip esp32s3 --port %PORT% --baud 921600 write_flash 0x0 home_alone.bin
if errorlevel 1 goto failed
echo.
echo DONE. If the screen is black, press RST on the board.
goto end
:nobin
echo There is no home_alone.bin here yet. Run 1_build.bat first.
goto end
:noidf
echo ESP-IDF was not found. Open "ESP-IDF 5.5 CMD" from the Start menu,
echo then drag this file into that window and press Enter.
goto end
:failed
echo.
echo FAILED. Close Arduino IDE, check the port and the cable.
echo Or hold BOOT, press RST, release BOOT, and run this file again.
:end
pause
