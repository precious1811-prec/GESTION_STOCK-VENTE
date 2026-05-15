# Configuration de l'application Gestion de Stock d'Étiquettes

# Paramètres de stockage
FICHIER_STOCK = "stock.json"

# Paramètres d'alerte
SEUIL_ALERTE = 5  # Stock faible si quantité <= SEUIL_ALERTE

# Paramètres d'interface
LARGEUR_FENETRE = 1200
HAUTEUR_FENETRE = 700

# Paramètres de rapport
NOMBRE_TOP_ARTICLES = 3

# Couleurs
COULEUR_OK = "#f0fff0"
COULEUR_ALERTE = "#ffe0e0"
COULEUR_BOUTON = "#007AFF"
COULEUR_BOUTON_HOVER = "#0056b3"

# Délimiteurs pour les exports
DELIMITEUR_CSV = ";"

# Format de date
FORMAT_DATE = "%d/%m/%Y %H:%M"

# Messages
MSG_STOCK_VIDE = "Le stock est vide!"
MSG_ERREUR_CODE_EXISTE = "L'étiquette {} existe déjà!"
MSG_ERREUR_INTRODUCTION_PAS_TROUVE = "Étiquette {} introuvable!"
MSG_SUCCES_AJOUT = "Étiquette {} ajoutée avec succès!"
MSG_SUCCES_SUPPRESSION = "Étiquette {} supprimée!"
MSG_SUCCES_MODIFICATION = "Quantité modifiée: {} → {}"
