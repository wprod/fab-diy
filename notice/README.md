# Notice de montage et d'achat de la demi-Fab

Cette notice couvre la machine du premier achat à la première découpe, **section par section, dans l'ordre du montage**.
Elle commence par le chariot : c'est le plus petit ensemble qui met en jeu la découpe de l'acier, le guidage, une vis à billes, un moteur et l'électronique.

Chaque section donne :

1. **ce qu'elle prouve** une fois montée ;
2. **ce qu'il faut acheter, où, et à quel prix** (tableau tiré de la liste d'achat, liens compris) ;
3. **les documents à joindre aux commandes** : DXF, fiche de coupe, fichiers d'impression. Ils sont copiés dans le dossier `documents/` de la section ;
4. **le montage**, étape par étape, avec ce qui diffère du [guide officiel Mekanika](https://support.mekanika.io/products/fab-cnc/assembly-guide) ;
5. **les contrôles** à passer avant la section suivante.

**État :** rien de tout cela n'a encore été acheté ni monté. Les quantités, les cotes et les fichiers ont été recoupés entre le guide officiel, le modèle 3D et la liste d'achat (voir [Ce qui a été vérifié](#ce-qui-a-été-vérifié)). Les prix marqués « estimé » n'ont pas été lus sur une fiche produit.

## Sommaire

<!-- synthese -->
| Section | Achats TTC, hors port |
|---|---:|
| [1. Le chariot et l'axe Z](#1-le-chariot-et-laxe-z) | 501,95 € |
| [1b. Essai du chariot au banc (facultatif)](#1b-essai-du-chariot-au-banc-facultatif) | 241,92 € |
| [2. Le portique (axe X)](#2-le-portique-axe-x) | 867,62 € |
| [3. Le châssis sur roulettes](#3-le-châssis-sur-roulettes) | 1 315,81 € |
| [4. Le portique sur le châssis et l'axe Y](#4-le-portique-sur-le-châssis-et-laxe-y) | 1 612,45 € |
| [5. Le boîtier de commande](#5-le-boîtier-de-commande) | 885,06 € |
| [6. Les câbles et les chaînes](#6-les-câbles-et-les-chaînes) | 440,43 € |
| [7. La mise en route et le martyr](#7-la-mise-en-route-et-le-martyr) | 119,79 € |
| Frais de port, toutes commandes | 478,20 € |
| **Total de la demi-Fab** | **6 463,23 €** |
<!-- /synthese -->

Les sachets de visserie sont comptés dans la première section qui s'en sert : la section 1 paraît donc plus chère qu'un chariot seul, et les suivantes moins.

Contenu du dossier :

| Dossier | Contenu |
|---|---|
| `0-commandes-completes/` | le dossier de découpe laser complet (zip, liste, message type) et la fiche de coupe de tous les profilés, pour commander en une fois |
| `1-chariot/` à `7-mise-en-route/` | `achats.csv` (la liste d'achat de la section) et `documents/` (les fichiers à joindre aux commandes) |

Les tableaux d'achat et les dossiers `documents/` sont produits par `.venv/bin/python scripts/make_notice.py` à partir de la liste d'achat de la demi-Fab. Ne pas les modifier à la main : corriger le chiffrage (`bom/chiffrage/`) puis relancer le script.

## Acheter section par section : ce que ça coûte

La liste d'achat d'origine est groupée **par fournisseur** : chacun est commandé une seule fois, donc un seul port. Acheter section par section coupe certaines commandes en deux, et chaque morceau paie son port.

<!-- ports -->
| Fournisseur | Port de la commande complète | | Première section concernée | Achats chez lui |
|---|---:|---|---|---:|
| Mekanika (pièce d'origine) | 91,20 € | lu | 2 | 1 014,17 € |
| Dold Mechatronik (aluprofile-express.de) | 89,16 € | estimé | 1 | 1 034,53 € |
| Dold Mechatronik | 58,41 € | estimé | 1 | 103,49 € |
| StepperOnline (entrepôt DE) | 52,00 € | estimé | 1 | 399,35 € |
| Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire | 44,63 € | estimé | 1 | 541,31 € |
| Sorotec | 30,40 € | lu | 1 | 866,67 € |
| AliExpress (vendeur entrepôt UE si dispo) | 19,83 € | estimé | 1 | 23,80 € |
| Ampul (ampul.eu) | 15,00 € | estimé | 5 | 320,50 € |
| PlanetCNC (planet-cnc.com) | 14,88 € | estimé | 1b | 225,60 € |
| Z24.de | 12,10 € | estimé | 4 | 88,03 € |
| AliExpress | 9,92 € | estimé | 1 | 178,21 € |
| JLCPCB | 7,93 € | estimé | 5 | 2,28 € |
| Bits and Parts (bitsandparts.nl) | 7,88 € | estimé | 4 | 11,31 € |
| TME (tme.eu/fr, Pologne, UE) | 7,08 € | lu | 1 | 125,34 € |
| Audiophonics (Bordeaux) | 6,90 € | estimé | 1b | 39,90 € |
| Reichelt (reichelt.com/be) | 6,89 € | estimé | 1b | 242,11 € |
| Amazon.fr (optionnel, décoratif) | 3,99 € | estimé | 6 | 7,00 € |
<!-- /ports -->

Ce qu'il faut en retenir :

- **Sans surcoût quand on les coupe :** Motedis (port gratuit au-delà de 27,77 €), AliExpress (port par vendeur de toute façon), les achats en magasin.
- **Peu de surcoût :** TME (7,08 € par commande) et Sorotec (barème lu : de 8,97 à 30,15 € selon le poids ; un petit colis coûte une dizaine d'euros).
- **Surcoût inconnu, à lire au panier :** les deux boutiques Dold (leurs ports chiffrés, 58 € et 89 €, sont ceux des gros colis de crémaillères et de profilés), StepperOnline (≈ 52 € pour les 4 kits ensemble : 47,58 € lus au panier pour les 3 kits NEMA 34, le reste estimé) et le découpeur laser, qui facture en plus une mise en route par commande.
- **À ne jamais couper :** la commande de profilés (colis de 53 kg) et, sauf pour le lot pilote du chariot, l'acier découpé.

**Mon conseil :** faire le chariot en lot pilote (section 1), puis commander tout le reste par fournisseur, comme dans [`bom/variantes/demi-fab/commandes/`](../bom/variantes/demi-fab/commandes/README.md). Le pilote coûte quelques ports en plus, de l'ordre de 50 à 100 € au total (estimation, deux barèmes n'ont pas pu être lus). En échange, il valide le découpeur, le guidage et toute la chaîne électronique avant d'engager les 5 000 € restants.

**À lancer en même temps que la section 1, parce que les délais sont longs :**

- la commande du **pignon-poulie** d'origine chez Mekanika (devis S34566 reçu le 15 décembre ; il comprend aussi les crémaillères, la vis à billes X et les petites pièces du pignon) et celle des 2 poulies moteur chez Z24.de, livrées avec alésage de 14 mm et rainure de clavette : plus aucun usinage à faire faire ([fiche du pignon-poulie](../docs/pignon-poulie.md)) ;
- le devis de découpe laser du **lot complet**, pour connaître le vrai prix de l'acier (≈ 590 € estimés) ;
- la confirmation écrite de Sorotec sur les rails de 1500 mm aboutables (point 12 de [budget.md](../docs/budget.md)) ;
- la commande du **support Ø65 de la Makita** : ses cotes décident de deux perçages de la section 1, il faut l'avoir en main avant de monter le chariot.

## 0. Avant de commencer

### Outillage

| Pour | Outils |
|---|---|
| Visser | clés Allen de 2 ; 2,5 ; 3 ; 4 et 5 mm (de bonne qualité : il y a plusieurs centaines de vis) ; clés plates de 7, 8, 10, 13, 14 et deux de 17 ; une clé dynamométrique pour l'écrou M10 du pignon (10 N·m) |
| Mesurer | pied à coulisse de 150 mm avec jauge de profondeur, équerre, réglet, mètre, niveau |
| Reprendre l'acier | taraud M6 et tourne-à-gauche, forets (dont 5 mm), fraise à 90°, lime, scie à métaux (tiges filetées M6 et M8), perceuse à colonne de préférence |
| Entretenir | pompe à graisse pour les graisseurs des patins |
| Câbler | multimètre, fer à souder, pince à dénuder, pince à sertir pour cosses isolées et embouts, foret étagé et scie cloche pour le boîtier |
| Fabriquer | une imprimante 3D (gabarit, 18 clips) ; une scie pour les cales en MDF |

Hors liste d'achat, pour se servir de la machine : un écran HDMI, un clavier et une souris pour le Raspberry Pi, des fraises à queue de 6 ou 8 mm dont une fraise à surfacer, des brides, une aspiration, des lunettes, un casque et un masque.

### Règles qui valent pour toutes les sections

- **Patins des rails :** ne jamais retirer la cale en plastique à la main. On pousse le patin sur le rail, et le rail chasse la cale. Sans elle, les billes tombent.
- **Vis à billes :** l'écrou ne doit jamais sortir de la vis. Il ne se remonte pas.
- **Vis M5 dans les patins HGH20CA :** le taraudage est peu profond. M5×14 à travers une plaque de 8 mm, M5×16 à travers une plaque de 10 mm, jamais plus long.
- **Serrage en deux temps :** on approche tout, on fait glisser l'axe d'un bout à l'autre, puis on serre quand le chariot est au plus près du palier concerné. C'est ce qui fait la précision de la machine.
- **Acier brut :** les pièces découpées rouillent. Les dégraisser et les peindre, ou les huiler, avant de les monter. Laisser nues les faces d'appui des rails et des patins.
- **Secteur 230 V :** le boîtier de commande se câble hors tension, et la partie puissance se fait relire par quelqu'un qui en a l'habitude.

### À chaque réception

- **Plaques d'acier :** les poser sur leur DXF imprimé à l'échelle 1, ou mesurer deux entraxes au pied à coulisse. Vérifier qu'une vis passe dans chaque trou.
- **Profilés :** les pièces d'une même longueur doivent être identiques entre elles ; vérifier les taraudages M6 en bout.
- **Rails et patins :** chaque patin glisse sur son rail sans point dur.
- **Vis à billes :** la longueur hors tout, le diamètre et la longueur des deux bouts usinés, et le sens de l'écrou : sa bride est du côté du bout long (voir section 1).
- **Capteurs de fin de course :** leur face dépasse de **30 mm** de la tôle qui les porte, sur les trois axes (étapes 1.13 et 4.8).

### Les commandes complètes

Le dossier [`0-commandes-completes/`](0-commandes-completes/) contient ce qu'il faut pour commander **toute** la machine d'un coup, après le pilote :

| Fichier | Pour qui |
|---|---|
| `fab-diy-decoupe-laser.zip` et `liste-decoupe.csv` | le découpeur laser : 44 pièces en 16 références, rangées par épaisseur |
| `message-devis-decoupe.md` | le message à envoyer avec le zip |
| `fiche-de-coupe-profiles.csv` | Dold (aluprofile-express.de) : les 6 lignes de profilés de la demi-Fab |

Les listes par fournisseur sont dans [`bom/variantes/demi-fab/commandes/`](../bom/variantes/demi-fab/commandes/README.md).

## 1. Le chariot et l'axe Z

Le chariot est l'ensemble qui porte la broche : une plaque d'acier, deux profilés 30×30 portant chacun un rail, la vis à billes de l'axe Z et son moteur, la plaque mobile et la plaque de broche. Il se monte et s'essaie sur un établi, sans le reste de la machine.

**Ce que cette section prouve :**

- le découpeur laser tient les cotes, perce correctement les petits trous et taraude proprement ;
- les rails, les patins et les paliers Sorotec tombent en face des trous des plaques ;
- la vis à billes achetée sur AliExpress a les bons bouts usinés ;
- le support de la Makita se monte sur la plaque de broche ;
- avec la section 1 bis : le moteur en boucle fermée, son driver, la carte PlanetCNC, le Raspberry Pi 5 et un capteur fonctionnent ensemble.

**Ce qu'elle ne prouve pas :** le pignon-poulie et l'entraînement par crémaillère (le point le plus risqué), les poulies moteur clavetées, l'équerrage du châssis, la vis à billes de 1500 mm, les moteurs NEMA 34 sous 72 V.

### À acheter

<!-- achats:1-chariot -->
**Sorotec (Blue Line)** : 119,38 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Palier libre à bride FF12 Blue Line (roulement 6000ZZ)](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/ball-screw-spindle/sorotec-blue-line/) | 1 | 12,00 € | 6 en tout : 1 en bas de la vis Z (section 1), 1 pour la vis X (section 2), 4 pour les deux blocs pignon (section 4) |
| [Palier fixe à bride FK12 Blue Line](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/ball-screw-spindle/sorotec-blue-line/) | 1 | 25,11 € | 2 en tout : 1 en haut de la vis Z (section 1), 1 pour la vis X (section 2) |
| [HGH20CA slide block short Blue Line](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/profile-rail-guides/sorotec-blue-line-936/) | 2 | 52,22 € | 6 en tout : 2 pour l'axe Z (section 1), 4 sous le portique pour l'axe Y (section 4) |
| [Rail HGR20 Blue Line 300 mm (réf. ZFS.NTS.HGR20.03)](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/profile-rail-guides/sorotec-blue-line-936/linear-guideways/hgr-20/) | 2 | 30,05 € | 2 rails de 300 mm, 5 trous |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 75,79 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 8 mm : Nut_Offset_bracket_v2_t8mm_x2.dxf](https://www.laserboost.com) | 2 | 7,46 € (estimé) | 2 pièces découpées ensemble : 1 ici (écrou de la vis Z), 1 pour le portique (écrou de la vis X) |
| [Pièce acier S235 découpée laser 8 mm : Fab_XL_X_Bearing_blocks_nuts_v10_t8mm_x1.dxf](https://www.laserboost.com) | 1 | 20,67 € (estimé) | plaque du chariot X : porte les 2 profilés de l'axe Z et, plus tard, les 4 patins de l'axe X |
| [Pièce acier S235 découpée laser 8 mm : Fab_XL_Z_plate_v4_t8mm_x1.dxf](https://www.laserboost.com) | 1 | 16,53 € (estimé) | plaque mobile de l'axe Z ; 8 trous à tarauder M6 |
| [Pièce acier S235 découpée laser 8 mm : Fab_XL_X_Bearing_Z_v1_t8mm_x1.dxf](https://www.laserboost.com) | 1 | 6,86 € (estimé) | plaque du bas : palier libre FF12 |
| [Pièce acier S235 découpée laser 8 mm : Fab_XL_X_Motor_Z_v1_t8mm_x1.dxf](https://www.laserboost.com) | 1 | 9,05 € (estimé) | plaque du haut : moteur Z, palier fixe FK12, capteur Z+ |
| [Pièce acier S235 découpée laser 3 mm : Bearing_Support_Offset_Plate_v7_t3mm_x2.dxf](https://www.laserboost.com) | 2 | 5,30 € (estimé) | 2 pièces découpées ensemble : 1 ici (palier du bas), 1 pour le portique |
| Plaque acier 8 mm 118x110, 16 trous : Spindle_plate_t8mm_x1.dxf | 1 | 9,92 € (estimé) | plaque d'interface de la broche ; elle se visse sur la plaque Z, les trous du support de la Makita s'y percent à la main |

**StepperOnline (entrepôt DE)** : 70,57 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Kit boucle fermée 1-CL57T-S30A-V41 : NEMA 23 3,0 N·m 23HS45-4204D-E1000 + driver CL57T V4.1](https://www.omc-stepperonline.com/fr/kit-cnc-3-0nm-424-83oz-in-pas-a-pas-en-boucle-fermee-ts-serie-1axe-nema-23-moteur-et-pilote-1-cl57t-s30a-v41) | 1 | 70,57 € | moteur Z et son driver CL57T (48 V au plus) |

**TME (tme.eu/fr, Pologne, UE)** : 66,60 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Bossard B4X20/BN272 (réf. 1000233) : DIN 912 M4x20, acier 8.8 noirci, multiple de 100](https://www.tme.eu/fr/details/b4x20_bn272/boulons/bossard/) | 1 | 5,20 € | 4 ici (palier FF12 du bas) |
| [RECA 00824 55 000 200 : ISO 4762 M4x55, acier 8.8 noir (sans revêtement), multiple de 200](https://www.tme.eu/fr/details/m4x55_4762_8bl/boulons/reca/00824-55-000-200/) | 1 | 26,00 € (estimé) | 4 ici (palier FK12), 4 en section 2 ; vendue seulement par 200 |
| [Bossard B5X16/BN272 (réf. 1000381) : DIN 912 M5x16, acier 8.8 noirci, multiple de 100](https://www.tme.eu/fr/details/b5x16_bn272/boulons/bossard/1000381/) | 2 | 9,40 € | 10 ici (rails Z) ; 2 sachets pour toute la machine (environ 130 vis) |
| [Bossard B6X16/BN7 (réf. 1007564) : DIN 912 M6x16, acier 12.9 noirci, multiple de 100](https://www.tme.eu/fr/details/b6x16_bn7/boulons/bossard/1007564/) | 3 | 18,60 € | 6 ici, plus 8 pour la plaque de broche ; 3 sachets pour toute la machine (châssis surtout) |
| [Bossard B6X20/BN7 (réf. 1007580) : DIN 912 M6x20, acier 12.9 noirci, multiple de 100](https://www.tme.eu/fr/details/b6x20_bn7/boulons/bossard/) | 1 | 7,40 € | 4 ici ; le reste en sections 2 et 4 |

**Motedis (motedis.fr)** : 56,56 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle DIN 9021 M4, acier zingué (réf. DIN9021-ZN-M4), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M4) | 3 | 0,81 € | 4 ici ; sert aussi aux sections 2 et 6 |
| [Rondelle DIN 9021 M6, acier zingué (réf. DIN9021-ZN-M6), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M6) | 1 | 0,40 € | 17 lots en tout : 8 rondelles sous les vis de la plaque de broche (section 1), 8 au portique (section 2), le reste au châssis et aux câbles |
| [Vis DIN 912 M5x14 8.8 zinguée (réf. DIN912-vz-M5x14), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x14) | 1 | 6,67 € | 8 ici (patins de l'axe Z) ; ne pas prendre plus long : le taraudage des patins est peu profond |
| [Vis DIN 912 M5x20 8.8 zinguée (réf. DIN912-vz-M5x20), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x20) | 1 | 9,33 € | 6 ici (logement d'écrou de la vis Z), 6 en section 2 (vis X). Le texte du guide dit M5×16 ; le modèle 3D et la nomenclature Mekanika disent M5×20 |
| [Vis DIN 912 M5x25 8.8 zinguée (réf. DIN912-vz-M5x25), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x25) | 1 | 6,67 € | 4 ici (écrou de la vis Z), 4 en section 2 |
| [Vis DIN 912 M5x40 8.8 zinguée (réf. DIN912-vz-M5x40), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x40) | 1 | 9,33 € | 4 ici (moteur Z) |
| [Écrou frein nylon DIN 985 M4, classe 8 zingué (réf. DIN985-ZN-M4), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-985-M6-M8-and-M12/DIN-985-x-M4) | 3 | 0,81 € | 8 ici ; le reste en sections 2 et 4 |
| [Écrou frein nylon DIN 985 M5, classe 8 zingué (réf. DIN985-ZN-M5), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-985-M6-M8-and-M12/DIN-985-x-M5) | 3 | 0,81 € | 4 ici ; le reste en sections 2, 4 et 6 (3 lots : 20 écrous nécessaires) |
| [Écrou frein nylon DIN 985 M6, classe 8 zingué (réf. DIN985-ZN-M6), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-985-M6-M8-and-M12/DIN-985-x-M6) | 3 | 1,20 € | 4 ici (tiges filetées des entretoises de 90 mm) ; le reste en sections 2 et 4 |
| [Douille de distance pour vis M5, L 20 mm (pas de 19 mm), acier zingué, Ø 5,4 / 7 (réf. 5334), lot de 10](https://www.motedis.fr/fr/Douille-de-distance-pour-vis-M5-avec-L-20-mm) | 1 | 2,93 € (estimé) | 4 ici (moteur Z), 4 en section 2 (palier libre de la vis X) ; 20 mm au lieu de 19 |
| [Douille de distance pour vis M5, L 30 mm, acier zingué, Ø int. 5,4 / ext. 7 (réf. 5343), lot de 10](https://www.motedis.fr/fr/Douille-de-distance-pour-vis-M5-avec-L-30-mm) | 2 | 3,20 € | 4 ici (palier FK12), 8 en section 2 |
| [2 entretoises de 90 mm : une douille lisse M6×40 et une M6×50 (Motedis DIN N0370, lots de 20) enfilées sur une tige filetée M6](https://www.motedis.fr/fr/Douille-decartement-DIN-N0370-M6x40) | 1 | 14,40 € (estimé) | 2 entretoises de 90 mm : une douille de 40 et une de 50, enfilées sur une tige filetée M6 de 115 mm |

**AliExpress (vendeur entrepôt UE si dispo)** : 23,80 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Vis à billes roulée C7 SFU1605, longueur 350 mm sur mesure, extrémités usinées standard BK/FK12, avec écrou](https://fr.aliexpress.com/item/1005012349041890.html) | 1 | 23,80 € (estimé) | vis à billes de 350 mm, écrou monté ; ne jamais sortir l'écrou de la vis |

**AliExpress** : 23,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Capteur inductif LJ12A3-4-Z/AY M12 PNP NF 6–36 V, portée 4 mm (lot de 10)](https://fr.aliexpress.com/item/1005002932053626.html) | 1 | 23,00 € (estimé) | lot de capteurs : 1 ici (Z+), 5 autres en section 4 ; 4 de rechange |

**Dold Mechatronik (aluprofile-express.de)** : 22,23 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Aluminiumprofil 30x30L I-Typ Nut 6, Zuschnitt 340 mm + 1x M6 Gewinde des deux côtés (art. 63009-Z)](https://www.aluprofile-express.de/Aluminiumprofil-30x30L-I-Typ-Nut-6-leicht-094kg-m-Zuschnitt-50-6000mm) | 2 | 14,97 € (estimé) | 2 profilés 30×30 de 340 mm, un taraudage M6 à chaque bout |
| [Nutenstein mit Steg I-Typ Nut 6 M5, einschwenkbar, Federkugel (art. 62361-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M5) | 14 | 4,23 € | 118 en tout ; répartition indicative : 14 au chariot (10 nécessaires), 50 au portique, 46 au châssis, 8 au boîtier |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 10 | 3,03 € | 232 en tout ; répartition indicative : 10 au chariot (6 nécessaires), 18 au portique, 176 au châssis, 24 aux crémaillères, 4 aux câbles |

**Dold Mechatronik** : 20,91 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Wellenkupplung XB flexibel D25L30 8,00 / 10,00 mm (à mâchoires, 5 Nm)](https://www.dold-mechatronik.de/Shaft-coupling-XB-flexible-D25L30-8.00-10.00mm) | 1 | 10,86 € | accouplement 8 mm (moteur) / 10 mm (vis) |
| [16H Gehäuse Kugelumlaufmutter (DSG16H)](https://www.dold-mechatronik.de/16H-screw-nut-housing) | 1 | 10,05 € | 2 en tout : 1 pour la vis Z (section 1), 1 pour la vis X (section 2) |

**AliExpress / Amazon** : 19,83 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Support de fraiseuse alu Ø65 mm à serrage, 85 mm de large au plus si possible | 1 | 19,83 € (estimé) | collier Ø65 de la Makita ; à commander en premier : ses cotes décident des perçages de la plaque de broche |

**Achat local (quincaillerie)** : 3,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Tige filetée acier zingué M6 × 1 m et M8 × 1 m | 1 | 3,00 € (estimé) | la tige M6 donne les 2 tiges de 115 mm des entretoises de 90 mm (section 1) ; la tige M8, les 6 goujons de 50 mm des butées (section 4) |

**Impression 3D maison (filament PETG)** : 0,28 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Gabarit de montage 60x60x3 mm imprimé en PETG, à la place du PMMA découpé laser (cad/impression-3d/gabarit-de-montage-3mm_x1.stl)](https://www.3djake.fr/prusa/prusament-petg-shimmering-violet-nfc) | 1 | 0,28 € (estimé) | gabarit de 60 × 60 × 3 mm, à imprimer |

**Total de la section, hors port : 501,95 €**
<!-- /achats:1-chariot -->

Les sachets de vis de ce tableau servent à toute la machine. Pour le chariot seul, il faut : 10 vis M5×16, 6 M5×20, 8 M5×14, 4 M5×25, 4 M5×40, 14 M6×16 (6 pour la plaque du chariot, 8 pour la plaque de broche), 4 M6×20, 4 M4×55, 4 M4×20, 8 écrous frein M4, 4 écrous frein M5, 4 écrous frein M6, 4 rondelles M4, 8 rondelles larges M6, 10 écrous coulissants M5 et 6 M6 (le tableau en compte 4 de plus de chaque, en rechange), et les vis du support de la Makita, à choisir support en main (étape 1.12).

### Comment commander ce lot pilote

| Fournisseur | Conseil pour le pilote |
|---|---|
| Découpe laser | Demander deux prix : le lot complet, et les 9 pièces du chariot seules (`1-chariot/documents/`). Commander d'abord les 9 pièces : c'est le test du découpeur. Coût : un envoi et une mise en route en plus. |
| Sorotec | Seulement les pièces du tableau. Le reste (≈ 750 €) suivra en section 2 ; le surcoût est d'une dizaine d'euros de port. |
| TME | **Toute** la commande TME d'un coup ([liste](../bom/variantes/demi-fab/commandes/tme-tme-eu-fr-pologne-ue.csv)) : les sachets servent à toute la machine, et on ne paie le port qu'une fois. |
| Motedis | Les lignes du tableau suffisent (port gratuit au-delà de 27,77 €). On peut aussi prendre toute la visserie Motedis maintenant. |
| StepperOnline | Le kit NEMA 23 seul, ou les 4 kits d'un coup (un seul port, 52 € lus pour les 4). Il ne restait que **2 kits NEMA 23** à l'entrepôt allemand le 12 décembre 2026 : ne pas attendre. |
| AliExpress | **Le support Ø65 d'abord,** puis la vis à billes de 350 mm et le lot de capteurs. À faire confirmer par écrit au vendeur de la vis : SFU1605, 350 mm hors tout, écrou monté avec sa bride du côté du bout long ; bout long (palier fixe FK12) : Ø12 sur 25 mm, filetage M12×1 sur 14 mm, Ø10 sur 15 mm ; bout court (palier libre FF12) : Ø10 sur 11 mm. |
| Quincaillerie | Une tige filetée M6 de 1 m (et la M8 des butées de la section 4, tant qu'on y est). |
| Dold (les deux boutiques) | 2 profilés 30×30, 24 écrous coulissants, 1 logement d'écrou et 1 accouplement : 43 € en tout. **Lire le port au panier.** S'il est élevé, deux issues : avancer ici toute la commande Dold Mechatronik sauf les crémaillères, ou acheter le logement d'écrou et l'accouplement chez le vendeur de la vis à billes. Je n'ai pas pu lire leur barème pour un petit colis. |

### Documents à joindre

Dans [`1-chariot/documents/`](1-chariot/documents/) :

| Fichier | À qui l'envoyer | Remarque |
|---|---|---|
| 7 fichiers `.dxf` | découpeur laser | échelle 1, en millimètres ; l'épaisseur et la quantité sont dans le nom du fichier (`t8mm_x1`) |
| `liste-decoupe.csv` | découpeur laser | 9 pièces : 7 en 8 mm, 2 en 3 mm ; seule la plaque Z a des taraudages (8 × M6) |
| `apercu-des-plaques.png` | pour soi | pour reconnaître les plaques à la réception |
| `fiche-de-coupe-profiles.csv` | Dold (aluprofile-express.de) | 2 × 30×30 de 340 mm, un taraudage M6 à chaque bout |
| `gabarit-de-montage-3mm_x1.stl` | imprimante 3D | le gabarit de 60 × 60 × 3 mm du guide (`FAB_Mounting_Gauge.dxf` : le même, pour le faire découper en PMMA). Sa languette de 24 mm de large donne le débord de la plaque du chariot de chaque côté des profilés. Son encoche de 20 × 30 mm règle le dépassement des capteurs (30 mm), et ses deux doigts règlent les butées : 26 mm pour Y, 31 mm pour X (étapes 1.13 et 4.8) |

![Les plaques du chariot](1-chariot/documents/apercu-des-plaques.png)

Le message type pour le découpeur est dans [`0-commandes-completes/message-devis-decoupe.md`](0-commandes-completes/message-devis-decoupe.md). Pour le pilote seul, l'adapter ainsi : « 9 pièces en 7 références : 7 pièces en 8 mm, 2 en 3 mm » ; retirer les phrases sur les tôles pliées, les écrous à sertir et les fraisures ; il reste 8 trous à tarauder M6, sur la plaque Z.

### À faire soi-même avant le montage

- **Imprimer le gabarit** de 60 × 60 × 3 mm.
- **Couper une cale de 70 mm** (chute de MDF ou de contreplaqué, bords bien parallèles) : c'est l'écart entre les deux profilés 30×30. Le guide fournit pour cela une jauge noire en MDF.
- **Tarauder en M6 les 8 trous de Ø5,04 de la plaque Z,** si le découpeur ne l'a pas fait.
- **Couper 2 tiges filetées M6 de 115 mm** pour les entretoises de 90 mm (étape 1.3), et ébavurer les bouts à la lime.
- **Percer la plaque de broche pour le support de la Makita,** support en main : voir l'étape 1.12. La plaque n'a pas d'alésage central ; ses 8 trous de Ø9 logent des têtes de vis et ne servent pas à fixer le support.
- **Peindre ou huiler** les plaques.

### Contrôles à la réception

| Pièce | Ce qu'on doit trouver |
|---|---|
| Plaque du chariot (178 × 240 mm) | 26 trous de Ø6,5 et 4 de Ø5,5 |
| Plaque du moteur Z (160 × 73 mm) | un trou central de Ø30,5, 4 trous de Ø4,5 (palier FK12), 4 de Ø5,5 (moteur), 2 de Ø6,5 à 100 mm l'un de l'autre, 2 encoches en demi-cercle pour le capteur |
| Plaque du palier bas (130 × 65 mm) | un trou central de Ø34,5, 4 trous de Ø4,5, 2 de Ø6,5 à 100 mm l'un de l'autre |
| Plaque Z (160 × 190 mm) | 8 trous de Ø5 (à tarauder M6), 12 de Ø5,5, 6 de Ø8,5 |
| Plaque de broche (118 × 110 mm) | 8 trous de Ø6,5 et 8 de Ø9 |
| Profilés 30×30 | 340 mm tous les deux, au dixième près entre eux ; une vis M6 se visse à chaque bout |
| Rails | 300 mm, 5 trous |
| Vis à billes | 350 mm hors tout ; le bout long entre dans le palier FK12 et finit en Ø10 pour l'accouplement ; le bout court (Ø10 sur 11 mm) entre dans le palier FF12 ; la bride de l'écrou est du côté du bout long. Un écrou monté à l'envers ne se retourne pas : renvoyer la vis |
| Palier FK12 | son écrou de blocage M12×1 et sa vis sans tête sont dans la boîte |
| Logement d'écrou DSG16H | mesurer la profondeur de ses 6 taraudages M5 : il en faut 10 mm pour des vis M5×20 (étape 1.4) |
| Support Ø65 | sa largeur, son épaisseur, l'entraxe de ses trous, et s'ils sont lisses ou taraudés (étape 1.12) |
| Moteur NEMA 23 | arbre de Ø8 mm, comme l'alésage de l'accouplement |
| Douilles M5 | 20 mm (au lieu de 19) et 30 mm |
| Douilles M6 de 40 et de 50 mm | lisses à l'intérieur : la tige filetée M6 les traverse |

### Montage

Chapitres [2](https://support.mekanika.io/products/fab-cnc/assembly-guide/2-x-axis-carriage) et [5](https://support.mekanika.io/products/fab-cnc/assembly-guide/5-z-axis-and-spindle) du guide officiel, variante **Z350**. Les photos et les animations du guide restent la référence pour l'orientation des pièces.

| Étape | Guide | Ce qu'on monte | Visserie |
|---|---|---|---|
| 1.1 | 2, étape 1 | **Les rails sur les profilés.** 5 écrous coulissants M5 dans la rainure, espacés de 60 mm, puis le rail. Le rail affleure un bout du profilé (ce sera le bas) et s'arrête 40 mm avant l'autre. Enfiler un patin HGH20CA sur chaque rail, graisseur vers le haut. Faire les deux ensembles identiques. | 10 × M5×16, 10 écrous coulissants M5 |
| 1.2 | 2, étape 2 | **La plaque du chariot.** 3 écrous coulissants M6 par profilé, dans la rainure opposée au rail. La plaque se pose dessus, son bord bas à ras du bout des profilés où les rails affleurent. Les profilés sont parallèles, à 70 mm l'un de l'autre (cale), et la plaque est centrée : elle dépasse de 24 mm de chaque côté (languette du gabarit). | 6 × M6×16, 6 écrous coulissants M6 |
| 1.3 | 2, étape 3 | **Les 2 entretoises de 90 mm,** côté opposé aux profilés. Elles vont dans les deux trous isolés du haut de la plaque, à 60 mm l'un de l'autre, 15 mm au-dessus de la rangée haute des trous de patins. **Ce qui change :** le kit a des entretoises taraudées, tenues par une vis M6×12 à chaque bout. Ici, chaque entretoise est une tige filetée M6 de 115 mm qui traverse la plaque, une douille de 40 mm et une de 50 mm. Côté profilés : un écrou frein, **un plat tourné vers le profilé** (l'écrou le touche presque), la tige à ras de l'écrou. Côté libre : la tige dépasse de 15 mm ; un écrou y serrera le support de chaîne en section 6. En attendant, y mettre le second écrou pour tenir les douilles. | 2 tiges M6 de 115 mm, 4 écrous frein M6 |
| 1.4 | 2, étape 4 | **La vis à billes.** Le logement DSG16H sur l'écrou de la vis, la bride de l'écrou posée sur la face plate du logement, côté bout long. Le palier FK12 sur le bout long, bloqué par son écrou de blocage (fourni dans la boîte du palier), puis la vis sans tête de cet écrou. L'accouplement au bout. **Vis :** le texte du guide dit M5×16, le modèle 3D et la nomenclature Mekanika disent M5×20. Prendre les M5×20 (10 mm de filet en prise au lieu de 6), après avoir vérifié qu'elles ne talonnent pas au fond des taraudages. | 6 × M5×20 |
| 1.5 | 2, étape 5 | **La vis sur la plaque du moteur Z.** Face plate du logement d'écrou vers le haut. Ordre de l'empilage, d'après le modèle 3D : la tête de la vis sous le palier, le palier, une rondelle, une douille de 30 mm, la plaque, l'écrou frein au-dessus. **Ne pas serrer.** | 4 × M4×55, 4 douilles M5×30, 4 rondelles M4, 4 écrous frein M4 |
| 1.6 | 2, étape 6 | **Le moteur.** Une douille de 20 mm sous chaque coin (19 mm dans le kit : sans conséquence ici, la vis M5×40 suffit), connecteur orienté comme sur la photo du guide. Serrer le moteur, puis l'accouplement sur l'arbre. | 4 × M5×40, 4 douilles M5×20, 4 écrous frein M5 |
| 1.7 | 2, étape 7 | **La plaque du moteur sur le haut des profilés,** dans leurs taraudages de bout. Le guide ajoute ici un support de chaîne : il ne concerne que la Z600. | 2 × M6×20 |
| 1.8 | 2, étape 8 | **La plaque du palier bas** sous les profilés, sa face arrière alignée avec celle de la plaque du chariot. | 2 × M6×20 |
| 1.9 | 2, étape 9 | **Le palier libre.** La cale de 3 mm d'abord, puis le palier FF12 emmanché sur le bout de la vis. Les circlips fournis avec le palier ne servent pas. | 4 × M4×20, 4 écrous frein M4 |
| 1.10 | 5, étapes 1 et 2 | **La plaque Z.** L'équerre d'écrou (52 × 40 mm) sur le logement d'écrou, trous vers le haut, puis la plaque Z par-dessus. Ensuite les deux patins. | 4 × M5×25, puis 8 × M5×14 |
| 1.11 | 5, étape 3 | **Le réglage de l'axe.** Plaque Z tout en haut : serrer les 4 vis du palier FK12, puis celles du moteur. Plaque Z tout en bas : serrer les 4 vis du palier FF12. Vérifier l'écrou de blocage. On déplace l'axe en tournant l'accouplement à la main. | — |
| 1.12 | 5, étape 4 | **La plaque de broche et le support de la Makita :** voir le détail sous ce tableau. | 8 × M6×16, 8 rondelles larges M6 ; vis du support |
| 1.13 | 8, étape 4a | **Le capteur Z+ et la course :** voir le détail sous ce tableau. | — |

Ne pas monter maintenant : les 4 patins à bride de l'axe X et l'écrou de la vis X, qui arrivent en section 2.

**Étape 1.12 : la plaque de broche et le support de la Makita.** Le kit Mekanika visse ici une broche à bride ; avec la Makita, tout ce paragraphe est propre à cette machine.

1. **La plaque de broche se visse seule sur la plaque Z,** en haut, par 8 vis M6×16 avec une rondelle large. La rondelle n'est pas un détail : derrière la plaque Z, 4 de ces vis tombent sur le dessus des patins. Une vis de 16 mm arrive juste à ras ; la rondelle lui laisse 1,6 mm de garde. Pas de M6×20 ni de M6×25 ici.
2. **Le support se fixe sur la plaque de broche, et rien ne doit dépasser derrière elle :** elle est plaquée contre la plaque Z. Selon le support reçu :
   - **trous lisses, vis par l'avant :** pointer, percer à Ø5 et tarauder M6 dans la plaque de broche ; vis M6 dont la longueur ne dépasse pas l'épaisseur traversée du support plus 8 mm ;
   - **trous taraudés au dos :** percer la plaque à Ø6,5, fraiser à 90° par l'arrière, et visser par l'arrière avec des vis M6 à tête fraisée (le sachet de M6×20 de la section 3 convient si le taraudage du support fait au moins 12 mm de profondeur).
3. **Où percer :** support centré entre les deux rangées de vis, et **le plus bas possible** : son bord bas au ras du bord bas de la plaque, ou jusqu'à 11 mm plus bas (il déborde alors sur la plaque Z, c'est sans inconvénient). Les trous du support ne doivent tomber ni sur un trou de Ø9, ni sur un trou de Ø6,5. Un support plus large que 85 mm recouvre les têtes des 2 vis M6 du bas : fraiser ces 2 trous et y mettre des vis à tête fraisée M6×16, ou choisir un support plus étroit.
4. **Pourquoi le plus bas possible :** l'axe Z350 est dessiné pour une broche longue. D'après le modèle 3D, Makita enfoncée au maximum dans un collier placé 11 mm sous la plaque, l'écrou de pince s'arrête à environ 17 mm du martyr en bas de course ; à 28 mm si le collier est au ras de la plaque ; à 62 mm s'il est centré en hauteur, et la fraise ne touche plus le martyr. Ces cotes sont calculées sur une silhouette approximative de la Makita : c'est le contrôle ci-dessous qui fait foi.
5. **Contrôle au banc :** plaque Z en bas de course, Makita en place, l'écrou de pince doit descendre au moins 70 mm sous la face inférieure du palier du bas (ce palier sera à 94 mm du martyr). Sinon, descendre le collier, ou prévoir un martyr plus épais.

**Étape 1.13 : le capteur Z+ et la course.** Le capteur est vertical, dans une des deux encoches de la plaque du moteur (celle de gauche sur le modèle 3D), entre ses deux écrous, et regarde vers le bas. **Sa cible n'est pas le haut de la plaque Z, mais son épaulement :** les deux coins du haut de la plaque Z sont entaillés de 30 mm, et c'est le fond de l'entaille qui monte vers le capteur.

1. **Dépassement : 30 mm** entre le dessous de la plaque du moteur et la face du capteur. Le guide renvoie à son gabarit sans écrire la cote : c'est la profondeur de l'encoche du gabarit. Poser les deux doigts du gabarit contre le dessous de la plaque du moteur, capteur dans l'encoche, et descendre le capteur jusqu'au fond. 30 mm est aussi la valeur du modèle 3D officiel et la profondeur de l'entaille de la plaque Z : quand le haut de la plaque Z vient toucher la plaque du moteur, l'épaulement arrive au ras du capteur sans l'écraser. **Jamais plus de 30 mm,** sinon c'est le capteur qui sert de butée. Sur cet axe, il n'y a aucune marge à 30 mm, alors que X et Y gardent 1 mm : une fois le capteur réglé au gabarit, le remonter d'un demi-tour d'écrou (filetage au pas de 1 mm), soit 29,5 mm.
2. **Moteur non alimenté, mesurer la course à la main.** Tourner l'accouplement jusqu'à la butée basse (le logement d'écrou arrive sur les vis du palier du bas), faire un repère, puis remonter jusqu'à ce que le haut de la plaque Z touche la plaque du moteur. D'après le modèle : environ 219 mm. En haut, les patins dépassent le bout des rails de 6 mm : c'est prévu, ils ne peuvent pas en sortir.
3. **Capteur alimenté en 24 V** (section 1 bis), remonter à la main : son voyant doit changer d'état 2 à 3 mm avant que la plaque Z touche la plaque du moteur. S'il ne change qu'au contact, ou pas du tout, ne lancer aucune prise d'origine : revoir le dépassement, et vérifier que le capteur est bien un modèle de 4 mm de portée.
4. **Noter la course utile,** du point où le voyant change jusqu'à la butée basse : environ 216 mm attendus. Le profil Mekanika en suppose 215, avec une limite basse à 0 : il ne reste qu'un millimètre avant la butée. La limite basse du logiciel se règle donc d'après cette mesure (section 1 bis, étape 9).

### Contrôles avant de continuer

- [ ] Toutes les vis sont entrées sans forcer ; aucun trou n'a dû être repris à la lime.
- [ ] Les 8 vis de la plaque de broche se vissent à la main dans la plaque Z.
- [ ] La plaque Z parcourt toute sa course en tournant l'accouplement à la main, sans point dur ni bruit. La course mesurée entre butées est notée (environ 219 mm attendus, dont 216 sous le point où le capteur déclenche).
- [ ] Le capteur Z+ dépasse de 30 mm sous la plaque du moteur ; en haut de course, la plaque Z touche la plaque du moteur sans toucher le capteur.
- [ ] En poussant la plaque Z à la main, aucun jeu ne se sent ni ne s'entend.
- [ ] Les deux profilés sont parallèles : l'effort pour tourner l'accouplement est le même en haut et en bas de la course.
- [ ] Le support serre la Makita, et l'axe de la fraise est parallèle aux rails (équerre contre la plaque Z).
- [ ] Plaque Z en bas, l'écrou de pince de la Makita est au moins 70 mm sous le palier du bas.
- [ ] Aucune vis ne dépasse derrière la plaque de broche, et les 8 vis M6×16 ne touchent pas les patins : la plaque Z coulisse aussi librement qu'avant.

Si un trou tombe à côté, noter lequel et de combien avant toute retouche : c'est l'information qui dira si le défaut vient du DXF ou du découpeur, et s'il faut changer quelque chose avant de commander le lot complet.

## 1b. Essai du chariot au banc (facultatif)

Faire tourner l'axe Z sur l'établi, avec l'électronique définitive. C'est une avance sur la section 5 : rien n'est acheté en plus, sauf si on s'arrête là.

**Ce que l'essai prouve :** le kit en boucle fermée et son driver, la carte PlanetCNC, l'installation du logiciel sur le Raspberry Pi 5, le réglage à 6400 impulsions par tour, la lecture d'un capteur.

### À acheter

<!-- achats:1b-essai-au-banc -->
**PlanetCNC (planet-cnc.com)** : 142,80 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [CNC controller Mk3/4 (4 axes)](https://shop.planet-cnc.com/product/cnc-controller-mk34/) | 1 | 142,80 € | la carte seule suffit pour l'essai |

**Reichelt (reichelt.com/be)** : 54,45 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [SanDisk Ultra microSDHC 32 Go A1 (SDSQUA4032GGN6MA)](https://www.reichelt.com/be/fr/shop/produit/carte_memoire_microsdhc_32_go_sandisk_ultra-297179) | 1 | 18,89 € | pour essayer l'image Mekanika sans toucher au SSD du Pi |
| [Mean Well LRS-75-24 (24 V 3,2 A, 76,8 W)](https://www.reichelt.com/be/fr/shop/produit/bloc_d_alimentation_a_decoupage_ferme_76_8_w_24_v_3_2_a-202969) | 1 | 15,87 € | alimente la carte et les capteurs |
| [Embase C14 à visser avec porte-fusible 5×20, 10 A](https://www.reichelt.com/be/fr/shop/recherche/embase%20C14%20fusible) | 1 | 3,47 € (estimé) | entrée secteur avec son fusible ; sert telle quelle à l'essai, puis se monte sur le boîtier |
| [Fusible 5×20 mm temporisé T 10 A (boîte de 10)](https://www.reichelt.com/be/fr/shop/recherche/fusible%205x20%20T%2010A) | 1 | 2,48 € (estimé) | fusibles de l'embase secteur |
| [Embouts de câblage isolés 0,75 mm² (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/embout%20de%20c%C3%A2blage%200,75) | 1 | 2,48 € (estimé) | embouts à sertir sur les fils souples |
| [Cordon secteur C13 vers fiche CEE 7/7 (Schuko/type E), 2 m, 10 A](https://www.reichelt.com/be/fr/shop/recherche/c%C3%A2ble%20C13) | 1 | 4,46 € (estimé) | cordon secteur, à brancher sur une multiprise à interrupteur pendant l'essai |
| [WAGO 221-413, borne de connexion 3 conducteurs](https://www.reichelt.com/be/fr/shop/produit/borne_de_connexion_raccord_3_conducteurs-149799) | 5 | 2,78 € | pour répartir phase, neutre et terre vers les alimentations |
| [WAGO 221-415, borne de connexion 5 conducteurs](https://www.reichelt.com/be/fr/shop/produit/borne_de_connexion_raccord_5_conducteurs-149800) | 5 | 4,02 € | idem, en 5 conducteurs |

**Audiophonics (Bordeaux)** : 39,90 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Mean Well LRS-350-48 (48 V, 7,3 A, 350 W)](https://www.audiophonics.fr/fr/alimentations-smps/mean-well-lrs-350-48-module-d-alimentation-a-decoupage-smps-48v-73a-350w-p-12170.html) | 1 | 39,90 € | alimente le driver CL57T du moteur Z, et lui seul |

**AliExpress** : 4,77 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Module optocoupleur 4 canaux PC817, version à entrées 24 V](https://www.aliexpress.com/w/wholesale-pc817-4-channel-optocoupler-module.html) | 1 | 1,79 € (estimé) | interface entre le capteur 24 V et l'entrée de la carte |
| [Câble USB-A vers USB-B coudé 30 cm](https://www.aliexpress.com/w/wholesale-usb-a-usb-b-angle-cable-30cm.html) | 1 | 2,98 € (estimé) | relie la carte PlanetCNC au Raspberry Pi |

**Total de la section, hors port : 241,92 €**
<!-- /achats:1b-essai-au-banc -->

- **La licence PlanetCNC (82,80 €) peut attendre :** sans elle, le logiciel exécute 25 lignes de programme au plus, ce qui suffit pour déplacer un axe. Elle est comptée en section 5.
- **Hors liste :** un écran HDMI, un clavier et une souris pour le Pi, son chargeur, une multiprise à interrupteur.
- **Fils :** du 1,5 mm² pour le secteur et le 48 V, du fil fin pour les signaux. Avancer pour cela la ligne « Petit matériel de câblage » de la section 5. Pour le capteur : un bout du câble blindé de la section 6, ou trois fils fins.
- Aucun document à joindre : tout s'achète sur catalogue.

### Câblage d'essai

Hors tension, sur une planche. Le détail des bornes est dans [plan-cablage.md](../docs/plan-cablage.md).

| De | Vers |
|---|---|
| Alimentation 24 V | PlanetCNC (+24V, GND) ; côté entrée de l'optocoupleur |
| Alimentation 48 V | puissance du driver CL57T. **Avant de brancher le driver :** vérifier que le sélecteur 115/230 V de l'alimentation est sur 230 V, puis régler sa sortie à 46 ou 47 V (le potentiomètre monte à près de 53 V, et le driver est donné pour 48 V au plus) |
| PlanetCNC, connecteur Axis 3 (STEP, DIR, ENA, GND) | driver : PUL+, DIR+, ENA+ ; PUL−, DIR− et ENA− ensemble au GND |
| Driver, sélecteur du niveau des signaux (s'il en a un) | sur 5 V, le niveau des sorties de la carte. Resté sur 24 V, le moteur ne bouge pas. À confirmer sur la notice livrée avec le driver |
| Driver | moteur et codeur, par les câbles de 1,7 m du kit |
| Capteur Z+ (24 V, signal, 0 V) | 24 V, entrée 3 de l'optocoupleur, 0 V ; sortie 3 de l'optocoupleur vers LIM3 du PlanetCNC, et sa masse côté sortie vers GND |
| PlanetCNC, entrées E-Stop, LIM1, LIM2 et LIM4 | **un pont de fil vers GND sur chacune.** Le profil attend des contacts fermés : une entrée laissée en l'air se lit comme un arrêt d'urgence ou un fin de course atteint, et le logiciel refuse tout mouvement |
| PlanetCNC, USB-B | Raspberry Pi 5 |

Poser le chariot à plat sur deux tasseaux, plaque du chariot dessous, rien sur la trajectoire de la plaque Z. Pour un essai en charge, le serrer debout contre un pied d'établi, Makita montée.

### Déroulé

1. **Logiciel :** installer PlanetCNC sur le Pi 5 et importer le profil FAB-Z350 ([reglages-planetcnc.md](../docs/reglages-planetcnc.md)). Le Pi 5 n'est pas la carte prévue par Mekanika : c'est justement ce que l'essai vérifie.
2. **Driver :** interrupteurs sur 6400 impulsions par tour.
3. **Capteur :** approcher un objet en acier. L'entrée LIM3 change d'état dans PlanetCNC.
4. **Sens :** demander +10 mm sur Z. Si la plaque descend, inverser le sens de l'axe 3 dans les réglages.
5. **Distance :** demander 100 mm, mesurer au pied à coulisse.
6. **Vitesse :** monter par paliers jusqu'à 3000 mm/min, la vitesse du profil.
7. **Boucle fermée :** couper l'alimentation, débrancher le câble du codeur, remettre sous tension et demander un déplacement lent. Le driver doit passer en alarme (voyant rouge) dès le début du mouvement, après un tour de moteur au plus, soit 5 mm. Recouper avant de rebrancher. **Ne jamais retenir la plaque à la main :** avec une vis au pas de 5 mm, ce moteur pousse plus de 300 kg.
8. **Capteur et arrêt :** monter Z à 300 mm/min vers le capteur, la main sur l'interrupteur de la multiprise. Le mouvement doit s'arrêter quand le voyant du capteur change, avant que la plaque Z touche la plaque du moteur. Ne pas lancer la prise d'origine du profil : elle enchaîne Z, X puis Y, et attend des moteurs qui ne sont pas là. Une prise d'origine de Z seul, si le logiciel la propose, n'a pas été essayée.
9. **Limite basse de Z :** dans les réglages, remplacer la limite basse de 0 par 215 − la course utile mesurée à l'étape 1.13 + 5 mm. Pour 216 mm mesurés : 4 mm. Sans cela, un déplacement à Z = 0 s'arrête à 1 mm de la butée basse.

### Critères

| Essai | Réussi si |
|---|---|
| Distance | 100 mm demandés = 100,0 mm mesurés, à ± 0,1 mm (1280 pas par mm) |
| Aller-retour | 10 allers-retours sur toute la course, retour au même point à 0,05 mm près |
| Vitesse | 3000 mm/min sans alarme ni bruit anormal |
| Capteur | détection franche, l'axe s'arrête avant le contact |
| Alarme | codeur débranché, le driver se met en alarme en moins d'un tour de moteur (5 mm) |

Si la distance est fausse d'un facteur rond (2, 4, 8), c'est le réglage des impulsions par tour. Si elle est fausse de quelques pour cent, c'est le pas de la vis qui n'est pas de 5 mm.

## 2. Le portique (axe X)

Deux poutres 60×60 de 1530 mm, portant chacune un rail de 1500 mm, serrées entre deux flasques d'acier de 10 mm. Le chariot de la section 1 roule dessus, entraîné par la vis à billes de 1500 mm et un moteur NEMA 34.

**Ce que cette section prouve :** les poutres taraudées en bout, les rails de 1500 mm, la vis à billes longue, le moteur NEMA 34 et son arbre de Ø14 claveté dans l'accouplement.

### À acheter

<!-- achats:2-portique -->
**Sorotec (Blue Line)** : 300,77 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Palier libre à bride FF12 Blue Line (roulement 6000ZZ)](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/ball-screw-spindle/sorotec-blue-line/) | 1 | 12,00 € | 6 en tout : 1 en bas de la vis Z (section 1), 1 pour la vis X (section 2), 4 pour les deux blocs pignon (section 4) |
| [Palier fixe à bride FK12 Blue Line](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/ball-screw-spindle/sorotec-blue-line/) | 1 | 25,11 € | 2 en tout : 1 en haut de la vis Z (section 1), 1 pour la vis X (section 2) |
| [HGW20CC flange slide block short Blue Line](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/profile-rail-guides/sorotec-blue-line-936/) | 4 | 116,63 € | les 4 patins à bride de l'axe X ; retirer leurs graisseurs |
| [Rail HGR20 Blue Line 1500 mm, 25 trous (réf. ZFS.NTS.HGR20.15)](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/profile-rail-guides/sorotec-blue-line-936/linear-guideways/hgr-20/) | 2 | 147,03 € | 6 rails en tout : 2 pour le portique (section 2) ; 4 pour l'axe Y (section 3), dont 2 rangés pour l'agrandissement |

**Dold Mechatronik (aluprofile-express.de)** : 158,35 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Aluminiumprofil 60x60L I-Typ Nut 6, Zuschnitt 1530 mm + 4x M6 Gewinde des deux côtés (art. 63023-Z)](https://www.aluprofile-express.de/Aluminiumprofil-60x60L-I-Typ-Nut-6-leicht-274kg-m-Zuschnitt-50-6000mm) | 2 | 131,23 € | nom dans la nomenclature Mekanika : Alu profile I-6060 (1530mm) [4x M6 threads on BOTH sides] |
| [Winkel 60x60 Nut 8 B-Typ, Alu-Druckguss, sans nez de centrage Nut 8 (art. 67250)](https://www.aluprofile-express.de/Winkel-60x60-Nut-8-B-Typ) | 2 | 6,55 € | 30 en tout : 2 au portique, 26 au châssis, 2 de rechange |
| [Nutenstein mit Steg I-Typ Nut 6 M5, einschwenkbar, Federkugel (art. 62361-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M5) | 50 | 15,12 € | 118 en tout ; répartition indicative : 14 au chariot (10 nécessaires), 50 au portique, 46 au châssis, 8 au boîtier |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 18 | 5,45 € | 232 en tout ; répartition indicative : 10 au chariot (6 nécessaires), 18 au portique, 176 au châssis, 24 aux crémaillères, 4 aux câbles |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 129,46 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 10 mm : Gantry_V2_v25_t10mm_x2.dxf](https://www.laserboost.com) | 2 | 88,90 € (estimé) | les 2 flasques du portique ; aucun taraudage |
| [Pièce acier S235 découpée laser 8 mm : Gantry_back_plate_plus_t8mm_x1.dxf](https://www.laserboost.com) | 1 | 40,56 € (estimé) | plaque arrière du portique |

**Mekanika (pièce d'origine)** : 114,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Mekanika M00080 : vis à billes SFS1620 de 1500 mm avec écrou, extrémités usinées](https://www.mekanika.io) | 1 | 114,00 € | vis à billes d'origine Mekanika, 1500 mm, extrémités usinées pour FK12 et FF12 |

**StepperOnline (entrepôt DE)** : 93,78 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Kit boucle fermée 1-CL86T-S90-V41 : NEMA 34 9,0 N·m 34HS46-6004D-E1000 (codeur 1000 ppr) + driver CL86T V4.1](https://www.omc-stepperonline.com/fr/kit-cnc-pas-a-pas-a-boucle-fermee-1-axe-serie-ts-9-nm-1274-76oz-in-nema-34-moteur-et-pilote-1-cl86t-s90-v41) | 1 | 93,78 € | 3 kits en tout : 1 pour l'axe X (section 2), 2 pour l'axe Y (section 4) |

**Dold Mechatronik** : 35,05 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Accouplement à mâchoires à moyeux serrants (Klemmnabe) D30L40, 10 / 14 mm](https://www.dold-mechatronik.de/) | 1 | 25,00 € (estimé) | accouplement 14 mm à clavette (moteur) / 10 mm (vis) ; l'arbre du moteur est plus long que prévu : voir l'étape 2.9 |
| [16H Gehäuse Kugelumlaufmutter (DSG16H)](https://www.dold-mechatronik.de/16H-screw-nut-housing) | 1 | 10,05 € | 2 en tout : 1 pour la vis Z (section 1), 1 pour la vis X (section 2) |

**TME (tme.eu/fr, Pologne, UE)** : 35,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Bossard B4X45/BN7 (réf. 1006959) : DIN 912 M4x45, acier 12.9 noirci, multiple de 100](https://www.tme.eu/fr/details/b4x45_bn7/boulons/bossard/) | 1 | 11,00 € (estimé) | nom dans la nomenclature Mekanika : DIN912 M4x45 Black Screw |
| [Bossard B5X60/BN7 (réf. 1007300) : DIN 912 M5x60, acier 12.9 noirci, multiple de 100](https://www.tme.eu/fr/details/b5x60_bn7/boulons/bossard/) | 1 | 16,00 € | nom dans la nomenclature Mekanika : DIN912 M5x60 Black screw |
| [Bossard B6X25/BN272 (réf. 1000659) : DIN 912 M6x25, acier 8.8 noirci, multiple de 100](https://www.tme.eu/fr/details/b6x25_bn272/boulons/bossard/1000659/) | 1 | 8,00 € | 4 ici (cornières des flasques) ; le reste pour les crémaillères. Le guide en met 8 sur la plaque de broche : avec la Makita, elle se visse en M6×16 |

**Motedis (motedis.fr)** : 1,21 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle DIN 9021 M5, acier zingué (réf. DIN9021-ZN-M5), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M5) | 3 | 0,81 € | 8 pour les chemins de câbles (section 6) ; le reste pour reculer le moteur X si son arbre gêne l'accouplement (étape 2.9) |
| [Rondelle DIN 9021 M6, acier zingué (réf. DIN9021-ZN-M6), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M6) | 1 | 0,40 € | 17 lots en tout : 8 rondelles sous les vis de la plaque de broche (section 1), 8 au portique (section 2), le reste au châssis et aux câbles |

**Total de la section, hors port : 867,62 €**
<!-- /achats:2-portique -->

**À partir d'ici, commander par fournisseur et non plus par section.** Passer les commandes complètes de Sorotec, des deux boutiques Dold et du découpeur : ce qui reste chez eux sert aux sections 2 à 7. Les listes par fournisseur sont dans [`bom/variantes/demi-fab/commandes/`](../bom/variantes/demi-fab/commandes/README.md). Il n'existe pas de liste « reste après le pilote » : en retirer à la main ce qui a été acheté pour le pilote, en pointant ligne par ligne le tableau de la section 1. Les tableaux des sections 2 à 7 servent alors à savoir à quoi sert chaque pièce, et à pointer les colis. Les 4 rails de l'axe Y s'achètent avec ceux de X, même si 2 attendent l'agrandissement.

### Documents à joindre

Dans [`2-portique/documents/`](2-portique/documents/) :

| Fichier | À qui | Remarque |
|---|---|---|
| `Gantry_V2_v25_t10mm_x2.dxf` | découpeur | les 2 flasques, acier de 10 mm. **Aucun taraudage** : le trou de Ø10,2 est le passage de la vis de pivot du bloc pignon |
| `Gantry_back_plate_plus_t8mm_x1.dxf` | découpeur | plaque arrière de 550 × 200 mm. Elle porte le logo Mekanika suivi d'un « + », découpés et dessinés tête en bas dans le DXF : la retourner au montage pour les lire à l'endroit |
| `liste-decoupe.csv` | découpeur | ces 2 références |
| `fiche-de-coupe-profiles.csv` | Dold | 2 × 60×60 de 1530 mm, **4 taraudages M6 à chaque bout** |

La seconde équerre d'écrou et la seconde cale de palier ont été découpées avec la section 1.

### Contrôles à la réception

- **Vis à billes X : la pièce d'origine Mekanika** (M00080, devis S34566), 1500 mm hors tout. Mekanika confirme par mail que les extrémités sont usinées pour les paliers FK12 et FF12. À la réception, contrôler quand même : bout long (palier fixe FK12) Ø12 sur 25 mm, filetage M12×1 sur 14 mm, Ø10 sur 15 mm ; bout court (palier libre FF12) Ø10 sur 11 mm ; le corps de l'écrou entre dans le logement DSG16H.
- **Accouplement D30L40 :** alésages de 14 mm (moteur, avec clavette) et de 10 mm (vis). Mesurer la profondeur de chaque alésage et le trou central de l'étoile en élastomère : l'arbre de ce moteur fait 37 mm, plus long que celui du moteur d'origine (étape 2.9).
- **Poutres 60×60 :** même longueur à 0,2 mm près ; une vis M6×20 se visse dans les 8 taraudages.
- **Vis M4×45 :** elles étaient en rupture chez TME au moment du chiffrage.

### Montage

Chapitres [3](https://support.mekanika.io/products/fab-cnc/assembly-guide/3-gantry) et [4](https://support.mekanika.io/products/fab-cnc/assembly-guide/4-carriage-and-gantry-assembly) du guide.

| Étape | Guide | Ce qu'on monte | Visserie |
|---|---|---|---|
| 2.1 | 3, étape 1 | **Un rail de 1500 mm sur chaque poutre :** 25 écrous coulissants M5 par rail. | 50 × M5×16, 50 écrous M5 |
| 2.2 | 3, étape 2 | **2 cornières de 60** sur les poutres. | 4 × M6×16, 4 écrous coulissants M6, 4 rondelles |
| 2.3 | 3, étape 3 | **14 écrous coulissants M6 glissés dans les rainures des deux poutres,** placés comme sur la photo du guide. Ils recevront la plaque arrière (10 vis) et les 2 supports du chemin de câbles de X (4 vis). Après l'étape suivante, les flasques ferment les rainures. | 14 écrous M6 |
| 2.4 | 3, étape 4 | **Les 2 flasques** en bout de poutres, et les **4 patins à bride HGW20CC** enfilés sur les rails, 2 par rail. **Retirer les graisseurs de ces 4 patins** avant de les enfiler. | 16 × M6×20 |
| 2.5 | 3, étape 5 | **Les cornières sur les flasques.** | 4 × M6×25, 4 rondelles, 4 écrous frein M6 |
| 2.6 | 3, étape 6 | **La vis à billes X :** logement d'écrou sur l'écrou (bride du côté du bout long, comme pour Z), palier FK12 face plate vers le bout de la vis, écrou de blocage, puis sa vis sans tête. Vis M5×20 et non M5×16, pour la même raison qu'à l'étape 1.4. | 6 × M5×20 |
| 2.7 | 3, étape 7 | **Le palier fixe sur le flasque,** sans serrer. | 4 × M4×55, 4 douilles de 30, 4 rondelles M4, 4 écrous frein M4 |
| 2.8 | 3, étape 8 | **Le palier libre FF12** et sa cale de 3 mm sur l'autre flasque. Les douilles achetées font 20 mm au lieu de 19. Si le bout de la vis n'entre plus à fond dans le roulement : retirer la cale de 3 mm et mettre à sa place 2 ou 3 rondelles M4 par vis (le guide prévoit cette variante), ou limer les 4 douilles à 19 mm. | 4 × M4×45, 4 douilles de 20, 4 écrous frein M4 |
| 2.9 | 3, étape 9 | **Le moteur NEMA 34** et l'accouplement D30L40, clavette en place. Avant de serrer, vérifier que l'arbre du moteur (37 mm) ne vient pas buter sur le bout de la vis ou sur l'étoile à l'intérieur de l'accouplement. S'il bute : reculer le moteur avec 2 ou 3 rondelles M5 sous chaque douille, et passer à des vis M5×65 (hors liste, en quincaillerie). | 4 × M5×60, 4 douilles de 30, 4 écrous frein M5 |
| 2.10 | 3, étape 10 | **La plaque arrière,** sur les 14 écrous de l'étape 2.3. | 10 × M6×16 |
| 2.11 | 4, étapes 1 et 2 | **Le chariot sur le portique.** Amener l'écrou de la vis X (son logement y est depuis l'étape 2.6) entre les patins, poser l'équerre d'écrou dessus, puis le chariot sur les 4 patins et l'équerre. Le guide fait cela avant de monter l'axe Z ; ici il est déjà monté, donc les vis se mettent par l'avant, Makita déposée : plaque Z tout en haut pour les 4 vis M5×25 de l'écrou et les 8 vis M6×20 des 2 patins du bas, puis plaque Z tout en bas pour les 8 vis des 2 patins du haut. | 4 × M5×25, 16 × M6×20 |
| 2.12 | 4, étape 3 | **Réglage de l'axe X,** comme pour Z : serrer chaque palier quand le chariot est contre lui. | — |

Le portique monté pèse lourd et se manipule à deux. Le poser sur des tréteaux, rails vers le haut.

### Contrôles avant de continuer

- [ ] Le chariot va d'un flasque à l'autre en tournant l'accouplement à la main, avec le même effort partout.
- [ ] Les deux flasques sont d'équerre avec les poutres, et parallèles entre eux : même distance en haut et en bas.
- [ ] La vis ne fouette pas quand on la fait tourner vite à la main.
- [ ] Facultatif : brancher le moteur X sur le banc de la section 1 bis avec un driver CL86T sous 72 V (connecteur Axis 1, 320 pas par mm).

## 3. Le châssis sur roulettes

La moitié avant de la table : 4 pieds, les longerons, les traverses, les 2 profilés 30×120 qui portent les rails de l'axe Y, 8 goussets et 4 roulettes à patin. Au sol : 1,9 × 1,6 m. Portique en butée arrière, le chemin de câbles de X dépasse derrière la table : la machine balaie 1,68 m de profondeur. **Garder 7 à 10 cm libres derrière elle.** Le dessus de la table est à 81 cm du sol, celui du martyr à 83 cm.

**Ce que cette section prouve :** les coupes des profilés, l'équerrage, la planéité et le parallélisme des deux rails Y, qui décident de la précision de la machine.

### À acheter

<!-- achats:3-chassis -->
**Dold Mechatronik (aluprofile-express.de)** : 811,16 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Aluminiumprofil 30x120L I-Typ Nut 6, Zuschnitt 1530 mm + 4x M6 Gewinde des deux côtés (art. 63047-Z)](https://www.aluprofile-express.de/Aluminiumprofil-30x120L-Nut-6-leicht-316kg-m-Zuschnitt-50-6000mm) | 2 | 152,83 € | nom dans la nomenclature Mekanika : Alu profile I-30120 (1530mm) [4x M6 threads on ONE side] |
| [Aluminiumprofil 30x60L I-Typ Nut 6, Zuschnitt 1410 mm (art. 63016-Z)](https://www.aluprofile-express.de/Aluminiumprofil-30x60L-I-Typ-Nut-6-leicht-168kg-m-Zuschnitt-50-6000mm) | 6 | 185,18 € | nom dans la nomenclature Mekanika : Alu profile I-6030 (1410mm) |
| [Aluminiumprofil 30x60L I-Typ Nut 6, Zuschnitt 600 mm + 2x M6 Gewinde des deux côtés (art. 63016-Z)](https://www.aluprofile-express.de/Aluminiumprofil-30x60L-I-Typ-Nut-6-leicht-168kg-m-Zuschnitt-50-6000mm) | 4 | 77,67 € | nom dans la nomenclature Mekanika : Alu Profile I-6030 (600mm) [2x M6 threads on BOTH sides] |
| [Aluminiumprofil 60x60L I-Typ Nut 6, Zuschnitt 1410 mm (art. 63023-Z)](https://www.aluprofile-express.de/Aluminiumprofil-60x60L-I-Typ-Nut-6-leicht-274kg-m-Zuschnitt-50-6000mm) | 4 | 207,11 € | nom dans la nomenclature Mekanika : Alu profile I-6060 (1410mm) |
| [Winkel 30 I-Typ Nut 6, Alu-Druckguss, avec nez de centrage (art. 62378)](https://www.aluprofile-express.de/Winkel-30-I-Typ-Nut-6) | 20 | 29,45 € | nom dans la nomenclature Mekanika : Angle Bracket 30 B-Type Rainure 6 |
| [Winkel 60x60 Nut 8 B-Typ, Alu-Druckguss, sans nez de centrage Nut 8 (art. 67250)](https://www.aluprofile-express.de/Winkel-60x60-Nut-8-B-Typ) | 28 | 91,77 € | 30 en tout : 2 au portique, 26 au châssis, 2 de rechange |
| [Nutenstein mit Steg I-Typ Nut 6 M5, einschwenkbar, Federkugel (art. 62361-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M5) | 46 | 13,91 € | 118 en tout ; répartition indicative : 14 au chariot (10 nécessaires), 50 au portique, 46 au châssis, 8 au boîtier |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 176 | 53,24 € | 232 en tout ; répartition indicative : 10 au chariot (6 nécessaires), 18 au portique, 176 au châssis, 24 aux crémaillères, 4 aux câbles |

**Sorotec (Blue Line)** : 294,07 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rail HGR20 Blue Line 1500 mm, 25 trous (réf. ZFS.NTS.HGR20.15)](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/profile-rail-guides/sorotec-blue-line-936/linear-guideways/hgr-20/) | 4 | 294,07 € | 6 rails en tout : 2 pour le portique (section 2) ; 4 pour l'axe Y (section 3), dont 2 rangés pour l'agrandissement |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 146,72 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 8 mm : Triangulation_v6_t8mm_x14.dxf](https://www.laserboost.com) | 14 | 122,72 € (estimé) | 14 découpés : 8 montés, 6 rangés pour l'agrandissement |
| Pièce acier S235 découpée laser 8 mm, 73 × 73 mm : Plaque_roulette_t8mm_x6.dxf | 6 | 24,00 € (estimé) | 6 découpées : 4 montées, 2 rangées pour l'agrandissement |

**Motedis (motedis.fr)** : 63,86 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle DIN 9021 M6, acier zingué (réf. DIN9021-ZN-M6), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M6) | 15 | 6,00 € | 17 lots en tout : 8 rondelles sous les vis de la plaque de broche (section 1), 8 au portique (section 2), le reste au châssis et aux câbles |
| [Roulette de levage FM-60 (réf. LC-FM60) : roulette pivotante à patin de calage, 250 kg, platine 73 × 73 mm, 4 trous Ø6,6 à 58 × 58 mm, hauteur 85 mm](https://www.motedis.fr/fr/Roulette-de-levage-FM-60) | 4 | 51,19 € | sachet de 4 roulettes FM-60 |
| [Vis DIN 7991 M6×20, acier 8.8 zingué, sachet de 100](https://www.motedis.fr/fr/Vis-a-tete-fraisee-a-six-pans-creux-selon-DIN-7991/M6x20) | 1 | 6,67 € | 2 par pied, à travers la plaque de roulette, dans les taraudages du bout du pied |

**Total de la section, hors port : 1 315,81 €**
<!-- /achats:3-chassis -->

On achète dès maintenant ce qui servira à l'agrandissement et ne se rachète pas à l'identique : les 4 rails Y (2 rangés), les 14 goussets (6 rangés), les 6 plaques de roulette (2 rangées).

### Documents à joindre

Dans [`3-chassis/documents/`](3-chassis/documents/) :

| Fichier | À qui | Remarque |
|---|---|---|
| `fiche-de-coupe-profiles.csv` | Dold | 16 profilés. Les 2 profilés 30×120 sont **taraudés aux deux bouts** (un seul dans la Fab complète). Demander une coupe en série sur la même butée, d'équerre, ébavurée ; taraudages M6 profonds de 15 mm au moins |
| `Triangulation_v6_t8mm_x14.dxf` | découpeur | les 14 goussets |
| `Plaque_roulette_t8mm_x6.dxf` | découpeur | 6 plaques de 73 × 73 mm : 4 trous de Ø5 à tarauder M6, 2 trous de Ø6,6 à fraiser à 90° côté roulette |
| `liste-decoupe.csv` | découpeur | ces 2 références |

Avec les profilés de la section 2, la commande Dold fait environ 53 kg : c'est elle qui porte les 89 € de port. Elle ne se coupe pas.

### À faire soi-même

- **2 barres de MDF de 18 mm, longues de 322,5 mm,** coupées ensemble en une passe : elles calent l'écart entre deux traverses de table. Leur égalité compte plus que leur longueur exacte.
- **Une cale de 35 mm** (ou la jauge de profondeur du pied à coulisse) : le dessus du rail Y est à 35,0 mm sous le dessus du profilé 30×120.
- **Roulettes :** mesurer l'entraxe des 4 trous de leur platine (58 × 58 mm d'après le plan Motedis) **avant** de tarauder les plaques de roulette.

### Montage

[Chapitre 1](https://support.mekanika.io/products/fab-cnc/assembly-guide/1-table-frame) du guide, pour la moitié avant seulement. Les écarts sont détaillés dans [demi-fab.md](../docs/demi-fab.md) (« Montage ») et [notes-de-montage.md](../docs/notes-de-montage.md).

| Étape | Guide | Ce qu'on monte, et ce qui change |
|---|---|---|
| 3.1 | 1, étapes 1 à 5 | **Préparer les profilés :** cornières, écrous coulissants M6, rondelles larges et vis M6×16 posés sans serrer. Ici : 4 pieds au lieu de 6, 6 profilés 30×60 de 1410 au lieu de 11, 4 profilés 60×60 de 1410 au lieu de 6. Cornières : 26 de 60 et 18 de 30 sur ce châssis ; il en reste 2 de 60 et 2 de 30 en rechange. |
| 3.2 | 1, étapes 6 et 7 | **Les deux côtés :** pied avant, pied du milieu (qui devient le pied arrière), longeron bas. |
| 3.3 | 1, étapes 8 à 10, et 12 | **Les traverses basses :** 2 traverses 30×60 à l'avant, la première à 58 mm derrière les pieds avant (la longueur d'une cornière de 60), la seconde 288 mm plus loin d'axe en axe : le boîtier de commande se posera à plat dessus. Puis la traverse 60×60 de la jonction, entre les pieds du milieu, **avec ses 2 cornières de 60 par-dessous, contre les pieds** (elles avaient été oubliées dans la première liste d'achat). Le « support du boîtier » que le guide fixe à 500 mm de haut n'existe pas ici : il est devenu la seconde traverse avant. |
| 3.4 | 1, étape 11 | **Les roulettes à la place des pieds réglables :** la plaque de roulette se visse au bout du pied par 2 vis M6×20 à tête fraisée (une vis de 16 ne prendrait que 8 mm dans l'aluminium), puis la roulette sous la plaque par 4 vis M6×16. |
| 3.5 | 1, étapes 13 à 17 | **Les rails Y sur les profilés 30×120 :** 25 écrous coulissants M5 et 25 vis M5×16 par rail, dessus du rail à 35,0 mm sous le dessus du profilé. Puis les 30×120 sur les pieds : une vis M6×16 dans le taraudage du haut de chaque pied, tête laissée à 3 mm, sert de guide dans la rainure du dessous du 30×120 (étape 16 du guide). Sur les pieds du milieu, la visser dans le trou côté avant : le 30×120 s'arrête au milieu de ce pied, l'autre trou attend l'agrandissement. Un seul rail par côté : pas d'aboutage (étape 19 du guide sans objet). |
| 3.6 | 1, étape 18 | **Mise à niveau** par les patins des 4 roulettes, à l'endroit où la machine travaillera. |
| 3.7 | 1, étapes 20 à 22 | **Les traverses de table :** 3 en 60×60 et 2 en 30×60, calées avec les barres de 322,5 mm. Les écrous du martyr (section 7) peuvent se poser plus tard : ceux de Dold entrent par le dessus de la rainure. |
| 3.8 | 1, étapes 23 et 24 | **8 goussets :** 4 dans le sens de la longueur (pieds avant, et pieds du milieu côté avant), 4 en travers (un contre chaque pied). |

### Contrôles avant de continuer

- [ ] Les deux diagonales du cadre haut sont égales à 1 mm près.
- [ ] Les deux rails Y sont parallèles : même écart à l'avant et à l'arrière, à 0,2 mm près.
- [ ] Les deux rails sont dans le même plan : un niveau posé en travers donne la même lecture à l'avant et à l'arrière.
- [ ] Patins descendus, la machine ne bouge pas quand on pousse un coin.
- [ ] Les roulettes ne servent qu'à déplacer la machine : on n'usine jamais sur ses roues.

## 4. Le portique sur le châssis et l'axe Y

Le portique se pose sur les 4 patins des rails Y. De chaque côté, un moteur NEMA 34 entraîne par courroie un pignon qui roule sur une crémaillère vissée au châssis. Puis les fins de course.

**Ce que cette section prouve :** le pignon-poulie d'origine Mekanika, les poulies moteur clavetées, les crémaillères d'origine Mekanika (1 m et 500 mm) et leur raccord. C'est la partie de la machine qui a le moins de pièces de catalogue.

### À acheter

<!-- achats:4-axe-y -->
**Mekanika (pièce d'origine)** : 900,17 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Mekanika M00411 : ressort de compression 14,5×9,6×1,6 mm](https://www.mekanika.io) | 2 | 5,69 € | nom dans la nomenclature Mekanika : Compression Spring 14.5x9.6x1.6mm |
| [Pignon-poulie d'origine Mekanika M01685, acier trempé (denture M2 Z15 + poulie HTD-5M 80 dents, une seule pièce)](https://www.mekanika.io) | 2 | 372,00 € | pignon-poulie d'origine Mekanika, en acier trempé (devis S34566) |
| [Mekanika M00273 : sachet de 2 entretoises 10×14×12 du pivot](https://www.mekanika.io) | 1 | 4,20 € | nom dans la nomenclature Mekanika : Offset spacer 10x14x12mm |
| [Mekanika M01688 : sachet de 2 entretoises C 12×18×18 du pignon v2](https://www.mekanika.io) | 1 | 4,08 € | nom dans la nomenclature Mekanika : Spacer - 12x18x18 |
| [Mekanika M01687 : sachet de 2 entretoises B 12×18×8 du pignon v2](https://www.mekanika.io) | 1 | 4,20 € | nom dans la nomenclature Mekanika : Spacer - 12x18x8 |
| [Mekanika M01686 : sachet de 2 entretoises A 12×16×3 du pignon v2](https://www.mekanika.io) | 1 | 3,00 € | nom dans la nomenclature Mekanika : Spacer -12x16x3 |
| [Mekanika M00832 : crémaillère droite M2 Q6 de 500 mm (2 pièces)](https://www.mekanika.io) | 2 | 204,00 € | 2 crémaillères de 500 mm, montées à la suite de celles de 1 m ; jauges de raccord après l'agrandissement |
| [Crémaillère droite d'origine Mekanika M00831, M2, 24×24×1005,31 mm (2 pièces)](https://www.mekanika.io) | 2 | 300,00 € | 2 crémaillères de 1 m d'origine Mekanika (devis S34566) |
| [Mekanika M00260 : sachet de 2 vis à épaulement ISO 7379 Ø12×50, filet M10](https://www.mekanika.io) | 1 | 3,00 € | nom dans la nomenclature Mekanika : ISO 7379 M10x50 Shoulder Screw |

**StepperOnline (entrepôt DE)** : 187,56 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Kit boucle fermée 1-CL86T-S90-V41 : NEMA 34 9,0 N·m 34HS46-6004D-E1000 (codeur 1000 ppr) + driver CL86T V4.1](https://www.omc-stepperonline.com/fr/kit-cnc-pas-a-pas-a-boucle-fermee-1-axe-serie-ts-9-nm-1274-76oz-in-nema-34-moteur-et-pilote-1-cl86t-s90-v41) | 2 | 187,56 € | 3 kits en tout : 1 pour l'axe X (section 2), 2 pour l'axe Y (section 4) |

**Sorotec (Blue Line)** : 152,45 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Palier libre à bride FF12 Blue Line (roulement 6000ZZ)](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/ball-screw-spindle/sorotec-blue-line/) | 4 | 48,00 € | 6 en tout : 1 en bas de la vis Z (section 1), 1 pour la vis X (section 2), 4 pour les deux blocs pignon (section 4) |
| [HGH20CA slide block short Blue Line](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/profile-rail-guides/sorotec-blue-line-936/) | 4 | 104,45 € | 6 en tout : 2 pour l'axe Z (section 1), 4 sous le portique pour l'axe Y (section 4) |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 109,78 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 3 mm + pliage : Cable_chain_support_02_v4_Component1_t3mm_x4.step](https://www.laserboost.com) | 4 | 45,71 € (estimé) | servent d'abord de cale pour poser le portique, puis de supports de chaîne |
| [Pièce acier S235 découpée laser 8 mm : Limit_switches_support_02_v15_t8mm_x4.dxf](https://www.laserboost.com) | 4 | 26,51 € (estimé) | les 4 supports de capteurs de fin de course |
| [Pièce acier S235 découpée laser 8 mm : Rack_Pinion_drive_plate_04_v21_t8mm_x2.dxf](https://www.laserboost.com) | 2 | 37,56 € (estimé) | les 2 plaques d'entraînement ; aucun taraudage |

**Z24.de** : 88,03 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Poulie HTD 20-5M-15 acier, 20 dents, livrée avec alésage 14 H7 et rainure de clavette DIN 6885 de 5 mm (usinage à la commande, art. 414992)](https://www.z24.de/a/40140-zahnscheiben-5m/414992) | 2 | 88,03 € (estimé) | poulies moteur de 20 dents, livrées finies : alésage 14 mm et rainure de clavette |

**Dold Mechatronik** : 47,53 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rillenkugellager 6301 2RS 12x37x12 mm](https://www.dold-mechatronik.de/Rillenkugellager-6301-2RS-12x37x12-mm) | 2 | 2,98 € | nom dans la nomenclature Mekanika : Ball Bearing 6301-2RS 12x37x12mm |
| [Zahnriemen geschlossen HTD-5M, largeur 15 mm, 475 mm / 95 dents (HTD-5M-15-475/95)](https://www.dold-mechatronik.de/Toothed-belt-HTD-5M-closed,-width-15mm,-length-selectable) | 2 | 14,52 € | nom dans la nomenclature Mekanika : Belt HTD-5M 15mm 475mm / 95 teeth |
| [Rillenkugellager 6801 / 61801 ZZ 12x21x5 mm](https://www.dold-mechatronik.de/Rillenkugellager-6801-ZZ-12x21x5-mm) | 2 | 2,88 € | nom dans la nomenclature Mekanika : FAB- Pinion v2 - Ball Bearing 6801-ZZ - 12x21x5mm |
| [Zahnstange M2 L=502,65 mm C45 non trempée 20x20 (GG-446-020-0005), utilisée comme jauge de raccord](https://www.dold-mechatronik.de/Zahnstange-f.-fortlaufende-Montage-Modul2-Material-C45-Laenge-waehlbar_1) | 1 | 27,15 € | sert à régler le raccord entre la crémaillère de 1 m et celle de 500 mm |

**Motedis (motedis.fr)** : 46,79 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Vis DIN 912 M4x30 8.8 zinguée (réf. DIN912-vz-M4x30), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M4x30) | 1 | 9,33 € | nom dans la nomenclature Mekanika : DIN912 M4x30 Black screw |
| [Vis DIN 912 M5x50 8.8 zinguée (réf. DIN912-vz-M5x50), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x50) | 1 | 16,00 € | nom dans la nomenclature Mekanika : DIN912 M5x50 Black screw |
| [Vis DIN 7380 / ISO 7380 M5x20, 8.8 zinguée (réf. DIN7380-vz-M5x20), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-7380/M5x20) | 1 | 8,00 € | nom dans la nomenclature Mekanika : ISO 7380 M5x20 Black Screw |
| [Vis DIN 7380 / ISO 7380 M6x25, 8.8 zinguée (réf. DIN7380-vz-M6x25), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-7380/M6x25) | 1 | 9,33 € | nom dans la nomenclature Mekanika : ISO 7380 M6x25 Black Screw |
| [Écrou DIN 439 forme B M8, acier 04 zingué (réf. DIN439-ZN-M8), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-439-M4-M5-M6-M8-M10-and-M12/DIN-439-x-M8) | 2 | 0,80 € | nom dans la nomenclature Mekanika : JamNut DIN439B M8 |
| [Écrou frein nylon DIN 985 M10, classe 8 zingué (réf. DIN985-ZN-M10), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-985-M6-M8-and-M12/DIN-985-x-M10) | 1 | 1,47 € | nom dans la nomenclature Mekanika : Lock Nut DIN985 M10 |
| [Écrou frein nylon DIN 985 M8, classe 8 zingué (réf. DIN985-ZN-M8), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-985-M6-M8-and-M12/DIN-985-x-M8) | 1 | 0,53 € | nom dans la nomenclature Mekanika : Lock Nut DIN985 M8 |
| [Douille de distance pour vis M5, L 6 mm, acier zingué, Ø int. 5,4 / ext. 7 (réf. 5340), lot de 10](https://www.motedis.fr/fr/Douille-de-distance-pour-vis-M5-avec-L-6-mm) | 1 | 1,33 € | nom dans la nomenclature Mekanika : Spacer M5x6mm |

**Achat local (bricolage / grossiste électrique)** : 38,28 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Bande brosse à talon alu, poils 20 mm, au mètre (bas de porte à brosse ou brossier) | 1 | 8,83 € (estimé) | nom dans la nomenclature Mekanika : Brush FBL0706 20mm (m) |
| Bande brosse à talon alu, poils 30 mm, au mètre | 3 | 29,45 € (estimé) | nom dans la nomenclature Mekanika : Brush FBL0706 30mm (m) |

**TME / Amazon / AliExpress** : 12,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Butée caoutchouc Ø30 × 20 à trou taraudé M8 d'un seul côté (butée « femelle » ; ex. Elesa DVA.5, référence à vérifier) | 6 | 12,00 € (estimé) | 6 butées à trou taraudé M8, chacune sur un goujon de 50 mm coupé dans la tige filetée M8 |

**Bits and Parts (bitsandparts.nl)** : 11,31 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [V-Slot wheel Creality/OpenBuilds noire, 625ZZ, Ø24 x 11 mm](https://www.bitsandparts.nl/en/v-slot-wheel-for-creality-openbuilds-3d-printer-black-p1911592) | 4 | 11,31 € | nom dans la nomenclature Mekanika : Wheel with Bearings for V-slot Profile - Type B |

**Dold Mechatronik (aluprofile-express.de)** : 10,81 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Winkel 20 B-Typ Nut 6, trous pour vis M5 (art. F093W203N06S05)](https://www.aluprofile-express.de/Winkel-20-B-Typ-Nut-6-mit-Bohrungen-fuer-M5-Schrauben) | 4 | 3,55 € | nom dans la nomenclature Mekanika : Angle Bracket Simple 20x20 M5 |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 24 | 7,26 € | 232 en tout ; répartition indicative : 10 au chariot (6 nécessaires), 18 au portique, 176 au châssis, 24 aux crémaillères, 4 aux câbles |

**TME (tme.eu/fr, Pologne, UE)** : 4,74 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Elesa+Ganter ISO 7379-10-M8-45 : vis épaulée Ø10 x 45, filet M8, acier 12.9 noirci](https://www.tme.eu/fr/details/iso7379-10-m8-45/vis-epaulees/elesa-ganter/) | 2 | 4,74 € | nom dans la nomenclature Mekanika : ISO 7379 M8x45 Shoulder Screw |

**Achat local (quincaillerie)** : 3,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Tige filetée acier zingué M6 × 1 m et M8 × 1 m | 1 | 3,00 € (estimé) | la tige M6 donne les 2 tiges de 115 mm des entretoises de 90 mm (section 1) ; la tige M8, les 6 goujons de 50 mm des butées (section 4) |

**Total de la section, hors port : 1 612,45 €**
<!-- /achats:4-axe-y -->

### Documents à joindre

Dans [`4-axe-y/documents/`](4-axe-y/documents/) :

| Fichier | À qui | Remarque |
|---|---|---|
| `Rack_Pinion_drive_plate_04_v21_t8mm_x2.dxf` | découpeur | 2 pièces identiques, une se retourne au montage. **Aucun taraudage** : les 4 trous de Ø4,3 sont des passages de vis M4, à pointer au laser puis à percer |
| `Limit_switches_support_02_v15_t8mm_x4.dxf` | découpeur | les 4 supports de capteurs |
| `Cable_chain_support_02_v4_Component1_t3mm_x4.step` | découpeur | tôle de 3 mm à 1 pli, 4 pièces, pour un découpeur qui plie |
| `Cable_chain_support_deplie_t3mm_x4.dxf` | découpeur | la même pièce à plat, si le découpeur ne plie pas : on la plie soi-même à l'étau |
| `liste-decoupe.csv` | découpeur | ces références |

Plus d'atelier d'usinage : le pignon-poulie est la pièce d'origine Mekanika (acier trempé), et les 2 poulies moteur sont commandées finies chez Z24.de (alésage 14 H7, rainure de clavette de 5 mm). La [fiche du pignon-poulie](../docs/pignon-poulie.md) garde les cotes et la version sur plan, en solution de secours.

### Montage

Chapitres [6](https://support.mekanika.io/products/fab-cnc/assembly-guide/6-gantry-and-frame-assembly), [7](https://support.mekanika.io/products/fab-cnc/assembly-guide/7-y-axis-motor-and-pinion-assembly) et [8](https://support.mekanika.io/products/fab-cnc/assembly-guide/8-y-axis-drive-and-machine-limits) du guide.

| Étape | Guide | Ce qu'on monte, et ce qui change | Visserie |
|---|---|---|---|
| 4.1 | 6, étapes 1 à 3 | **Le portique sur le châssis,** à deux. 2 supports de chaîne servent de cale provisoire. Les flasques se vissent sur les 4 patins HGH20CA. | 4 × M6×20 et 4 écrous frein M6 (provisoires) ; 16 × M5×16, pas plus long |
| 4.2 | 7, étapes 1 et 2 | **Les 2 blocs pignon :** sur chaque plaque d'entraînement, 2 paliers FF12 face à face, tenus par 4 vis traversantes approchées sans serrer. Enfiler la vis à épaulement Ø10 × 45, qui sert de pivot, **puis les 2 entretoises 10×14×12 et un écrou M8 serré à fond :** c'est ce qui aligne les deux paliers, et le guide insiste sur ce point. Serrer alors les 4 vis, retirer l'écrou et les entretoises, et faire de même pour l'autre bloc, en miroir. Les entretoises resservent à l'étape 4.6. | 8 × M4×30, 8 écrous frein M4 |
| 4.3 | 7, étape 3 | **Les 2 moteurs Y,** câbles vers le haut. **Approcher les 4 vis sans les serrer :** elles se serrent à l'étape 4.5, une fois la courroie posée. Les vis M6×25 conviennent si la bride du moteur fait 10 mm d'épaisseur au plus ; au-delà, l'écrou frein n'est plus pris en entier : passer à des M6×30 (hors liste). | 8 vis à tête bombée M6×25, 8 écrous frein M6 |
| 4.4 | 7, étape 4 | **Le pignon-poulie.** Sur la vis à épaulement Ø12 × 50, depuis la tête : entretoise 12×16×3, petit roulement, entretoise 12×18×18 (chanfrein côté petit roulement), pignon-poulie, gros roulement, entretoise 12×18×8, plaque, écrou frein M10 serré à 10 N·m. | — |
| 4.5 | 7, étapes 5 à 7 | **La poulie moteur,** alignée avec une barre de MDF de 18 mm posée à plat ; la courroie ; le tendeur à 2 galets. **La courroie se monte presque sans mou :** pour un entraxe de 101,5 mm, son trajet théorique fait 475,9 mm, pour 475 mm de courroie. Pousser le moteur vers le pignon (jeu des vis M6 dans leurs trous), poser la courroie, serrer alors les 4 vis du moteur, puis régler le tendeur, qui aura peu à pousser. Ne pas forcer la courroie par-dessus un flasque. | 2 × M5×50, 2 douilles de 6, 2 écrous frein M5 |
| 4.6 | 7, étapes 8 à 10 | **La cornière de liaison** (son nez de centrage est à limer s'il gêne), **la brosse** dans l'encoche du haut de la plaque (20 mm d'après la nomenclature Mekanika, 15 mm d'après le guide : recouper les poils s'ils frottent trop), **puis le bloc sur le flasque :** une entretoise 10×14×12 sur la vis à épaulement, la vis dans le trou de Ø10,2 du flasque, écrou frein M8. Pièce lourde : à deux. | 2 vis à tête bombée M5×20, 2 écrous frein M5, 2 écrous frein M8 |
| 4.7 | 8, étapes 1 et 2 | **Les crémaillères,** dans la rainure du bas des 30×120. De chaque côté : la crémaillère Mekanika de 1 m à l'avant, mise en place et serrée avec la barre de MDF de 18 mm et un serre-joint comme dans le guide (8 vis). Puis la crémaillère Mekanika de 500 mm derrière : la jauge Dold de 502 mm, posée dents dans les dents à cheval sur le raccord, lui donne sa place ; serrer ses vis. Elle doit s'arrêter avant le support du capteur arrière (502,7 mm de libre pour 502,65 mm théoriques) : la présenter à blanc d'abord. Elle est trempée et ne se recoupe pas : si elle bute, décaler le support du capteur. | M6×25, écrous coulissants M6 |
| 4.8 | 8, étapes 3 à 6 | **Les 4 supports de capteurs** en bout des 30×120. Ceux de l'arrière se vissent au bout côté jonction, d'où ses taraudages. Puis les capteurs X−, X+, Y1−, Y1+ et Y2−, face à **30 mm** de la tôle qui les porte, comme pour Z. À côté de chacun, une butée : un goujon M8 de 50 mm coupé dans la tige filetée, collé au frein-filet dans la butée en caoutchouc, tenu sur la tôle par un contre-écrou de chaque côté, plus un troisième pour bloquer. Le bout de la butée dépasse de la tôle de **31 mm sur X** et de **26 mm sur Y** : détail sous ce tableau. | 16 × M6×20 ; 6 goujons M8 de 50 mm, 18 contre-écrous M8 |
| 4.9 | 8, étape 7 | **Les brosses de 30 mm** dans la rainure du dessus des 2 longerons. | — |
| 4.10 | 8, étape 8 | **Le pignon contre la crémaillère :** ressort sur une vis M5×50, serré en laissant 2 à 3 mm de course. | 2 × M5×50, 2 vis à tête bombée M5×20, 4 écrous frein M5 |

**Étape 4.8 : capteurs et butées.** Chaque capteur vise une entaille de la pièce qui arrive, et la butée arrête cette pièce 1 mm avant qu'elle touche le capteur. Les cotes viennent du modèle 3D officiel et des DXF, et le gabarit officiel porte les mêmes à 0,1 mm près.

**Avec le gabarit imprimé :** pour un capteur, les deux doigts contre la tôle, le capteur dans l'encoche, sa face au fond (30 mm). Pour une butée, le bout d'un doigt contre la tôle, le long de la butée : le caoutchouc arrive au ras de l'épaulement du gabarit. Le doigt dont l'épaulement est à 31 mm du bout sert pour X, celui à 26 mm pour Y : les mesurer une fois et les marquer au feutre.

| Axe | Ce que vise le capteur | Ce qui touche la butée | Butée |
|---|---|---|---|
| X | l'entaille de 24 × 12,5 mm du coin bas de la plaque du chariot | le profilé 30×30 de l'axe Z et la plaque du palier bas | 31 mm |
| Y | l'entaille de 5 mm du chant du flasque, à hauteur du capteur | le chant du flasque | 26 mm |
| Z | l'entaille de 30 mm du coin haut de la plaque Z | pas de butée : le haut de la plaque Z s'arrête sur la plaque du moteur | — |

Contrôle à la main, capteurs alimentés, pour chacune des 5 positions : en poussant doucement contre la butée, le voyant du capteur a changé **avant** le contact, et il reste environ 1 mm entre la tôle et la face du capteur. Sinon, reprendre la butée, jamais le capteur.

### Contrôles avant de continuer

- [ ] Pignons débrayés, le portique roule d'un bout à l'autre à la main, sans point dur.
- [ ] Pignons engagés, on ne sent pas de marche au passage du raccord entre les deux crémaillères, d'un côté comme de l'autre.
- [ ] Le portique est d'équerre : même cote entre chaque flasque et la traverse avant.
- [ ] Les courroies sont tendues et restent centrées sur les poulies quand on fait tourner les moteurs à la main.
- [ ] Aux 5 positions, le voyant du capteur change avant le contact avec la butée, et rien ne touche la face du capteur.

## 5. Le boîtier de commande

Le boîtier d'origine, avec quatre changements : drivers en boucle fermée, alimentation 48 V pour l'axe Z, coupure de puissance par contacteur sur l'arrêt d'urgence, relais et prise de la Makita à la place du boîtier de variateur.

**Ce que cette section prouve :** que tout tient dans la tôle d'origine, et que l'arrêt d'urgence coupe réellement la puissance.

### À acheter

<!-- achats:5-boitier -->
**Ampul (ampul.eu)** : 320,50 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Alimentation à découpage industrielle Ampul 72 V 20,8 A 1500 W, entrée 190–265 V, refroidie par ventilateur, marquée CE](https://ampul.eu/en/switched-power-supply/5872-power-supply-72v-208a-1500w) | 1 | 320,50 € (estimé) | nom dans la nomenclature Mekanika : SMPS 1500W 72V 20A (CNC Fab) |

**Reichelt / RS / Conrad** : 150,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Boîte à bouton d'arrêt d'urgence complète : coup de poing Ø40 à accrochage, déverrouillage par rotation, 2 contacts NF (ex. Schneider Harmony XALK178F) | 1 | 45,00 € (estimé) | boîte à bouton complète, à visser sur un profilé ; 2 contacts NF |
| Contacteur modulaire rail DIN 25 A, bobine 24 V CC, 4 contacts NO (ex. Finder série 22 en 24 V CC) | 1 | 50,00 € (estimé) | nom dans la nomenclature Mekanika : Contacteur de puissance (arrêt d'urgence) |
| Bouton poussoir Ø22 Schneider Harmony XB5, vert, 1 NO | 1 | 12,00 € (estimé) | nom dans la nomenclature Mekanika : Bouton marche vert 1 NO (réarmement du contacteur) |
| Rail DIN 35×7,5 mm perforé, 30 cm | 1 | 5,00 € (estimé) | nom dans la nomenclature Mekanika : Rail DIN 35 mm (contacteur et relais) |
| Relais de puissance modulaire rail DIN 25 A, bobine 24 V CC (ex. Finder 22.32 24 V), 2 NO | 1 | 38,00 € (estimé) | nom dans la nomenclature Mekanika : Relais de puissance 25 A pour la Makita |

**PlanetCNC (planet-cnc.com)** : 82,80 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [PlanetCNC controller license (logiciels TNG + CNCUSB)](https://shop.planet-cnc.com/product/planetcnc-controller-license/) | 1 | 82,80 € | code lié à la carte ; sans lui, 25 lignes de programme au plus |

**Reichelt (reichelt.com/be)** : 80,15 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [SUN MF92252V2-1, ventilateur axial 92×92×25 mm 24 V CC, 76,4 m³/h](https://www.reichelt.com/be/fr/shop/produit/ventilateur_axial_92_x_92_x_25_mm_24_v_76_4_m3_h_32_dba-260692) | 1 | 3,83 € | nom dans la nomenclature Mekanika : Axial Fan 24V 92x92mm, panel mount |
| [Grille de protection métallique pour ventilateur 92 mm](https://www.reichelt.com/be/fr/shop/recherche/grille%20ventilateur%2092) | 1 | 1,19 € (estimé) | nom dans la nomenclature Mekanika : Fan cover 92mm |
| [Bornier à vis 2 pôles pas 5,08 mm pour CI](https://www.reichelt.com/be/fr/shop/recherche/AKL%20101-02) | 1 | 0,35 € (estimé) | nom dans la nomenclature Mekanika : Screw 2 Way PCB Terminal Block 5mm Pitch |
| [Bornier à ressort (sans vis) 4 pôles pas 3,5 mm pour CI](https://www.reichelt.com/be/fr/shop/recherche/bornier%203,5%204) | 1 | 1,19 € (estimé) | nom dans la nomenclature Mekanika : Screwless 4 Way PCB Terminal Block 3.5mm Pitch |
| [Clé USB 8 Go (plus petite capacité courante)](https://www.reichelt.com/be/fr/shop/recherche/cl%C3%A9%20USB%208%20Go) | 1 | 5,45 € (estimé) | nom dans la nomenclature Mekanika : USB Key 2Gb |
| [Neutrik NC3FAV, embase XLR 3 femelle, CI vertical, SANS contact de masse (NC3FAV2 convient aussi)](https://www.reichelt.com/be/fr/shop/recherche/XLR%203%20femelle) | 6 | 28,56 € (estimé) | nom dans la nomenclature Mekanika : XLR 3 pole female panel, vertical PCB |
| [Fiche banane mâle noire 4 mm à vis, 16 A](https://www.reichelt.com/be/fr/shop/recherche/fiche%20banane%20noire) | 1 | 1,49 € (estimé) | nom dans la nomenclature Mekanika : Black Male Banana Connector - Screw Termination, 50V, 16A |
| [Cosses femelles isolées bleues 4,8×0,5 mm, 1,5–2,5 mm² (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/cosse%20femelle%204,8%20bleu) | 1 | 4,96 € (estimé) | nom dans la nomenclature Mekanika : Blue Insulated Female Spade Connector, Receptacle, 4.8 x 0.5mm Tab Size, 1.5mm² to 2.5mm² |
| [Douille banane femelle 4 mm à languette](https://www.reichelt.com/be/fr/shop/recherche/douille%20banane) | 1 | 1,19 € (estimé) | nom dans la nomenclature Mekanika : Female Banana Socket - Tab Termination |
| [Cosses fourche isolées rouges M4, 0,5–1,5 mm² (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/cosse%20fourche%20M4) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Fork Spade Terminal 0.5mm² to 1.5mm², 22AWG to 16AWG, M4 Stud Size |
| [Cosses rondes isolées rouges M4, 0,5–1,5 mm² (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/cosse%20ronde%20M4) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Insulated Ring Terminal 0.5mm² to 1.5mm², 22AWG to 16AWG, M4 Stud Size |
| [Interrupteur à bascule bipolaire (DPST) de façade, 10 A 250 V au moins](https://www.reichelt.com/be/fr/shop/recherche/interrupteur%20%C3%A0%20bascule%20bipolaire) | 1 | 2,18 € (estimé) | nom dans la nomenclature Mekanika : Rocker switch DPST, panel mount |
| [Neutrik NC4FD-L-1, embase XLR 4 femelle (vis M3), plus 4 fils de 18 cm](https://www.reichelt.com/be/fr/shop/recherche/XLR%204%20femelle) | 4 | 21,82 € (estimé) | nom dans la nomenclature Mekanika : XLR 4 pole female panel M3, Pre-wired 18cm breakout |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 79,56 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 1,5 mm + pliage : Fab_Control_Unit_Base_v50_Base_t1.5mm_x1.step](https://www.laserboost.com) | 1 | 50,41 € (estimé) | fond du boîtier, tôle pliée |
| [Pièce acier S235 découpée laser 1,5 mm + pliage : Fab_Control_Unit_Cover_v14_Cover_t1.5mm_x1.step](https://www.laserboost.com) | 1 | 29,15 € (estimé) | capot du boîtier, tôle pliée |

**AliExpress** : 39,77 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Module relais 5 V 1 canal (SRD-05VDC, optocouplé)](https://www.aliexpress.com/w/wholesale-5v-relay-module-1-channel.html) | 1 | 1,49 € (estimé) | nom dans la nomenclature Mekanika : 5V Relay Module, 1 Channel |
| [Prolongateur RJ45 mâle/femelle de façade 50 cm](https://www.aliexpress.com/w/wholesale-rj45-panel-mount-extension-cable.html) | 1 | 3,47 € (estimé) | nom dans la nomenclature Mekanika : Ethernet RJ45 female 50cm, panel mount |
| [Connecteur aviation GX12 2 broches, embase mâle + fiche femelle](https://www.aliexpress.com/w/wholesale-gx12-aviation-connector.html) | 1 | 2,48 € (estimé) | nom dans la nomenclature Mekanika : GX12 male 2 pins aux 45cm, panel mount (Emergency Button) |
| [Connecteur aviation GX12 2 broches, embase mâle + fiche femelle](https://www.aliexpress.com/w/wholesale-gx12-aviation-connector.html) | 2 | 4,96 € (estimé) | nom dans la nomenclature Mekanika : GX12 male 2 pins aux 45cm, panel mount (Safety Enclosure) |
| [Connecteur aviation GX12 3 broches, embase mâle + fiche femelle](https://www.aliexpress.com/w/wholesale-gx12-aviation-connector.html) | 1 | 2,48 € (estimé) | nom dans la nomenclature Mekanika : GX12 male 3 pins aux 45cm, panel mount (Probe) |
| [Connecteur aviation GX12 5 broches, embase mâle + fiche femelle](https://www.aliexpress.com/w/wholesale-gx12-aviation-connector.html) | 2 | 5,55 € (estimé) | nom dans la nomenclature Mekanika : GX12 male 5 pins output 45cm, panel mount (VFD, Laser) |
| [Prolongateur HDMI femelle de façade vers micro-HDMI mâle](https://www.aliexpress.com/w/wholesale-hdmi-panel-mount-micro-hdmi.html) | 1 | 4,46 € (estimé) | nom dans la nomenclature Mekanika : HDMI (female) panel mount to micro HDMI (male) |
| [Prolongateur USB-A mâle/femelle de façade 30 cm](https://www.aliexpress.com/w/wholesale-usb-panel-mount-extension-cable.html) | 2 | 4,96 € (estimé) | nom dans la nomenclature Mekanika : USB-A male to A female panel mount, 30cm |
| [Prolongateur USB-A mâle/femelle de façade 50 cm](https://www.aliexpress.com/w/wholesale-usb-panel-mount-extension-cable.html) | 1 | 2,98 € (estimé) | nom dans la nomenclature Mekanika : USB-A male to A female panel mount, 50cm, Blue (FAB) |
| [Toile inox ouverture 0,5 mm, feuille 30×30 cm](https://www.aliexpress.com/w/wholesale-stainless-steel-mesh-sheet-0.5mm.html) | 1 | 6,94 € (estimé) | nom dans la nomenclature Mekanika : Dust Filter Mesh, 13cmx20cmx0.375mm, 0.5mm aperture |

**Reichelt / achat local** : 35,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Fil souple H05V-K 1,5 mm² (bleu, marron, vert-jaune : 5 m de chaque), fil de signal 0,5 mm² (10 m), barrette de terre, tresse de masse, porte-fusible en ligne + fusible 1 A, embouts 1,5 mm², gaine thermorétractable, 8 écrous M3 | 1 | 35,00 € (estimé) | fils internes, barrette de terre, fusible de 1 A : Mekanika livre le boîtier câblé, sa nomenclature ne les liste pas |

**Motedis (motedis.fr)** : 28,81 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Vis DIN 912 M5x12 8.8 zinguée (réf. DIN912-vz-M5x12), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x12) | 1 | 6,67 € | nom dans la nomenclature Mekanika : DIN912 M5x12 Black screw |
| [Vis DIN 7380 / ISO 7380 M3x10, 8.8 zinguée (réf. DIN7380-vz-M3x10), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-7380/M3x10) | 1 | 5,33 € | nom dans la nomenclature Mekanika : ISO 7380 M3x10 Black Screw |
| [Écrou hexagonal DIN 934 M4, classe 8 zingué (réf. DIN934-ZN-M4), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-934-M4-M5-M6-M8-M10-and-M12/DIN-934-x-M4) | 3 | 0,81 € | nom dans la nomenclature Mekanika : Nut DIN934 M4 |
| [Vis tête fraisée six pans creux DIN 7991 / ISO 10642 M4x35, 8.8 zinguée (réf. DIN7991-vz-M4x35), sachet de 100](https://www.motedis.fr/fr/Vis-a-tete-fraisee-a-six-pans-creux-selon-DIN-7991/M4x35) | 1 | 16,00 € | nom dans la nomenclature Mekanika : TFHC M4x35 Black screw |

**TME (tme.eu/fr, Pologne, UE)** : 19,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Bossard B4X12/BN272 (réf. 1000195) : DIN 912 / ISO 4762 M4x12, acier 8.8 noirci, multiple de 100](https://www.tme.eu/fr/details/b4x12_bn272/boulons/bossard/1000195/) | 1 | 4,00 € | nom dans la nomenclature Mekanika : DIN912 M4x12 Black screw |
| [DREMEC 114X30 (TFF-M3X30/DR114) : entretoise hexagonale M3 femelle/femelle 30 mm, laiton nickelé, clé 5,5](https://www.tme.eu/fr/details/tff-m3x30_dr114/entretoises-metalliques/dremec/114x30/) | 10 | 4,30 € | nom dans la nomenclature Mekanika : Hex spacer M3x30 female/female |
| [DREMEC 114X08 (TFF-M3X8/DR114) : entretoise hexagonale M3 femelle/femelle 8 mm, laiton nickelé, clé 5,5](https://www.tme.eu/fr/details/tff-m3x8_dr114/entretoises-metalliques/dremec/114x08/) | 10 | 2,40 € | nom dans la nomenclature Mekanika : Hex spacer M3x8 female/female |
| [Kraftberg M3X4/ISO7380-1-A2 : vis tête bombée six pans creux M3x4, INOX A2 (classe non annoncée), multiple de 100](https://www.tme.eu/fr/details/m3x4_iso7380-1-a2/boulons/kraftberg/) | 1 | 2,00 € (estimé) | nom dans la nomenclature Mekanika : ISO 7380 M3x4 Black Screw |
| [Elesa+Ganter DVA.4-15-15-M4-10-55 : pied caoutchouc Ø15 x 15, goujon acier M4 x 10](https://www.tme.eu/fr/details/dva4-15-15-m4/jambes/elesa-ganter/dva-4-15-15-m4-10-55/) | 10 | 6,30 € | 4 pieds sous le boîtier de commande : ils l'encadrent sur les 2 traverses basses avant ; 6 de rechange |

**Reichelt / Conrad** : 17,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Prise encastrable 2P+T 16 A 250 V type E (française), montage panneau | 1 | 8,00 € (estimé) | nom dans la nomenclature Mekanika : Prise de façade 2P+T pour la Makita |
| Câble souple 4 conducteurs 0,5 mm² (LiYY ou H05VV-F), 5 m | 1 | 6,00 € (estimé) | nom dans la nomenclature Mekanika : Câble d'arrêt d'urgence 4 × 0,5 mm², 5 m |
| Presse-étoupe PG9 polyamide avec écrou, câble Ø4 à 8 mm | 4 | 3,00 € (estimé) | nom dans la nomenclature Mekanika : Presse-étoupes PG9 pour les câbles codeur |

**Reichelt (reichelt.com/fr)** : 11,90 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Multiprise 4 prises 2P+T (type E français) 16 A 3500 W](https://www.reichelt.com/fr/fr/shop/) | 1 | 11,90 € (estimé) | nom dans la nomenclature Mekanika : Power Distribution Unit 4-Way, 16A, 4000W |

**AliExpress / Amazon** : 9,92 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Convertisseur abaisseur 12/24 V → 5 V 5 A sortie USB-C | 1 | 9,92 € (estimé) | nom dans la nomenclature Mekanika : USB-C 24V to 5V 3A converter |

**Reichelt / Kubii** : 5,95 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Raspberry Pi Active Cooler officiel | 1 | 5,95 € (estimé) | nom dans la nomenclature Mekanika : Ventilateur actif Raspberry Pi 5 |

**Dold Mechatronik (aluprofile-express.de)** : 2,42 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Nutenstein mit Steg I-Typ Nut 6 M5, einschwenkbar, Federkugel (art. 62361-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M5) | 8 | 2,42 € | 118 en tout ; répartition indicative : 14 au chariot (10 nécessaires), 50 au portique, 46 au châssis, 8 au boîtier |

**JLCPCB** : 2,28 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [5 PCB 2 couches ≤ 100×100 mm, 1,6 mm, HASL (sans composants)](https://jlcpcb.com/) | 1 | 2,28 € (estimé) | nom dans la nomenclature Mekanika : PCB Custom for CNC Limit Switches |

**Total de la section, hors port : 885,06 €**
<!-- /achats:5-boitier -->

Si l'essai 1 bis a été fait, la carte PlanetCNC, les alimentations 24 V et 48 V et l'optocoupleur sont déjà là.

### Documents à joindre

Dans [`5-boitier/documents/`](5-boitier/documents/) :

| Fichier | À qui | Remarque |
|---|---|---|
| `Fab_Control_Unit_Base_v50_Base_t1.5mm_x1.step` et `Fab_Control_Unit_Cover_v14_Cover_t1.5mm_x1.step` | découpeur qui plie | tôle de 1,5 mm pliée ; le développé est à calculer par le découpeur ; **6 écrous à sertir M3 sur la base,** dans ses 6 trous de Ø4,22 ; aucun sur le capot |
| `liste-decoupe.csv` | découpeur | ces 2 références |
| `fab-fins-de-course-gerber.zip` | JLCPCB ou équivalent | circuit de 2 couches, 1,6 mm, sans composants : 5 exemplaires au minimum de commande |

Ces deux tôles sont les seules pièces qu'un découpeur sans plieuse ne peut pas faire. Les demander dans le même devis que le reste de l'acier, ou acheter un coffret du commerce ([boitier-commande.md](../docs/boitier-commande.md), dernière section).

### Montage

Il n'y a pas de chapitre du guide : Mekanika livre le boîtier monté. Les trois documents à suivre :

| Document | Ce qu'il donne |
|---|---|
| [boitier-commande.md](../docs/boitier-commande.md) | l'implantation, et les perçages à faire à la main, pièces en main |
| [plan-cablage.md](../docs/plan-cablage.md) | le câblage fil par fil, d'origine puis modifié |
| [carte-fins-de-course.md](../docs/carte-fins-de-course.md) | la carte des capteurs, à souder (6 embases NC3FAV, 2 borniers) |

Ordre conseillé :

1. **Souder la carte des fins de course.** Embases NC3FAV, et pas NC3FAV1 : ces dernières mettraient un signal au châssis.
2. **Présenter chaque composant dans la tôle avant de percer** : driver CL57T, alimentation 48 V, pont du rail DIN, prise de la Makita, 4 presse-étoupes, bouton marche, barrette de terre.
3. **Câbler la partie 24 V et la carte PlanetCNC,** avant de fixer l'alimentation 48 V, qui passe près de ses borniers.
4. **Câbler la puissance,** en 1,5 mm² : embase et fusible 10 A, interrupteur, contacteur, puis les alimentations 72 V et 48 V et le relais de la Makita. Pas de disjoncteur : le fusible de 10 A est la seule protection. Toutes les terres sur la barrette, et le 0 V de l'alimentation 24 V relié à cette barrette en un seul point.
5. **Câbler l'arrêt d'urgence, le bouton marche et le relais de la Makita** en suivant le tableau « Arrêt d'urgence et bouton marche » du plan de câblage, fil par fil : fusible de 1 A sur le +24 V qui part vers le bouton, diode sur chaque bobine.
6. **Régler :** les 4 drivers sur 6400 impulsions par tour, et sur 5 V s'ils ont un sélecteur de niveau des signaux ; le sélecteur secteur des alimentations 72 V et 48 V sur 230 V ; la sortie de l'alimentation 48 V sur 46 ou 47 V.
7. **Câbler les alarmes** des 4 drivers en série sur l'entrée IN4, en respectant la polarité de chaque sortie. Tout allant bien, mesurer la tension entre IN4 et GND : au-dessus de 0,8 V, la carte ne lit plus la boucle comme fermée, et il faut mettre 2 drivers sur IN4 et 2 sur IN3.

Trois règles : le driver CL57T ne se branche **jamais** sur le 72 V ; le 24 V reste hors contacteur, pour que la carte garde la position après un arrêt d'urgence ; le fusible de 10 A de l'embase protège tout, Makita comprise.

### Contrôles avant de continuer

À faire sans moteur branché, puis avec.

- [ ] Continuité de la terre entre la broche de terre de l'embase et la tôle, le capot et chaque alimentation.
- [ ] Tensions à vide : 24 V, 48 V (pas plus), 72 V.
- [ ] Le contacteur ne colle qu'après un appui sur le bouton marche, et retombe à l'arrêt d'urgence. Arrêt d'urgence relâché, rien ne repart seul.
- [ ] Arrêt d'urgence enfoncé : plus de 72 V ni de 48 V, plus de tension sur la prise de la Makita, mais la carte et le Pi restent alimentés.
- [ ] **Savoir ce que fait la Makita au réarmement.** Une lampe sur la prise à la place de la Makita : broche demandée dans le logiciel, enfoncer l'arrêt d'urgence, le relâcher, appuyer sur marche. Si la lampe se rallume, la Makita repartirait de même : arrêter la broche dans le logiciel, ou couper l'interrupteur de la Makita, avant chaque appui sur marche.
- [ ] Entre IN4 et GND, tout allant bien : moins de 0,8 V.
- [ ] PlanetCNC signale l'arrêt d'urgence, et l'alarme quand on débranche le codeur d'un driver.

## 6. Les câbles et les chaînes

Les chaînes porte-câbles de X et de Y, les câbles des moteurs, des codeurs et des capteurs, l'arrêt d'urgence sur le châssis.

### À acheter

<!-- achats:6-cables -->
**Reichelt (reichelt.com/be)** : 107,51 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Neutrik NC4MXX-B, fiche XLR 4 mâle de câble, noire](https://www.reichelt.com/be/fr/shop/produit/connecteur_de_cable_4_broches_avec_boitier_chrome_noir-414152) | 4 | 23,21 € | 4 fiches mâles à souder sur les fils des 4 moteurs |
| [Colliers de serrage 100×2,5 mm (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/collier%20100%202,5) | 1 | 1,98 € (estimé) | nom dans la nomenclature Mekanika : Cable Tie 100mm x 2.5 mm |
| [Colliers de serrage noirs 200×4,6 mm (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/collier%20200%204,8) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Cable Tie 200mm x 4.6 mm, Black |
| [Colliers de serrage blancs 368×4,8 mm (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/collier%20370) | 1 | 5,95 € (estimé) | nom dans la nomenclature Mekanika : Cable Tie 368mm x 4.8 mm, White |
| [Neutrik NC4MXX-B, fiche XLR 4 mâle de câble, noire](https://www.reichelt.com/be/fr/shop/produit/connecteur_de_cable_4_broches_avec_boitier_chrome_noir-414152) | 4 | 23,21 € (estimé) | bout des 4 câbles moteur, côté boîtier |
| [Neutrik NC4FXX-B, fiche XLR 4 femelle de câble, noire](https://www.reichelt.com/be/fr/shop/recherche/NC4FXX) | 4 | 25,79 € (estimé) | bout des 4 câbles moteur, côté moteur |
| [Neutrik NC3MXX, fiche XLR 3 mâle de câble](https://www.reichelt.com/be/fr/shop/recherche/NC3MXX) | 6 | 23,40 € (estimé) | une par câble de capteur, côté boîtier |

**Achat local (bricolage / grossiste électrique)** : 101,37 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Goulotte flexible fendue à visser 30 mm (31 x 33), L 500 mm, ex. Hager VK flex M5692](https://hager.com/fr-be/catalogue/produits/m5692-goulot-vk-flex-30-500mm) | 3 | 23,80 € (estimé) | nom dans la nomenclature Mekanika : Cable Trunking D31mm L500mm |
| Chemin de câbles tôle perforée acier galvanisé 100 x 50 mm, longueur 3 m, à recouper en 2 x 1,5 m | 1 | 39,67 € (estimé) | nom dans la nomenclature Mekanika : FAB - Steel cable tray 3000mm (2x1500mm) |
| Console / bras support pour chemin de câbles 100 mm | 2 | 11,90 € (estimé) | nom dans la nomenclature Mekanika : Steel cable tray cantilever arm |
| Gaine spiralée polyéthylène Ø 15 à 20 mm, 2 m (ou 2,5 m) | 1 | 6,00 € (estimé) | nom dans la nomenclature Mekanika : Gaine spiralée pour regrouper les câbles |
| Câble souple H05VV-F 3G1,5 mm², 6 m, avec fiche mâle 2P+T et prolongateur femelle 2P+T | 1 | 20,00 € (estimé) | de la prise du boîtier au chariot, par les deux chaînes |

**AliExpress** : 80,33 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Câble blindé souple 3×0,3 mm² pour chaîne porte-câbles (TRVVP), vendu au mètre](https://www.aliexpress.com/w/wholesale-rvvp-3-core-shielded-cable.html) | 25 | 24,79 € (estimé) | 25 m de câble blindé pour chaîne porte-câbles ; en couper un bout pour l'essai au banc |
| [Câble moteur blindé souple 4×1,0 mm² (TRVVP, pour chaîne porte-câbles), au mètre](https://www.aliexpress.com/w/wholesale-trvvp-4-core-1mm-shielded-cable.html) | 4 | 11,11 € (estimé) | nom dans la nomenclature Mekanika : Motor cable X 340cm, Red (Fab) |
| [Câble moteur blindé souple 4×1,0 mm² (TRVVP, pour chaîne porte-câbles), au mètre](https://www.aliexpress.com/w/wholesale-trvvp-4-core-1mm-shielded-cable.html) | 4 | 11,11 € (estimé) | nom dans la nomenclature Mekanika : Motor cable Y1 340cm, Green (Fab) |
| [Câble moteur blindé souple 4×1,0 mm² (TRVVP, pour chaîne porte-câbles), au mètre](https://www.aliexpress.com/w/wholesale-trvvp-4-core-1mm-shielded-cable.html) | 6 | 16,66 € (estimé) | nom dans la nomenclature Mekanika : Motor cable Y2 530cm, Yellow (Fab) |
| [Câble moteur blindé souple 4×1,0 mm² (TRVVP, pour chaîne porte-câbles), au mètre](https://www.aliexpress.com/w/wholesale-trvvp-4-core-1mm-shielded-cable.html) | 6 | 16,66 € (estimé) | nom dans la nomenclature Mekanika : Motor cable Z 570cm, Blue (Fab) |

**Motedis (motedis.fr)** : 77,17 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Chaîne porte-câbles CK 24 largeur 60 mm (24 × 60 int., 32 × 75 ext., pas 44 mm), sachet de 1 m : 3 sachets pour les chaînes X et Y](https://www.motedis.fr/fr/Chaine-porte-cables-CK-24-1-sachet-24-maillons-longueur-1m) | 3 | 63,06 € | 3 sachets de 1 m : 1,2 m pour la chaîne de X, le reste pour celle de Y |
| [Éléments de connexion de la chaîne CK 24 largeur 60 mm : 2 paires (une par chaîne)](https://www.motedis.fr/fr/Chaine-porte-cables-CK-24-1-sachet-24-maillons-longueur-1m) | 2 | 7,44 € | une paire d'embouts par chaîne |
| [Vis DIN 912 M6x12 8.8 zinguée (réf. DIN912-vz-M6x12), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M6x12) | 1 | 6,67 € | 8 pour les supports de chaîne et les chemins de câbles |

**StepperOnline (entrepôt DE)** : 47,44 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Câbles codeur longs StepperOnline : 4 × CE5M (4,7 m)](https://www.omc-stepperonline.com/fr/4-7m-185-cable-d-extension-d-encodeur-pour-moteur-pas-a-pas-en-boucle-fermee-ce5m) | 4 | 47,44 € (estimé) | 4 câbles de 4,7 m, qui remplacent ceux de 1,7 m des kits |

**Dold Mechatronik (aluprofile-express.de)** : 18,76 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Abdeckprofil Kunststoff NBR I-Typ Nut 6, ca. 1000 mm (art. 62491)](https://www.aluprofile-express.de/Abdeckprofil-Kunststoff-NBR-I-Typ-Nut-6-ca-1000-mm) | 1 | 5,94 € | nom dans la nomenclature Mekanika : Cable Cover for I-type 6 Profile (2m) |
| [Nutenstein mit Steg I-Typ Nut 6 M4, einschwenkbar, Federkugel (art. 62347-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M4) | 24 | 11,61 € | nom dans la nomenclature Mekanika : I-Type Sliding Nut M4 |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 4 | 1,21 € | 232 en tout ; répartition indicative : 10 au chariot (6 nécessaires), 18 au portique, 176 au châssis, 24 aux crémaillères, 4 aux câbles |

**Amazon.fr (optionnel, décoratif)** : 7,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle aluminium anodisé M3, assortiment multicolore (~100 pcs), part au prorata](https://www.amazon.fr/s?k=rondelle+aluminium+anodis%C3%A9+M3) | 2 | 1,40 € (estimé) | nom dans la nomenclature Mekanika : Coloured Washer M3 - Blue |
| [Rondelle aluminium anodisé M3, assortiment multicolore (~100 pcs), part au prorata](https://www.amazon.fr/s?k=rondelle+aluminium+anodis%C3%A9+M3) | 3 | 2,10 € (estimé) | nom dans la nomenclature Mekanika : Coloured Washer M3 - Green |
| [Rondelle aluminium anodisé M3, assortiment multicolore (~100 pcs), part au prorata](https://www.amazon.fr/s?k=rondelle+aluminium+anodis%C3%A9+M3) | 3 | 2,10 € (estimé) | nom dans la nomenclature Mekanika : Coloured Washer M3 - Red |
| [Rondelle aluminium anodisé M3, assortiment multicolore (~100 pcs), part au prorata](https://www.amazon.fr/s?k=rondelle+aluminium+anodis%C3%A9+M3) | 2 | 1,40 € (estimé) | nom dans la nomenclature Mekanika : Coloured Washer M3 - Yellow |

**Impression 3D maison (filament PETG)** : 0,85 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Clip porte-câbles pour rainure 6 mm, PETG 1,3 g/pièce (cad/impression-3d/clip-porte-cables-rainure-6_x18.stl)](https://www.3djake.fr/prusa/prusament-petg-shimmering-violet-nfc) | 18 | 0,85 € (estimé) | nom dans la nomenclature Mekanika : SPT - Cable Holder 3d Print |

**Total de la section, hors port : 440,43 €**
<!-- /achats:6-cables -->

- **Chaîne porte-câbles : 3 sachets de 1 m et 2 paires d'embouts,** pour 1,2 m sur X et environ 1,2 m sur Y. Le sachet de 1 m était en rupture chez Motedis le 12 décembre 2026. À la réception, présenter un embout sur un support de chaîne : ses trous doivent tomber dans la fente de 5,6 × 67 mm.
- **Chaîne imprimée en 3D à la place :** c'est possible, et ça retire environ 70 € d'achats (les deux lignes Motedis ci-dessus, qui restent comptées dans le budget). Il faut 1,2 m pour X et environ 1,2 m pour Y. Ce que le modèle choisi doit respecter :
  - **passage intérieur** d'au moins 25 × 50 mm, celui de la chaîne d'origine Mekanika ;
  - **largeur hors tout** de 75 mm au plus, comme la chaîne chiffrée (les supports acier font 80 mm de large) ;
  - **embouts** percés de 2 trous M5 dans l'axe de la chaîne, espacés de 60 mm au plus : ils tombent dans la fente de 5,6 × 67 mm du support acier (relevée sur le DXF) ;
  - **rayon de courbure :** non vérifié ici. Il dépend de l'écart de hauteur entre le chemin de câbles et le support mobile, à mesurer une fois le portique monté, avant d'imprimer toute la longueur.
- **Câbles codeur : mesurer avant de commander.** La liste prend 4 câbles CE5M de 4,7 m, qui remplacent ceux de 1,7 m des kits : 5 m utiles avec les fils du moteur. Poser une ficelle sur le trajet de chaque câble, de son moteur au boîtier en passant par les chaînes. Au-delà de 5 m, il faut rallonger soi-même en câble blindé.
- **Fiches XLR 4 :** 4 mâles au bout des câbles côté boîtier, 4 femelles au bout côté moteur, 4 mâles sur les fils des moteurs. L'axe Z passe lui aussi en XLR 4 : le connecteur Micro-Fit du kit d'origine n'accepte pas un câble de 1,0 mm².
- **Fiches XLR 3 :** 6 mâles, une par câble de capteur, côté boîtier.
- **À la réception des moteurs :** s'ils arrivent avec une fiche ronde déjà montée sur leurs fils, la couper pour souder la XLR. Vérifier aussi que le câble moteur passe dans le serre-câble des XLR (8 mm de diamètre au plus).
- **Ne jamais brancher ni débrancher un moteur sous tension :** le driver n'y survit pas, et ces fiches ne sont pas faites pour couper du courant.

### Documents à joindre

Dans [`6-cables/documents/`](6-cables/documents/) : `clip-porte-cables-rainure-6_x18.stl`, à imprimer 18 fois ([cad/impression-3d/](../cad/impression-3d/README.md)). Le reste s'achète sur catalogue.

### Montage

Chapitres [9](https://support.mekanika.io/products/fab-cnc/assembly-guide/9-cable-management) et [11](https://support.mekanika.io/products/fab-cnc/assembly-guide/11-machine-connection) du guide.

| Étape | Guide | Ce qu'on monte, et ce qui change |
|---|---|---|
| 6.1 | 9, étapes 1 et 2 | **Les supports de chaîne** à leur place définitive (2 d'entre eux ont servi de cale en 4.1). Un sur le flasque gauche du portique, tourné vers le haut, avec les 2 vis M6×20 et les 2 écrous frein de l'étape 4.1. Un sur les 2 tiges filetées des entretoises de 90 mm du chariot, tourné vers le haut, serré par les 2 écrous frein laissés en attente à l'étape 1.3 (le guide y met 2 vis M6×12). Deux à l'arrière du portique, tournés vers le bas, sur les 4 écrous coulissants mis en attente pour eux à l'étape 2.3 (4 × M6×12) : ils portent le chemin de câbles de X, attaché par des colliers croisés. |
| 6.2 | 9, étape 3 | **Le chemin de câbles de Y** entre le pied avant et le pied du milieu, à 150 mm sous le longeron. Le guide le met entre le pied du milieu et le pied arrière : l'écart est le même. |
| 6.3 | 9, étapes 4 à 6 | **Les chaînes.** Celle de Y fait environ 1,2 m au lieu de 1,9 m. Son bout fixe est au milieu de la course, environ 0,7 m derrière le pied avant. Vérifier qu'elle suit le portique d'un bout à l'autre avant de serrer. |
| 6.4 | 9, étapes 10b à 13 | **Les câbles,** dans l'ordre du guide : Z, puis Y2 et X+, puis X, Y1 et X−, puis les capteurs Y. Regrouper au bout de l'axe Y dans la gaine spiralée. Chaque câble codeur suit son câble moteur ; blindage relié d'un seul côté, au boîtier. La rallonge secteur de la Makita suit le câble de Z par les deux chaînes. |
| 6.5 | 9, étapes 14 à 16 | **La boîte de l'arrêt d'urgence** à l'avant gauche, câble vers le bas ; les goulottes ; le fil de terre du châssis. |
| 6.6 | 11 | **Le boîtier posé à plat** sur les 2 traverses basses avant, la multiprise, les branchements. Pas de boîtier de variateur. |

Brochage des fiches XLR 4, identique aux deux bouts : A+ sur la broche 2, A− sur la 1, B+ sur la 3, B− sur la 4.

### Contrôles avant de continuer

- [ ] Portique et chariot poussés à la main sur toute leur course : aucune chaîne ne se tend, ne frotte ni ne se coince.
- [ ] Chaque câble est repéré aux deux bouts (X, Y1, Y2, Z).
- [ ] Continuité de chaque conducteur de chaque câble moteur, et aucun court-circuit entre conducteurs ni avec le blindage.
- [ ] Le châssis est relié à la terre du boîtier.

## 7. La mise en route et le martyr

### À acheter

<!-- achats:7-mise-en-route -->
**Leroy Merlin (retrait en magasin)** : 49,90 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Panneau MDF 18 mm 2500×1220 mm (réf. 69130586) | 1 | 49,90 € (estimé) | coupé à 1500 mm : le morceau de 1500 × 1220 fait le martyr, celui de 1000 × 1220 attend l'agrandissement |

**AliExpress** : 30,34 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Palpeur d'outil Z à course ressort, 24 V, 3 fils, répétabilité 0,002 mm](https://fr.aliexpress.com/item/1005012109557514.html) | 1 | 30,34 € (estimé) | vérifier qu'il fonctionne en 5 V |

**Quincaillerie / négoce (Rampa SKD acier ou équivalent)** : 17,50 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Inserts à visser acier zingué M8, pour bois et MDF, 15 mm de long au plus | 25 | 17,50 € (estimé) | pour les brides de serrage |

**Dold Mechatronik (aluprofile-express.de)** : 10,80 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 36 | 10,80 € (estimé) | à joindre à la commande de profilés de la section 3, pour ne pas payer un second port |

**Motedis (motedis.fr)** : 8,27 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle DIN 9021 M6, acier zingué (réf. DIN9021-ZN-M6), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M6) | 4 | 1,60 € | à joindre à la commande de visserie Motedis |
| [Vis DIN 7380 / ISO 7380 M6x16, 8.8 zinguée (réf. DIN7380-vz-M6x16), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-7380/M6x16) | 1 | 6,67 € | 35 vis du martyr : tête basse, à 5 mm sous la surface ; à joindre à la commande de visserie Motedis |

**Achat local (bricolage / grossiste électrique)** : 2,98 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Chute de MDF ou contreplaqué ~300 x 300 mm | 1 | 2,98 € (estimé) | nom dans la nomenclature Mekanika : Square Plate - First CNC Test |

**Total de la section, hors port : 119,79 €**
<!-- /achats:7-mise-en-route -->

La licence PlanetCNC, comptée en section 5, devient indispensable ici : sans elle, un programme s'arrête après 25 lignes.

### Premiers mouvements

Dans l'ordre de [reglages-planetcnc.md](../docs/reglages-planetcnc.md), « Premier essai » :

1. **Pignons débrayés** de la crémaillère, ou vitesse très basse.
2. **Chaque capteur** essayé à la main avec un objet en acier : l'entrée change d'état.
3. **L'arrêt d'urgence :** la puissance tombe et le logiciel le signale.
4. **Chaque axe :** 10 mm pour le sens, puis 100 mm pour la distance. X : 320 pas par mm ; Z : 1280 ; Y : 271,7 dans le profil, 271,62 par le calcul. L'écart fait 0,3 mm par mètre : le départager en mesurant un déplacement de 1 m.
5. **Les deux moteurs Y tournent dans le même sens,** vus du portique. Sinon, le portique se met en travers : essayer d'abord à très basse vitesse.
6. **Course de Y :** avancer doucement vers l'arrière, noter la position 10 mm avant la butée, et la saisir comme limite logicielle (environ 1170 mm, au lieu de 2700 dans le profil).
7. **Course de Z :** vérifier que la limite basse est celle calculée à l'essai au banc (section 1 bis, étape 9), et non le 0 du profil.
8. **Prise d'origine,** la main sur l'arrêt d'urgence, puis mise d'équerre du portique. Pour les premières, baisser la vitesse d'approche à 500 mm/min : à 2000 mm/min, un axe met environ 2 mm à s'arrêter, et les capteurs ne préviennent que 2 à 3 mm avant les butées.
9. **Un dessin au feutre** fixé à la place de la Makita : un carré de 300 mm et ses diagonales. Elles doivent être égales à 0,5 mm près.

### Le martyr

1. **Couper le panneau** de MDF de 18 mm à 1500 mm : le morceau de 1500 × 1220 mm fait le martyr, celui de 1000 × 1220 attend l'agrandissement.
2. **Le poser :** son bord avant à ras de la face avant de la traverse avant, centré en largeur. Il reste 95 mm de vide de chaque côté, entre le panneau et les longerons : le panneau de 1220 mm ne les atteint pas. Son bord arrière tombe au milieu de la traverse 60×60 de la jonction ; l'autre moitié de cette traverse portera le panneau de l'agrandissement.
3. **Tracer 7 rangées de 5 vis,** une par rainure du dessus des traverses : 2 rainures sur les traverses 60×60 avant et du milieu, 1 sur chaque 30×60, 1 seule sur celle de la jonction. Depuis le bord avant, environ : 15, 45, 398, 750, 780, 1133 et 1485 mm. Relever ces cotes sur la machine plutôt que sur ce texte. Aucune vis dans les longerons.
4. **Lamer à Ø20 sur 10 mm de profondeur,** percer à Ø6,5. Vis à tête bombée M6×16 (clé Allen de 4) et rondelle large : l'ensemble fait 4,9 mm de haut, le dessus de la tête reste à **5 mm sous la surface**, et il reste 8 mm de MDF sous la rondelle. Ne pas prendre ici les vis à tête cylindrique des autres sachets : leur tête de 6 mm arriverait à 2,4 mm de la surface, trop près d'une fraise après quelques surfaçages.
5. **Mesurer la profondeur de la rainure** des traverses (jauge du pied à coulisse) avant de serrer : la vis y descend de 6,4 mm et ne doit pas toucher le fond, sinon elle ne serre pas le panneau. Si la rainure fait moins de 7 mm, ajouter une rondelle sous la tête. Il faut 35 vis, 35 rondelles larges et 35 écrous coulissants.
6. **Poser les 25 inserts M8** pour les brides, loin des vis.
7. **Surfacer** le martyr avec la machine : c'est ce qui le rend parallèle aux axes.

### La Makita et le palpeur

- La Makita se branche sur la prise du boîtier, commandée par la sortie OUT1 à travers le relais de 25 A. Sa vitesse se règle à sa molette.
- Vérifier que le palpeur d'outil fonctionne en 5 V avant de le câbler sur l'entrée IN1.

### Première découpe

Une chute de MDF ou de contreplaqué de 300 × 300 mm, bridée. Fraise de 6 mm, passes de 3 mm, 1500 mm/min pour commencer. Mesurer la pièce : un carré de 100 mm doit faire 100 mm à 0,2 mm près dans les deux sens.

## Ce qui a été vérifié

Deux relectures, le 12 puis le 13 décembre 2026, sur les fichiers de ce dépôt, le guide officiel (ses 97 étapes), les fichiers 3D officiels et les sites joignables. **Aucune pièce n'a été achetée, montée ni essayée.**

| Vérification | Résultat |
|---|---|
| Régénération de la liste d'achat, des commandes et du dossier de découpe à partir de leurs sources | identiques aux fichiers du dépôt avant correction |
| Ouverture de tous les DXF, unités, dimensions hors tout | conformes à `cad/steel/*/parts.csv`, tous en millimètres |
| Les 13 plaques plates réextraites des fichiers 3D officiels (13 décembre) | identiques aux DXF du dépôt, entité par entité |
| Trous des plaques comparés aux pièces qui s'y fixent (patins HGH20CA et HGW20CC, logement DSG16H, paliers FK12 et FF12, moteurs, bouts des profilés) | tous les entraxes concordent |
| Quantités de chaque étape du guide, additionnées, comparées à la liste d'achat (refait vis par vis le 13 décembre) | couvertes, une fois les corrections ci-dessous faites |
| Capteurs, butées et course de l'axe Z, relevés sur le modèle 3D officiel et sur les DXF (13 décembre) | cohérents avec le profil PlanetCNC de Mekanika : il suppose 215 mm de course sous le capteur, le modèle en donne 216 |
| Dépassement des capteurs (30 mm) et des butées (31 mm sur X, 26 mm sur Y), comparé au contour du gabarit officiel `FAB_Mounting_Gauge.dxf` | identiques à 0,1 mm près : encoche de 30 mm, doigts de 31 et 26 mm |
| Vue 3D de la demi-Fab, corrigée puis recomptée pièce par pièce (13 décembre) | 8 goussets, 18 cornières de 30, 28 cornières de 60 (26 au châssis, 2 au portique) et 140 rondelles larges au châssis : les nombres de la liste d'achat. Rails de l'axe Z de 300 mm à 5 vis, martyr de 1500 mm |
| Somme des 8 listes d'achat par section, plus les ports | égale au total de la nomenclature, au centime près |
| Prix et stock de 35 lignes chez Motedis et StepperOnline, relus sur les fiches (12 décembre) | 30 conformes, 4 prix changés (+5,54 € en tout), 1 estimation remplacée par des références réelles |

### Erreurs trouvées et corrigées le 12 décembre

- **Deux taraudages faux dans la liste de découpe.** Le trou de Ø10,2 des flasques du portique était donné « à tarauder M12 », et les 4 trous de Ø4,3 des plaques d'entraînement « à tarauder M5 ». Ce sont des trous de passage : la vis de pivot à épaulement Ø10 dans le premier cas, les vis M4 des paliers FF12 dans le second. Taraudés, ils auraient rendu les 4 pièces inutilisables.
- **Fiches XLR des câbles moteur** (≈ 43 €) : Mekanika livre ses câbles avec leurs fiches ; la liste d'achat prenait le câble au mètre sans les fiches de bout de câble.
- **Fixation du martyr** (≈ 12 €) : les écrous coulissants et les rondelles, que Mekanika fournit avec son martyr et non avec la machine.
- **Gaine spiralée** (≈ 6 €) : utilisée par le guide, absente de la nomenclature.
- **Un sachet de vis M4×16 en trop** (7 €) : elles ne servent qu'au boîtier du variateur, qui n'est pas construit.
- **Câbles codeur :** ce ne sont pas des rallonges, mais des câbles qui remplacent celui du kit.

### Erreurs trouvées et corrigées le 13 décembre

**Dans le dossier de découpe.** Les formes et les quantités étaient justes ; c'est le message au découpeur qui ne l'était pas.

- **Petits trous passés sous silence.** Presque toutes les plaques ont des trous plus petits que l'épaisseur de la tôle (Ø4,3 à Ø6,6 dans le 8 mm, Ø5,5 à Ø8,5 dans le 10 mm), qu'un laser ne perce pas toujours. Le message n'en signalait que deux. La liste de découpe les compte maintenant pièce par pièce.
- **Reprises oubliées dans le message :** les 6 écrous à sertir M3 de la base du boîtier et les 12 fraisures des plaques de roulette.
- **Plaque de broche mal décrite.** Elle était donnée « percée pour une broche de Ø80 » : elle n'a pas d'alésage, et ses 8 trous de Ø9 sont des dégagements pour des têtes de vis, pas des trous de fixation.
- **Logo de la plaque arrière :** 74 000 points dans le DXF, de quoi faire refuser le fichier par un outil de devis en ligne. Ramené à 972 points, à 0,02 mm près.

**Dans la liste d'achat** (+ 126 € en tout).

- **2 cornières de 60 manquaient :** 28 nécessaires pour 26 achetées. 30 maintenant.
- **Entretoises de 90 mm du chariot :** les douilles achetées sont lisses, les vis M6×12 du guide n'y tiennent rien. Remplacées par une tige filetée qui les traverse.
- **Butées en caoutchouc :** leur goujon de 20 mm était trop court pour l'axe X, où le chariot aurait atteint le palier de la vis avant la butée. Remplacées par des butées à trou taraudé sur un goujon de 50 mm.
- **Arrêt d'urgence :** le bouton était acheté sans sa boîte.
- **Moteur Z :** le connecteur Micro-Fit d'origine n'accepte pas le câble de 1,0 mm². Il passe en XLR 4, comme les trois autres.
- **Manquaient aussi :** les 6 fiches XLR 3 des câbles de capteurs, la rallonge secteur de la Makita, les fils de câblage du boîtier, la barrette de terre, un fusible de 1 A.
- **Trop justes :** les vis M6×16 (2 de reste sur 200), les rondelles larges M6, les écrous frein M5 et M6. Un lot de plus de chaque.
- **Vis des plaques de roulette :** M6×20 au lieu de M6×16, qui ne prenaient que 8 mm dans l'aluminium.
- **Câbles codeur :** 4 câbles de 4,7 m, ceux de 2,7 m étaient trop courts pour X et Y1.
- **Retiré :** le disjoncteur de 15 A, qui n'a ni perçage ni utilité derrière un fusible de 10 A.

**Dans les instructions de montage.**

- **Capteur de l'axe Z :** sa cible est l'entaille du coin de la plaque Z, pas son bord haut, et il dépasse de 30 mm. Une première rédaction du 13 décembre donnait un réglage faux, corrigé le même jour en relisant le DXF.
- **Vis M5×20 :** la notice les disait sans usage. Elles fixent les deux logements d'écrou des vis à billes.
- **Plaque de broche :** elle se visse seule, en M6×16 avec rondelle ; des vis plus longues auraient touché les patins.
- **Martyr :** le panneau de 1220 mm n'atteint pas les longerons, donc aucune vis dans les profilés latéraux ; un lamage de 5 mm ne noyait pas les têtes ; les vis M6×25 auraient touché le fond des rainures. Vis à tête bombée M6×16 dans des lamages de 10 mm : têtes à 5 mm sous la surface. Le panneau se coupe à 1500 mm et non à 1250.
- **Essai au banc :** sans 4 ponts de fil, le logiciel serait resté en arrêt d'urgence ; il manquait aussi le câble USB, la carte SD et le petit matériel, achetés seulement en section 5.
- **Étapes incomplètes :** alignement des paliers du bloc pignon (4.2), montage du chariot sur le portique quand l'axe Z est déjà en place (2.11), position des traverses basses (3.3), butées (4.8).

**Dans le câblage.**

- **La Makita peut repartir au réarmement** après un arrêt d'urgence, si la broche est restée demandée dans le logiciel. Un câblage qui l'empêche a été étudié, puis écarté à votre demande : l'affleureuse est provisoire. Le câblage reste le plus simple, et un contrôle de la section 5 montre ce qui se passe ([plan-cablage.md](../docs/plan-cablage.md), « Makita »).
- **Le 0 V du 24 V n'était pas relié à la terre,** et le fil qui part vers le bouton d'arrêt d'urgence n'avait pas de fusible.
- **« Retenir la plaque à la main »** pour essayer la boucle fermée : retiré. Ce moteur pousse plus de 300 kg.

Total de la demi-Fab après ces corrections : **≈ 5 950 € TTC**, au lieu de 5 830 € le 12 décembre et de 5 774 € avant. Le 14 décembre, le pignon-poulie renforcé (v3, fait sur plan) l'a porté à ≈ 6 280 €. Le 15 décembre, la pièce d'origine achetée chez Mekanika (devis S34566, acier trempé) l'a ramené à ≈ 6 230 €, puis les poulies moteur livrées finies (Z24.de, à la place de la rainure faite par un atelier) l'ont porté à ≈ 6 270 €. Enfin, le devis Mekanika complété (crémaillères de 1 m et de 500 mm, vis à billes X, entretoises, vis à épaulement et ressorts d'origine : 1 105,37 € TTC port compris) l'a ramené à ≈ 6 210 €. Le 18 décembre, l'alimentation 72 V vendue en Europe (Ampul, à la place du générique AliExpress) l'a porté à **≈ 6 460 €**.

### Choix faits pendant la relecture, à valider

| Choix | Pourquoi | Ce que ça change pour vous |
|---|---|---|
| Moteur Z en XLR 4 | le Micro-Fit n'accepte pas le câble | une paire de fiches en plus, plus de pince à sertir spéciale |
| Pas de disjoncteur | pas de place prévue, pas d'utilité | le fusible de 10 A de l'embase est la seule protection |
| Butées à trou taraudé sur goujon M8 | réglage du guide impossible autrement | un goujon à couper et à coller par butée |
| Entretoises de 90 mm sur tige filetée | les douilles du commerce sont lisses | 2 tiges M6 de 115 mm à couper |
| Martyr de 1500 × 1220 mm | il porte sur 5 traverses au lieu de 4 | le reste du panneau fait 1000 mm, pour l'agrandissement |
| Vis du martyr à tête bombée | une tête cylindrique resterait à 2,4 mm de la surface | un sachet de vis en plus (7 €) |
| Support de la Makita commandé en premier, percé à la main | ses cotes ne sont connues qu'à la réception | deux perçages à faire soi-même |

## Ce qui reste à vérifier

| Point | Pourquoi ce n'est pas fait | Quand le faire |
|---|---|---|
| Prix et stock chez Dold, Sorotec, TME, Reichelt, PlanetCNC, AliExpress, Audiophonics | sites non joignables depuis l'environnement où cette notice a été écrite ; les prix datent du chiffrage de novembre | au panier, avant chaque commande |
| Port d'un petit colis chez les deux boutiques Dold, port d'un kit seul chez StepperOnline | même raison | au panier, pour le pilote |
| Prix de l'acier découpé (≈ 590 € estimés, fourchette 320 à 850 €) | seul un devis le donnera | dès maintenant |
| TVA des prix StepperOnline | les fiches ne disent pas si le prix est hors taxes | au panier |
| Lignes ajoutées le 13 décembre (≈ 120 € : boîte d'arrêt d'urgence, butées à trou taraudé, fiches XLR 3, tiges filetées, rallonge, petit matériel de câblage) | références à choisir, prix estimés | à la commande |
| Vis à billes : cotes des bouts usinés, sens de l'écrou | aucun vendeur arrêté | par écrit, avant l'achat |
| Support Ø65 de la Makita : largeur, trous, et hauteur atteinte par la fraise | dépend du modèle acheté ; les cotes d'atteinte sont calculées sur une silhouette approximative | à la réception, étape 1.12 |
| Dépassement de 30 mm des capteurs, course de 216 mm de l'axe Z | relevés sur le modèle 3D officiel et les DXF, pas sur une machine ; le guide n'écrit pas la cote | à la main, étapes 1.13 et 4.8 |
| Profondeur des taraudages du logement d'écrou DSG16H (vis M5×20) | fiche non lue | à la réception, étape 1.4 |
| Douilles Motedis de 40 et 50 mm : lisses, diamètre extérieur de 12 mm au plus | la fiche ne donne pas les diamètres | à la réception |
| Accouplement de l'axe X avec un arbre de moteur de 37 mm ; épaisseur de la bride des moteurs NEMA 34 | plans du moteur non joignables | à la réception, étapes 2.9 et 4.3 |
| Fiches déjà montées sur les moteurs, connecteurs des câbles codeur longs, diamètre du câble moteur | fiches techniques non joignables | avant la section 6 |
| Sélecteur 5 V / 24 V et bornes des drivers ; tension de la boucle d'alarme | notice de la version livrée non lue | sections 1 bis et 5 |
| Ce que fait PlanetCNC de la sortie broche après un arrêt d'urgence | non vérifié | essai à la lampe, section 5 |
| Démarrage de l'image Mekanika sur un Raspberry Pi 5 ; prise d'origine de l'axe Z seul | image prévue pour le Pi 4B ; logiciel non essayé | section 1 bis |
| Longueur réelle de la crémaillère Mekanika de 500 mm (502,7 mm de libre) | non communiquée | à la réception, avant la section 4 |
| Entraxe des embouts de la chaîne porte-câbles | la fiche ne le donne pas | à la réception |
| Profondeur des rainures des profilés Dold (vis du martyr) | plan non joignable | section 7 |
| Dimensions des composants ajoutés dans le boîtier | relevées de mémoire des catalogues | pièces en main, avant de percer |
| Entraxe de la platine des roulettes FM-60 (58 mm) | lu sur le plan PDF de Motedis, pas mesuré | à la réception, section 3 |
