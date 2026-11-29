@echo off
cd /d "%~dp0"
title Instalador y Actualizador - FixFex
color 0A

:: 1. Si no existe el entorno virtual, lo crea desde cero
if not exist "venv\Scripts\python.exe" (
    echo Creando entorno virtual de python...
    python -m venv venv
    echo %CD%> "venv\ruta.txt"
    goto instalar_librerias
)

:: 2. Si ya existe, lee la ruta guardada anteriormente
set "RUTA_ANTERIOR="
if exist "venv\ruta.txt" set /p RUTA_ANTERIOR=<"venv\ruta.txt"

:: 3. Compara la ruta guardada con la ruta actual (%CD%)
if /i not "%RUTA_ANTERIOR%"=="%CD%" (
    echo Se detecto un cambio de carpeta. Reparando rutas del entorno virtual...
    python -m venv --upgrade venv
    echo %CD%> "venv\ruta.txt"
) else (
    echo Entorno virtual verificado en su ruta actual.
)

:instalar_librerias
echo.
echo Instalando / actualizando librerias...
"venv\Scripts\python.exe" -m pip install -r requisitos.txt

echo.
echo Instalacion completa. Ya puedes usar el programa :)
pause
