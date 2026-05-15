# Application de gestion de stock d'étiquettes
# Python pour débutants

import json
import os
import csv
from datetime import datetime

class GestionnaireStock:
    """Classe pour gérer le stock d'étiquettes"""
    
    def __init__(self, nom_fichier="stock.json"):
        self.nom_fichier = nom_fichier
        self.stock = self.charger_stock()
    
    def charger_stock(self):
        """Charge le stock depuis le fichier JSON"""
        if os.path.exists(self.nom_fichier):
            with open(self.nom_fichier, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def sauvegarder_stock(self):
        """Sauvegarde le stock dans le fichier JSON"""
        with open(self.nom_fichier, 'w', encoding='utf-8') as f:
            json.dump(self.stock, f, indent=2, ensure_ascii=False)
    
    def ajouter_etiquette(self, code, nom, quantite):
        """Ajoute une nouvelle étiquette au stock"""
        if code in self.stock:
            print(f"⚠️  L'étiquette {code} existe déjà!")
            return False
        
        self.stock[code] = {
            "nom": nom,
            "quantite": quantite,
            "date_ajout": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "historique": [{"action": "Création", "quantite": quantite, "date": datetime.now().strftime("%d/%m/%Y %H:%M")}]
        }
        self.sauvegarder_stock()
        print(f"✅ Étiquette {code} ajoutée avec succès!")
        return True
    
    def afficher_stock(self):
        """Affiche tout le stock"""
        if not self.stock:
            print("❌ Le stock est vide!")
            return
        
        print("\n" + "="*60)
        print("STOCK D'ÉTIQUETTES".center(60))
        print("="*60)
        
        for code, info in self.stock.items():
            print(f"\nCode: {code}")
            print(f"  Nom: {info['nom']}")
            print(f"  Quantité: {info['quantite']} unités")
            print(f"  Ajouté le: {info['date_ajout']}")
    
    def chercher_etiquette(self, code):
        """Cherche une étiquette par son code"""
        if code in self.stock:
            return self.stock[code]
        return None
    
    def modifier_quantite(self, code, quantite):
        """Modifie la quantité d'une étiquette"""
        if code not in self.stock:
            print(f"❌ Étiquette {code} introuvable!")
            return False
        
        ancienne_quantite = self.stock[code]["quantite"]
        self.stock[code]["quantite"] = quantite
        
        # Ajouter à l'historique
        action = "Ajout" if quantite > ancienne_quantite else "Retrait"
        difference = abs(quantite - ancienne_quantite)
        self.stock[code]["historique"].append({
            "action": action,
            "quantite": difference,
            "date": datetime.now().strftime("%d/%m/%Y %H:%M")
        })
        
        self.sauvegarder_stock()
        print(f"✅ Quantité modifiée: {ancienne_quantite} → {quantite}")
        return True
    
    def supprimer_etiquette(self, code):
        """Supprime une étiquette du stock"""
        if code not in self.stock:
            print(f"❌ Étiquette {code} introuvable!")
            return False
        
        del self.stock[code]
        self.sauvegarder_stock()
        print(f"✅ Étiquette {code} supprimée!")
        return True
    
    def afficher_historique(self, code):
        """Affiche l'historique des modifications"""
        if code not in self.stock:
            print(f"❌ Étiquette {code} introuvable!")
            return
        
        print(f"\nHistorique de {code}:")
        for entree in self.stock[code]["historique"]:
            print(f"  - {entree['action']}: {entree['quantite']} unités ({entree['date']})")
    
    def generer_rapport(self):
        """Génère un rapport statistique du stock"""
        if not self.stock:
            print("❌ Le stock est vide!")
            return
        
        total_quantite = 0
        total_articles = len(self.stock)
        articles_faibles = []
        seuil_alerte = 5
        
        print("\n" + "="*60)
        print("RAPPORT DE STOCK".center(60))
        print("="*60)
        print(f"Date du rapport: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        print(f"Total d'articles: {total_articles}")
        print("-"*60)
        
        for code, info in self.stock.items():
            quantite = info["quantite"]
            total_quantite += quantite
            
            if quantite <= seuil_alerte:
                articles_faibles.append((code, info["nom"], quantite))
        
        print(f"Quantité totale: {total_quantite} unités")
        print(f"Moyenne par article: {total_quantite / total_articles:.0f} unités")
        
        print("\n📉 Articles avec stock faible (≤ 5 unités):")
        if articles_faibles:
            for code, nom, quantite in articles_faibles:
                print(f"  ⚠️  {code} ({nom}): {quantite} unités")
        else:
            print("  ✅ Aucun article en alerte!")
        
        print("\n📈 Top 3 articles les plus stockés:")
        top_articles = sorted(self.stock.items(), key=lambda x: x[1]["quantite"], reverse=True)[:3]
        for i, (code, info) in enumerate(top_articles, 1):
            print(f"  {i}. {code} ({info['nom']}): {info['quantite']} unités")
        
        print("="*60)
    
    def exporter_csv(self, nom_fichier="export_stock.csv"):
        """Exporte le stock en fichier CSV"""
        if not self.stock:
            print("❌ Le stock est vide!")
            return False
        
        try:
            with open(nom_fichier, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f, delimiter=';')
                
                # En-têtes
                writer.writerow(["Code", "Nom", "Quantité", "Date d'ajout"])
                
                # Données
                for code, info in self.stock.items():
                    writer.writerow([
                        code,
                        info["nom"],
                        info["quantite"],
                        info["date_ajout"]
                    ])
            
            print(f"✅ Export réussi! Fichier: {nom_fichier}")
            return True
        except Exception as e:
            print(f"❌ Erreur lors de l'export: {e}")
            return False
    
    def exporter_json(self, nom_fichier="export_stock.json"):
        """Exporte le stock complet en JSON"""
        try:
            with open(nom_fichier, 'w', encoding='utf-8') as f:
                json.dump(self.stock, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Export JSON réussi! Fichier: {nom_fichier}")
            return True
        except Exception as e:
            print(f"❌ Erreur lors de l'export: {e}")
            return False
    
    def verifier_alertes(self):
        """Vérifie et affiche les articles en alerte"""
        seuil_alerte = 5
        articles_alerte = []
        
        for code, info in self.stock.items():
            if info["quantite"] <= seuil_alerte:
                articles_alerte.append((code, info["nom"], info["quantite"]))
        
        if articles_alerte:
            print("\n🚨 ALERTES STOCK FAIBLE:")
            print("="*50)
            for code, nom, quantite in articles_alerte:
                print(f"⚠️  {code} - {nom}: {quantite} unités")
            print("="*50)
        else:
            print("\n✅ Aucune alerte! Stock en bon état.")
    
    def importer_donnees(self, nom_fichier):
        """Importe des données d'un fichier CSV"""
        if not os.path.exists(nom_fichier):
            print(f"❌ Fichier {nom_fichier} introuvable!")
            return False
        
        try:
            with open(nom_fichier, 'r', encoding='utf-8') as f:
                reader = csv.reader(f, delimiter=';')
                next(reader)  # Sauter l'en-tête
                
                count = 0
                for row in reader:
                    if len(row) >= 3:
                        code, nom, quantite = row[0], row[1], int(row[2])
                        self.ajouter_etiquette(code, nom, quantite)
                        count += 1
            
            print(f"✅ {count} articles importés!")
            return True
        except Exception as e:
            print(f"❌ Erreur lors de l'import: {e}")
            return False


def menu_principal():
    """Menu principal de l'application"""
    gestionnaire = GestionnaireStock()
    
    while True:
        print("\n" + "="*50)
        print("GESTION DE STOCK D'ÉTIQUETTES".center(50))
        print("="*50)
        print("📋 CONSULTATION")
        print("  1. Afficher le stock")
        print("  2. Chercher une étiquette")
        print("  3. Voir l'historique")
        print("  4. Vérifier les alertes")
        
        print("\n✏️  MODIFICATION")
        print("  5. Ajouter une étiquette")
        print("  6. Modifier la quantité")
        print("  7. Supprimer une étiquette")
        
        print("\n📊 RAPPORTS & EXPORTS")
        print("  8. Générer un rapport")
        print("  9. Exporter en CSV")
        print("  10. Exporter en JSON")
        print("  11. Importer depuis CSV")
        
        print("\n  0. Quitter")
        print("="*50)
        
        choix = input("Choisir une option: ").strip()
        
        if choix == "1":
            gestionnaire.afficher_stock()
        
        elif choix == "2":
            code = input("Code à chercher: ").strip()
            info = gestionnaire.chercher_etiquette(code)
            if info:
                print(f"\n✅ Trouvé!")
                print(f"  Nom: {info['nom']}")
                print(f"  Quantité: {info['quantite']} unités")
                print(f"  Ajouté le: {info['date_ajout']}")
            else:
                print(f"❌ Étiquette {code} introuvable!")
        
        elif choix == "3":
            code = input("Code de l'étiquette: ").strip()
            gestionnaire.afficher_historique(code)
        
        elif choix == "4":
            gestionnaire.verifier_alertes()
        
        elif choix == "5":
            code = input("Code de l'étiquette: ").strip()
            nom = input("Nom: ").strip()
            try:
                quantite = int(input("Quantité initiale: ").strip())
                if quantite < 0:
                    print("❌ La quantité doit être positive!")
                else:
                    gestionnaire.ajouter_etiquette(code, nom, quantite)
            except ValueError:
                print("❌ Veuillez entrer un nombre valide!")
        
        elif choix == "6":
            code = input("Code de l'étiquette: ").strip()
            try:
                quantite = int(input("Nouvelle quantité: ").strip())
                if quantite < 0:
                    print("❌ La quantité doit être positive!")
                else:
                    gestionnaire.modifier_quantite(code, quantite)
            except ValueError:
                print("❌ Veuillez entrer un nombre valide!")
        
        elif choix == "7":
            code = input("Code à supprimer: ").strip()
            confirmation = input("Êtes-vous sûr? (oui/non): ").strip().lower()
            if confirmation == "oui":
                gestionnaire.supprimer_etiquette(code)
        
        elif choix == "8":
            gestionnaire.generer_rapport()
        
        elif choix == "9":
            nom_fichier = input("Nom du fichier (défaut: export_stock.csv): ").strip()
            if not nom_fichier:
                nom_fichier = "export_stock.csv"
            gestionnaire.exporter_csv(nom_fichier)
        
        elif choix == "10":
            nom_fichier = input("Nom du fichier (défaut: export_stock.json): ").strip()
            if not nom_fichier:
                nom_fichier = "export_stock.json"
            gestionnaire.exporter_json(nom_fichier)
        
        elif choix == "11":
            nom_fichier = input("Nom du fichier à importer: ").strip()
            if nom_fichier:
                gestionnaire.importer_donnees(nom_fichier)
            else:
                print("❌ Veuillez entrer un nom de fichier valide!")
        
        elif choix == "0":
            print("Au revoir! 👋")
            break
        
        else:
            print("❌ Choix invalide!")


if __name__ == "__main__":
    menu_principal()
