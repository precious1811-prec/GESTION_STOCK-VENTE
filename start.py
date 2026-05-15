#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script de lancement de l'application Gestion de Stock d'Étiquettes
Gère automatiquement l'installation des dépendances
"""

import sys
import subprocess
import os

def check_pyqt5():
    """Vérifie si PyQt5 est installé"""
    try:
        import PyQt5
        return True
    except ImportError:
        return False

def install_requirements():
    """Installe les dépendances depuis requirements.txt"""
    print("Installation des dépendances...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def main():
    print("=" * 50)
    print("Gestion de Stock d'Étiquettes - Lancement")
    print("=" * 50)
    print()
    
    # Vérifier PyQt5
    if not check_pyqt5():
        print("❌ PyQt5 n'est pas installé.")
        print("Installation en cours...")
        install_requirements()
        print("✅ Installation terminée!")
        print()
    
    # Lancer l'application
    print("🚀 Lancement de l'application...")
    print()
    
    try:
        from app_gui import main as run_app
        run_app()
    except Exception as e:
        print(f"❌ Erreur lors du lancement: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
