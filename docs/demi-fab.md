# Demi-Fab : la moitié avant, agrandissable plus tard

> **C'est la version retenue**, montée sur 4 roulettes à patin (voir plus bas). Une [variante inclinée](demi-fab-inclinee.md) a été étudiée puis écartée : elle ne gagnait qu'environ 1 m² au sol, pour 420 € de plus et une conception non éprouvée.

Pour un garage où la Fab complète ne tient pas. On ne monte que la moitié avant de la machine. Le jour où la place le permet, on ajoute la moitié arrière sans rien démonter.

![Demi-Fab vue de dessus](img/demi-fab.png)

| | Demi-Fab | Fab complète |
|---|---|---|
| Au sol, hors tout | **≈ 1,9 × 1,6 m** | ≈ 1,9 × 3,15 m |
| Zone de travail | ≈ 1330 × **1170** mm | 1330 × 2700 mm |
| Prix TTC estimé, roulettes comprises | **≈ 5 830 €** | ≈ 7 220 € |
| Agrandissement, plus tard | ≈ 1 640 € | — |

Construire en deux fois coûte environ **170 € de plus** que tout faire d'un coup, roulettes mises à part. L'écart vient surtout d'un second envoi de profilés (≈ 90 €) et des deux bouts de crémaillère provisoires (70 €).

La largeur de 1,9 m compte les moteurs Y, qui dépassent d'environ 13 cm de chaque côté (ils ne sont pas dans le modèle 3D ; longueur prise sur la fiche du moteur). Prévoir environ 60 cm libres autour de la machine pour charger une plaque et tourner autour, soit un espace d'environ 2,5 × 2,2 m.

## Pourquoi ça marche sur la Fab

L'axe Y de la Fab est déjà fait de deux moitiés identiques : deux profilés 30×120 de 1530 mm bout à bout, joints au-dessus des pieds du milieu ([verifications.md](verifications.md), section 4). La demi-Fab, c'est la moitié avant seule :

- elle porte les deux traverses basses où se pose le boîtier de commande, et l'arrêt d'urgence ;
- le portique, l'axe Z, les moteurs, le boîtier et toute l'électronique sont **exactement ceux de la Fab complète** ;
- les pieds du milieu deviennent les pieds arrière.

## Ce qui change dans la liste d'achat

Chiffrage dans [`bom/chiffrage/variantes/demi-fab.csv`](../bom/chiffrage/variantes/demi-fab.csv), appliqué par `python3 scripts/price_bom.py`. Résultat : [`bom/variantes/demi-fab/fab-diy-bom.csv`](../bom/variantes/demi-fab/fab-diy-bom.csv), et les listes de commande dans [`bom/variantes/demi-fab/commandes/`](../bom/variantes/demi-fab/commandes/README.md).

