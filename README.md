# GitInterface

Interface graphique (Tkinter) pour piloter un dépôt Git sans passer par la ligne de commande.

## Fonctionnalités

- Ouverture d'un dépôt Git existant depuis un sélecteur de dossier
- Affichage des fichiers stagés / non-stagés (modifiés et non suivis)
- Ajout (`git add`) et retrait (`git restore --staged`) de fichiers par simple clic
- Saisie d'un message de commit et validation (`git commit`)
- Visualisation des branches sous forme d'arborescence

## Structure du projet

- `main.py` : point d'entrée de l'application
- `class_utils/interface.py` : fenêtre principale et menu
- `class_utils/commandGit.py` : exécution des commandes Git via `subprocess`
- `class_utils/frameRepo/` : composants d'affichage d'un dépôt (fichiers stagés/non-stagés, branches)
- `class_utils/logsWrite.py` : journalisation des commandes exécutées

## Prérequis

- Python 3 avec `tkinter`
- Git installé et accessible dans le `PATH`

## Utilisation

```bash
python3 main.py
```

Utiliser le menu `File > Open` pour sélectionner un dépôt Git à ouvrir.
