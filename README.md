# Premier script Python (Lab 1)

## Le but

Exécuter un fichier Python depuis le terminal, poser une question à l'utilisateur et utiliser sa réponse.

## Les deux scripts

| Script | Comportement |
|---|---|
| `bonjour.py` | écrit `Bonjour Python` |
| `bonjour_input.py` | demande un prénom, salue et indique sa longueur |

## Comment lancer

Avec Python 3.6 ou plus récent (`python3` sur macOS et Linux) :

1. `python bonjour.py`
2. `python bonjour_input.py`

## Exemple

```text
Quel est votre prénom ? Akram
Bonjour Akram
Ravi de te rencontrer, Akram !
Longueur du prénom : 5 caractères.
```

## Essayer dans le REPL

Taper `python` seul, puis :

```text
>>> prenom = " Akram ".strip()
>>> len(prenom)
5
>>> exit()
```

## Notions vues

- `input()` retourne toujours du texte.
- `strip()` enlève les espaces autour de la saisie.
- `len()` compte les caractères.
- `str()` transforme un nombre en texte pour l'assembler avec `+`.
