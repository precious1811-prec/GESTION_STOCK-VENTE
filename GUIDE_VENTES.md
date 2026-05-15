# 💰 GUIDE DES VENTES - Application Gestion Stock et Ventes

## 🎯 Vue d'ensemble

L'application a maintenant **deux onglets principaux**:
1. **📦 Stock** - Gestion des articles en stock
2. **💸 Ventes** - Enregistrement et suivi des ventes

---

## 🆕 NOUVELLE PARTIE: VENTES

### 📋 Onglet Ventes

L'onglet **Ventes** affiche un tableau avec:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ N°    │ Étiquette                   │ Quantité │ Prix U. │ Total  │ Client  │
│ Fac   │ (Code - Nom)               │          │         │ (€)    │         │
├─────────────────────────────────────────────────────────────────────────────┤
│ 1     │ ETIQ001 - Étiquette Std    │ 10       │ 15.50€  │ 155€   │ Dupont  │
│ 2     │ ETIQ002 - Colorée Bleu     │ 5        │ 20.00€  │ 100€   │ -       │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 🔘 Boutons disponibles

```
[💰 Enregistrer Vente] [📄 Voir Facture] [🗑️ Supprimer Vente] [🔄 Actualiser]
```

---

## 💰 ENREGISTRER UNE VENTE

### Processus étape par étape

#### 1️⃣ Cliquer sur **[💰 Enregistrer Vente]**

Une fenêtre de dialogue s'ouvre:

```
┌───────────────────────────────────────┐
│ Enregistrer une vente                 │
├───────────────────────────────────────┤
│ Sélectionner une étiquette:           │
│ [ETIQ001 - Std (Stock: 150)   ▼]     │
│                                       │
│ Quantité vendue:                      │
│ [10                            ▼]    │
│                                       │
│ Prix unitaire (€):                    │
│ [15.50                         ▼]    │
│                                       │
│ Client (optionnel):                   │
│ [Dupont SA                    ]      │
│                                       │
│ [Enregistrer vente]  [Annuler]       │
└───────────────────────────────────────┘
```

#### 2️⃣ Remplir les champs

- **Étiquette**: Choisissez dans la liste déroulante
- **Quantité**: Nombre d'unités vendues
- **Prix unitaire**: Prix par unité (en euros)
- **Client**: Nom du client (facultatif)

#### 3️⃣ Cliquer **[Enregistrer vente]**

✅ **Résultat**:
- ✔️ Facture numérotée automatiquement
- ✔️ Stock diminue automatiquement
- ✔️ Vente enregistrée avec date/heure
- ✔️ Message de confirmation

```
╔════════════════════════════════╗
║         Succès                 ║
╠════════════════════════════════╣
║ Vente enregistrée!             ║
║ N° Facture: 1                  ║
║ Montant: 155.00€              ║
╚════════════════════════════════╝
```

---

## 📄 AFFICHER UNE FACTURE

### Voir les détails d'une vente

1. **Sélectionnez** une ligne dans le tableau des ventes
2. Cliquez sur **[📄 Voir Facture]**

### Facture s'affiche

```
═══════════════════════════════════════════
                FACTURE
═══════════════════════════════════════════

N° Facture: 1
Date: 06/05/2026 14:35:42

───────────────────────────────────────────
ARTICLE
───────────────────────────────────────────
Code: ETIQ001
Nom: Étiquette Standard 100x50
Quantité: 10 unité(s)
Prix unitaire: 15.50€

───────────────────────────────────────────
DÉTAILS CLIENT
───────────────────────────────────────────
Client: Dupont SA

───────────────────────────────────────────
TOTAL
───────────────────────────────────────────
Montant: 155.00€

═══════════════════════════════════════════
        Merci de votre achat!
═══════════════════════════════════════════
```

---

## 🗑️ SUPPRIMER UNE VENTE

### Annuler une vente

1. **Sélectionnez** la facture à supprimer
2. Cliquez **[🗑️ Supprimer Vente]**
3. **Confirmez** l'action

