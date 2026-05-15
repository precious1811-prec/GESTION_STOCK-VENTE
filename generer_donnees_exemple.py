import json
import os
from datetime import datetime

def creer_donnees_exemple():
    """Crée un fichier stock_exemple.json avec des données de test"""
    
    donnees_exemple = {
        "ETIQ001": {
            "nom": "Étiquette Standard 100x50",
            "quantite": 150,
            "date_ajout": "01/05/2026 09:00",
            "historique": [
                {"action": "Création", "quantite": 150, "date": "01/05/2026 09:00"},
                {"action": "Retrait", "quantite": 50, "date": "03/05/2026 14:30"},
                {"action": "Ajout", "quantite": 100, "date": "04/05/2026 10:15"}
            ]
        },
        "ETIQ002": {
            "nom": "Étiquette Colorée Bleu",
            "quantite": 3,
            "date_ajout": "02/05/2026 11:30",
            "historique": [
                {"action": "Création", "quantite": 200, "date": "02/05/2026 11:30"},
                {"action": "Retrait", "quantite": 197, "date": "05/05/2026 16:45"}
            ]
        },
        "ETIQ003": {
            "nom": "Étiquette Réfléchissante",
            "quantite": 75,
            "date_ajout": "28/04/2026 08:00",
            "historique": [
                {"action": "Création", "quantite": 75, "date": "28/04/2026 08:00"}
            ]
        },
        "ETIQ004": {
            "nom": "Étiquette Plastique Résistant",
            "quantite": 250,
            "date_ajout": "20/04/2026 14:00",
            "historique": [
                {"action": "Création", "quantite": 500, "date": "20/04/2026 14:00"},
                {"action": "Retrait", "quantite": 250, "date": "25/04/2026 09:30"}
            ]
        },
        "ETIQ005": {
            "nom": "Étiquette Haute Température",
            "quantite": 50,
            "date_ajout": "15/04/2026 10:00",
            "historique": [
                {"action": "Création", "quantite": 100, "date": "15/04/2026 10:00"},
                {"action": "Retrait", "quantite": 50, "date": "22/04/2026 13:15"}
            ]
        }
    }
    
    with open("stock_exemple.json", "w", encoding="utf-8") as f:
        json.dump(donnees_exemple, f, indent=2, ensure_ascii=False)
    
    print("✅ Fichier stock_exemple.json créé!")
    print("📊 Données d'exemple générées avec 5 articles")
    print()
    print("Pour charger ces données:")
    print("1. Lancez l'application: python app_gui.py")
    print("2. Menu → Fichier → Importer CSV")
    print("3. Ou copiez/renommez stock_exemple.json en stock.json")

if __name__ == "__main__":
    creer_donnees_exemple()
