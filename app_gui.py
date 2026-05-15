import sys
import json
import os
import csv
from datetime import datetime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QPushButton, QDialog, QLabel,
    QLineEdit, QSpinBox, QMessageBox, QTabWidget, QTextEdit,
    QFileDialog, QInputDialog, QHeaderView, QMenu, QMenuBar,
    QDoubleSpinBox, QDateEdit, QComboBox
)
from PyQt5.QtCore import Qt, QSize, QDate
from PyQt5.QtGui import QIcon, QColor, QFont, QBrush


class GestionnaireStock:
    """Classe pour gérer le stock des produits"""
    
    def __init__(self, nom_fichier="stock.json"):
        self.nom_fichier = nom_fichier
        self.stock = self.charger_stock()
    
    def charger_stock(self):
        if os.path.exists(self.nom_fichier):
            with open(self.nom_fichier, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def sauvegarder_stock(self):
        with open(self.nom_fichier, 'w', encoding='utf-8') as f:
            json.dump(self.stock, f, indent=2, ensure_ascii=False)
    
    def ajouter_etiquette(self, code, nom, quantite):
        # Vérifier si le code existe déjà
        if code in self.stock:
            return False, f" Le code '{code}' existe déjà!"
        
        # Vérifier si le nom existe déjà
        for c, info in self.stock.items():
            if info["nom"].lower() == nom.lower():
                return False, f" Un produit avec le nom '{nom}' existe déjà (Code: {c})!\nSupprimer d'abord ou utiliser un nom différent."
        
        self.stock[code] = {
            "nom": nom,
            "quantite": quantite,
            "date_ajout": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "historique": [{"action": "Création", "quantite": quantite, "date": datetime.now().strftime("%d/%m/%Y %H:%M")}]
        }
        self.sauvegarder_stock()
        return True, f" Produit {code} ({nom}) ajouté avec succès!"
    
    def modifier_quantite(self, code, quantite):
        if code not in self.stock:
            return False, f" Produit {code} introuvable!"
        
        ancienne_quantite = self.stock[code]["quantite"]
        self.stock[code]["quantite"] = quantite
        
        action = "Ajout" if quantite > ancienne_quantite else "Retrait"
        difference = abs(quantite - ancienne_quantite)
        self.stock[code]["historique"].append({
            "action": action,
            "quantite": difference,
            "date": datetime.now().strftime("%d/%m/%Y %H:%M")
        })
        
        self.sauvegarder_stock()
        return True, f"Quantité modifiée: {ancienne_quantite} → {quantite}"
    
    def supprimer_etiquette(self, code):
        if code not in self.stock:
            return False, f"Produit {code} introuvable!"
        
        del self.stock[code]
        self.sauvegarder_stock()
        return True, f"Produit {code} supprimé!"
    
    def get_stock_list(self):
        return list(self.stock.items())
    
    def get_etiquette(self, code):
        return self.stock.get(code)
    
    def exporter_csv(self, nom_fichier):
        if not self.stock:
            return False, "Le stock est vide!"
        
        try:
            with open(nom_fichier, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f, delimiter=';')
                writer.writerow(["Code", "Nom", "Quantité", "Date d'ajout"])
                for code, info in self.stock.items():
                    writer.writerow([code, info["nom"], info["quantite"], info["date_ajout"]])
            return True, f"Export réussi! Fichier: {nom_fichier}"
        except Exception as e:
            return False, f"Erreur lors de l'export: {e}"
    
    def exporter_json(self, nom_fichier):
        try:
            with open(nom_fichier, 'w', encoding='utf-8') as f:
                json.dump(self.stock, f, indent=2, ensure_ascii=False)
            return True, f"Export JSON réussi! Fichier: {nom_fichier}"
        except Exception as e:
            return False, f"Erreur lors de l'export: {e}"
    
    def importer_donnees(self, nom_fichier):
        if not os.path.exists(nom_fichier):
            return False, f"Fichier {nom_fichier} introuvable!"
        
        try:
            with open(nom_fichier, 'r', encoding='utf-8') as f:
                reader = csv.reader(f, delimiter=';')
                next(reader)
                count = 0
                for row in reader:
                    if len(row) >= 3:
                        code, nom, quantite = row[0], row[1], int(row[2])
                        self.ajouter_etiquette(code, nom, quantite)
                        count += 1
            return True, f"{count} articles importés!"
        except Exception as e:
            return False, f"Erreur lors de l'import: {e}"
    
    def generer_rapport(self):
        if not self.stock:
            return None
        
        total_quantite = sum(info["quantite"] for info in self.stock.values())
        total_articles = len(self.stock)
        articles_faibles = [(code, info["nom"], info["quantite"]) 
                           for code, info in self.stock.items() if info["quantite"] <= 5]
        top_articles = sorted(self.stock.items(), key=lambda x: x[1]["quantite"], reverse=True)[:3]
        
        return {
            "total_articles": total_articles,
            "total_quantite": total_quantite,
            "moyenne": total_quantite / total_articles if total_articles > 0 else 0,
            "articles_faibles": articles_faibles,
            "top_articles": top_articles
        }


class GestionnaireVentes:
    """Classe pour gérer les ventes et factures"""
    
    def __init__(self, nom_fichier="ventes.json"):
        self.nom_fichier = nom_fichier
        self.ventes = self.charger_ventes()
        self.numero_facture = self.get_prochain_numero_facture()
    
    def charger_ventes(self):
        if os.path.exists(self.nom_fichier):
            with open(self.nom_fichier, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def sauvegarder_ventes(self):
        with open(self.nom_fichier, 'w', encoding='utf-8') as f:
            json.dump(self.ventes, f, indent=2, ensure_ascii=False)
    
    def get_prochain_numero_facture(self):
        """Génère le prochain numéro de facture"""
        if not self.ventes:
            return 1
        return max(int(key) for key in self.ventes.keys()) + 1
    
    def enregistrer_vente(self, code_etiquette, nom_etiquette, quantite, prix_unitaire, client=""):
        """Enregistre une nouvelle vente"""
        numero_facture = str(self.numero_facture)
        
        self.ventes[numero_facture] = {
            "numero": numero_facture,
            "code_produit": code_etiquette,
            "nom_produit": nom_etiquette,
            "quantite": quantite,
            "prix_unitaire": prix_unitaire,
            "prix_total": quantite * prix_unitaire,
            "client": client,
            "date": datetime.now().strftime("%d/%m/%Y"),
            "heure": datetime.now().strftime("%H:%M:%S"),
            "date_complete": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
        
        self.numero_facture += 1
        self.sauvegarder_ventes()
        return numero_facture
    
    def get_ventes_list(self):
        return list(self.ventes.items())
    
    def get_vente(self, numero):
        return self.ventes.get(numero)
    
    def supprimer_vente(self, numero):
        if numero in self.ventes:
            del self.ventes[numero]
            self.sauvegarder_ventes()
            return True
        return False
    
    def generer_rapport_ventes(self, date_debut=None, date_fin=None):
        """Génère un rapport des ventes"""
        if not self.ventes:
            return None
        
        total_ventes = 0
        total_montant = 0
        ventes_par_article = {}
        
        for numero, vente in self.ventes.items():
            total_ventes += 1
            total_montant += vente["prix_total"]
            
            code = vente["code_produit"]
            if code not in ventes_par_article:
                ventes_par_article[code] = {
                    "nom": vente["nom_produit"],
                    "quantite": 0,
                    "montant": 0
                }
            ventes_par_article[code]["quantite"] += vente["quantite"]
            ventes_par_article[code]["montant"] += vente["prix_total"]
        
        # Trier par montant
        top_ventes = sorted(ventes_par_article.items(), 
                           key=lambda x: x[1]["montant"], reverse=True)[:5]
        
        return {
            "total_ventes": total_ventes,
            "total_montant": total_montant,
            "moyenne": total_montant / total_ventes if total_ventes > 0 else 0,
            "ventes_par_article": ventes_par_article,
            "top_ventes": top_ventes
        }
    
    def exporter_factures_csv(self, nom_fichier):
        """Exporte les factures en CSV"""
        if not self.ventes:
            return False, "Aucune vente à exporter!"
        
        try:
            with open(nom_fichier, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f, delimiter=';')
                writer.writerow(["N° Facture", "Code Étiquette", "Nom", "Quantité", 
                               "Prix Unitaire", "Prix Total", "Client", "Date"])
                for numero, vente in self.ventes.items():
                    writer.writerow([
                        vente["numero"],
                        vente["code_produit"],
                        vente["nom_produit"],
                        vente["quantite"],
                        f"{vente['prix_unitaire']:.0f} FC",
                        f"{vente['prix_total']:.0f} FC",
                        vente["client"],
                        vente["date"]
                    ])
            return True, f"Export réussi! Fichier: {nom_fichier}"
        except Exception as e:
            return False, f"Erreur lors de l'export: {e}"


class AjouterEtiquetteDialog(QDialog):
    """Fenêtre pour ajouter une étiquette"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Ajouter une étiquette")
        self.setGeometry(100, 100, 400, 250)
        self.initUI()
        self.result_data = None
    
    def initUI(self):
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("Code:"))
        self.code_input = QLineEdit()
        layout.addWidget(self.code_input)
        
        layout.addWidget(QLabel("Nom:"))
        self.nom_input = QLineEdit()
        layout.addWidget(self.nom_input)
        
        layout.addWidget(QLabel("Quantité initiale:"))
        self.quantite_input = QSpinBox()
        self.quantite_input.setMaximum(10000)
        layout.addWidget(self.quantite_input)
        
        button_layout = QHBoxLayout()
        ok_btn = QPushButton("Ajouter")
        cancel_btn = QPushButton("Annuler")
        ok_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(ok_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def get_data(self):
        return self.code_input.text(), self.nom_input.text(), self.quantite_input.value()


class ModifierEtiquetteDialog(QDialog):
    """Fenêtre pour modifier une étiquette"""
    
    def __init__(self, code, nom, quantite, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Modifier {code}")
        self.setGeometry(100, 100, 400, 250)
        self.initUI(code, nom, quantite)
    
    def initUI(self, code, nom, quantite):
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel(f"Code: {code}"))
        
        layout.addWidget(QLabel("Nom:"))
        self.nom_input = QLineEdit(nom)
        layout.addWidget(self.nom_input)
        
        layout.addWidget(QLabel("Nouvelle quantité:"))
        self.quantite_input = QSpinBox()
        self.quantite_input.setMaximum(10000)
        self.quantite_input.setValue(quantite)
        layout.addWidget(self.quantite_input)
        
        button_layout = QHBoxLayout()
        ok_btn = QPushButton("Modifier")
        cancel_btn = QPushButton("Annuler")
        ok_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(ok_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def get_data(self):
        return self.nom_input.text(), self.quantite_input.value()


class DetailsEtiquetteDialog(QDialog):
    """Fenêtre pour voir les détails et l'historique"""
    
    def __init__(self, code, data, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Détails - {code}")
        self.setGeometry(100, 100, 500, 400)
        self.initUI(code, data)
    
    def initUI(self, code, data):
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel(f"Code: {code}"))
        layout.addWidget(QLabel(f"Nom: {data['nom']}"))
        layout.addWidget(QLabel(f"Quantité actuelle: {data['quantite']} unités"))
        layout.addWidget(QLabel(f"Ajouté le: {data['date_ajout']}"))
        
        layout.addWidget(QLabel("\nHistorique:"))
        
        historique_text = QTextEdit()
        historique_text.setReadOnly(True)
        
        historique_str = ""
        for entree in data.get("historique", []):
            historique_str += f"• {entree['action']}: {entree['quantite']} unités ({entree['date']})\n"
        
        historique_text.setText(historique_str)
        layout.addWidget(historique_text)
        
        close_btn = QPushButton("Fermer")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)
        
        self.setLayout(layout)


class RapportDialog(QDialog):
    """Fenêtre pour afficher le rapport"""
    
    def __init__(self, rapport, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Rapport de Stock")
        self.setGeometry(100, 100, 600, 500)
        self.initUI(rapport)
    
    def initUI(self, rapport):
        layout = QVBoxLayout()
        
        rapport_text = QTextEdit()
        rapport_text.setReadOnly(True)
        
        texte = f"""RAPPORT DE STOCK
Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}

STATISTIQUES:
• Total d'articles: {rapport['total_articles']}
• Quantité totale: {rapport['total_quantite']} unités
• Moyenne par article: {rapport['moyenne']:.0f} unités

ARTICLES AVEC STOCK FAIBLE (≤ 5 unités):
"""
        if rapport['articles_faibles']:
            for code, nom, quantite in rapport['articles_faibles']:
                texte += f"  • {code} ({nom}): {quantite} unités\n"
        else:
            texte += "  Aucun article en alerte!\n"
        
        texte += f"\nTOP 3 ARTICLES LES PLUS STOCKÉS:\n"
        for i, (code, info) in enumerate(rapport['top_articles'], 1):
            texte += f"  {i}. {code} ({info['nom']}): {info['quantite']} unités\n"
        
        rapport_text.setText(texte)
        layout.addWidget(rapport_text)
        
        close_btn = QPushButton("Fermer")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)
        
        self.setLayout(layout)


class EnregistrerVenteDialog(QDialog):
    """Fenêtre pour enregistrer une vente"""
    
    def __init__(self, stock_dict, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Enregistrer une vente")
        self.setGeometry(100, 100, 500, 400)
        self.stock_dict = stock_dict
        self.initUI()
    
    def initUI(self):
        layout = QVBoxLayout()
        
        layout.addWidget(QLabel("Sélectionner une étiquette:"))
        self.code_combo = QComboBox()
        for code, info in self.stock_dict.items():
            self.code_combo.addItem(f"{code} - {info['nom']} (Stock: {info['quantite']})", code)
        layout.addWidget(self.code_combo)
        
        layout.addWidget(QLabel("Quantité vendue:"))
        self.quantite_input = QSpinBox()
        self.quantite_input.setMinimum(1)
        self.quantite_input.setMaximum(10000)
        self.quantite_input.setValue(1)
        layout.addWidget(self.quantite_input)
        
        layout.addWidget(QLabel("Prix unitaire (FC):"))
        self.prix_input = QDoubleSpinBox()
        self.prix_input.setMinimum(0)
        self.prix_input.setMaximum(100000)
        self.prix_input.setValue(10.00)
        self.prix_input.setDecimals(2)
        layout.addWidget(self.prix_input)
        
        layout.addWidget(QLabel("Client (optionnel):"))
        self.client_input = QLineEdit()
        layout.addWidget(self.client_input)
        
        button_layout = QHBoxLayout()
        ok_btn = QPushButton("Enregistrer vente")
        cancel_btn = QPushButton("Annuler")
        ok_btn.clicked.connect(self.accept)
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(ok_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        self.setLayout(layout)
    
    def get_data(self):
        code = self.code_combo.currentData()
        quantite = self.quantite_input.value()
        prix = self.prix_input.value()
        client = self.client_input.text()
        return code, quantite, prix, client


class RapportVentesDialog(QDialog):
    """Fenêtre pour afficher le rapport de ventes"""
    
    def __init__(self, rapport, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Rapport de Ventes")
        self.setGeometry(100, 100, 700, 600)
        self.initUI(rapport)
    
    def initUI(self, rapport):
        layout = QVBoxLayout()
        
        rapport_text = QTextEdit()
        rapport_text.setReadOnly(True)
        
        texte = f"""RAPPORT DE VENTES
Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}

STATISTIQUES:
• Total de ventes enregistrées: {rapport['total_ventes']}
• Montant total: {rapport['total_montant']:.0f} FC
• Montant moyen par vente: {rapport['moyenne']:.0f} FC

TOP 5 ARTICLES LES PLUS VENDUS (par chiffre d'affaires):
"""
        for i, (code, info) in enumerate(rapport['top_ventes'], 1):
            texte += f"  {i}. {code} ({info['nom']})\n"
            texte += f"     Quantité: {info['quantite']} unités | Montant: {info['montant']:.0f} FC\n"
        
        rapport_text.setText(texte)
        layout.addWidget(rapport_text)
        
        close_btn = QPushButton("Fermer")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)
        
        self.setLayout(layout)


class MainWindow(QMainWindow):
    """Fenêtre principale de l'application"""
    
    def __init__(self):
        super().__init__()
        self.gestionnaire = GestionnaireStock()
        self.gestionnaire_ventes = GestionnaireVentes()
        self.initUI()
        self.load_stock_table()
        self.load_ventes_table()
    
    def initUI(self):
        self.setWindowTitle("Gestion de Stock d'Étiquettes et Ventes")
        self.setGeometry(50, 50, 1400, 750)
        
        # Style
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QPushButton {
                background-color: #007AFF;
                color: white;
                border: none;
                padding: 8px 15px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #003f87;
            }
            QTableWidget {
                background-color: white;
                alternate-background-color: #f9f9f9;
                border: 1px solid #ddd;
            }
            QTableWidget::item:selected {
                background-color: #007AFF;
                color: white;
            }
            QTabWidget::pane {
                border: 1px solid #ddd;
            }
        """)
        
        # Menu bar
        menubar = self.menuBar()
        
        fichier_menu = menubar.addMenu("Fichier")
        import_action = fichier_menu.addAction("Importer CSV (Stock)")
        import_action.triggered.connect(self.importer_donnees)
        export_csv_action = fichier_menu.addAction("Exporter CSV (Stock)")
        export_csv_action.triggered.connect(self.exporter_csv)
        export_json_action = fichier_menu.addAction("Exporter JSON (Stock)")
        export_json_action.triggered.connect(self.exporter_json)
        export_factures = fichier_menu.addAction("Exporter Factures (CSV)")
        export_factures.triggered.connect(self.exporter_factures)
        fichier_menu.addSeparator()
        quitter_action = fichier_menu.addAction("Quitter")
        quitter_action.triggered.connect(self.close)
        
        outils_menu = menubar.addMenu("Outils")
        rapport_stock = outils_menu.addAction("Rapport Stock")
        rapport_stock.triggered.connect(self.afficher_rapport)
        rapport_ventes = outils_menu.addAction("Rapport Ventes")
        rapport_ventes.triggered.connect(self.afficher_rapport_ventes)
        alerte_action = outils_menu.addAction("Vérifier Alertes")
        alerte_action.triggered.connect(self.verifier_alertes)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        
        # Titre
        titre = QLabel("Gestion de Stock d'Étiquettes et Ventes")
        titre_font = QFont()
        titre_font.setPointSize(16)
        titre_font.setBold(True)
        titre.setFont(titre_font)
        layout.addWidget(titre)
        
        # Onglets
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabBar::tab {
                font-size: 14px;
                font-weight: bold;
                padding: 8px 20px;
                min-width: 150px;
            }
        """)
        
        # Onglet Stock
        stock_widget = QWidget()
        stock_layout = QVBoxLayout()
        
        stock_buttons_layout = QHBoxLayout()
        ajouter_btn = QPushButton("Ajouter Produit")
        ajouter_btn.setMinimumHeight(50)
        ajouter_btn.setStyleSheet("font-weight: bold; font-size: 14px;")
        ajouter_btn.clicked.connect(self.ajouter_etiquette)
        stock_buttons_layout.addWidget(ajouter_btn)
        
        modifier_btn = QPushButton("Modifier Quantite")
        modifier_btn.clicked.connect(self.modifier_etiquette)
        stock_buttons_layout.addWidget(modifier_btn)
        
        details_btn = QPushButton("Details")
        details_btn.clicked.connect(self.afficher_details)
        stock_buttons_layout.addWidget(details_btn)
        
        supprimer_btn = QPushButton("Supprimer")
        supprimer_btn.clicked.connect(self.supprimer_etiquette)
        stock_buttons_layout.addWidget(supprimer_btn)
        
        refresh_btn = QPushButton("Actualiser")
        refresh_btn.clicked.connect(self.load_stock_table)
        stock_buttons_layout.addWidget(refresh_btn)
        
        stock_layout.addLayout(stock_buttons_layout)
        
        self.stock_table = QTableWidget()
        self.stock_table.setColumnCount(5)
        self.stock_table.setHorizontalHeaderLabels(["Code", "Nom", "Quantité", "Date d'ajout", "Statut"])
        self.stock_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.stock_table.setAlternatingRowColors(True)
        stock_layout.addWidget(self.stock_table)
        
        stock_widget.setLayout(stock_layout)
        self.tabs.addTab(stock_widget, "STOCK")
        
        # Onglet Ventes
        ventes_widget = QWidget()
        ventes_layout = QVBoxLayout()
        
        ventes_buttons_layout = QHBoxLayout()
        vente_btn = QPushButton("Enregistrer Vente")
        vente_btn.setMinimumHeight(50)
        vente_btn.setStyleSheet("font-weight: bold; font-size: 14px;")
        vente_btn.clicked.connect(self.enregistrer_vente)
        ventes_buttons_layout.addWidget(vente_btn)
        
        facture_btn = QPushButton("Voir Facture")
        facture_btn.clicked.connect(self.afficher_facture)
        ventes_buttons_layout.addWidget(facture_btn)
        
        suppr_vente_btn = QPushButton("Supprimer Vente")
        suppr_vente_btn.clicked.connect(self.supprimer_vente)
        ventes_buttons_layout.addWidget(suppr_vente_btn)
        
        refresh_ventes_btn = QPushButton("Actualiser")
        refresh_ventes_btn.clicked.connect(self.load_ventes_table)
        ventes_buttons_layout.addWidget(refresh_ventes_btn)
        
        ventes_layout.addLayout(ventes_buttons_layout)
        
        self.ventes_table = QTableWidget()
        self.ventes_table.setColumnCount(7)
        self.ventes_table.setHorizontalHeaderLabels(["N° Facture", "Étiquette", "Quantité", "Prix Unit.", "Prix Total", "Client", "Date"])
        self.ventes_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.ventes_table.setAlternatingRowColors(True)
        ventes_layout.addWidget(self.ventes_table)
        
        ventes_widget.setLayout(ventes_layout)
        self.tabs.addTab(ventes_widget, "VENTES")
        
        layout.addWidget(self.tabs)
        
        # Barre de statut
        self.statusBar().showMessage("Prêt")
        
        central_widget.setLayout(layout)
    
    def load_stock_table(self):
        """Charge le tableau avec les données du stock"""
        stock_list = self.gestionnaire.get_stock_list()
        self.stock_table.setRowCount(len(stock_list))
        
        for row, (code, info) in enumerate(stock_list):
            self.stock_table.setItem(row, 0, QTableWidgetItem(code))
            self.stock_table.setItem(row, 1, QTableWidgetItem(info["nom"]))
            
            quantite_item = QTableWidgetItem(str(info["quantite"]))
            self.stock_table.setItem(row, 2, quantite_item)
            
            self.stock_table.setItem(row, 3, QTableWidgetItem(info["date_ajout"]))
            
            statut = "🔴 FAIBLE" if info["quantite"] <= 5 else "🟢 OK"
            statut_item = QTableWidgetItem(statut)
            self.stock_table.setItem(row, 4, statut_item)
            
            if info["quantite"] <= 5:
                for col in range(5):
                    self.stock_table.item(row, col).setBackground(QColor("#ffe0e0"))
        
        self.statusBar().showMessage(f"Stock: {len(stock_list)} articles")
    
    def load_ventes_table(self):
        """Charge le tableau avec les données des ventes"""
        ventes_list = self.gestionnaire_ventes.get_ventes_list()
        self.ventes_table.setRowCount(len(ventes_list))
        
        for row, (numero, vente) in enumerate(ventes_list):
            self.ventes_table.setItem(row, 0, QTableWidgetItem(vente["numero"]))
            self.ventes_table.setItem(row, 1, QTableWidgetItem(f"{vente['code_produit']} - {vente['nom_produit']}"))
            self.ventes_table.setItem(row, 2, QTableWidgetItem(str(vente["quantite"])))
            self.ventes_table.setItem(row, 3, QTableWidgetItem(f"{vente['prix_unitaire']:.0f} FC"))
            self.ventes_table.setItem(row, 4, QTableWidgetItem(f"{vente['prix_total']:.0f} FC"))
            self.ventes_table.setItem(row, 5, QTableWidgetItem(vente["client"] or "-"))
            self.ventes_table.setItem(row, 6, QTableWidgetItem(vente["date"]))
    
    def ajouter_etiquette(self):
        dialog = AjouterEtiquetteDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            code, nom, quantite = dialog.get_data()
            if not code or not nom:
                QMessageBox.warning(self, "Erreur", "Veuillez remplir tous les champs!")
                return
            
            success, message = self.gestionnaire.ajouter_etiquette(code, nom, quantite)
            if success:
                QMessageBox.information(self, "Succès", message)
                self.load_stock_table()
            else:
                QMessageBox.warning(self, "Erreur", message)
    
    def modifier_etiquette(self):
        selected_items = self.stock_table.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une étiquette!")
            return
        
        code = self.stock_table.item(self.stock_table.currentRow(), 0).text()
        data = self.gestionnaire.get_etiquette(code)
        
        dialog = ModifierEtiquetteDialog(code, data["nom"], data["quantite"], self)
        if dialog.exec_() == QDialog.Accepted:
            nom, quantite = dialog.get_data()
            success, message = self.gestionnaire.modifier_quantite(code, quantite)
            if success:
                QMessageBox.information(self, "Succès", message)
                self.load_stock_table()
            else:
                QMessageBox.warning(self, "Erreur", message)
    
    def afficher_details(self):
        selected_items = self.stock_table.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une étiquette!")
            return
        
        code = self.stock_table.item(self.stock_table.currentRow(), 0).text()
        data = self.gestionnaire.get_etiquette(code)
        
        dialog = DetailsEtiquetteDialog(code, data, self)
        dialog.exec_()
    
    def supprimer_etiquette(self):
        selected_items = self.stock_table.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une étiquette!")
            return
        
        code = self.stock_table.item(self.stock_table.currentRow(), 0).text()
        
        reply = QMessageBox.question(self, "Confirmation", f"Êtes-vous sûr de vouloir supprimer {code}?",
                                     QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            success, message = self.gestionnaire.supprimer_etiquette(code)
            if success:
                QMessageBox.information(self, "Succès", message)
                self.load_stock_table()
            else:
                QMessageBox.warning(self, "Erreur", message)
    
    def enregistrer_vente(self):
        """Enregistre une nouvelle vente"""
        if not self.gestionnaire.stock:
            QMessageBox.warning(self, "Erreur", "Aucun article en stock!")
            return
        
        dialog = EnregistrerVenteDialog(self.gestionnaire.stock, self)
        if dialog.exec_() == QDialog.Accepted:
            code, quantite, prix, client = dialog.get_data()
            data = self.gestionnaire.get_etiquette(code)
            
            if quantite > data["quantite"]:
                QMessageBox.warning(self, "Erreur", f"Quantité insuffisante! Stock: {data['quantite']}")
                return
            
            # Enregistrer la vente
            numero_facture = self.gestionnaire_ventes.enregistrer_vente(
                code, data["nom"], quantite, prix, client
            )
            
            # Diminuer le stock
            nouvelle_quantite = data["quantite"] - quantite
            self.gestionnaire.modifier_quantite(code, nouvelle_quantite)
            
            QMessageBox.information(self, "Succès", 
                                  f"Vente enregistrée!\nN° Facture: {numero_facture}\nMontant: {quantite * prix:.0f} FC")
            self.load_stock_table()
            self.load_ventes_table()
    
    def afficher_facture(self):
        """Affiche une facture détaillée"""
        selected_items = self.ventes_table.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une facture!")
            return
        
        numero = self.ventes_table.item(self.ventes_table.currentRow(), 0).text()
        vente = self.gestionnaire_ventes.get_vente(numero)
        
        if vente:
            facture_text = f"""
═══════════════════════════════════════════
                    FACTURE
═══════════════════════════════════════════

N° Facture: {vente['numero']}
Date: {vente['date_complete']}

───────────────────────────────────────────
ARTICLE
───────────────────────────────────────────
Code: {vente['code_produit']}
Nom: {vente['nom_produit']}
Quantité: {vente['quantite']} unité(s)
Prix unitaire: {vente['prix_unitaire']:.0f} FC

───────────────────────────────────────────
DÉTAILS CLIENT
───────────────────────────────────────────
Client: {vente['client'] or 'Non spécifié'}

───────────────────────────────────────────
TOTAL
───────────────────────────────────────────
Montant: {vente['prix_total']:.0f} FC

═══════════════════════════════════════════
            Merci de votre achat!
═══════════════════════════════════════════
            """
            
            dialog = QDialog(self)
            dialog.setWindowTitle(f"Facture {numero}")
            dialog.setGeometry(100, 100, 500, 400)
            
            layout = QVBoxLayout()
            
            text_edit = QTextEdit()
            text_edit.setReadOnly(True)
            text_edit.setFont(QFont("Courier", 9))
            text_edit.setText(facture_text)
            layout.addWidget(text_edit)
            
            close_btn = QPushButton("Fermer")
            close_btn.clicked.connect(dialog.accept)
            layout.addWidget(close_btn)
            
            dialog.setLayout(layout)
            dialog.exec_()
    
    def supprimer_vente(self):
        """Supprime une vente"""
        selected_items = self.ventes_table.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Erreur", "Sélectionnez une vente!")
            return
        
        numero = self.ventes_table.item(self.ventes_table.currentRow(), 0).text()
        
        reply = QMessageBox.question(self, "Confirmation", 
                                    f"Êtes-vous sûr de vouloir supprimer la facture {numero}?\nLe stock sera annulé!",
                                    QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            vente = self.gestionnaire_ventes.get_vente(numero)
            
            # Restaurer le stock
            data = self.gestionnaire.get_etiquette(vente["code_produit"])
            nouvelle_quantite = data["quantite"] + vente["quantite"]
            self.gestionnaire.modifier_quantite(vente["code_produit"], nouvelle_quantite)
            
            # Supprimer la vente
            self.gestionnaire_ventes.supprimer_vente(numero)
            
            QMessageBox.information(self, "Succès", "Vente supprimée et stock restauré!")
            self.load_stock_table()
            self.load_ventes_table()
    
    def afficher_rapport(self):
        rapport = self.gestionnaire.generer_rapport()
        if rapport:
            dialog = RapportDialog(rapport, self)
            dialog.exec_()
        else:
            QMessageBox.warning(self, "Erreur", "Le stock est vide!")
    
    def afficher_rapport_ventes(self):
        """Affiche le rapport de ventes"""
        rapport = self.gestionnaire_ventes.generer_rapport_ventes()
        if rapport:
            dialog = RapportVentesDialog(rapport, self)
            dialog.exec_()
        else:
            QMessageBox.warning(self, "Erreur", "Aucune vente enregistrée!")
    
    def verifier_alertes(self):
        articles_alerte = [(code, info["nom"], info["quantite"]) 
                          for code, info in self.gestionnaire.stock.items() 
                          if info["quantite"] <= 5]
        
        if articles_alerte:
            message = "🚨 ARTICLES EN ALERTE (stock ≤ 5):\n\n"
            for code, nom, quantite in articles_alerte:
                message += f"• {code} - {nom}: {quantite} unités\n"
            QMessageBox.warning(self, "Alertes Stock", message)
        else:
            QMessageBox.information(self, "Alertes Stock", " Aucune alerte! Stock en bon état.")
    
    def exporter_csv(self):
        fichier, _ = QFileDialog.getSaveFileName(self, "Exporter en CSV", "", "CSV Files (*.csv)")
        if fichier:
            success, message = self.gestionnaire.exporter_csv(fichier)
            if success:
                QMessageBox.information(self, "Succès", message)
            else:
                QMessageBox.warning(self, "Erreur", message)
    
    def exporter_json(self):
        fichier, _ = QFileDialog.getSaveFileName(self, "Exporter en JSON", "", "JSON Files (*.json)")
        if fichier:
            success, message = self.gestionnaire.exporter_json(fichier)
            if success:
                QMessageBox.information(self, "Succès", message)
            else:
                QMessageBox.warning(self, "Erreur", message)
    
    def exporter_factures(self):
        """Exporte les factures en CSV"""
        fichier, _ = QFileDialog.getSaveFileName(self, "Exporter Factures", "", "CSV Files (*.csv)")
        if fichier:
            success, message = self.gestionnaire_ventes.exporter_factures_csv(fichier)
            if success:
                QMessageBox.information(self, "Succès", message)
            else:
                QMessageBox.warning(self, "Erreur", message)
    
    def importer_donnees(self):
        fichier, _ = QFileDialog.getOpenFileName(self, "Importer CSV", "", "CSV Files (*.csv)")
        if fichier:
            success, message = self.gestionnaire.importer_donnees(fichier)
            if success:
                QMessageBox.information(self, "Succès", message)
                self.load_stock_table()
            else:
                QMessageBox.warning(self, "Erreur", message)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
