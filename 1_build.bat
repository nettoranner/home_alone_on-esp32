@echo off
rem Turns the source code into one file: home_alone.bin
setlocal
set "SRC=%~dp0"
set "WORK=C:\esp32\home_alone"
if defined IDF_PATH where cmake >nul 2>&1 && goto ready
set IDF=C:\Espressif\frameworks\esp-idf-v5.5.6-2
set IDF_TOOLS_PATH=C:\Espressif
set IDF_PYTHON_ENV_PATH=C:\Espressif\python_env\idf5.5_py3.11_env
if not exist "%IDF%\export.bat" goto noidf
set "PATH=%IDF_PYTHON_ENV_PATH%\Scripts;C:\Espressif\tools\idf-git\2.44.0\cmd;%PATH%"
call "%IDF%\export.bat"
if not defined IDF_PATH goto noidf
:ready
echo.
echo [1/3] Copying the code to %WORK% (short path, Windows needs it)
cd /d "%SRC%"
xcopy *.* "%WORK%" /E /I /Y /Q >nul
if errorlevel 1 goto failed
cd /d "%WORK%"
echo [2/3] Compiling. The first time takes several minutes.
python build_img.py games\ha1.bin games\ha2.bin games\beta.bin home_alone.bin menu
if errorlevel 1 goto failed
echo [3/3] Copying the result back
copy /y home_alone.bin "%SRC%home_alone.bin" >nul
if errorlevel 1 goto failed
echo.
echo DONE: home_alone.bin is next to this file. Now run 2_flash.bat
goto end
:noidf
echo ESP-IDF was not found. Open "ESP-IDF 5.5 CMD" from the Start menu,
echo then drag this file into that window and press Enter.
goto end
:failed
echo.
echo BUILD FAILED. Copy the last 30 lines above and send them to Claude.
:end
pause
