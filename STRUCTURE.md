# 📁 Structure du Projet

```
PROJET SHED/
│
├── 📄 app_gui.py                    ⭐ Application principale (interface graphique)
├── 📄 main.py                       🔄 Version console (ancien)
├── 📄 start.py                      🚀 Script de lancement intelligent
├── 📄 run.bat                       🎯 Lancement rapide (Windows)
├── 📄 config.py                     ⚙️  Configuration de l'application
│
├── 📚 Documentation
├── 📄 README.md                     📖 Guide d'utilisation complet
├── 📄 STRUCTURE.md                  📁 Ce fichier
├── 📄 requirements.txt              📦 Dépendances Python
│
├── 🔧 Utilitaires
├── 📄 generer_donnees_exemple.py   📊 Génère des données de test
├── 📄 __init__.py                   📦 Package Python
│
├── 💾 Données
├── 📄 stock.json                    📊 Base de données (créée à l'utilisation)
├── 📄 stock_exemple.json            📋 Données d'exemple
├── 📄 export_stock.csv              📤 Exports (créés par l'application)
└── 📄 export_stock.json             📤 Exports (créés par l'application)

.venv/                              🐍 Environnement virtuel Python
```

---

## 📄 Description des fichiers

### ⭐ app_gui.py (FICHIER PRINCIPAL)
- **Contient**: Classe GestionnaireStock + Interface PyQt5
- **Taille**: ~500 lignes
- **Fonctionnalités**:
  - MainWindow (fenêtre principale avec tableau)
  - AjouterEtiquetteDialog (fenêtre d'ajout)
  - ModifierEtiquetteDialog (fenêtre de modification)
  - DetailsEtiquetteDialog (fenêtre de détails)
  - RapportDialog (fenêtre de rapport)

### 🔄 main.py (ANCIEN - CONSOLE)
- **Utilité**: Version ancienne en mode console
- **État**: Fonctionnelle mais remplacée par app_gui.py
- **Garde**: Pour référence ou fallback

### 🚀 start.py
- **Utilité**: Lancement intelligent de l'application
- **Fonction**: Vérifie et installe les dépendances
- **Avantage**: Pas besoin de configuration manuelle

### 📄 config.py
- **Contient**: Tous les paramètres configurables
- **Exemples**:
  - SEUIL_ALERTE = 5
  - LARGEUR_FENETRE = 1200
  - FORMAT_DATE = "%d/%m/%Y %H:%M"

### 📊 generer_donnees_exemple.py
- **Utilité**: Crée un fichier de données de test
- **Usage**: `python generer_donnees_exemple.py`
- **Crée**: stock_exemple.json avec 5 articles

---

## 🚀 Comment utiliser

### Option 1: Lancement rapide (Windows)
```bash
Double-clic sur: run.bat
```

### Option 2: Script Python intelligent
```bash
python start.py
```

### Option 3: Lancement direct
```bash
python app_gui.py
```

### Option 4: Mode console (ancien)
```bash
python main.py
```

---

## 📚 Classes et Structure OOP

### GestionnaireStock
```python
class GestionnaireStock:
    - charger_stock()           # Charge JSON
    - sauvegarder_stock()       # Sauvegarde JSON
    - ajouter_etiquette()       # Ajoute une étiquette
    - modifier_quantite()       # Modifie quantité + historique
    - supprimer_etiquette()     # Supprime l'étiquette
    - exporter_csv()            # Export en CSV
    - exporter_json()           # Export en JSON
    - importer_donnees()        # Import depuis CSV
    - generer_rapport()         # Génère statistiques
```

### MainWindow (PyQt5)
```python
class MainWindow(QMainWindow):
    - initUI()                  # Crée interface principale
    - load_stock_table()        # Remplit le tableau
    - ajouter_etiquette()       # Ouvre dialog d'ajout
    - modifier_etiquette()      # Ouvre dialog de modification
    - afficher_details()        # Ouvre dialog de détails
    - supprimer_etiquette()     # Supprime avec confirmation
    - afficher_rapport()        # Affiche rapport
    - verifier_alertes()        # Affiche alertes
```

### Dialogs (Sous-fenêtres)
- `AjouterEtiquetteDialog` - Formulaire d'ajout
- `ModifierEtiquetteDialog` - Modification de quantité
- `DetailsEtiquetteDialog` - Historique complet
- `RapportDialog` - Affichage rapport

---

## 💾 Format des données

### JSON (stock.json)
```json
{
  "CODE001": {
    "nom": "Étiquette Standard",
    "quantite": 150,
    "date_ajout": "06/05/2026 14:30",
    "historique": [
      {"action": "Création", "quantite": 150, "date": "06/05/2026 14:30"},
      {"action": "Retrait", "quantite": 50, "date": "06/05/2026 15:45"}
    ]
  }
}
```

### CSV (export_stock.csv)
```
Code;Nom;Quantité;Date d'ajout
CODE001;Étiquette Standard;150;06/05/2026 14:30
CODE002;Étiquette Colorée;80;05/05/2026 10:00
```

---

## 🎨 Interface Utilisateur

### Fenêtre Principale
- **Menu Bar**: Fichier | Outils | (Quit)
- **Boutons**: Ajouter | Modifier | Détails | Supprimer | Actualiser
- **Tableau**: Code | Nom | Quantité | Date | Statut
- **Barre de Statut**: Nombre total d'articles

### Dialogs (Fenêtres supplémentaires)
1. **Ajouter Étiquette** - Formulaire
2. **Modifier Étiquette** - Changer quantité
3. **Détails Étiquette** - Afficher historique
4. **Rapport Stock** - Statistiques
5. **Messages** - Confirmations, erreurs

---

## ⚙️ Configuration

Tous les paramètres se trouvent dans `config.py`:

```python
FICHIER_STOCK = "stock.json"        # Nom du fichier
SEUIL_ALERTE = 5                    # Seuil d'alerte
LARGEUR_FENETRE = 1200             # Largeur
HAUTEUR_FENETRE = 700              # Hauteur
NOMBRE_TOP_ARTICLES = 3             # Top articles rapport
COULEUR_BOUTON = "#007AFF"         # Couleur boutons
```

---

## 📦 Dépendances

Voir `requirements.txt`:
```
PyQt5==5.15.9
openpyxl==3.10.10
```

Installation:
```bash
pip install -r requirements.txt
```

---

## 🔧 Développement

### Modifier l'interface
1. Ouvrir `app_gui.py`
2. Modifier la méthode `initUI()` de `MainWindow`
3. Relancer l'application

### Ajouter une nouvelle fonctionnalité
1. Ajouter méthode à `GestionnaireStock`
2. Ajouter bouton/menu dans `MainWindow.initUI()`
3. Connecter le bouton à la nouvelle méthode

### Déboguer
1. Lancer: `python app_gui.py`
2. Les erreurs apparaîtront dans la console

---

## 📊 Exemple d'utilisation

1. **Lancer l'app**: `python app_gui.py`
2. **Ajouter articles**: Bouton "Ajouter"
3. **Vérifier alertes**: Menu Outils → Vérifier Alertes
4. **Générer rapport**: Menu Outils → Générer Rapport
5. **Exporter**: Menu Fichier → Exporter CSV/JSON

---

## 🆘 Troubleshooting

| Problème | Solution |
|----------|----------|
| PyQt5 not installed | `pip install PyQt5` |
| stock.json not found | Créez un premier article |
| Import CSV échoue | Vérifiez le format et encoding |
| App lente | Réduisez le nombre d'articles |

---

**Projet**: Gestion de Stock d'Étiquettes  
**Version**: 1.0  
**Niveau**: Débutant (70% Python)  
**Framework**: PyQt5  
**Dernière mise à jour**: 06/05/2026
