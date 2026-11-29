# Demi-Fab : la moitié avant, agrandissable plus tard

Pour un garage où la Fab complète ne tient pas. On ne monte que la moitié avant de la machine. Le jour où la place le permet, on ajoute la moitié arrière sans rien démonter.

![Demi-Fab vue de dessus](img/demi-fab.png)

| | Demi-Fab | Fab complète |
|---|---|---|
| Au sol, hors tout | **≈ 1,8 × 1,6 m** | ≈ 1,8 × 3,15 m |
| Zone de travail | ≈ 1330 × **1170** mm | 1330 × 2700 mm |
| Prix TTC estimé | **≈ 5 810 €** | ≈ 7 205 € |
| Agrandissement, plus tard | ≈ 1 620 € | — |

Construire en deux fois coûte donc environ **225 € de plus** que tout faire d'un coup (5 810 + 1 620 = 7 430 €). L'écart vient d'un second envoi de profilés, du port des barres de 2 m et de deux bouts de crémaillère provisoires.

Prévoir environ 60 cm libres autour de la machine pour charger une plaque et tourner autour, soit un espace d'environ 2,4 × 2,2 m.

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
| Profilés | voir la fiche de coupe plus bas | à peu près la moitié du châssis | 430 € |
| Cornières, écrous, vis, rondelles | — | sans ceux de la moitié arrière | 128 € |
| Martyr et inserts | 2 panneaux, 50 inserts | 1 panneau coupé en deux, 25 inserts | 67 € |
| Chaîne porte-câbles | 4 sachets | 3 sachets | 20 € |
| Pieds réglables | 2 lots de 4 | 1 lot de 4 | 7 € |

Les quantités de la moitié arrière ont été comptées pièce par pièce dans le modèle 3D.

## Ce qu'on achète dès maintenant, pour pouvoir agrandir

Ces pièces sont achetées comme pour la Fab complète, même si une partie attend dans un placard :

1. **Les 4 rails Y** (et les 2 rails X), en une seule commande Sorotec. Les deux rails d'un même côté doivent être appairés pour s'abouter sans marche : deux rails commandés plus tard ne le seront pas. 2 rails attendent l'agrandissement (147 €).
2. **Les 14 goussets et les 6 plaques de pied**, découpés avec le reste de l'acier. Le dossier de découpe laser ne change pas ([devis-decoupe.md](devis-decoupe.md)). 6 goussets et 2 plaques attendent ; les faire découper seuls plus tard coûterait plus cher en frais fixes et en port.
3. **Les câbles moteur et capteurs à la longueur de la Fab complète** : le surplus reste enroulé dans le boîtier.
4. **Les 2 profilés 30×120 taraudés aux deux bouts**, et non à un seul : voir plus bas.

## Fiche de coupe des profilés (demi-Fab)