| Poste | Fab complète | Demi-Fab | Économie |
|---|---|---|---:|
| Crémaillères | 2 × 2 m DamenCNC + 2 × 1 m Dold, port 126 € | 2 × 1 m Dold + 2 bouts provisoires de 0,5 m | 740 € |
| Profilés | voir la fiche de coupe plus bas | 2 profilés sur 4 en 30×120, 6 sur 11 en 30×60, 4 sur 6 en 60×60, 4 pieds | 430 € |
| Cornières, écrous, vis, rondelles | 38 + 50 cornières, 168 + 368 écrous | 20 + 26 cornières, 118 + 232 écrous | 163 € |
| Martyr et inserts | 1 panneau, 50 inserts | le même panneau coupé en deux (une moitié attend l'agrandissement), 25 inserts | 18 € |
| Brosses de protection des longerons | 4 × 1,5 m | 2 × 1,5 m | 29 € |
| Port des profilés (Dold) | tranche jusqu'à 120 kg | tranche jusqu'à 90 kg | 20 € |
| Chaîne porte-câbles | 4 sachets | 3 sachets | 21 € |
| Fixation du martyr (écrous coulissants, rondelles, vis M6×25) | 60 de chaque, donc un 2e sachet de vis | 36 de chaque, pris sur le sachet de vis déjà compté | 16 € |
| Appuis au sol | 6 pieds réglables et 6 plaques de pied | 4 roulettes FM-60 sur plaques d'acier, 1 sachet de vis M6×16 fraisées | − 43 € |
| **Total** | | | **1 394 €** |

Les quantités de la moitié arrière ont été comptées pièce par pièce dans le modèle 3D : une cornière, une vis ou un écrou compte pour la moitié arrière s'il touche une pièce de la moitié arrière. Les marges de la nomenclature sont gardées.

## Ce qu'on achète dès maintenant, pour pouvoir agrandir

Ces pièces sont achetées comme pour la Fab complète, même si une partie attend dans un placard :

1. **Les 4 rails Y** (et les 2 rails X), en une seule commande Sorotec. Les deux rails d'un même côté doivent être appairés pour s'abouter sans marche : deux rails commandés plus tard ne le seront pas. 2 rails attendent l'agrandissement (147 €).
2. **Les 14 goussets et les 6 plaques de roulette**, découpés avec le reste de l'acier. Le dossier de découpe laser ne change pas ([devis-decoupe.md](devis-decoupe.md)). 6 goussets et 2 plaques de roulette attendent ; les faire découper seuls plus tard coûterait plus cher en frais fixes et en port.
3. **Les câbles moteur et capteurs à la longueur de la Fab complète** : le surplus reste enroulé dans le boîtier.
4. **Les 2 profilés 30×120 taraudés aux deux bouts**, et non à un seul : voir plus bas.

## Sur roulettes

La demi-Fab repose sur **4 roulettes à patin de calage Motedis FM-60** (250 kg chacune, 85 mm de haut, 51 € TTC les 4), à la place des pieds réglables.

![Plaque de roulette](../cad/steel/diy/plaque-roulette.png)

- **La plaque de roulette** remplace la plaque de pied d'origine : acier de 8 mm, 73 × 73 mm, découpée avec le reste de l'acier (`cad/steel/diy/`, `scripts/make_caster_plate.py`).
- **Elle se visse au bout du pied** par 2 vis M6×16 à tête fraisée, dans les deux taraudages M6 du profilé, comme la plaque d'origine. Les trous sont fraisés côté roulette, pour que les têtes soient noyées.
- **La roulette se visse sous la plaque** par 4 vis M6×16, à travers sa platine (4 trous à 58 × 58 mm, d'après le plan Motedis) dans 4 taraudages M6 de la plaque. Les bouts de vis dépassent de 8 mm à côté du pied, pas dessous.

- **Hors usage**, pousser la machine dans un coin du garage : 1,9 × 1,6 m au sol, et environ 0,5 m de haut libre sous la table pour ranger les plaques.
- **Pour travailler**, la tirer de 60 cm pour tourner autour, puis **descendre les patins** : la machine ne doit jamais usiner sur ses roues.
- **Toujours la remettre au même endroit.** Un sol de garage n'est jamais parfaitement plat : une roulette plus haute que les autres vrillerait légèrement la table. La mise à niveau se fait une fois, avec les patins, puis ne bouge plus.
- La table se retrouve à peu près à la même hauteur qu'avec les pieds réglables.

## Fiche de coupe des profilés (demi-Fab)

À envoyer à la place de celle de [profiles-coupe.md](profiles-coupe.md), avec les mêmes consignes (coupe en série, d'équerre, ébavurée ; taraudage M6 sur au moins 15 mm).

| Réf. | Section | Longueur | Qté | Taraudage en bout | Rôle |
|---|---|---:|---:|---|---|
| M00058 | 30×120 | 1530 mm | **2** | 4 × M6, **les deux bouts** | Longerons hauts de l'axe Y |
| M00061 | 60×60 | 1530 mm | 2 | 4 × M6, les deux bouts | Poutres du portique (inchangé) |
| M00060 | 60×60 | 1410 mm | **4** | aucun | 3 traverses de table, 1 traverse basse à la jonction |
| M00059 | 30×60 | 1410 mm | **6** | aucun | 2 longerons bas, 2 traverses basses (boîtier), 2 traverses de table |
| M00930 | 30×60 | 600 mm | **4** | 2 × M6, les deux bouts | Pieds avant et milieu |
| M00055 | 30×30 | 340 mm | 2 | 1 × M6, les deux bouts | Supports de rail de l'axe Z (inchangé, Z350) |

Environ 53 kg de profilés au lieu de 84.

**Pourquoi tarauder les deux bouts des 30×120 :** le support du capteur de fin de course arrière se visse en bout de profilé. Dans la Fab complète, il est au bout arrière de la moitié arrière. Dans la demi-Fab, il se visse sur le bout côté jonction, qui est lisse dans la version complète. Une fois la machine agrandie, ces 4 trous ne servent plus.

## Crémaillères

Par côté, dans le repère du modèle 3D (Y croît vers l'arrière) :

| | Fab complète | Demi-Fab | Après agrandissement |
|---|---|---|---|
| De Y = −1403 à −398 | Dold 1 m | **Dold 1 m** | Dold 1 m (gardée) |
| De Y = −398 à la jonction (105) | barre Gambini de 2 m | **bout provisoire de 0,5 m** | barre Gambini de 2 m |
| Au-delà de la jonction | (même barre de 2 m) | — | (même barre de 2 m) |

À l'agrandissement, on retire le bout provisoire et on pose la barre de 2 m : on retombe exactement sur la Fab complète.

**Le bout provisoire de 0,5 m** (une crémaillère de 500 mm convient) doit avoir la même denture que la Dold. À vérifier sur la fiche avant d'acheter :

- module 2, denture droite (pas hélicoïdale) ;
- section 24 × 24 mm, ligne primitive à 22 mm de la face d'appui ;
- trous traversants sur le côté, pour vis M6 avec lamage, comme sur la Dold. L'écartement des trous importe peu, puisqu'elle se visse sur des écrous coulissants. En revanche, une crémaillère trempée se perce mal : ne pas compter percer soi-même.

Elle est comptée à 35 € pièce port compris chez AliExpress, sans prix relevé. Il n'existe pas de version de précision de cette longueur chez les vendeurs déjà retenus : DamenCNC ne vend la Gambini Q6 qu'en 2010,6 mm, et Dold n'a pas de Q6 de 500 mm (vérifié le 29 novembre 2026).

**Le compromis :** un bout chinois est moins précis qu'une crémaillère Q6. Les 50 derniers centimètres de course seront un peu moins réguliers tant que la machine n'est pas agrandie. Pour l'éviter, on peut prendre une deuxième crémaillère Dold de 1 m par côté et la faire recouper à 503 mm par un atelier (la pièce est trempée). Elle reviendrait à environ 300 € pièce, au lieu de 35 €, et serait aussi retirée à l'agrandissement.

## Montage : ce qui diffère

On suit le guide officiel et [notes-de-montage.md](notes-de-montage.md), pour la moitié avant seulement :

- **Châssis (chapitre 1) :** 4 pieds, 2 longerons bas, les 2 traverses basses avant et la traverse basse 60×60 à la jonction, puis 3 traverses de table 60×60 et 2 traverses 30×60. 8 goussets : 4 dans le sens de la longueur (pieds avant et pieds du milieu, côté avant), et 4 en travers (contre chaque pied).
- **Supports de capteurs arrière :** au bout côté jonction des 30×120, avec 4 vis M6×20, comme à l'avant. Le capteur Y1+ s'y monte.
- **Chemin de câbles Y (chapitre 9, étape 3) :** le guide le pose entre le pied du milieu et le pied arrière, à 150 mm sous le longeron. Ici, le poser de la même façon entre le **pied avant et le pied du milieu** : l'écart est le même (1470 mm), le chemin de câbles de 1,5 m et ses 2 supports ne changent pas.
- **Chaîne porte-câbles Y (étapes 4 et 6) :** environ 1,2 m au lieu de 1,9. Comme dans le guide, son bout fixe se pose dans le chemin de câbles, au milieu de la course (environ 0,7 m derrière le pied avant), et elle s'étend vers l'arrière. Vérifier qu'elle suit le portique d'un bout à l'autre avant de serrer les colliers.
- **Brosses de 30 mm (chapitre 8, étape 7) :** dans la rainure du dessus des 2 longerons 30×120.
- **Mise à niveau :** par les patins des 4 roulettes, à l'endroit où la machine travaillera.

## Réglages PlanetCNC

Tout est comme dans [reglages-planetcnc.md](reglages-planetcnc.md), sauf la **course logicielle de Y : environ 5 à 1170 mm au lieu de 5 à 2700**. Au premier essai, avancer doucement le portique vers l'arrière, noter la position à 10 mm de la butée, et prendre cette valeur.

## Les plaques de 2,5 m

La zone de travail fait environ 1330 × 1170 mm. Une plaque de 2500 × 1220 se coupe en deux avant l'usinage. Pour une pièce plus longue que 1170 mm, on la travaille en deux fois en la décalant à la main : Vectric et Carveco savent découper un projet en tuiles et ajouter des repères pour recaler la plaque.

## L'agrandissement, le jour venu

**À acheter (≈ 1 640 €) :**

- profilés : 2 × 30×120 de 1530 (taraudés à un seul bout, comme dans la Fab complète), 5 × 30×60 de 1410, 2 × 60×60 de 1410, 2 pieds de 600, avec leur port (≈ 530 €) ;
- 2 barres Gambini de 2 m chez DamenCNC, avec leur port (≈ 810 €) ;
- 18 cornières de 30, 24 cornières de 60, 50 écrous coulissants M5 et 136 M6, environ 140 vis M6×16 et 140 rondelles larges (≈ 180 €) ;
- 3 m de brosse de 30 mm, 1 sachet de chaîne porte-câbles, 2 roulettes à patin pour les pieds arrière ;
- 25 inserts pour le martyr, et de quoi fixer sa deuxième moitié : 24 écrous coulissants M6, 24 rondelles larges et un sachet de vis M6×25.

Déjà achetés et rangés : 2 rails, 6 goussets, 2 plaques de roulette, la deuxième moitié du panneau de martyr.

**À faire :**

1. Démonter les supports de capteurs de la jonction et les bouts de crémaillère provisoires.
2. Monter la moitié arrière du châssis, comme au chapitre 1 du guide.
3. Abouter les rails et poser les barres de 2 m, en alignant la jonction avec une jauge de raccord. C'est le point le plus délicat : prendre son temps. La jauge Dold (M00832) suffit ; le gabarit Gambini Q6 de DamenCNC (60 € TTC, à ajouter à la commande des barres) est plus juste, voir le point 18 de [budget.md](budget.md).
4. Remonter les supports de capteurs au bout arrière. Déplacer le chemin de câbles Y entre le pied du milieu et le pied arrière, rallonger la chaîne à 1,9 m et poser son bout fixe comme dans le guide.
5. Refaire la mise à niveau par le pied du milieu, puis passer la course Y à 2700 mm dans PlanetCNC.
