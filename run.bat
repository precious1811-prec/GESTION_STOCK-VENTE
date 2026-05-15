@echo off
REM Script de lancement de l'application
REM Gestion de Stock d'Étiquettes - Interface Graphique

echo ===================================
echo Demarrage de l'application...
echo ===================================
echo.

REM Vérifier si le virtualenv existe
if not exist ".venv" (
    echo Creation du virtualenv...
    python -m venv .venv
)

REM Activer le virtualenv
call .venv\Scripts\activate.bat

REM Installer les dépendances
echo Installation des dépendances...
pip install -q -r requirements.txt

REM Lancer l'application
echo.
echo Lancement de l'application...
echo.
python app_gui.py

pause
