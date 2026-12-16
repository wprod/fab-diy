# Pièces acier : correspondance nomenclature ↔ fichiers

Généré par `scripts/extract_steel.py` à partir des STEP officiels (dossier `cad/source/`).
Les fichiers sont dans `cad/steel/<assemblage>/dxf/` (découpe 2D) et `.../step/` (3D, une pièce par fichier).
Aperçu de tous les DXF : [`cad/steel/preview.png`](../cad/steel/preview.png).

La **nuance d'acier n'est pas indiquée** dans le dépôt (S235 par défaut, à confirmer avec Mekanika ou sur Discord).

## Plaques plates (DXF prêts pour la découpe laser ou jet d'eau)

| Réf. BOM | Pièce (nomenclature) | Nom dans le STEP | Ép. | Qté | Dimensions | Fichier |
|---|---|---|---|---|---|---|
| M00284 | Y gantry | Gantry_V2 v25 | 10 mm | 2 | 432 × 300 | `fab/dxf/Gantry_V2_v25_t10mm_x2.dxf` |
| M00285 | Y gantry back plate | Gantry back plate v12 | 8 mm | 1 | 550 × 200 | `fab/dxf/Gantry_back_plate_v12_t8mm_x1.dxf` |
| M00283 | R&P drive plate | Rack & Pinion drive plate_04 | 8 mm | 2 | 304 × 158 | `fab/dxf/Rack_Pinion_drive_plate_04_v21_t8mm_x2.dxf` |
| M00281 | Gusset plate | Triangulation v6 | 8 mm | **14** (12 dans la BOM) | 397 × 30 | `fab/dxf/Triangulation_v6_t8mm_x14.dxf` |
| M00282 | Limit sensor support plate | Limit switches support 02 v15 | 8 mm | 4 | 80 × 120 | `fab/dxf/Limit_switches_support_02_v15_t8mm_x4.dxf` |
| M00354 | Nut Offset | Nut Offset bracket v2 | 8 mm | 2 | 52 × 40 | `fab/dxf/Nut_Offset_bracket_v2_t8mm_x2.dxf` |
| M00364 | Bearing Support Offset Plate | Bearing Support Offset Plate v7 | 3 mm | 2 | 42 × 42 | `fab/dxf/Bearing_Support_Offset_Plate_v7_t3mm_x2.dxf` |
| M00361 | Z Plate *(probable)* | Fab XL - Z_plate v4 | 8 mm | 1 | 160 × 190 | `fab/dxf/Fab_XL_Z_plate_v4_t8mm_x1.dxf` |
| M00360 | X Nut *(probable)* | Fab XL - X_Bearing blocks & nuts v10 | 8 mm | 1 | 178 × 240 | `fab/dxf/Fab_XL_X_Bearing_blocks_nuts_v10_t8mm_x1.dxf` |
| M00359 | Z-axis Top Motor Plate | Fab XL - X_Motor Z v1 | 8 mm | 1 | 160 × 73 | `fab/dxf/Fab_XL_X_Motor_Z_v1_t8mm_x1.dxf` |
| M00358 | Z-Axis Bottom Bearing Plate | Fab XL - X_Bearing Z v1 | 8 mm | 1 | 130 × 65 | `fab/dxf/Fab_XL_X_Bearing_Z_v1_t8mm_x1.dxf` |
| — | *(absente de la BOM)* support de broche | Spindle plate | 8 mm | 1 | 118 × 110 | `fab/dxf/Spindle_plate_t8mm_x1.dxf` |
| M00488 | End connection plate 30x60 *(achetée par Mekanika ; remplacée ici par la plaque de roulette)* | Foot Plate 3060 M6 v2 | 10 mm | 6 | 60 × 30 | `fab/dxf/Foot_Plate_3060_M6_v2_t10mm_x6.dxf` |
| — | Plaque de roulette *(redessinée : relie le pied à une roulette Motedis FM-60)* | — | 8 mm | 6 | 73 × 73 | `diy/Plaque_roulette_t8mm_x6.dxf` |
| M00278 | Support de chaîne porte-câbles *déplié, à plier soi-même (sinon STEP plié, plus bas)* | — | 3 mm | 4 | 80 × 124,2 | `diy/Cable_chain_support_deplie_t3mm_x4.dxf` |
| — | Goussets du berceau, variante inclinée *(redessinés, hors dossier de devis)* | — | 3 mm | 4 + 4 | 153 × 190 et 102 × 246 | `berceau/dxf/Berceau_gousset_{bas,haut}_t3mm_x4.dxf` |
| M01379 | CU-VFD Mounting plate *(facultative, redessinée : voir plus bas)* | — | 3 mm | 0 à 4 | 64 × 45 | `diy/CU_VFD_Mounting_plate_DIY_t3mm_x4.dxf` |

