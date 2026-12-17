<p align="center"><img src="logo.webp" width="360" alt="One Pixel Less"></p>

# One Pixel Less

Jeu incrémental en pixel art : détruis les **10 000 000 pixels** d'une image cachée avec tes balles.

Développé par **VOLKITOX game studio**.

## Jouer

- **Windows** : télécharge `OnePixelLess-Windows.zip` dans la page [Releases](../../releases), dézippe et lance `OnePixelLess.exe`.
- **Navigateur** : ouvre `index.html` (une connexion est nécessaire pour les polices).

## Contenu

- Balles à améliorer (nombre, dégâts, vitesse, pouvoir) et labo de fusion jusqu'à 31 balles
- Brouillard de guerre, pixel doré caché, événements aléatoires, combos et coups critiques
- Cartes à collectionner en 3D (Standard, Rare, Épique, Holographique, Gold) dans un carnet
- Succès, talents, prestige, défi du jour, records et 5 emplacements de sauvegarde
- Musique procédurale avec deux thèmes (Cosmos, Arcade 8 bits) qui évolue avec le zoom

## Structure

| Fichier | Rôle |
|---|---|
| `index.html` | Le jeu complet (HTML, CSS, JavaScript) |
| `logo.webp` | Logo du jeu |
| `studio.webp` | Logo du studio (écran de démarrage) |
| `build/windows/` | Compilation Windows (Neutralino) : `loader.html` lance la dernière version téléchargée, sinon le jeu livré |

## Mises à jour automatiques

Le jeu vérifie au lancement (puis toutes les 30 min) la version de `index.html` sur la branche `main` de ce dépôt.
Si elle est plus récente, un bandeau « Mise à jour disponible » propose de redémarrer.

Pour publier une mise à jour auprès des joueurs :

1. Modifie `index.html` et augmente `const VERSION='x.y.z'`.
2. Pousse sur `main`.

C'est tout : la version Windows télécharge le nouveau jeu et le lance au redémarrage, sans réinstaller.
Les sauvegardes sont conservées. Une nouvelle image (fichier `.webp` ajouté) demande en revanche un nouveau zip.

## Boîte à idées

Le menu « Boîte à idées » du jeu affiche les issues ouvertes dont le titre commence par `[Idée]`, triées par nombre de 👍.
L'idée la plus votée est mise en avant, avec la mention « 48 h écoulées » quand elle a au moins 48 heures.
Proposer : [nouvelle idée](../../issues/new?template=idee.yml). Voter : réaction 👍 sur l'issue.

## Compiler la version Windows

```bash
cd build/windows
npm install
pip install pillow
python3 build.py
```

Le zip est créé dans `build/windows/OnePixelLess-Windows.zip`. La version est lue depuis `const VERSION` dans `index.html`.
