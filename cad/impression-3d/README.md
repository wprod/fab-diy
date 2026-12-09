# Pièces à imprimer en 3D

| Fichier | Pièce | Nombre | Taille | Filament |
|---|---|---:|---|---|
| `clip-porte-cables-rainure-6_x18.stl` | Clip porte-câbles qui se clipse dans les rainures de 6 mm des profilés (réf. Mekanika M01551) | 18 | 20 × 16,7 × 6 mm | 1,3 g pièce |
| `gabarit-de-montage-3mm_x1.stl` | Gabarit de montage de 60 × 60 mm : réglage des capteurs, passage des câbles dans les clips (réf. M00716) | 1 | 60 × 60 × 3 mm | 7,8 g |

Les deux pièces sont déjà posées à plat dans le bon sens : pas de support à ajouter. En tout, environ 35 g de filament. Aperçu : `apercu.png`.

## Réglages conseillés

- **Matière : PETG.** Il plie sans casser, ce qu'il faut pour un clip. Le PLA se ramollit dans un atelier chaud et devient cassant.
- **Couches de 0,2 mm**, buse de 0,4 mm.
- **Clips :** 4 parois (périmètres), 40 % de remplissage. Imprimer d'abord **un seul clip** et l'essayer dans une rainure avant de lancer les 17 autres : si c'est trop dur ou trop lâche, mettre l'échelle à 98 % ou 102 % dans le trancheur.
- **Gabarit :** 100 % de remplissage, pour qu'il reste bien plan.

## D'où viennent ces fichiers

`scripts/make_3d_prints.py` les fabrique :
- le clip depuis le STEP officiel de Mekanika (`Cable Clip for I-type Groove 6mm.step`, stocké en Git LFS : voir le README principal pour le télécharger dans `cad/source/`) ;
- le gabarit depuis le DXF officiel (`cad/gabarits/`), extrudé sur 3 mm. Les lettres « FAB » gravées sur l'original sont laissées de côté.

Pas d'imprimante : un fablab, ou un service en ligne (Craftcloud, JLC3DP…) pour 20 à 30 € port compris.
