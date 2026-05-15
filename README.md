# 🎨 Gestion de Stock d'Étiquettes - Interface Graphique

## 📋 Installation et Lancement

### 1️⃣ Configuration automatique
L'environnement Python a déjà été configuré avec un virtualenv.

### 2️⃣ Packages installés
- **PyQt5** - Interface graphique professionnelle
- **openpyxl** - Support Excel (optionnel)

### 3️⃣ Lancer l'application

Ouvrez PowerShell dans le dossier du projet et tapez:

```powershell
.venv/Scripts/python.exe app_gui.py
```

Ou en raccourci:
```powershell
python app_gui.py
```

---

## 🎯 Fonctionnalités

### 📊 Interface Principale
- **Tableau récapitulatif** avec code, nom, quantité, date d'ajout et statut
- **Code couleur** : 🟢 Stock OK | 🔴 Stock faible (≤ 5)
- **Barre de statut** avec le nombre total d'articles

### ➕ Gestion des Articles

#### Ajouter une étiquette
- Bouton "Ajouter" ou Menu → Fichier
- Fenêtre de dialogue avec champs:
  - Code (identifiant unique)
  - Nom (description)
  - Quantité initiale
- Sauvegarde automatique

#### Modifier une étiquette
- Sélectionner une ligne dans le tableau
- Bouton "Modifier"
- Changez la quantité
- L'historique est mis à jour automatiquement

#### Voir les détails
- Sélectionner une ligne
- Bouton "Détails"
- Affiche:
  - Code, nom, quantité
  - Date d'ajout
  - **Historique complet** des modifications

#### Supprimer une étiquette
- Sélectionner une ligne
- Bouton "Supprimer"
- Demande de confirmation

### 📊 Rapports et Alertes

#### Générer un rapport
- Menu → Outils → Générer Rapport
- Affiche:
  - Total d'articles et quantité totale
  - Moyenne par article
  - **Articles en alerte** (stock ≤ 5)
  - **Top 3** articles les plus stockés

#### Vérifier les alertes
- Menu → Outils → Vérifier Alertes
- Liste les articles avec stock faible
- Interface visuelle claire

### 📁 Imports/Exports

#### Exporter en CSV
- Menu → Fichier → Exporter CSV
- Fichier compatible Excel, Google Sheets, etc.
- Format: Code; Nom; Quantité; Date d'ajout

#### Exporter en JSON
- Menu → Fichier → Exporter JSON
- Export complet avec historique
- Utile pour les sauvegardes

#### Importer CSV
- Menu → Fichier → Importer CSV
- Charge des articles depuis un fichier CSV
- Ajoute automatiquement au stock existant

---

## 🎨 Design et Interface

✨ **Caractéristiques**:
- Interface moderne avec boutons bleus
- Tableau avec alternance de couleurs
- Codes couleur pour les alertes
- Dialogues clairs et intuitifs
- Menu bar pour accès rapide

### 🎯 Multi-fenêtres
- **Fenêtre principale** : tableau et boutons
- **Fenêtre Ajouter** : formulaire d'ajout
- **Fenêtre Modifier** : modification de quantité
- **Fenêtre Détails** : affichage de l'historique
- **Fenêtre Rapport** : statistiques
- **Boîtes de dialogue** : confirmations, avertissements

---

## 📊 Données

### Stockage
Les données sont sauvegardées automatiquement dans **stock.json**

Format:
```json
{
  "ETIQ001": {
    "nom": "Étiquette Standard",
    "quantite": 150,
    "date_ajout": "06/05/2026 14:30",
    "historique": [
      {
        "action": "Création",
        "quantite": 150,
        "date": "06/05/2026 14:30"
      }
    ]
  }
}
```

---

## 🔧 Utilisation Avancée

### Personnaliser le seuil d'alerte
Modifiez la valeur `5` dans le code (cherchez `<= 5`)

### Ajouter de nouvelles colonnes au tableau
Modifiez la méthode `load_stock_table()` dans `MainWindow`

### Changer les couleurs
Modifiez le StyleSheet dans `initUI()`

---

## 🐛 Troubleshooting

### L'application ne démarre pas
```powershell
# Vérifiez que PyQt5 est installé
pip list | grep PyQt5

# Réinstallez si nécessaire
pip install PyQt5
```

### Erreur "stock.json not found"
L'application crée automatiquement le fichier à la première utilisation

### Le fichier CSV ne s'importe pas
Vérifiez le format:
- Délimiteur: `;` (point-virgule)
- Encodage: UTF-8
- En-têtes: Code; Nom; Quantité; Date d'ajout

---

## 💡 Conseils

1. **Sauvegardez régulièrement**: Exportez en JSON
2. **Suivez les alertes**: Vérifiez régulièrement le stock faible
3. **Historique**: Consultez l'historique pour tracer les modifications
4. **Exports**: Gardez des copies en CSV pour Excel

---

## 📝 Notes Développeur

- **Langage**: Python 3.13.5
- **Framework GUI**: PyQt5
- **Architecture**: POO (Programmation Orientée Objet)
- **Niveau**: Débutant - 70%

**Fichiers**:
- `app_gui.py` - Application graphique
- `main.py` - Version console (ancien)
- `stock.json` - Base de données

---

Bon usage! 🚀
