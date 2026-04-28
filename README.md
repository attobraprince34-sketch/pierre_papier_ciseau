# Pierre Papier Ciseau

Un jeu simple en Python qui permet de jouer à "Pierre, Papier, Ciseau" contre l'ordinateur.

## Description

Ce programme demande à l'utilisateur de choisir entre `pierre`, `papier` ou `ciseau`, puis génère aléatoirement le choix de l'ordinateur. Le jeu compte les points pour chaque partie et affiche le résultat final après la fin de la session.

## Fichier principal

- `app.py` : script principal contenant la logique du jeu.

## Prérequis

- Python 3 installé sur votre machine.

## Exécution

Ouvrez un terminal dans le dossier `pierre_papier_ciseau` puis lancez :

```bash
python app.py
```

## Règles du jeu

- `pierre` bat `ciseau`
- `papier` bat `pierre`
- `ciseau` bat `papier`
- Même choix = égalité

## Notes

- Le jeu fonctionne dans la console et demande l'entrée de l'utilisateur à chaque tour.
- Les scores de l'utilisateur et de l'ordinateur sont affichés à la fin.