## Tôles pliées (STEP 3D à envoyer tel quel)

Les découpeurs en ligne de tôlerie acceptent le STEP 3D et calculent eux-mêmes le développé.
Pour faire le développé soi-même : atelier *SheetMetal* de FreeCAD (gratuit) ou *Flat Pattern* dans Fusion.

**Le boîtier de commande doit de toute façon être plié par un professionnel** (plusieurs plis dans de la tôle de 1,5 mm) : autant choisir un découpeur qui plie, et lui confier aussi les 4 supports de chaîne. Laserboost, Xometry et Fractory plient à partir du STEP.

**Support de chaîne plié soi-même** (si le découpeur ne plie pas, ou chez un métallier) : le développé est dans `diy/Cable_chain_support_deplie_t3mm_x4.dxf` (80 × 124,2 mm, aperçu `diy/support-chaine-deplie.png`, fait par `scripts/make_chain_support_flat.py`). La ligne de pli est sur un calque à part, à ne pas découper.
1. Tracer la ligne de pli au crayon ou à la pointe : à 27,1 mm du bout percé de 2 trous ronds.
2. Serrer la partie longue (celle avec la fente) dans un étau solide, aux mâchoires d'au moins 100 mm, la ligne pile au ras des mâchoires.
3. Replier le bout court à 90° à la massette, en tapant près du pli à travers une cale de bois dur. Vérifier à l'équerre.
4. Le bout replié doit mesurer environ 30 mm à l'extérieur. La pièce est symétrique : le sens du pli n'a pas d'importance.

| Réf. BOM | Pièce | Ép. | Qté | Fichier |
|---|---|---|---|---|
| M00278 | Cable chain holder | 3 mm | 4 | `fab/step/Cable_chain_support_02_v4_Component1_t3mm_x4.step` |
| M00279 | Control Unit Base | 1,5 mm | 1 | `fab-cu/step/Fab_Control_Unit_Base_v50_Base_t1.5mm_x1.step` |
| M00280 | Control Unit Cover | 1,5 mm | 1 | `fab-cu/step/Fab_Control_Unit_Cover_v14_Cover_t1.5mm_x1.step` |
| M00355 | VFD Base *(reportée, voir plus bas)* | 1,5 mm | 1 | `vfd-cu/step/VFD_Enclosure_Base_v26_Base_t1.5mm_x1.step` |
| M00356 | VFD Cover *(reportée)* | 1,5 mm | 1 | `vfd-cu/step/VFD_Enclosure_Cover_v5_Cover_t1.5mm_x1.step` |

## À savoir avant de commander

