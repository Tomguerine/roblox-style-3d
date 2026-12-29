# roblox-style-3d

Un skill pour [Claude Code](https://claude.com/claude-code) qui fait des créatures 3D style Roblox avec Blender : grosses pièces, studs, yeux Roblox. Il rend une image de contrôle et exporte en FBX et GLB.

![Loup, dragon et requin faits avec le skill](apercu.jpg)

Ces trois-là viennent de demandes toutes simples : « Fais-moi un loup », « Fais-moi un dragon », « Fais-moi un requin ».

## Installer

Il faut [Blender](https://www.blender.org/download/) (gratuit, testé avec la 4.5) et Claude Code.

**Le plus simple** : demande à Claude Code

> Installe ce skill : https://github.com/Tomguerine/roblox-style-3d

**À la main, sur Windows (PowerShell)**
```powershell
git clone https://github.com/Tomguerine/roblox-style-3d "$HOME\.claude\skills\roblox-style-3d"
```

**À la main, sur Mac ou Linux**
```bash
git clone https://github.com/Tomguerine/roblox-style-3d ~/.claude/skills/roblox-style-3d
```

Pas de git ? Bouton vert **Code**, puis **Download ZIP**, et mets le dossier au même endroit sous le nom `roblox-style-3d`.

Relance Claude Code après l'installation.

## Utiliser

> Fais-moi un dragon bleu style Roblox avec Blender.

Tu récupères une image, un FBX et un GLB. Dans Roblox Studio, importe le FBX avec **3D Import**.

## Essayer un exemple sans Claude

Depuis le dossier du skill :
```
blender -b --factory-startup -P scripts/studio.py -- exemples/dragon.py sortie
```
Autres exemples : `loup.py`, `requin.py`, `sanglier_givre.py`.

## Limites

- Testé avec Blender 4.5 sur Windows.
- Vérifie les couleurs et l'orientation après l'import dans Roblox Studio.
- Les modèles ne sont pas animés : à toi de les animer dans Studio.
- Le résultat change d'une demande à l'autre : n'hésite pas à faire corriger.

## Licence

[MIT](LICENSE) : tu peux l'utiliser, le modifier et le partager, même dans un jeu qui rapporte de l'argent.

Projet indépendant, sans lien avec Roblox, Anthropic ou Blender.
