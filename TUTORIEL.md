# 📚 Tutoriel Complet - Gestion de Stock d'Étiquettes

## 🎯 Table des matières
1. [Installation](#installation)
2. [Premier lancement](#premier-lancement)
3. [Ajouter des articles](#ajouter-des-articles)
4. [Gérer les quantités](#gérer-les-quantités)
5. [Consulter les données](#consulter-les-données)
6. [Générer des rapports](#générer-des-rapports)
7. [Importer/Exporter](#importerexporter)
8. [Astuces et conseils](#astuces-et-conseils)

---

## 📥 Installation

### Prérequis
- **Python 3.8+** (recommandé 3.10+)
- **Windows, macOS ou Linux**

### Étapes

#### 1️⃣ Télécharger le projet
```bash
# Aller dans le dossier du projet
cd "PROJET SHED"
```

#### 2️⃣ Lancer l'installation automatique
**Option A - Windows (plus facile)**
```bash
Double-clic sur run.bat
```

**Option B - Tous OS**
```bash
python start.py
```

**Option C - Manuel**
```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
python app_gui.py
```

#### 3️⃣ Première utilisation
L'application crée automatiquement `stock.json` à la première utilisation.

---

## 🚀 Premier lancement

Après le démarrage de l'application:

```
┌─────────────────────────────────────┐
│ Gestion de Stock d'Étiquettes      │
├─────────────────────────────────────┤
│ [➕] [✏️] [📋] [🗑️] [🔄]            │
├─────────────────────────────────────┤
│ Code | Nom | Quantité | Date | ... │
│                                     │
│ (tableau vide pour le moment)      │
│                                     │
├─────────────────────────────────────┤
│ Prêt                               │
└─────────────────────────────────────┘
```

**Menu Bar**:
- **Fichier**: Importer, Exporter, Quitter
- **Outils**: Rapport, Alertes

---

## ➕ Ajouter des articles

### Méthode 1: Bouton "Ajouter"
1. Cliquez sur le bouton **[➕ Ajouter]**
2. Remplissez le formulaire:
   - **Code**: ETIQ001 (identifiant unique)
   - **Nom**: Étiquette Standard 100x50
   - **Quantité initiale**: 150
3. Cliquez **[Ajouter]**

### Méthode 2: Menu
1. Menu → **Fichier** → **Importer CSV**
2. Sélectionnez un fichier CSV au format:
   ```
   Code;Nom;Quantité;Date d'ajout
   ETIQ001;Étiquette Standard;150;06/05/2026 14:30
   ```

### Exemple d'ajout
```
Dialog "Ajouter une étiquette"
┌──────────────────────────────┐
│ Code: [ETIQ001________]      │
│ Nom: [Étiquette Standard___] │
│ Quantité: [150          ▼]   │
│ [Ajouter] [Annuler]          │
└──────────────────────────────┘
```

✅ **Résultat**: Article ajouté et visible dans le tableau

---

## 📊 Gérer les quantités

### Modifier une quantité

1. **Sélectionnez** l'article dans le tableau
2. Cliquez **[✏️ Modifier]**
3. Modifiez la **quantité**
4. Cliquez **[Modifier]**

### Exemple
```
Avant:  ETIQ001 | Étiquette Standard | 150 | 06/05/2026 | 🟢 OK
        ↓ (modifier de 150 à 100)
Après:  ETIQ001 | Étiquette Standard | 100 | 06/05/2026 | 🟢 OK
```

### Historique
Chaque modification est enregistrée:
- Quantité précédente
- Quantité nouvelle
- Date et heure exacte

---

## 👁️ Consulter les données

### Voir les détails d'un article

1. **Sélectionnez** l'article
2. Cliquez **[📋 Détails]**

### Affiche:
```
┌────────────────────────────────┐
│ Code: ETIQ001                  │
│ Nom: Étiquette Standard        │
│ Quantité actuelle: 100 unités  │
│ Ajouté le: 06/05/2026 14:30   │
│                                │
│ Historique:                    │
│ • Création: 150 (06/05 14:30) │
│ • Retrait: 50 (06/05 15:45)   │
│ • Ajout: 30 (07/05 09:00)     │
│                                │
│ [Fermer]                       │
└────────────────────────────────┘
```

### Tableau principal
- 🟢 **Vert** = Stock OK (> 5 unités)
- 🔴 **Rouge** = Stock faible (≤ 5 unités)

---

## 📈 Générer des rapports

### Rapport complet

Menu → **Outils** → **Générer Rapport**

Affiche:
```
📊 RAPPORT DE STOCK
Date: 06/05/2026 14:30

📈 STATISTIQUES:
• Total d'articles: 5
• Quantité totale: 558 unités
• Moyenne par article: 111 unités

🚨 ARTICLES AVEC STOCK FAIBLE (≤ 5):
  • ETIQ002 (Colorée Bleu): 3 unités
  • ETIQ005 (Haute Température): 2 unités

📈 TOP 3 ARTICLES LES PLUS STOCKÉS:
  1. ETIQ004 (Plastique): 250 unités
  2. ETIQ001 (Standard): 150 unités
  3. ETIQ003 (Réfléchissante): 75 unités
```

### Vérifier les alertes

Menu → **Outils** → **Vérifier Alertes**

Affiche uniquement les articles avec stock faible.

---

## 📤 Importer/Exporter

### 📥 Importer un fichier CSV

1. Menu → **Fichier** → **Importer CSV**
2. Sélectionnez un fichier `.csv`
3. Format attendu:
   ```
   Code;Nom;Quantité;Date d'ajout
   ETIQ001;Standard;150;06/05/2026 14:30
   ETIQ002;Colorée;80;05/05/2026 10:00
   ```
4. Les articles sont **ajoutés** au stock existant

### 📤 Exporter en CSV

1. Menu → **Fichier** → **Exporter CSV**
2. Choisissez le nom du fichier: `export_stock.csv`
3. Ouvrez avec: Excel, Google Sheets, etc.

### 📤 Exporter en JSON

1. Menu → **Fichier** → **Exporter JSON**
2. Choisissez le nom du fichier: `export_stock.json`
3. Contient l'**historique complet**

### Exemple d'export

**CSV** (simple):
```
Code;Nom;Quantité;Date d'ajout
ETIQ001;Standard;150;06/05/2026 14:30
ETIQ002;Colorée;80;05/05/2026 10:00
```

**JSON** (complet):
```json
{
  "ETIQ001": {
    "nom": "Standard",
    "quantite": 150,
    "date_ajout": "06/05/2026 14:30",
    "historique": [...]
  }
}
```

---

## 🎯 Cas d'usage courants

### Cas 1: Ajouter rapidement 10 articles

1. Préparez un fichier **import.csv**
2. Importez-le: Menu → Fichier → Importer CSV

### Cas 2: Suivre les pertes de stock

1. Consultez l'**historique** de chaque article
2. Identifiez les **patterns** de consommation

### Cas 3: Générer un rapport mensuel

1. Menu → Outils → Générer Rapport
2. Prendre une **capture d'écran**
3. Exporter en CSV pour archivage

### Cas 4: Alerter sur les articles critiques

1. Menu → Outils → Vérifier Alertes
2. Commander les articles avec stock faible
3. Mettre à jour après réception

---

## 💡 Astuces et conseils

### ✅ Bonnes pratiques

1. **Code unique**: Utilisez des codes significatifs
   - ✅ `ETIQ-STD-100x50`
   - ❌ `ABC`, `123`

2. **Sauvegarde régulière**: Exportez en JSON
   ```
   Menu → Fichier → Exporter JSON
   ```

3. **Audit trail**: L'historique enregistre tout
   - Qui a modifié? (date/heure)
   - Combien? (quantité)
   - Pourquoi? (consultez vos notes)

4. **Alertes**: Vérifiez régulièrement
   ```
   Menu → Outils → Vérifier Alertes
   ```

### 🔧 Personnalisation

#### Modifier le seuil d'alerte
Ouvrez `config.py` et changez:
```python
SEUIL_ALERTE = 5  # Changez en 10, 20, etc.
```

#### Ajouter des colonnes
Modifiez `load_stock_table()` dans `app_gui.py`

#### Changer les couleurs
Modifiez le `StyleSheet` dans `MainWindow.initUI()`

---

## 🆘 Erreurs courantes

### ❌ "Étiquette ETIQ001 existe déjà!"
**Solution**: Utilisez un code unique ou supprimez l'ancien

### ❌ "Le stock est vide!"
**Solution**: Ajoutez au moins un article

### ❌ "Fichier CSV introuvable"
**Solution**: Vérifiez le chemin et le nom du fichier

### ❌ "Veuillez sélectionner une étiquette"
**Solution**: Cliquez sur une ligne du tableau avant d'appuyer sur Modifier

### ❌ PyQt5 not installed
```bash
pip install PyQt5
```

---

## 📞 Support

### Questions fréquentes

**Q: Les données sont-elles sauvegardées automatiquement?**
R: Oui, chaque action modifie `stock.json`

**Q: Puis-je récupérer un article supprimé?**
R: Non directement, mais vous pouvez importer depuis une sauvegarde JSON

**Q: Combien d'articles puis-je stocker?**
R: Théoriquement illimité, mais l'app ralentit après 10,000

**Q: Comment archiver les données?**
R: Exportez régulièrement en JSON/CSV

---

## 🚀 Prochaines étapes

1. **Ajouter vos premiers articles**
2. **Générer un rapport** pour vérifier
3. **Configurer les alertes** à votre seuil
4. **Planifier des exports** réguliers
5. **Intégrer** dans votre workflow

---

**Besoin d'aide?**
- Consultez [README.md](README.md) pour les détails techniques
- Consultez [STRUCTURE.md](STRUCTURE.md) pour la structure du code
- Vérifiez que `app_gui.py` est bien présent

**Bon usage! 🎉**
