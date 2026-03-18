import time

import requests

API_QUOTE_URL = "https://citation.lecog.fr/public/api/random-quote.php"


def afficher_citation_aleatoire():
    """Récupère et affiche une citation aléatoire depuis l'API lecog.fr."""
    try:
        # Ajoute un timestamp pour éviter le cache
        response = requests.get(API_QUOTE_URL, params={"t": int(time.time())})
        response.raise_for_status()
        data = response.json()

        if data["success"]:
            quote = data["data"]
            author = quote["author"]["name"]
            text = quote["text"]
            categories = ", ".join([cat["name"] for cat in quote["categories"]])

            print(f"\nCitation : {text}")
            print(f"Auteur : {author}")
            print(f"Catégories : {categories}\n")
        else:
            print("Erreur : Impossible de récupérer une citation.")

    except requests.exceptions.RequestException as e:
        print(f"Erreur de connexion : {e}")