À envoyer à la place de celle de [profiles-coupe.md](profiles-coupe.md), avec les mêmes consignes (coupe en série, d'équerre, ébavurée ; taraudage M6 sur au moins 15 mm).

| Réf. | Section | Longueur | Qté | Taraudage en bout | Rôle |
|---|---|---:|---:|---|---|
| M00058 | 30×120 | 1530 mm | **2** | 4 × M6, **les deux bouts** | Longerons hauts de l'axe Y |
| M00061 | 60×60 | 1530 mm | 2 | 4 × M6, les deux bouts | Poutres du portique (inchangé) |
| M00060 | 60×60 | 1410 mm | **4** | aucun | 3 traverses de table, 1 traverse basse à la jonction |
| M00059 | 30×60 | 1410 mm | **6** | aucun | 2 longerons bas, 2 traverses basses (boîtier), 2 traverses de table |
| M00930 | 30×60 | 600 mm | **4** | 2 × M6, les deux bouts | Pieds avant et milieu |
| M00055 | 30×30 | 240 mm | 2 | 1 × M6, les deux bouts | Supports de rail de l'axe Z (inchangé) |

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

**Le bout provisoire de 0,5 m** doit avoir la même denture que la Dold : module 2, denture droite, section 24 × 24 mm, ligne primitive à 22 mm de la face d'appui. Il se visse sur des écrous coulissants, donc les trous peuvent être repercés. Il est compté à 35 € pièce chez AliExpress, sans prix relevé.

**Le compromis :** un bout chinois est moins précis qu'une crémaillère Q6. Les 50 derniers centimètres de course seront un peu moins réguliers tant que la machine n'est pas agrandie. Pour l'éviter, on peut prendre une deuxième crémaillère Dold de 1 m par côté et la faire recouper à 503 mm par un atelier (la pièce est trempée). Elle reviendrait à environ 300 € pièce, au lieu de 35 €, et serait aussi retirée à l'agrandissement.

## Montage : ce qui diffère

On suit le guide officiel et [notes-de-montage.md](notes-de-montage.md), pour la moitié avant seulement :

- **Châssis (chapitre 1) :** 4 pieds, 2 longerons bas, les 2 traverses basses avant et la traverse basse 60×60 à la jonction, puis 3 traverses de table 60×60 et 2 traverses 30×60. 8 goussets : 4 dans le sens de la longueur (pieds avant et pieds du milieu, côté avant), et 4 en travers (contre chaque pied).
- **Supports de capteurs arrière :** au bout côté jonction des 30×120, avec 4 vis M6×20, comme à l'avant. Le capteur Y1+ s'y monte.
- **Chaîne porte-câbles Y :** environ 1,1 m au lieu de 1,9. Son point fixe va au milieu de la course, et environ 0,8 m de chemin de câbles suffit. Longueurs à ajuster au montage.
- **Mise à niveau :** par les 4 pieds.

## Réglages PlanetCNC

Tout est comme dans [reglages-planetcnc.md](reglages-planetcnc.md), sauf la **course logicielle de Y : environ 5 à 1170 mm au lieu de 5 à 2700**. Au premier essai, avancer doucement le portique vers l'arrière, noter la position à 10 mm de la butée, et prendre cette valeur.

## Les plaques de 2,5 m

La zone de travail fait environ 1330 × 1170 mm. Une plaque de 2500 × 1220 se coupe en deux avant l'usinage. Pour une pièce plus longue que 1170 mm, on la travaille en deux fois en la décalant à la main : Vectric et Carveco savent découper un projet en tuiles et ajouter des repères pour recaler la plaque.

## L'agrandissement, le jour venu

**À acheter (≈ 1 620 €) :**

- profilés : 2 × 30×120 de 1530 (taraudés à un seul bout, comme dans la Fab complète), 5 × 30×60 de 1410, 2 × 60×60 de 1410, 2 pieds de 600 ;
- 2 barres Gambini de 2 m chez DamenCNC, avec leur port (≈ 810 €) ;
- 12 cornières de 30, 18 cornières de 60, environ 170 écrous coulissants, des vis et des rondelles M6 ;
- 1 lot de pieds réglables, 1 sachet de chaîne porte-câbles, 1,5 m de chemin de câbles ;
- 1 panneau de MDF et 25 inserts pour le martyr.

Déjà achetés et rangés : 2 rails, 6 goussets, 2 plaques de pied.

**À faire :**

1. Démonter les supports de capteurs de la jonction et les bouts de crémaillère provisoires.
2. Monter la moitié arrière du châssis, comme au chapitre 1 du guide.
3. Abouter les rails et poser les barres de 2 m, en alignant la jonction avec la jauge de raccord (M00832). C'est le point le plus délicat : prendre son temps.
4. Remonter les supports de capteurs au bout arrière, rallonger la chaîne Y et déplacer son point fixe à la jonction, comme dans le guide.
5. Refaire la mise à niveau par le pied du milieu, puis passer la course Y à 2700 mm dans PlanetCNC.
