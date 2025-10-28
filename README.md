# formations

Application Flask simple qui affiche un message de salutation personnalisé.

## Description

Cette application Flask permet de:
- Afficher un formulaire pour saisir un nom
- Afficher un message "hello <name>" avec le nom saisi

## Installation

1. Cloner le dépôt:
```bash
git clone https://github.com/d3vpasha/formations.git
cd formations
```

2. Créer un environnement virtuel (optionnel mais recommandé):
```bash
python3 -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate
```

3. Installer les dépendances:
```bash
pip install -r requirements.txt
```

## Utilisation

1. Démarrer l'application:
```bash
python app.py
```

2. Ouvrir votre navigateur et aller à:
```
http://localhost:5000
```

3. Entrer votre nom dans le formulaire et cliquer sur "Envoyer"

4. Le message "hello <votre nom>" s'affichera

## Structure du projet

```
formations/
├── app.py              # Application Flask principale
├── requirements.txt    # Dépendances Python
├── templates/
│   ├── index.html     # Page avec le formulaire
│   └── greet.html     # Page de salutation
└── README.md          # Ce fichier
```