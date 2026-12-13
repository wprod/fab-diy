# Modèle 3D de la machine

`fab-diy.glb` est la machine telle que ce dépôt la construit, en un seul fichier 3D (format glTF, 2 Mo) :

- la **demi-Fab**, avec ses 8 goussets, ses 18 cornières de 30 et ses 28 cornières de 60, comme dans la liste d'achat ; la moitié arrière du châssis est dans le fichier, marquée « agrandissement » ;
- l'**axe Z350** : supports de 340 mm, rails de 300 mm à 5 vis, vis à billes de 350 mm, moteur Z 100 mm plus haut ;
- l'**affleureuse Makita** dans un support Ø65, à la place de la broche 2,2 kW ;
- les **roulettes FM-60** sur plaques de 8 mm, à la place des pieds réglables ;
- le **martyr** d'une seule épaisseur de MDF 18 mm : le morceau de 1500 × 1220 mm, et celui de 1000 mm dans la vue agrandie ;
- le **boîtier de commande** posé sur les deux traverses basses avant.

La Makita, les roulettes et le boîtier sont des silhouettes simplifiées. Les vis sont dessinées sans filets. Les câbles, chaînes porte-câbles et brosses ne sont pas dessinés. Les moteurs sont ceux du modèle Mekanika : les moteurs en boucle fermée retenus sont plus longs.

## Le regarder

- **Dans le navigateur**, avec la page `index.html` : axes mobiles, bascule demi-Fab / Fab complète, clic sur une pièce pour voir sa ligne de nomenclature et son prix. Elle doit être servie par un petit serveur web, par exemple :

  ```bash
  python3 -m http.server -d cad/modele-3d 8000
  ```

  puis ouvrir <http://localhost:8000>.
- **Dans n'importe quelle visionneuse glTF** (Blender, visionneuse 3D de Windows, sites de visualisation glTF) : ouvrir `fab-diy.glb`.

Dans le fichier, chaque pièce porte son nom, sa famille et sa référence de nomenclature (`extras` glTF). Les groupes `portique`, `chariotX` et `chariotZ` sont les axes mobiles.

## Le refaire

Il se reconstruit à partir du STEP officiel (`cad/source/FAB V1.0.stp`) en deux étapes :

```bash
python3 scripts/step_to_mesh.py "cad/source/FAB V1.0.stp" /tmp/fab-mesh.pkl
```

```bash
python3 scripts/make_3d_model.py /tmp/fab-mesh.pkl
```

La première lit le STEP et le découpe en maillages (environ 4 minutes, à ne refaire que si le STEP change). La seconde applique les choix du projet et écrit `fab-diy.glb` en quelques secondes. Elle le compresse avec `gltfpack` (via `npx`, donc Node.js) ; sans Node.js, le fichier est écrit non compressé (environ 17 Mo).

D'après le modèle Mekanika Fab V1.0, sous licence CERN-OHL-S-2.0.