⚠️ **Important**: 
- La vente est supprimée
- ✔️ Le stock est **automatiquement restauré**
- Ex: Si vous aviez vendu 10 unités, les 10 unités sont rajoutées au stock

---

## 📊 RAPPORT DE VENTES

### Générer des statistiques

Menu → **Outils** → **Rapport Ventes**

Affiche:

```
💰 RAPPORT DE VENTES
Date: 06/05/2026 14:30

📊 STATISTIQUES:
• Total de ventes enregistrées: 5
• Montant total: 820.50€
• Montant moyen par vente: 164.10€

🏆 TOP 5 ARTICLES LES PLUS VENDUS (par chiffre d'affaires):
  1. ETIQ001 (Étiquette Standard)
     Quantité: 50 unités | Montant: 775.00€
  
  2. ETIQ002 (Étiquette Colorée)
     Quantité: 10 unités | Montant: 200.00€
  
  3. ETIQ003 (Réfléchissante)
     Quantité: 5 unités | Montant: 125.00€
```

---

## 📤 EXPORTER LES FACTURES

### Exporter en CSV

Menu → **Fichier** → **Exporter Factures (CSV)**

Crée un fichier `factures.csv` avec:

```csv
N° Facture;Code Étiquette;Nom;Quantité;Prix Unitaire;Prix Total;Client;Date
1;ETIQ001;Étiquette Standard;10;15.50€;155.00€;Dupont;06/05/2026
2;ETIQ002;Colorée Bleu;5;20.00€;100.00€;-;06/05/2026
```

Compatible avec:
- ✅ Excel
- ✅ Google Sheets
- ✅ LibreOffice Calc

---

## 🔗 INTÉGRATION STOCK ↔ VENTES

### Fonctionnement automatique

```
1. AVANT VENTE
   ├─ Stock: ETIQ001 = 150 unités
   └─ Ventes: 0

2. ENREGISTRER VENTE
   ├─ Vendez 10 unités
   └─ Prix: 15.50€ chacune

3. APRÈS VENTE
   ├─ Stock: ETIQ001 = 140 unités ✔️ (diminué auto)
   ├─ Ventes: 1 facture
   └─ Montant: 155.00€

4. SI SUPPRESSION DE VENTE
   ├─ Stock: ETIQ001 = 150 unités ✔️ (restauré auto)
   └─ Ventes: 0
```

---

## 💡 CAS D'USAGE COURANTS

### Cas 1: Vendre des articles

1. Onglet "💸 Ventes"
2. Bouton "💰 Enregistrer Vente"
3. Choisir article, quantité, prix
4. Le stock se met à jour automatiquement

### Cas 2: Imprimer une facture

1. Cliquer sur la vente
2. "📄 Voir Facture"
3. Copier/Imprimer (Ctrl+C, Ctrl+P)

### Cas 3: Suivre les ventes du mois

1. Menu → Outils → "Rapport Ventes"
2. Voir montant total, top articles
3. Exporter en CSV pour archivage

### Cas 4: Annuler une vente (erreur)

1. Sélectionner la facture
2. Cliquer "🗑️ Supprimer Vente"
3. Stock et ventes restaurés

### Cas 5: Générer un reçu pour le client

1. Sélectionner la facture
2. "📄 Voir Facture"
3. Imprimer la facture
4. Donner au client

---

## 📁 FICHIERS DE DONNÉES

### stock.json
Contient la gestion du stock

### 🆕 ventes.json
Contient toutes les factures

Format:
```json
{
  "1": {
    "numero": "1",
    "code_etiquette": "ETIQ001",
    "nom_etiquette": "Étiquette Standard",
    "quantite": 10,
    "prix_unitaire": 15.50,
    "prix_total": 155.00,
    "client": "Dupont SA",
    "date": "06/05/2026",
    "heure": "14:35:42",
    "date_complete": "06/05/2026 14:35:42"
  }
}
```

---

## 🔢 NUMÉROTATION DES FACTURES

- Les factures sont **numérotées automatiquement**: 1, 2, 3...
- Chaque vente = 1 facture unique
- Les numéros ne se réutilisent jamais
- Impossible d'avoir deux factures avec le même numéro

---

