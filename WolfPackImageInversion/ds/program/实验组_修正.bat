@echo off
chcp 65001 >nul
cd /d "%~dp0"
python -I -X utf8 group.py --plan=plan_fix.json
pause
