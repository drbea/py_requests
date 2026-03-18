# Author: PEVE BEAOVOGUI
# file: main.py

from src import citations

# Importe ici les autres modules (ex: from src import weather)


def afficher_menu():
    """Affiche le menu principal et retourne le choix de l'utilisateur."""
    print("\n=== Menu Principal ===")
    print("1. Afficher une citation aléatoire")
    print("2. Afficher la météo")
    # ajouter le numero selon l'ordre
    print("q, quit, . Quitter")
    choix = input("Choisissez une option (1, 2, ...q) : ")
    return choix


def main():
    while True:
        choix = afficher_menu()

        if choix == "1":
            citations.afficher_citation_aleatoire()
        elif choix == "2":
            # Appeler la fonction météo (ex: weather.afficher_meteo())
            print("Fonctionnalité en cours de développement...")
        elif choix.lower() in ["q", "quit"]:
            print("Au revoir !")
            break
        else:
            print("Option invalide. Veuillez réessayer.")


if __name__ == "__main__":
    main()