- **Écarts à lever :**
  - ~~**Goussets**~~ : **levé, 14.** La nomenclature en donne 12, mais les 14 du STEP sont tous utiles (positions dans [verifications.md](verifications.md), section 5).
  - ~~**CU-VFD Mounting plate 3 mm ×4 (M01379)**~~ : **levé.** Ces pattes servent au nouveau montage du boîtier ; avec ce châssis, le boîtier se pose sans patte. Voir « Fixation des boîtiers » plus bas.
  - **Spindle plate :** présente dans le STEP mais pas dans la nomenclature de la Fab, car elle est vendue avec la broche. Elle n'a pas d'alésage central : 8 trous de Ø6,5 pour la visser sur la plaque Z, et 8 trous de Ø9 qui logent les têtes des vis M5 de la plaque Z (patins et équerre d'écrou). Les trous du support de la Makita s'y ajoutent à la main, sans toucher au DXF.
- **Pièces symétriques :** la *drive plate* gauche et la droite ont la même géométrie. On découpe 2 fois le même DXF et on retourne une des deux pièces au montage.
- **Logo :** la *Gantry back plate* contient le logo MEKANIKA découpé, dessiné tête en bas dans le DXF : il est tourné de 180°, pas en miroir (corrigé le 16 décembre 2026). La plaque est symétrique, il suffit de la retourner au montage pour le lire à l'endroit. C'est leur marque : à garder pour un usage perso, à retirer si tu publies ou vends ton dérivé. Depuis le 13 décembre 2026, ses courbes sont exportées en 972 points au lieu de 74 000 (écart de 0,02 mm au plus) : le fichier passe de 3,4 Mo à 95 ko, et les logiciels de découpe le lisent sans peine. Les 12 autres plaques, ré-extraites du modèle officiel le même jour, sont identiques trait pour trait. **Plaque retenue, « Mekanika + » :** `python3 scripts/make_gantry_plate.py` garde le logo et lui ajoute un « + » de 30 mm dans le même trait (7,2 mm) : `cad/steel/diy/Gantry_back_plate_plus_t8mm_x1.dxf`. Contour et 10 trous identiques à l'originale ; l'ensemble fait 335 × 44 mm, centré, entre les deux poutres (104 mm de libre). C'est elle qui est dans le dossier de découpe depuis le 16 décembre 2026. Un texte passé en argument ajoute une ligne en lettres pochoir sous le logo (non retenu).
- **Trous des DXF :** pour chaque trou, le DXF donne le plus petit diamètre qui traverse la plaque (correction du 2 décembre 2026). Avant, la coupe à mi-épaisseur tombait dans le lamage de la plaque de pied : le DXF donnait Ø11 au lieu de Ø6,5, et un contour de filetage au lieu du trou central Ø10,3. Les 12 autres plaques n'ont pas changé.
- **Diamètres des trous** (relevés dans les DXF) :
  - **Passages de vis :** Ø4,5 (M4), Ø5,5 (M5), Ø6,5 (M6), Ø8,5 (M8).
  - **Trous à tarauder** (vérifié le 12 décembre 2026 sur le modèle 3D et le guide officiel) :
    - Z plate : 8 × Ø5,04, à tarauder M6. La plaque de broche s'y visse par 8 vis M6.
    - Plaques de roulette : 4 × Ø5 chacune, à tarauder M6.
  - **Trous qui ressemblent à des avant-trous mais ne se taraudent pas** (correction du 12 décembre 2026 : la liste de découpe les donnait à tarauder) :
    - Gantry : 1 × Ø10,2. C'est le passage de la vis à épaulement Ø10 × 45 (filet M8) qui sert de pivot au bloc pignon ; elle est tenue par un écrou frein M8 (guide, chapitre 7, étape 10).
    - Drive plate : 4 × Ø4,3 sur un cercle de Ø42. Ce sont les passages des 4 vis M4×30 qui serrent les deux paliers FF12 de part et d'autre de la plaque, avec des écrous frein M4 (guide, chapitre 7, étape 1).
- **Petits trous dans les plaques épaisses :** en découpe laser, on vise un Ø au moins égal à l'épaisseur. Or presque toutes les plaques ont des trous plus petits : de Ø4,3 à Ø6,6 dans le 8 mm, de Ø5,5 à Ø8,5 dans le 10 mm (34 trous par flasque de portique). La liste de découpe les compte pièce par pièce, dans la colonne `trous_plus_petits_que_l_epaisseur`. Selon sa machine, le découpeur les coupe au diamètre, les pointe pour qu'on les perce, ou les refuse : lui poser la question avec la liste.
- **Écrous à sertir du boîtier de commande** (relevé sur le STEP le 13 décembre 2026) : le fond (Base) a 6 trous de Ø4,22, le perçage d'un écrou à sertir M3 : 4 pour les vis du capot, 2 sur une paroi. Le capot (Cover) n'en a pas : ses 4 trous de Ø3,3 sont des passages.
- **Regroupement par épaisseur** (utile pour les devis) :
  - **8 mm :** 34 pièces, dont 14 goussets et 6 plaques de roulette.
  - **10 mm :** 2 gantries (et 6 plaques de pied pour une machine sur pieds réglables).
  - **3 mm :** 2 plaques plates + 4 pliées.
  - **1,5 mm :** 2 capots pliés pour le boîtier de commande ; 2 de plus pour le boîtier VFD, reportés.

## Fixation des boîtiers et pattes (M01379)

**En bref : les boîtiers se posent à plat sur les deux traverses basses avant, sans patte.** C'est le montage que le guide officiel décrit pour ce châssis. Les pattes sont facultatives.

### Ce que dit le guide officiel

Le guide (chapitre « Machine Connection ») décrit deux montages, selon la date de la machine :

| | Ancien montage | Nouveau montage (depuis mars 2026) |
|---|---|---|
| Position du boîtier | à plat, à l'avant gauche, « bien calé entre les 2 profilés bas » | à la verticale, suspendu à un profilé placé à 500 mm de haut |
| Fixation | aucune | 4 pattes à encoche en acier de 3 mm (2 par boîtier), 10 vis M5×12, 2 pieds en caoutchouc en butée |
| Châssis | 3 traverses basses | 2 traverses basses et un « support du boîtier » |

Les 4 « CU-VFD Mounting plate » de la nomenclature sont les pattes du nouveau montage. Leur géométrie n'est publiée nulle part (ni STEP, ni DXF) : on ne les voit que sur les photos du guide.

**Ce projet suit l'ancien montage**, celui du modèle 3D (voir [verifications.md](verifications.md), section 9). Il n'a donc pas besoin de ces pattes.

### Ce que montrent les STEP

Les deux traverses basses avant (30×60 de 1410 mm, à Y = −1262 et −974) sont à **288 mm d'entraxe**. Cet écart correspond aux pieds des deux boîtiers :

| Boîtier | Entraxe des pieds M4 | Position par rapport aux traverses |
|---|---|---|
| Commande | 335 × 420 mm | 335 − 17 = 318 mm = largeur hors tout des deux traverses : les pieds les encadrent **par l'extérieur** |
| VFD | 242 × 145 mm | 242 + 17 = 259 mm pour 258 mm entre les traverses : les pieds se logent **à l'intérieur** |

Les pieds en caoutchouc font Ø17 mm : ce sont eux qui calent le boîtier, d'où le « bien calé » du guide.

### Patte de blocage facultative

![Patte et plan de pose](../cad/steel/diy/pattes-boitiers.png)

Si tu veux visser le boîtier au lieu de le laisser simplement posé (machine déplacée, vibrations), une patte est dessinée dans `cad/steel/diy/`. Ce n'est pas la pièce d'origine.

- Plaque de 64 × 45 mm, acier 3 mm, avec 1 trou Ø4,5 et 2 lumières de 5,5 × 9 mm.
- Elle se glisse entre le fond du boîtier et le pied en caoutchouc, et se visse par deux M5×12 dans la rainure du dessus de la traverse, au-delà du bord du boîtier.
- Le trou de pied tombe à 23,5 mm de l'axe de la traverse pour le boîtier de commande et à 23,0 mm pour le VFD : une seule patte sert aux deux.
- Deux pattes par boîtier, en diagonale, suffisent.

Elle n'est ni dans la BOM ni dans le dossier de devis (environ 10 € les 4). Génération : `.venv/bin/python scripts/make_cu_bracket.py`.

### À vérifier

- Diamètre réel des pieds en caoutchouc achetés : au-delà de Ø17, ils ne passent plus de part et d'autre des traverses.
