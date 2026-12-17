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
| `build/windows/` | Script de compilation Windows (Neutralino) |

## Compiler la version Windows

```bash
cd build/windows
npm install
pip install pillow
python3 build.py
```

Le zip est créé dans `build/windows/OnePixelLess-Windows.zip`. La version est lue depuis `const VERSION` dans `index.html`.
