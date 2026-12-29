---
name: roblox-style-3d
description: Fait des créatures et objets 3D style Roblox (grosses pièces, studs, yeux Roblox, cristaux) avec Blender, rendu de contrôle et export GLB/FBX. À utiliser pour tout « modèle 3D pour mon jeu Roblox » : pet, monstre, boss, coffre, objet.
---

# Modèles 3D style Roblox

Il faut Blender (testé avec la 4.5), lancé en `-b`. Si `blender` n'est pas reconnu : sous Windows, chercher `C:\Program Files\Blender Foundation\Blender *\blender.exe` ; sur Mac, `/Applications/Blender.app/Contents/MacOS/Blender`. Les chemins `scripts/` et `exemples/` sont dans le dossier de ce skill : les appeler avec leur chemin complet. Lire l'exemple le plus proche du sujet avant d'écrire un modèle : `dragon.py` (ailes, cornes), `loup.py` (quatre pattes, queue), `requin.py` (nageoires, grande gueule), `sanglier_givre.py` (le plus simple). S'en inspirer pour la technique, pas recopier la bête.

## Méthode
1. Demander (ou choisir) : le sujet, 2 ou 3 couleurs principales, mignon ou féroce.
2. Dire la silhouette en une phrase : la forme qu'on reconnaît en noir. Exagérer un élément.
3. Écrire `<nom>.py` avec `parts.py` : `box`, `beam`, `spike`, `crystal`. Finir par `parts.render(c, out)` puis `parts.export(c, out, "<nom>")`, comme l'exemple. Ajouter le dossier `scripts` du skill au `sys.path`.
4. Rendre : `blender -b --factory-startup -P <skill>/scripts/studio.py -- <nom>.py <sortie>` → `rendu.png`, le GLB et le FBX. Ajouter `idle` à la fin pour la boucle de repos (images `i_####.png`, 24 i/s).
5. **Regarder `rendu.png`**, écrire ce qui ne va pas, corriger. Au moins deux tours.
6. Livrer le GLB, le FBX et le rendu.

## Le style
- **Grosses pièces** : 40 à 100 pièces, biseautées, parfois penchées. Jamais un nuage de petits cubes.
- **Simple** : se lire d'un coup d'œil. Trop de plumes, de pointes ou de couleurs : on en retire.
- **Proportions enfantines** : tête énorme (plus d'un tiers du corps), pattes courtes et épaisses, corps compact.
- **Yeux à la Roblox** : une barre noire plate avec un petit carré blanc, **sans cadre ni sourcils**.
- **Couleurs** : 1 claire dominante, 1 vive, 1 sombre, 1 qui brille. Aplats, pas de texture réaliste.
- **Contraste entre voisins** : deux grandes pièces qui se touchent n'ont pas la même teinte.
- **Studs** par la texture (déjà dans le moteur), pas en géométrie.
- **Pas de contour noir**, pas d'effets (particules, halos) : seul le modèle part dans le jeu.
- Original : s'inspirer d'un style, ne jamais refaire la créature ou le modèle d'un jeu existant.

## Ce qui fait « jeu Roblox »
- Un animal se reconnaît à **un ou deux traits énormes** : bec, défenses, oreilles, mâchoire, aileron.
- 2 ou 3 couleurs de corps, ventre ou museau plus clair, griffes claires.
- Bête rare : corps plus sombre et **une seule** couleur qui brille (cristaux, fissures), ailes ou cornes.
- Un thème tient en une couleur : poison vert, glace bleue, feu orange, os beige.
- Volumes à facettes en rangs pour la fourrure, la crinière ou le dos.

## Pièges
- Petits cubes partout : silhouette bruitée, studs invisibles.
- Défenses ou bras devant la gueule : vérifier la vue de face.
- Corps et tête de la même couleur : la tête disparaît.

## Dans Roblox Studio
Importer le FBX avec « 3D Import ». Chaque mesh doit rester sous 20 000 triangles (`triangles.json`). Vérifier les couleurs et l'orientation après l'import : cette étape n'est pas automatique.
