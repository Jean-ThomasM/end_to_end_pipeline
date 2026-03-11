import requests
from dotenv import load_dotenv
import os
import pprint

load_dotenv()
CLIENT_ID = os.getenv("FRANCE_TRAVAIL_API_URL")
CLIENT_SECRET = os.getenv("FRANCE_TRAVAIL_API_KEY")
TOKEN_URL = "https://serveur-authentification.francetravail.fr/token"
API_URL = "https://api.francetravail.fr/offres"


mon_badge_actuel = None
def obtenir_nouveau_badge():
    """Étape 1 : Demander un badge au guichet."""
    global mon_badge_actuel
    print("🔄 Demande d'un nouveau badge en cours...")
    
    # On envoie nos papiers au serveur d'authentification
    donnees = {
        "grant_type": "client_credentials",
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    }
    
    # reponse = requests.post(TOKEN_URL, data=donnees)
    # mon_badge_actuel = reponse.json()["access_token"]
    
    # Pour l'exemple, on simule la réponse :
    mon_badge_actuel = "Badge_Valide_XYZ"
    print(f"✅ Nouveau badge obtenu : {mon_badge_actuel}\n")


def interroger_api():
    """Étape 2 et 3 : Montrer le badge au vigile (et gérer s'il est périmé)."""
    global mon_badge_actuel
    
    # Si on n'a pas de badge du tout, on va en chercher un
    if not mon_badge_actuel:
        obtenir_nouveau_badge()

    # On prépare notre requête avec le badge en évidence
    entetes = {"Authorization": f"Bearer {mon_badge_actuel}"}
    print("🚶 Tentative d'entrer pour voir les offres...")
    
    # --- SIMULATION ---
    # Normalement on fait : reponse = requests.get(API_URL, headers=entetes)
    # Imaginons ici que le serveur nous renvoie une erreur 401 (Badge périmé)
    statut_reponse = 401 
    # ------------------

    if statut_reponse == 401:
        print("❌ Alerte 401 : Le vigile nous refuse l'entrée. Le badge est périmé !")
        print("🏃 Retour au guichet pour un nouveau badge...")
        
        # On force la demande d'un TOUT NOUVEAU badge
        obtenir_nouveau_badge()
        
        # On retente notre chance avec le nouveau badge
        entetes_mises_a_jour = {"Authorization": f"Bearer {mon_badge_actuel}"}
        print("🚶 Nouvelle tentative avec le nouveau badge...")
        
        # reponse = requests.get(API_URL, headers=entetes_mises_a_jour)
        print("🎉 Succès ! Les portes s'ouvrent, on télécharge les offres.")

# Lancement du test
interroger_api()