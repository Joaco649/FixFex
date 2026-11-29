@echo off
cd /d "%~dp0"
title FixFex
mode con: cols=80 lines=25
color 0B

venv\Scripts\python.exe "FixFex.py"