## ⚠️ VALIDATION DES VENTES

### L'application vérifie:

✅ **Quantité disponible**: 
- Si vous vendez 10 unités, il faut minimum 10 en stock
- Sinon: ❌ Erreur "Quantité insuffisante!"

✅ **Prix positif**:
- Prix unitaire ≥ 0€
- Impossible de vendre à prix négatif

✅ **Montant total** = Quantité × Prix unitaire (automatique)

---

## 📊 TABLEAU DES VENTES

Colonnes affichées:

| Colonne | Contenu | Exemple |
|---------|---------|---------|
| N° Fac | Numéro de facture | 1 |
| Étiquette | Code et nom | ETIQ001 - Std |
| Quantité | Unités vendues | 10 |
| Prix Unit. | Prix par unité | 15.50€ |
| Prix Total | Montant total | 155.00€ |
| Client | Nom du client | Dupont SA |
| Date | Date de la vente | 06/05/2026 |

---

## 🎨 INTERFACE MULTI-FENÊTRES

### Fenêtres du module Ventes:

1. **Enregistrer Vente** - Dialogue d'ajout
2. **Voir Facture** - Affichage facture détaillée
3. **Rapport Ventes** - Statistiques
4. **Exporter CSV** - Sauvegarde des factures

---

## 🔍 RECHERCHE ET FILTRAGE

📌 **À venir**: Fonctionnalités avancées
- Filtrer par date
- Rechercher par client
- Montants par période

---

## 💾 SAUVEGARDES

### Recommandations

1. **Quotidien**: Vérifier les ventes du jour
2. **Hebdomadaire**: Exporter rapport ventes
3. **Mensuel**: Exporter factures en CSV
4. **Mensuel**: Backup complet JSON

---

## 🆘 TROUBLESHOOTING

| Problème | Solution |
|----------|----------|
| Quantité insuffisante | Ajouter du stock d'abord |
| Client non enregistré | Entrer le nom manuellement |
| Facture perdue | Consulter ventes.json |
| Export ne fonctionne pas | Vérifier le chemin du fichier |

---

## 🚀 WORKFLOW COMPLET

```
1. PRÉPARATION
   └─ Ajouter articles au stock (onglet Stock)

2. VENTE
   ├─ Onglet "Ventes"
   ├─ Bouton "Enregistrer Vente"
   └─ Stock diminue automatiquement

3. SUIVI
   ├─ Voir facture
   ├─ Générer rapport
   └─ Consulter statistiques

4. ARCHIVAGE
   ├─ Exporter factures (CSV)
   ├─ Exporter rapport
   └─ Backup complet
```

---

## 📈 EXEMPLE COMPLET

### Jour 1: Ajouter stock

**Onglet Stock** → Ajouter:
- ETIQ001: Étiquette Standard (150 unités)
- ETIQ002: Étiquette Colorée (80 unités)

### Jour 2: Première vente

**Onglet Ventes** → Enregistrer:
- Quantité: 10
- Prix unitaire: 15€
- Client: Dupont

✅ Stock devient:
- ETIQ001: 140 unités ✔️

### Jour 3: Rapport

Menu → Outils → Rapport Ventes
- Montant total: 150€
- Articles vendus: 1
- Top article: ETIQ001

### Jour 4: Annuler vente

Supprimer la facture 1
- Stock restauré à 150 unités ✔️
- Vente supprimée ✔️

---

## 🎓 CONCEPTS AVANCÉS

### Marges bénéficiaires
```
Prix de vente - Prix de revient = Bénéfice
15.00€ - 8.00€ = 7.00€ par unité
```

### Analyse de ventes
```
Article | Qty | Prix U. | Total | %
ETIQ001 | 50  | 15.00€  | 750€  | 75%
ETIQ002 | 10  | 20.00€  | 200€  | 20%
ETIQ003 | 2   | 25.00€  | 50€   | 5%
Total   | 62  |         | 1000€ | 100%
```

---

**Version**: 1.1 avec Ventes  
**Date**: 06/05/2026  
**Statut**: ✅ Complet et fonctionnel

Bienvenue dans la gestion complète! 💼✨
