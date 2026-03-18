# Projet py_requests

Un projet Python modulaire pour découvrir et utiliser la bibliothèque `requests` via un menu interactif. Ce projet permet d'afficher des citations aléatoires, la météo, et est conçu pour être facilement extensible.

---

## Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/drbea/py_requests.git
cd py_requests
```

### 2. Créer et activer un environnement virtuel

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .\.venv\Scripts\activate  # Windows
```

### 3. Installer les dépendances

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

> **Note** : Si `requirements.txt` n'existe pas, installe manuellement requests :
> ```bash
> pip install requests
> ```

---

## Utilisation

### Lancer le menu principal

```bash
python main.py
```

Suis les instructions du menu pour interagir avec les différentes fonctionnalités.

---

## Structure du projet

```
py_requests/
├── .venv/               # Environnement virtuel
├── src/                 # Modules fonctionnels
│   ├── citations.py     # Module pour afficher des citations
│   ├── weather.py       # Module pour afficher la météo (exemple)
│   └── ...              # Autres modules
├── main.py              # Point d'entrée du projet
├── requirements.txt     # Dépendances Python
└── README.md            # Documentation
```

---

## Ajouter un nouveau module

Pour ajouter une nouvelle fonctionnalité (ex: blagues, actualités, etc.), suivez ces étapes :

### 1. Créer un nouveau fichier dans `src/`

Exemple : `src/jokes.py`

### 2. Définir une fonction principale

Dans `src/jokes.py`, définissez une fonction qui sera appelée depuis le menu :

```python
# src/jokes.py
import requests

def afficher_blague_aleatoire():
    """Affiche une blague aléatoire depuis une API."""
    try:
        response = requests.get("https://api.example.com/jokes/random")
        response.raise_for_status()
        data = response.json()
        print(f"\nBlague : {data['joke']}\n")
    except requests.exceptions.RequestException as e:
        print(f"Erreur : {e}")
```

### 3. Importer le module dans `main.py`

Ajoutez l'import en haut de `main.py` :

```python
from src import jokes  # Ajoutez cette ligne
```

### 4. Ajouter une option dans le menu

Modifiez la fonction `afficher_menu()` et la boucle principale dans `main.py` pour inclure la nouvelle option :

```python
def afficher_menu():
    print("\n=== Menu Principal ===")
    print("1. Afficher une citation aléatoire")
    print("2. Afficher une blague aléatoire")  # Nouvelle option
    print("3. Afficher la météo")
    print("q. Quitter")
    choix = input("Choisissez une option (1-3, q) : ")
    return choix

# Dans la boucle principale :
elif choix == "2":
    jokes.afficher_blague_aleatoire()  # Appel de la nouvelle fonction
```

### 5. Tester le nouveau module

Lancez le projet et testez la nouvelle fonctionnalité :

```bash
python main.py
```

---

## Exemple : Ajout d'un module "Actualités"

### 1. Créer `src/news.py`

```python
# src/news.py
import requests

def afficher_actualites():
    """Affiche les dernières actualités depuis une API."""
    try:
        response = requests.get("https://api.example.com/news")
        response.raise_for_status()
        data = response.json()
        for i, article in enumerate(data["articles"][:3], 1):
            print(f"\n{i}. {article['title']}")
            print(f"   Source : {article['source']}\n")
    except requests.exceptions.RequestException as e:
        print(f"Erreur : {e}")
```

### 2. Mettre à jour `main.py`

- Importer le module : `from src import news`
- Ajouter une option dans le menu et appeler `news.afficher_actualites()`

---

## Notes supplémentaires

- **Gestion des erreurs** : Assurez-vous que chaque module gère les erreurs de connexion ou de données.
- **Documentation** : Documentez chaque fonction avec des docstrings pour faciliter la maintenance.
- **Tests** : Testez chaque module individuellement avant de l'intégrer au menu.

---

## Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet.
2. Créez une branche pour votre fonctionnalité :
   ```bash
   git checkout -b feature/ma-fonctionnalite
   ```
3. Committez vos modifications :
   ```bash
   git commit -m "Ajout de ma fonctionnalité"
   ```
4. Poussez la branche :
   ```bash
   git push origin feature/ma-fonctionnalite
   ```
5. Ouvrez une Pull Request.

---

## Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

---

**Questions ?** N'hésitez pas à ouvrir une issue sur le dépôt !