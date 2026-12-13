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
| [1. Le chariot et l'axe Z](#1-le-chariot-et-laxe-z) | 493,80 € |
| [1b. Essai du chariot au banc (facultatif)](#1b-essai-du-chariot-au-banc-facultatif) | 200,36 € |
| [2. Le portique (axe X)](#2-le-portique-axe-x) | 819,40 € |
| [3. Le châssis sur roulettes](#3-le-châssis-sur-roulettes) | 1 303,38 € |
| [4. Le portique sur le châssis et l'axe Y](#4-le-portique-sur-le-châssis-et-laxe-y) | 1 506,91 € |
| [5. Le boîtier de commande](#5-le-boîtier-de-commande) | 653,27 € |
| [6. Les câbles et les chaînes](#6-les-câbles-et-les-chaînes) | 377,45 € |
| [7. La mise en route et le martyr](#7-la-mise-en-route-et-le-martyr) | 113,12 € |
| Frais de port, toutes commandes | 359,90 € |
| **Total de la demi-Fab** | **5 827,59 €** |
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
| Dold Mechatronik (aluprofile-express.de) | 89,16 € | estimé | 1 | 1 021,42 € |
| Dold Mechatronik | 58,41 € | lu | 1 | 696,00 € |
| StepperOnline (entrepôt DE) | 52,00 € | estimé | 1 | 390,11 € |
| Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire | 44,63 € | estimé | 1 | 541,31 € |
| Sorotec | 30,40 € | lu | 1 | 866,67 € |
| AliExpress (vendeur entrepôt UE si dispo) | 19,83 € | estimé | 1 | 109,10 € |
| PlanetCNC (planet-cnc.com) | 14,88 € | estimé | 1b | 225,60 € |
| AliExpress | 9,92 € | estimé | 1 | 335,18 € |
| JLCPCB | 7,93 € | estimé | 5 | 2,28 € |
| Bits and Parts (bitsandparts.nl) | 7,88 € | estimé | 4 | 11,31 € |
| TME (tme.eu/fr, Pologne, UE) | 7,08 € | lu | 1 | 136,36 € |
| Audiophonics (Bordeaux) | 6,90 € | estimé | 1b | 39,90 € |
| Reichelt (reichelt.com/be) | 6,89 € | estimé | 1b | 216,95 € |
| Amazon.fr (optionnel, décoratif) | 3,99 € | estimé | 6 | 7,00 € |
<!-- /ports -->

Ce qu'il faut en retenir :

- **Sans surcoût quand on les coupe :** Motedis (port gratuit au-delà de 27,77 €), AliExpress (port par vendeur de toute façon), les achats en magasin.
- **Peu de surcoût :** TME (7,08 € par commande) et Sorotec (barème lu : de 8,97 à 30,15 € selon le poids ; un petit colis coûte une dizaine d'euros).
- **Surcoût inconnu, à lire au panier :** les deux boutiques Dold (leurs ports chiffrés, 58 € et 89 €, sont ceux des gros colis de crémaillères et de profilés), StepperOnline (52 € lus pour les 4 kits ensemble) et le découpeur laser, qui facture en plus une mise en route par commande.
- **À ne jamais couper :** la commande de profilés (colis de 53 kg) et, sauf pour le lot pilote du chariot, l'acier découpé.

**Mon conseil :** faire le chariot en lot pilote (section 1), puis commander tout le reste par fournisseur, comme dans [`bom/variantes/demi-fab/commandes/`](../bom/variantes/demi-fab/commandes/README.md). Le pilote coûte quelques ports en plus, de l'ordre de 50 à 100 € au total (estimation, deux barèmes n'ont pas pu être lus). En échange, il valide le découpeur, le guidage et toute la chaîne électronique avant d'engager les 5 000 € restants.

**À lancer en même temps que la section 1, parce que les délais sont longs :**

- le devis du **pignon-poulie** et du brochage des poulies moteur ([fiche pour l'atelier](../docs/pignon-poulie.md)) : l'usinage prend plusieurs semaines, et c'est la pièce la plus risquée de la machine ;
- le devis de découpe laser du **lot complet**, pour connaître le vrai prix de l'acier (≈ 590 € estimés) ;
- la confirmation écrite de Sorotec sur les rails de 1500 mm aboutables (point 12 de [budget.md](../docs/budget.md)) ;
- la recherche d'une crémaillère provisoire de 0,5 m conforme ([demi-fab.md](../docs/demi-fab.md), « Crémaillères »).

## 0. Avant de commencer

### Outillage

| Pour | Outils |
|---|---|
| Visser | clés Allen de 2 ; 2,5 ; 3 ; 4 et 5 mm (de bonne qualité : il y a plusieurs centaines de vis) ; clés plates de 7, 8, 10, 13, 14 et deux de 17 ; une clé dynamométrique pour l'écrou M10 du pignon (10 N·m) |
| Mesurer | pied à coulisse de 150 mm avec jauge de profondeur, équerre, réglet, mètre, niveau |
| Reprendre l'acier | taraud M6 et tourne-à-gauche, forets (dont 5 mm), fraise à 90°, lime, perceuse à colonne de préférence |
| Entretenir | pompe à graisse pour les graisseurs des patins |
| Câbler | multimètre, fer à souder, pince à dénuder, pince à sertir pour cosses isolées et embouts, pince à sertir Micro-Fit, foret étagé et scie cloche pour le boîtier |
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
- **Vis à billes :** la longueur hors tout, et le diamètre des deux bouts usinés (voir section 1).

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

**Ce qu'elle ne prouve pas :** le pignon-poulie usiné et l'entraînement par crémaillère (le point le plus risqué), les poulies moteur brochées, l'équerrage du châssis, la vis à billes de 1500 mm, les moteurs NEMA 34 sous 72 V.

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
| Plaque acier 8 mm 118x110, 16 trous : Spindle_plate_t8mm_x1.dxf | 1 | 9,92 € (estimé) | plaque d'interface de la broche ; trous du support Makita à percer |

**StepperOnline (entrepôt DE)** : 70,57 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Kit boucle fermée 1-CL57T-S30A-V41 : NEMA 23 3,0 N·m 23HS45-4204D-E1000 + driver CL57T V4.1](https://www.omc-stepperonline.com/fr/kit-cnc-3-0nm-424-83oz-in-pas-a-pas-en-boucle-fermee-ts-serie-1axe-nema-23-moteur-et-pilote-1-cl57t-s30a-v41) | 1 | 70,57 € | moteur Z et son driver CL57T (48 V au plus) |

**TME (tme.eu/fr, Pologne, UE)** : 68,40 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Bossard B4X20/BN272 (réf. 1000233) : DIN 912 M4x20, acier 8.8 noirci, multiple de 100](https://www.tme.eu/fr/details/b4x20_bn272/boulons/bossard/) | 1 | 5,20 € | 4 ici (palier FF12 du bas) |
| [RECA 00824 55 000 200 : ISO 4762 M4x55, acier 8.8 noir (sans revêtement), multiple de 200](https://www.tme.eu/fr/details/m4x55_4762_8bl/boulons/reca/00824-55-000-200/) | 1 | 26,00 € (estimé) | 4 ici (palier FK12), 4 en section 2 ; vendue seulement par 200 |
| [Bossard B5X16/BN272 (réf. 1000381) : DIN 912 M5x16, acier 8.8 noirci, multiple de 100](https://www.tme.eu/fr/details/b5x16_bn272/boulons/bossard/1000381/) | 2 | 9,40 € | 16 ici (rails Z, logement d'écrou) ; 2 sachets pour toute la machine (environ 140 vis) |
| [Bossard B6X16/BN7 (réf. 1007564) : DIN 912 M6x16, acier 12.9 noirci, multiple de 100](https://www.tme.eu/fr/details/b6x16_bn7/boulons/bossard/1007564/) | 2 | 12,40 € | 6 ici ; 2 sachets pour toute la machine (châssis surtout) |
| [Bossard B6X20/BN7 (réf. 1007580) : DIN 912 M6x20, acier 12.9 noirci, multiple de 100](https://www.tme.eu/fr/details/b6x20_bn7/boulons/bossard/) | 1 | 7,40 € | 4 ici ; le reste en sections 2 et 4 |
| [Bossard B6X25/BN272 (réf. 1000659) : DIN 912 M6x25, acier 8.8 noirci, multiple de 100](https://www.tme.eu/fr/details/b6x25_bn272/boulons/bossard/1000659/) | 1 | 8,00 € | 8 ici (plaque de broche) ; le reste pour les crémaillères et le martyr |

**Motedis (motedis.fr)** : 52,03 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle DIN 9021 M4, acier zingué (réf. DIN9021-ZN-M4), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M4) | 3 | 0,81 € | 4 ici ; sert aussi aux sections 2 et 6 |
| [Vis DIN 912 M5x14 8.8 zinguée (réf. DIN912-vz-M5x14), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x14) | 1 | 6,67 € | 8 ici (patins de l'axe Z) ; ne pas prendre plus long : le taraudage des patins est peu profond |
| [Vis DIN 912 M5x25 8.8 zinguée (réf. DIN912-vz-M5x25), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x25) | 1 | 6,67 € | 4 ici (écrou de la vis Z), 4 en section 2 |
| [Vis DIN 912 M5x40 8.8 zinguée (réf. DIN912-vz-M5x40), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x40) | 1 | 9,33 € | 4 ici (moteur Z) |
| [Vis DIN 912 M6x12 8.8 zinguée (réf. DIN912-vz-M6x12), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M6x12) | 1 | 6,67 € | 2 ici (entretoises M6×90) ; 10 en section 6 |
| [Écrou frein nylon DIN 985 M4, classe 8 zingué (réf. DIN985-ZN-M4), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-985-M6-M8-and-M12/DIN-985-x-M4) | 3 | 0,81 € | 8 ici ; le reste en sections 2 et 4 |
| [Écrou frein nylon DIN 985 M5, classe 8 zingué (réf. DIN985-ZN-M5), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-985-M6-M8-and-M12/DIN-985-x-M5) | 2 | 0,54 € | 4 ici ; le reste en sections 2, 4 et 6 |
| [Douille de distance pour vis M5, L 20 mm (pas de 19 mm), acier zingué, Ø 5,4 / 7 (réf. 5334), lot de 10](https://www.motedis.fr/fr/Douille-de-distance-pour-vis-M5-avec-L-20-mm) | 1 | 2,93 € (estimé) | 4 ici (moteur Z), 4 en section 2 ; 20 mm au lieu de 19 |
| [Douille de distance pour vis M5, L 30 mm, acier zingué, Ø int. 5,4 / ext. 7 (réf. 5343), lot de 10](https://www.motedis.fr/fr/Douille-de-distance-pour-vis-M5-avec-L-30-mm) | 2 | 3,20 € | 4 ici (palier FK12), 8 en section 2 |
| [Empilage de 2 douilles d'écartement rondes acier zingué DIN N0370 : M6x40 + M6x50 (lots de 20 chacun)](https://www.motedis.fr/fr/Douille-decartement-DIN-N0370-M6x40) | 1 | 14,40 € (estimé) | 2 entretoises de 90 mm, faites de 2 douilles vissées bout à bout |

**AliExpress (vendeur entrepôt UE si dispo)** : 23,80 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Vis à billes roulée C7 SFU1605, longueur 350 mm sur mesure, extrémités usinées standard BK/FK12, avec écrou](https://fr.aliexpress.com/item/1005012349041890.html) | 1 | 23,80 € (estimé) | vis à billes de 350 mm, écrou monté ; ne jamais sortir l'écrou de la vis |

**AliExpress** : 23,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Capteur inductif LJ12A3-4-Z/AY M12 PNP NF 6–36 V, portée 4 mm (lot de 10)](https://fr.aliexpress.com/item/1005002932053626.html) | 1 | 23,00 € (estimé) | lot de capteurs : 1 ici (Z+), 5 autres en section 4 |

**Dold Mechatronik** : 20,91 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Wellenkupplung XB flexibel D25L30 8,00 / 10,00 mm (à mâchoires, 5 Nm)](https://www.dold-mechatronik.de/Shaft-coupling-XB-flexible-D25L30-8.00-10.00mm) | 1 | 10,86 € | accouplement 8 mm (moteur) / 10 mm (vis) |
| [16H Gehäuse Kugelumlaufmutter (DSG16H)](https://www.dold-mechatronik.de/16H-screw-nut-housing) | 1 | 10,05 € | 2 en tout : 1 pour la vis Z (section 1), 1 pour la vis X (section 2) |

**AliExpress / Amazon** : 19,83 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Support de fraiseuse alu Ø65 mm à serrage | 1 | 19,83 € (estimé) | collier Ø65 de la Makita, à visser sur la plaque de broche |

**Dold Mechatronik (aluprofile-express.de)** : 19,81 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Aluminiumprofil 30x30L I-Typ Nut 6, Zuschnitt 340 mm + 1x M6 Gewinde des deux côtés (art. 63009-Z)](https://www.aluprofile-express.de/Aluminiumprofil-30x30L-I-Typ-Nut-6-leicht-094kg-m-Zuschnitt-50-6000mm) | 2 | 14,97 € (estimé) | 2 profilés 30×30 de 340 mm, un taraudage M6 à chaque bout |
| [Nutenstein mit Steg I-Typ Nut 6 M5, einschwenkbar, Federkugel (art. 62361-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M5) | 10 | 3,02 € | 118 en tout ; répartition indicative : 10 au chariot, 50 au portique, 50 au châssis, 8 au boîtier |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 6 | 1,82 € | 232 en tout ; répartition indicative : 6 au chariot, 18 au portique, 180 au châssis, 24 aux crémaillères, 4 aux câbles |

**Impression 3D maison (filament PETG)** : 0,28 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Gabarit de montage 60x60x3 mm imprimé en PETG, à la place du PMMA découpé laser (cad/impression-3d/gabarit-de-montage-3mm_x1.stl)](https://www.3djake.fr/prusa/prusament-petg-shimmering-violet-nfc) | 1 | 0,28 € (estimé) | gabarit de 60 × 60 × 3 mm, à imprimer |

**Total de la section, hors port : 493,80 €**
<!-- /achats:1-chariot -->

Les sachets de vis de ce tableau servent à toute la machine. Pour le chariot seul, il faut : 16 vis M5×16, 8 M5×14, 4 M5×25, 4 M5×40, 6 M6×16, 4 M6×20, 2 M6×12, 4 M4×55, 4 M4×20, 8 vis M6 pour la plaque de broche, 8 écrous frein M4, 4 écrous frein M5, 4 rondelles M4, 10 écrous coulissants M5 et 6 M6.

### Comment commander ce lot pilote

| Fournisseur | Conseil pour le pilote |
|---|---|
| Découpe laser | Demander deux prix : le lot complet, et les 9 pièces du chariot seules (`1-chariot/documents/`). Commander d'abord les 9 pièces : c'est le test du découpeur. Coût : un envoi et une mise en route en plus. |
| Sorotec | Seulement les pièces du tableau. Le reste (≈ 750 €) suivra en section 2 ; le surcoût est d'une dizaine d'euros de port. |
| TME | **Toute** la commande TME d'un coup ([liste](../bom/variantes/demi-fab/commandes/tme-tme-eu-fr-pologne-ue.csv)) : les sachets servent à toute la machine, et on ne paie le port qu'une fois. |
| Motedis | Les lignes du tableau suffisent (port gratuit au-delà de 27,77 €). On peut aussi prendre toute la visserie Motedis maintenant. |
| StepperOnline | Le kit NEMA 23 seul, ou les 4 kits d'un coup (un seul port, 52 € lus pour les 4). Il ne restait que **2 kits NEMA 23** à l'entrepôt allemand le 12 décembre 2026 : ne pas attendre. |
| AliExpress | La vis à billes de 350 mm, le lot de capteurs et le support Ø65. Vérifier sur l'annonce de la vis : longueur hors tout 350 mm, bouts usinés pour paliers FK12/FF12, écrou monté. |
| Dold (les deux boutiques) | 2 profilés 30×30, 16 écrous coulissants, 1 logement d'écrou et 1 accouplement : 36 € en tout. **Lire le port au panier.** S'il est élevé, deux issues : avancer ici toute la commande Dold Mechatronik sauf les crémaillères, ou acheter le logement d'écrou et l'accouplement chez le vendeur de la vis à billes. Je n'ai pas pu lire leur barème pour un petit colis. |

### Documents à joindre

Dans [`1-chariot/documents/`](1-chariot/documents/) :

| Fichier | À qui l'envoyer | Remarque |
|---|---|---|
| 7 fichiers `.dxf` | découpeur laser | échelle 1, en millimètres ; l'épaisseur et la quantité sont dans le nom du fichier (`t8mm_x1`) |
| `liste-decoupe.csv` | découpeur laser | 9 pièces : 7 en 8 mm, 2 en 3 mm ; seule la plaque Z a des taraudages (8 × M6) |
| `apercu-des-plaques.png` | pour soi | pour reconnaître les plaques à la réception |
| `fiche-de-coupe-profiles.csv` | Dold (aluprofile-express.de) | 2 × 30×30 de 340 mm, un taraudage M6 à chaque bout |
| `gabarit-de-montage-3mm_x1.stl` | imprimante 3D | le gabarit de 60 × 60 × 3 mm du guide (`FAB_Mounting_Gauge.dxf` : le même, pour le faire découper en PMMA) |

![Les plaques du chariot](1-chariot/documents/apercu-des-plaques.png)

Le message type pour le découpeur est dans [`0-commandes-completes/message-devis-decoupe.md`](0-commandes-completes/message-devis-decoupe.md) : remplacer le décompte des pièces par « 9 pièces en 7 références ».

### À faire soi-même avant le montage

- **Imprimer le gabarit** de 60 × 60 × 3 mm.
- **Couper une cale de 70 mm** (chute de MDF ou de contreplaqué, bords bien parallèles) : c'est l'écart entre les deux profilés 30×30. Le guide fournit pour cela une jauge noire en MDF.
- **Tarauder en M6 les 8 trous de Ø5,04 de la plaque Z,** si le découpeur ne l'a pas fait.
- **Percer la plaque de broche pour le support de la Makita :** la plaque est dessinée pour une broche de Ø80. Poser le support Ø65 dessus, centré, pointer ses trous, percer. Ses cotes ne sont connues qu'une fois le support en main.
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
| Vis à billes | 350 mm hors tout ; le bout long entre dans le palier FK12 et finit en Ø10 pour l'accouplement ; le bout court entre dans le palier FF12 |
| Moteur NEMA 23 | arbre de Ø8 mm, comme l'alésage de l'accouplement |
| Douilles M5 | 20 mm (au lieu de 19) et 30 mm |

### Montage

Chapitres [2](https://support.mekanika.io/products/fab-cnc/assembly-guide/2-x-axis-carriage) et [5](https://support.mekanika.io/products/fab-cnc/assembly-guide/5-z-axis-and-spindle) du guide officiel, variante **Z350**. Les photos et les animations du guide restent la référence pour l'orientation des pièces.

| Étape | Guide | Ce qu'on monte | Visserie |
|---|---|---|---|
| 1.1 | 2, étape 1 | **Les rails sur les profilés.** 5 écrous coulissants M5 dans la rainure, espacés de 60 mm, puis le rail. Le rail affleure un bout du profilé (ce sera le bas) et s'arrête 40 mm avant l'autre. Enfiler un patin HGH20CA sur chaque rail, graisseur vers le haut. Faire les deux ensembles identiques. | 10 × M5×16, 10 écrous coulissants M5 |
| 1.2 | 2, étape 2 | **La plaque du chariot.** 3 écrous coulissants M6 par profilé, dans la rainure opposée au rail. La plaque se pose dessus, son bord bas à ras du bout des profilés où les rails affleurent. Les profilés sont parallèles, à 70 mm l'un de l'autre (cale), et la plaque est centrée (gabarit de 60 mm). | 6 × M6×16, 6 écrous coulissants M6 |
| 1.3 | 2, étape 3 | **Les 2 entretoises M6×90,** côté opposé aux profilés. Elles vont dans les deux trous isolés du haut de la plaque, à 60 mm l'un de l'autre, 15 mm au-dessus de la rangée haute des trous de patins. Elles porteront le support de la chaîne porte-câbles. | 2 × M6×12 |
| 1.4 | 2, étape 4 | **La vis à billes.** Le logement DSG16H sur l'écrou de la vis. Le palier FK12 sur le bout long, bloqué par son écrou de blocage (fourni dans la boîte du palier), puis la vis sans tête de cet écrou. L'accouplement au bout. | 6 × M5×16 |
| 1.5 | 2, étape 5 | **La vis sur la plaque du moteur Z.** Face plate du logement d'écrou vers le haut. À chaque trou : une douille de 30 mm, une rondelle, la vis, un écrou frein. **Ne pas serrer.** | 4 × M4×55, 4 douilles M5×30, 4 rondelles M4, 4 écrous frein M4 |
| 1.6 | 2, étape 6 | **Le moteur.** Une douille de 20 mm sous chaque coin, connecteur orienté comme sur la photo du guide. Serrer le moteur, puis l'accouplement sur l'arbre. | 4 × M5×40, 4 douilles M5×20, 4 écrous frein M5 |
| 1.7 | 2, étape 7 | **La plaque du moteur sur le haut des profilés,** dans leurs taraudages de bout. Le guide ajoute ici un support de chaîne : il ne concerne que la Z600. | 2 × M6×20 |
| 1.8 | 2, étape 8 | **La plaque du palier bas** sous les profilés, sa face arrière alignée avec celle de la plaque du chariot. | 2 × M6×20 |
| 1.9 | 2, étape 9 | **Le palier libre.** La cale de 3 mm d'abord, puis le palier FF12 emmanché sur le bout de la vis. Les circlips fournis avec le palier ne servent pas. | 4 × M4×20, 4 écrous frein M4 |
| 1.10 | 5, étapes 1 et 2 | **La plaque Z.** L'équerre d'écrou (52 × 40 mm) sur le logement d'écrou, trous vers le haut, puis la plaque Z par-dessus. Ensuite les deux patins. | 4 × M5×25, puis 8 × M5×14 |
| 1.11 | 5, étape 3 | **Le réglage de l'axe.** Plaque Z tout en haut : serrer les 4 vis du palier FK12, puis celles du moteur. Plaque Z tout en bas : serrer les 4 vis du palier FF12. Vérifier l'écrou de blocage. On déplace l'axe en tournant l'accouplement à la main. | — |
| 1.12 | 5, étape 4 | **La plaque de broche et le support de la Makita,** dans les 8 taraudages M6 de la plaque Z. Choisir des vis qui ne dépassent pas de plus de quelques millimètres derrière la plaque Z : M6×16 si la plaque de broche est vissée seule (8 + 8 mm d'acier), M6×25 si le support est pris dans le même empilage. | 8 vis M6 |
| 1.13 | 8, étape 4a | **Le capteur Z+** dans une des encoches de la plaque du moteur, entre ses deux écrous. Sa face s'arrête à 2 mm environ de la pièce qu'il détecte (portée 4 mm) : jamais au contact. | — |

Ne pas monter maintenant : les 4 patins à bride de l'axe X et l'écrou de la vis X, qui arrivent en section 2.

### Contrôles avant de continuer

- [ ] Toutes les vis sont entrées sans forcer ; aucun trou n'a dû être repris à la lime.
- [ ] Les 8 vis de la plaque de broche se vissent à la main dans la plaque Z.
- [ ] La plaque Z parcourt toute sa course en tournant l'accouplement à la main, sans point dur ni bruit. La course utile attendue est d'environ 210 mm.
- [ ] En poussant la plaque Z à la main, aucun jeu ne se sent ni ne s'entend.
- [ ] Les deux profilés sont parallèles : l'effort pour tourner l'accouplement est le même en haut et en bas de la course.
- [ ] Le support serre la Makita, et l'axe de la fraise est parallèle aux rails (équerre contre la plaque Z).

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

**Audiophonics (Bordeaux)** : 39,90 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Mean Well LRS-350-48 (48 V, 7,3 A, 350 W)](https://www.audiophonics.fr/fr/alimentations-smps/mean-well-lrs-350-48-module-d-alimentation-a-decoupage-smps-48v-73a-350w-p-12170.html) | 1 | 39,90 € | alimente le driver CL57T du moteur Z, et lui seul |

**Reichelt (reichelt.com/be)** : 15,87 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Mean Well LRS-75-24 (24 V 3,2 A, 76,8 W)](https://www.reichelt.com/be/fr/shop/produit/bloc_d_alimentation_a_decoupage_ferme_76_8_w_24_v_3_2_a-202969) | 1 | 15,87 € | alimente la carte et les capteurs |

**AliExpress** : 1,79 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Module optocoupleur 4 canaux PC817, version à entrées 24 V](https://www.aliexpress.com/w/wholesale-pc817-4-channel-optocoupler-module.html) | 1 | 1,79 € (estimé) | interface entre le capteur 24 V et l'entrée de la carte |

**Total de la section, hors port : 200,36 €**
<!-- /achats:1b-essai-au-banc -->

- **La licence PlanetCNC (82,80 €) peut attendre :** sans elle, le logiciel exécute 25 lignes de programme au plus, ce qui suffit pour déplacer un axe. Elle est comptée en section 5.
- Il faut aussi : un cordon secteur, quelques fils, un bout du câble blindé des capteurs, et de quoi alimenter le Pi (son chargeur).
- Aucun document à joindre : tout s'achète sur catalogue.

### Câblage d'essai

Hors tension, sur une planche. Le détail des bornes est dans [plan-cablage.md](../docs/plan-cablage.md).

| De | Vers |
|---|---|
| Alimentation 24 V | PlanetCNC (+24V, GND) ; côté entrée de l'optocoupleur |
| Alimentation 48 V | puissance du driver CL57T. **Régler la tension à 48 V au plus avant de brancher le driver** (le potentiomètre monte à près de 53 V) |
| PlanetCNC, connecteur Axis 3 (STEP, DIR, ENA, GND) | driver : PUL+, DIR+, ENA+ ; PUL−, DIR− et ENA− ensemble au GND |
| Driver | moteur et codeur, par les câbles de 1,7 m du kit |
| Capteur Z+ (24 V, signal, 0 V) | 24 V, entrée 3 de l'optocoupleur, 0 V ; sortie 3 de l'optocoupleur vers LIM3 du PlanetCNC, et sa masse côté sortie vers GND |
| PlanetCNC, USB-B | Raspberry Pi 5 |

Poser le chariot à plat sur deux tasseaux, plaque du chariot dessous, rien sur la trajectoire de la plaque Z. Pour un essai en charge, le serrer debout contre un pied d'établi, Makita montée.

### Déroulé

1. **Logiciel :** installer PlanetCNC sur le Pi 5 et importer le profil FAB-Z350 ([reglages-planetcnc.md](../docs/reglages-planetcnc.md)). Le Pi 5 n'est pas la carte prévue par Mekanika : c'est justement ce que l'essai vérifie.
2. **Driver :** interrupteurs sur 6400 impulsions par tour.
3. **Capteur :** approcher un objet en acier. L'entrée LIM3 change d'état dans PlanetCNC.
4. **Sens :** demander +10 mm sur Z. Si la plaque descend, inverser le sens de l'axe 3 dans les réglages.
5. **Distance :** demander 100 mm, mesurer au pied à coulisse.
6. **Vitesse :** monter par paliers jusqu'à 3000 mm/min, la vitesse du profil.
7. **Boucle fermée :** retenir la plaque à la main pendant un déplacement lent. Le driver doit passer en alarme au lieu de perdre des pas en silence.
8. **Prise d'origine de Z,** la main sur l'interrupteur de l'alimentation 48 V.

### Critères

| Essai | Réussi si |
|---|---|
| Distance | 100 mm demandés = 100,0 mm mesurés, à ± 0,1 mm (1280 pas par mm) |
| Aller-retour | 10 allers-retours sur toute la course, retour au même point à 0,05 mm près |
| Vitesse | 3000 mm/min sans alarme ni bruit anormal |
| Capteur | détection franche, l'axe s'arrête avant le contact |
| Alarme | le driver signale le blocage |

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
| [Winkel 60x60 Nut 8 B-Typ, Alu-Druckguss, sans nez de centrage Nut 8 (art. 67250)](https://www.aluprofile-express.de/Winkel-60x60-Nut-8-B-Typ) | 2 | 6,55 € | 26 en tout : 2 au portique, 24 au châssis |
| [Nutenstein mit Steg I-Typ Nut 6 M5, einschwenkbar, Federkugel (art. 62361-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M5) | 50 | 15,12 € | 118 en tout ; répartition indicative : 10 au chariot, 50 au portique, 50 au châssis, 8 au boîtier |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 18 | 5,45 € | 232 en tout ; répartition indicative : 6 au chariot, 18 au portique, 180 au châssis, 24 aux crémaillères, 4 aux câbles |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 129,46 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 10 mm : Gantry_V2_v25_t10mm_x2.dxf](https://www.laserboost.com) | 2 | 88,90 € (estimé) | les 2 flasques du portique ; aucun taraudage |
| [Pièce acier S235 découpée laser 8 mm : Gantry_back_plate_v12_t8mm_x1.dxf](https://www.laserboost.com) | 1 | 40,56 € (estimé) | plaque arrière du portique |

**StepperOnline (entrepôt DE)** : 93,78 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Kit boucle fermée 1-CL86T-S90-V41 : NEMA 34 9,0 N·m 34HS46-6004D-E1000 (codeur 1000 ppr) + driver CL86T V4.1](https://www.omc-stepperonline.com/fr/kit-cnc-pas-a-pas-a-boucle-fermee-1-axe-serie-ts-9-nm-1274-76oz-in-nema-34-moteur-et-pilote-1-cl86t-s90-v41) | 1 | 93,78 € | 3 kits en tout : 1 pour l'axe X (section 2), 2 pour l'axe Y (section 4) |

**AliExpress (vendeur entrepôt UE si dispo)** : 64,46 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Vis à billes roulée C7 SFS1620, longueur 1500 mm sur mesure, extrémités usinées standard BK/FK12, avec écrou](https://fr.aliexpress.com/item/1005012349041890.html) | 1 | 64,46 € (estimé) | vis à billes de 1500 mm hors tout, pas 1450 |

**Dold Mechatronik** : 35,05 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Accouplement à mâchoires à moyeux serrants (Klemmnabe) D30L40, 10 / 14 mm](https://www.dold-mechatronik.de/) | 1 | 25,00 € (estimé) | accouplement 14 mm à clavette (moteur) / 10 mm (vis) |
| [16H Gehäuse Kugelumlaufmutter (DSG16H)](https://www.dold-mechatronik.de/16H-screw-nut-housing) | 1 | 10,05 € | 2 en tout : 1 pour la vis Z (section 1), 1 pour la vis X (section 2) |

**TME (tme.eu/fr, Pologne, UE)** : 27,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Bossard B4X45/BN7 (réf. 1006959) : DIN 912 M4x45, acier 12.9 noirci, multiple de 100](https://www.tme.eu/fr/details/b4x45_bn7/boulons/bossard/) | 1 | 11,00 € (estimé) | nom dans la nomenclature Mekanika : DIN912 M4x45 Black Screw |
| [Bossard B5X60/BN7 (réf. 1007300) : DIN 912 M5x60, acier 12.9 noirci, multiple de 100](https://www.tme.eu/fr/details/b5x60_bn7/boulons/bossard/) | 1 | 16,00 € | nom dans la nomenclature Mekanika : DIN912 M5x60 Black screw |

**Motedis (motedis.fr)** : 10,53 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle DIN 9021 M6, acier zingué (réf. DIN9021-ZN-M6), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M6) | 1 | 0,40 € | 15 lots en tout : 8 rondelles au portique, le reste au châssis et aux câbles |
| [Vis DIN 912 M5x20 8.8 zinguée (réf. DIN912-vz-M5x20), sachet de 100](https://www.motedis.fr/fr/Vis-DIN-912/M5x20) | 1 | 9,33 € | aucun usage trouvé dans le guide pour la Z350 : facultatif |
| [Écrou frein nylon DIN 985 M6, classe 8 zingué (réf. DIN985-ZN-M6), lot de 10](https://www.motedis.fr/fr/Ecrou-DIN-985-M6-M8-and-M12/DIN-985-x-M6) | 2 | 0,80 € | nom dans la nomenclature Mekanika : Lock Nut DIN985 M6 |

**Total de la section, hors port : 819,40 €**
<!-- /achats:2-portique -->

**À partir d'ici, commander par fournisseur et non plus par section.** Passer les commandes complètes de Sorotec, des deux boutiques Dold et du découpeur : tout ce qui reste chez eux sert aux sections 2 à 4 et 7. Les listes par fournisseur sont dans [`bom/variantes/demi-fab/commandes/`](../bom/variantes/demi-fab/commandes/README.md) ; en retirer ce qui a été acheté pour le pilote. Les tableaux des sections 2 à 7 servent alors à savoir à quoi sert chaque pièce, et à pointer les colis. Les 4 rails de l'axe Y s'achètent avec ceux de X, même si 2 attendent l'agrandissement.

### Documents à joindre

Dans [`2-portique/documents/`](2-portique/documents/) :

| Fichier | À qui | Remarque |
|---|---|---|
| `Gantry_V2_v25_t10mm_x2.dxf` | découpeur | les 2 flasques, acier de 10 mm. **Aucun taraudage** : le trou de Ø10,2 est le passage de la vis de pivot du bloc pignon |
| `Gantry_back_plate_v12_t8mm_x1.dxf` | découpeur | plaque arrière de 550 × 200 mm. Elle porte le logo Mekanika découpé, vu en miroir dans le DXF |
| `liste-decoupe.csv` | découpeur | ces 2 références |
| `fiche-de-coupe-profiles.csv` | Dold | 2 × 60×60 de 1530 mm, **4 taraudages M6 à chaque bout** |

La seconde équerre d'écrou et la seconde cale de palier ont été découpées avec la section 1.

### Contrôles à la réception

- **Vis à billes X : 1500 mm hors tout.** Beaucoup de vendeurs s'arrêtent à 1450 mm, et une 1450 n'atteint pas le palier libre ([verifications.md](../docs/verifications.md), section 6).
- **Accouplement D30L40 :** alésages de 14 mm (moteur, avec clavette) et de 10 mm (vis).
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
| 2.6 | 3, étape 6 | **La vis à billes X :** logement d'écrou, palier FK12, écrou de blocage. | 6 × M5×16 |
| 2.7 | 3, étape 7 | **Le palier fixe sur le flasque,** sans serrer. | 4 × M4×55, 4 douilles de 30, 4 rondelles M4, 4 écrous frein M4 |
| 2.8 | 3, étape 8 | **Le palier libre FF12** et sa cale de 3 mm sur l'autre flasque. | 4 × M4×45, 4 douilles de 20, 4 écrous frein M4 |
| 2.9 | 3, étape 9 | **Le moteur NEMA 34** et l'accouplement D30L40, clavette en place. | 4 × M5×60, 4 douilles de 30, 4 écrous frein M5 |
| 2.10 | 3, étape 10 | **La plaque arrière,** sur les 14 écrous de l'étape 2.3. | 10 × M6×16 |
| 2.11 | 4, étapes 1 et 2 | **Le chariot sur le portique :** l'équerre d'écrou et le logement d'écrou de la vis X sur la plaque du chariot, puis la plaque sur les 4 patins. | 4 × M5×25, 16 × M6×20 |
| 2.12 | 4, étape 3 | **Réglage de l'axe X,** comme pour Z : serrer chaque palier quand le chariot est contre lui. | — |

Le portique monté pèse lourd et se manipule à deux. Le poser sur des tréteaux, rails vers le haut.

### Contrôles avant de continuer

- [ ] Le chariot va d'un flasque à l'autre en tournant l'accouplement à la main, avec le même effort partout.
- [ ] Les deux flasques sont d'équerre avec les poutres, et parallèles entre eux : même distance en haut et en bas.
- [ ] La vis ne fouette pas quand on la fait tourner vite à la main.
- [ ] Facultatif : brancher le moteur X sur le banc de la section 1 bis avec un driver CL86T sous 72 V (connecteur Axis 1, 320 pas par mm).

## 3. Le châssis sur roulettes

La moitié avant de la table : 4 pieds, les longerons, les traverses, les 2 profilés 30×120 qui portent les rails de l'axe Y, 8 goussets et 4 roulettes à patin. Au sol : 1,9 × 1,6 m.

**Ce que cette section prouve :** les coupes des profilés, l'équerrage, la planéité et le parallélisme des deux rails Y, qui décident de la précision de la machine.

### À acheter

<!-- achats:3-chassis -->
**Dold Mechatronik (aluprofile-express.de)** : 800,47 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Aluminiumprofil 30x120L I-Typ Nut 6, Zuschnitt 1530 mm + 4x M6 Gewinde des deux côtés (art. 63047-Z)](https://www.aluprofile-express.de/Aluminiumprofil-30x120L-Nut-6-leicht-316kg-m-Zuschnitt-50-6000mm) | 2 | 152,83 € | nom dans la nomenclature Mekanika : Alu profile I-30120 (1530mm) [4x M6 threads on ONE side] |
| [Aluminiumprofil 30x60L I-Typ Nut 6, Zuschnitt 1410 mm (art. 63016-Z)](https://www.aluprofile-express.de/Aluminiumprofil-30x60L-I-Typ-Nut-6-leicht-168kg-m-Zuschnitt-50-6000mm) | 6 | 185,18 € | nom dans la nomenclature Mekanika : Alu profile I-6030 (1410mm) |
| [Aluminiumprofil 30x60L I-Typ Nut 6, Zuschnitt 600 mm + 2x M6 Gewinde des deux côtés (art. 63016-Z)](https://www.aluprofile-express.de/Aluminiumprofil-30x60L-I-Typ-Nut-6-leicht-168kg-m-Zuschnitt-50-6000mm) | 4 | 77,67 € | nom dans la nomenclature Mekanika : Alu Profile I-6030 (600mm) [2x M6 threads on BOTH sides] |
| [Aluminiumprofil 60x60L I-Typ Nut 6, Zuschnitt 1410 mm (art. 63023-Z)](https://www.aluprofile-express.de/Aluminiumprofil-60x60L-I-Typ-Nut-6-leicht-274kg-m-Zuschnitt-50-6000mm) | 4 | 207,11 € | nom dans la nomenclature Mekanika : Alu profile I-6060 (1410mm) |
| [Winkel 30 I-Typ Nut 6, Alu-Druckguss, avec nez de centrage (art. 62378)](https://www.aluprofile-express.de/Winkel-30-I-Typ-Nut-6) | 20 | 29,45 € | nom dans la nomenclature Mekanika : Angle Bracket 30 B-Type Rainure 6 |
| [Winkel 60x60 Nut 8 B-Typ, Alu-Druckguss, sans nez de centrage Nut 8 (art. 67250)](https://www.aluprofile-express.de/Winkel-60x60-Nut-8-B-Typ) | 24 | 78,66 € | 26 en tout : 2 au portique, 24 au châssis |
| [Nutenstein mit Steg I-Typ Nut 6 M5, einschwenkbar, Federkugel (art. 62361-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M5) | 50 | 15,12 € | 118 en tout ; répartition indicative : 10 au chariot, 50 au portique, 50 au châssis, 8 au boîtier |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 180 | 54,45 € | 232 en tout ; répartition indicative : 6 au chariot, 18 au portique, 180 au châssis, 24 aux crémaillères, 4 aux câbles |

**Sorotec (Blue Line)** : 294,07 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rail HGR20 Blue Line 1500 mm, 25 trous (réf. ZFS.NTS.HGR20.15)](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/profile-rail-guides/sorotec-blue-line-936/linear-guideways/hgr-20/) | 4 | 294,07 € | 6 rails en tout : 2 pour le portique (section 2) ; 4 pour l'axe Y (section 3), dont 2 rangés pour l'agrandissement |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 146,72 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 8 mm : Triangulation_v6_t8mm_x14.dxf](https://www.laserboost.com) | 14 | 122,72 € (estimé) | 14 découpés : 8 montés, 6 rangés pour l'agrandissement |
| Pièce acier S235 découpée laser 8 mm, 73 × 73 mm : Plaque_roulette_t8mm_x6.dxf | 6 | 24,00 € (estimé) | 6 découpées : 4 montées, 2 rangées pour l'agrandissement |

**Motedis (motedis.fr)** : 62,12 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle DIN 9021 M6, acier zingué (réf. DIN9021-ZN-M6), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M6) | 14 | 5,60 € | 15 lots en tout : 8 rondelles au portique, le reste au châssis et aux câbles |
| [Roulette de levage FM-60 (réf. LC-FM60) : roulette pivotante à patin de calage, 250 kg, platine 73 × 73 mm, 4 trous Ø6,6 à 58 × 58 mm, hauteur 85 mm](https://www.motedis.fr/fr/Roulette-de-levage-FM-60) | 4 | 51,19 € | sachet de 4 roulettes FM-60 |
| [Vis DIN 7991 M6×16, acier 8.8 zingué, sachet de 100](https://www.motedis.fr/fr/Vis-a-tete-fraisee-a-six-pans-creux-selon-DIN-7991/M6x16) | 1 | 5,33 € | nom dans la nomenclature Mekanika : Vis M6×16 à tête fraisée (pieds sur plaques de roulette) |

**Total de la section, hors port : 1 303,38 €**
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
| 3.1 | 1, étapes 1 à 5 | **Préparer les profilés :** cornières, écrous coulissants M6, rondelles larges et vis M6×16 posés sans serrer. Ici : 4 pieds au lieu de 6, 6 profilés 30×60 de 1410 au lieu de 11, 4 profilés 60×60 de 1410 au lieu de 6. |
| 3.2 | 1, étapes 6 et 7 | **Les deux côtés :** pied avant, pied du milieu (qui devient le pied arrière), longeron bas. |
| 3.3 | 1, étapes 8 à 10, et 12 | **Les traverses basses :** 2 traverses 30×60 à l'avant, à 288 mm d'entraxe, sur lesquelles le boîtier de commande se posera à plat, et la traverse 60×60 à la jonction. Le « support du boîtier » que le guide fixe à 500 mm de haut n'existe pas ici : il est devenu la seconde traverse avant. |
| 3.4 | 1, étape 11 | **Les roulettes à la place des pieds réglables :** la plaque de roulette se visse au bout du pied par 2 vis M6×16 à tête fraisée, puis la roulette sous la plaque par 4 vis M6×16. |
| 3.5 | 1, étapes 13 à 17 | **Les rails Y sur les profilés 30×120 :** 25 écrous coulissants M5 et 25 vis M5×16 par rail, dessus du rail à 35,0 mm sous le dessus du profilé. Puis les 30×120 sur les pieds. Un seul rail par côté : pas d'aboutage (étape 19 du guide sans objet). |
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

**Ce que cette section prouve :** le pignon-poulie usiné, les poulies brochées, la crémaillère provisoire de 0,5 m et son raccord avec la crémaillère Dold. C'est la partie de la machine qui a le moins de pièces de catalogue.

### À acheter

<!-- achats:4-axe-y -->
**Dold Mechatronik** : 640,04 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rillenkugellager 6301 2RS 12x37x12 mm](https://www.dold-mechatronik.de/Rillenkugellager-6301-2RS-12x37x12-mm) | 2 | 2,98 € | nom dans la nomenclature Mekanika : Ball Bearing 6301-2RS 12x37x12mm |
| [Zahnriemen geschlossen HTD-5M, largeur 15 mm, 475 mm / 95 dents (HTD-5M-15-475/95)](https://www.dold-mechatronik.de/Toothed-belt-HTD-5M-closed,-width-15mm,-length-selectable) | 2 | 14,52 € | nom dans la nomenclature Mekanika : Belt HTD-5M 15mm 475mm / 95 teeth |
| [Rillenkugellager 6801 / 61801 ZZ 12x21x5 mm](https://www.dold-mechatronik.de/Rillenkugellager-6801-ZZ-12x21x5-mm) | 2 | 2,88 € | nom dans la nomenclature Mekanika : FAB- Pinion v2 - Ball Bearing 6801-ZZ - 12x21x5mm |
| [Zahnstange M2 L=502,65 mm C45 non trempée 20x20 (GG-446-020-0005), utilisée comme jauge de raccord](https://www.dold-mechatronik.de/Zahnstange-f.-fortlaufende-Montage-Modul2-Material-C45-Laenge-waehlbar_1) | 1 | 27,14 € | jauge de raccord entre deux crémaillères |
| [Zahnstange M=2 24x24x1005,31 mm, trempée et rectifiée C45, denture droite Q6, L1=1000, avec perçages (G&G 445-020-0210)](https://www.dold-mechatronik.de/Zahnstange-M2-24x24x1005,31mm-gehaertet-und-geschliffen-aus-C45,-gerade-verzahnt-6h25,-L11000,-mit-Bohrbild) | 2 | 592,52 € | 2 crémaillères de 1 m, trempées et rectifiées |

**StepperOnline (entrepôt DE)** : 187,56 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Kit boucle fermée 1-CL86T-S90-V41 : NEMA 34 9,0 N·m 34HS46-6004D-E1000 (codeur 1000 ppr) + driver CL86T V4.1](https://www.omc-stepperonline.com/fr/kit-cnc-pas-a-pas-a-boucle-fermee-1-axe-serie-ts-9-nm-1274-76oz-in-nema-34-moteur-et-pilote-1-cl86t-s90-v41) | 2 | 187,56 € | 3 kits en tout : 1 pour l'axe X (section 2), 2 pour l'axe Y (section 4) |

**Sorotec (Blue Line)** : 152,45 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Palier libre à bride FF12 Blue Line (roulement 6000ZZ)](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/ball-screw-spindle/sorotec-blue-line/) | 4 | 48,00 € | 6 en tout : 1 en bas de la vis Z (section 1), 1 pour la vis X (section 2), 4 pour les deux blocs pignon (section 4) |
| [HGH20CA slide block short Blue Line](https://www.sorotec.de/shop/CNC-Mechanics/linear-technology/profile-rail-guides/sorotec-blue-line-936/) | 4 | 104,45 € | 6 en tout : 2 pour l'axe Z (section 1), 4 sous le portique pour l'axe Y (section 4) |

**Dold Mechatronik (pignon) + AliExpress (poulie) + atelier d'usinage local** : 137,85 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pignon M2 Z15 C45 largeur 20 (Dold GG-416-020-0015) + poulie HTD-5M 80 dents type AF alésage 12, assemblés](https://www.dold-mechatronik.de/Spur-gear-M2-Z15-tooth-width20) | 2 | 137,85 € (estimé) | pignon du commerce et poulie de 80 dents, usinés et assemblés par un atelier |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 109,78 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 3 mm + pliage : Cable_chain_support_02_v4_Component1_t3mm_x4.step](https://www.laserboost.com) | 4 | 45,71 € (estimé) | servent d'abord de cale pour poser le portique, puis de supports de chaîne |
| [Pièce acier S235 découpée laser 8 mm : Limit_switches_support_02_v15_t8mm_x4.dxf](https://www.laserboost.com) | 4 | 26,51 € (estimé) | les 4 supports de capteurs de fin de course |
| [Pièce acier S235 découpée laser 8 mm : Rack_Pinion_drive_plate_04_v21_t8mm_x2.dxf](https://www.laserboost.com) | 2 | 37,56 € (estimé) | les 2 plaques d'entraînement ; aucun taraudage |

**AliExpress** : 70,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Crémaillère droite module 2, section 24×24, rectifiée, longueur 500 mm | 2 | 70,00 € (estimé) | 2 bouts de 0,5 m, remplacés par des barres de 2 m à l'agrandissement |

**Dold Mechatronik + atelier local** : 59,24 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Poulie HTD-5M 20 dents acier BSY205M15-B-P14 (alésage 14 H7) + rainure de clavette 5 mm DIN 6885 brochée](https://www.dold-mechatronik.de/Toothed-belt-wheel-HTD-5M-15mm-wide-20-teeth-bore-14.00mm-H7-with-clamping-screws-steel) | 2 | 59,24 € (estimé) | poulies moteur de 20 dents, alésées à 14 mm avec rainure de clavette |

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

**TME (tme.eu/fr, Pologne, UE)** : 21,96 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Elesa+Ganter ISO 7379-12-M10-50 : vis épaulée Ø12 x 50, filet M10, acier 12.9 noirci](https://www.tme.eu/fr/details/iso7379-12-m10-50/vis-epaulees/elesa-ganter/) | 2 | 6,18 € (estimé) | nom dans la nomenclature Mekanika : ISO 7379 M10x50 Shoulder Screw |
| [Elesa+Ganter ISO 7379-10-M8-45 : vis épaulée Ø10 x 45, filet M8, acier 12.9 noirci](https://www.tme.eu/fr/details/iso7379-10-m8-45/vis-epaulees/elesa-ganter/) | 2 | 4,74 € | nom dans la nomenclature Mekanika : ISO 7379 M8x45 Shoulder Screw |
| [Elesa+Ganter DVA.4-30-20-M8-20-55 : butée/pied caoutchouc Ø30 x 20, goujon acier M8 x 20, 55 Shore](https://www.tme.eu/fr/details/dva4-30-20-m8/jambes/elesa-ganter/dva-4-30-20-m8-20-55/) | 6 | 11,04 € | nom dans la nomenclature Mekanika : Rubber Bump M8x68 |

**AliExpress (vendeur entrepôt UE si dispo)** : 20,84 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Ressorts de compression fil 1,6 mm, Ø ext. ≈ 9,6 mm, longueur libre ≈ 14,5 mm (lot)](https://fr.aliexpress.com/w/wholesale-ressort-compression-1.6mm.html) | 1 | 4,96 € (estimé) | nom dans la nomenclature Mekanika : Compression Spring 14.5x9.6x1.6mm |
| [Entretoise acier/inox Ø int. 10, Ø ext. 14, L 12 mm (lot)](https://fr.aliexpress.com/w/wholesale-entretoise-acier-10x14.html) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Offset spacer 10x14x12mm |
| [Entretoise acier/inox Ø int. 12, Ø ext. 18, L 18 mm (lot)](https://fr.aliexpress.com/w/wholesale-entretoise-acier-12x18.html) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Spacer - 12x18x18 |
| [Entretoise acier/inox Ø int. 12, Ø ext. 18, L 8 mm (lot)](https://fr.aliexpress.com/w/wholesale-entretoise-acier-12x18.html) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Spacer - 12x18x8 |
| [Entretoise / rondelle épaisse Ø int. 12, Ø ext. 16, ép. 3 mm (lot)](https://fr.aliexpress.com/w/wholesale-entretoise-acier-12x16.html) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Spacer -12x16x3 |

**Bits and Parts (bitsandparts.nl)** : 11,31 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [V-Slot wheel Creality/OpenBuilds noire, 625ZZ, Ø24 x 11 mm](https://www.bitsandparts.nl/en/v-slot-wheel-for-creality-openbuilds-3d-printer-black-p1911592) | 4 | 11,31 € | nom dans la nomenclature Mekanika : Wheel with Bearings for V-slot Profile - Type B |

**Dold Mechatronik (aluprofile-express.de)** : 10,81 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Winkel 20 B-Typ Nut 6, trous pour vis M5 (art. F093W203N06S05)](https://www.aluprofile-express.de/Winkel-20-B-Typ-Nut-6-mit-Bohrungen-fuer-M5-Schrauben) | 4 | 3,55 € | nom dans la nomenclature Mekanika : Angle Bracket Simple 20x20 M5 |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 24 | 7,26 € | 232 en tout ; répartition indicative : 6 au chariot, 18 au portique, 180 au châssis, 24 aux crémaillères, 4 aux câbles |

**Total de la section, hors port : 1 506,91 €**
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

Pour l'atelier d'usinage : la [fiche du pignon-poulie](../docs/pignon-poulie.md) et son dessin, avec une vis à épaulement Ø12 × 50, les deux roulements et les trois entretoises, pour ajuster les logements. Lui demander aussi les 2 poulies moteur : alésage 14 H7 et rainure de clavette de 5 mm.

### Montage

Chapitres [6](https://support.mekanika.io/products/fab-cnc/assembly-guide/6-gantry-and-frame-assembly), [7](https://support.mekanika.io/products/fab-cnc/assembly-guide/7-y-axis-motor-and-pinion-assembly) et [8](https://support.mekanika.io/products/fab-cnc/assembly-guide/8-y-axis-drive-and-machine-limits) du guide.

| Étape | Guide | Ce qu'on monte, et ce qui change | Visserie |
|---|---|---|---|
| 4.1 | 6, étapes 1 à 3 | **Le portique sur le châssis,** à deux. 2 supports de chaîne servent de cale provisoire. Les flasques se vissent sur les 4 patins HGH20CA. | 4 × M6×20 et 4 écrous frein M6 (provisoires) ; 16 × M5×16, pas plus long |
| 4.2 | 7, étapes 1 et 2 | **Les 2 blocs pignon :** sur chaque plaque d'entraînement, 2 paliers FF12 face à face, serrés par 4 vis traversantes. La vis à épaulement Ø10 × 45 sert de pivot. | 8 × M4×30, 8 écrous frein M4 |
| 4.3 | 7, étape 3 | **Les 2 moteurs Y.** | 8 vis à tête bombée M6×25, 8 écrous frein M6 |
| 4.4 | 7, étape 4 | **Le pignon-poulie.** Sur la vis à épaulement Ø12 × 50, depuis la tête : entretoise 12×16×3, petit roulement, entretoise 12×18×18 (chanfrein côté petit roulement), pignon-poulie, gros roulement, entretoise 12×18×8, plaque, écrou frein M10 serré à 10 N·m. | — |
| 4.5 | 7, étapes 5 à 7 | **La poulie moteur,** alignée avec une barre de MDF de 18 mm posée à plat ; la courroie ; le tendeur à 2 galets. | 2 × M5×50, 2 douilles de 6, 2 écrous frein M5 |
| 4.6 | 7, étapes 8 à 10 | **La cornière de liaison, la brosse de 20 mm, puis le bloc sur le flasque,** par le trou de Ø10,2 du flasque. | 2 vis à tête bombée M5×20, écrous frein M5 et M8 |
| 4.7 | 8, étapes 1 et 2 | **Les crémaillères.** De chaque côté : la Dold de 1 m à l'avant, le bout provisoire de 0,5 m derrière, raccordés avec la jauge. 8 vis par mètre. | M6×25, écrous coulissants M6 |
| 4.8 | 8, étapes 3 à 6 | **Les 4 supports de capteurs** en bout des 30×120. Ceux de l'arrière se vissent au bout côté jonction, d'où ses taraudages. Puis les capteurs X−, X+, Y1−, Y1+ et Y2−, et les butées en caoutchouc. | 16 × M6×20 ; contre-écrous M8 |
| 4.9 | 8, étape 7 | **Les brosses de 30 mm** dans la rainure du dessus des 2 longerons. | — |
| 4.10 | 8, étape 8 | **Le pignon contre la crémaillère :** ressort sur une vis M5×50, serré en laissant 2 à 3 mm de course. | 2 × M5×50, 2 vis à tête bombée M5×20, 4 écrous frein M5 |

### Contrôles avant de continuer

- [ ] Pignons débrayés, le portique roule d'un bout à l'autre à la main, sans point dur.
- [ ] Pignons engagés, on ne sent pas de marche au passage du raccord entre les deux crémaillères, d'un côté comme de l'autre.
- [ ] Le portique est d'équerre : même cote entre chaque flasque et la traverse avant.
- [ ] Les courroies sont tendues et restent centrées sur les poulies quand on fait tourner les moteurs à la main.
- [ ] Chaque capteur est atteint par sa cible avant que le portique touche sa butée en caoutchouc.

## 5. Le boîtier de commande

Le boîtier d'origine, avec quatre changements : drivers en boucle fermée, alimentation 48 V pour l'axe Z, coupure de puissance par contacteur sur l'arrêt d'urgence, relais et prise de la Makita à la place du boîtier de variateur.

**Ce que cette section prouve :** que tout tient dans la tôle d'origine, et que l'arrêt d'urgence coupe réellement la puissance.

### À acheter

<!-- achats:5-boitier -->
**Reichelt / RS / Conrad** : 143,00 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Arrêt d'urgence Schneider Harmony XB5 Ø40 à accrochage, déverrouillage par rotation, 2 contacts NF | 1 | 38,00 € (estimé) | nom dans la nomenclature Mekanika : Emergency Stop Button 1NC |
| Contacteur modulaire rail DIN 25 A, bobine 24 V CC, 4 contacts NO (ex. Finder série 22 en 24 V CC) | 1 | 50,00 € (estimé) | nom dans la nomenclature Mekanika : Contacteur de puissance (arrêt d'urgence) |
| Bouton poussoir Ø22 Schneider Harmony XB5, vert, 1 NO | 1 | 12,00 € (estimé) | nom dans la nomenclature Mekanika : Bouton marche vert 1 NO (réarmement du contacteur) |
| Rail DIN 35×7,5 mm perforé, 30 cm | 1 | 5,00 € (estimé) | nom dans la nomenclature Mekanika : Rail DIN 35 mm (contacteur et relais) |
| Relais de puissance modulaire rail DIN 25 A, bobine 24 V CC (ex. Finder 22.32 24 V), 2 NO | 1 | 38,00 € (estimé) | nom dans la nomenclature Mekanika : Relais de puissance 25 A pour la Makita |

**AliExpress** : 129,72 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Module relais 5 V 1 canal (SRD-05VDC, optocouplé)](https://www.aliexpress.com/w/wholesale-5v-relay-module-1-channel.html) | 1 | 1,49 € (estimé) | nom dans la nomenclature Mekanika : 5V Relay Module, 1 Channel |
| [Alimentation à découpage 72 V 1500 W (20–25 A), entrée 110/220 V, sortie ajustable](https://www.aliexpress.com/w/wholesale-72v-1500w-power-supply.html) | 1 | 80,72 € (estimé) | nom dans la nomenclature Mekanika : SMPS 1500W 72V 20A (CNC Fab) |
| [Disjoncteur thermique de façade 15 A 250 VAC à réarmement](https://www.aliexpress.com/w/wholesale-15a-thermal-circuit-breaker-panel.html) | 1 | 3,47 € (estimé) | nom dans la nomenclature Mekanika : Circuit Breaker 15A 250V AC |
| [Prolongateur RJ45 mâle/femelle de façade 50 cm](https://www.aliexpress.com/w/wholesale-rj45-panel-mount-extension-cable.html) | 1 | 3,47 € (estimé) | nom dans la nomenclature Mekanika : Ethernet RJ45 female 50cm, panel mount |
| [Connecteur aviation GX12 2 broches, embase mâle + fiche femelle](https://www.aliexpress.com/w/wholesale-gx12-aviation-connector.html) | 1 | 2,48 € (estimé) | nom dans la nomenclature Mekanika : GX12 male 2 pins aux 45cm, panel mount (Emergency Button) |
| [Connecteur aviation GX12 2 broches, embase mâle + fiche femelle](https://www.aliexpress.com/w/wholesale-gx12-aviation-connector.html) | 2 | 4,96 € (estimé) | nom dans la nomenclature Mekanika : GX12 male 2 pins aux 45cm, panel mount (Safety Enclosure) |
| [Connecteur aviation GX12 3 broches, embase mâle + fiche femelle](https://www.aliexpress.com/w/wholesale-gx12-aviation-connector.html) | 1 | 2,48 € (estimé) | nom dans la nomenclature Mekanika : GX12 male 3 pins aux 45cm, panel mount (Probe) |
| [Connecteur aviation GX12 5 broches, embase mâle + fiche femelle](https://www.aliexpress.com/w/wholesale-gx12-aviation-connector.html) | 3 | 8,33 € (estimé) | nom dans la nomenclature Mekanika : GX12 male 5 pins output 45cm, panel mount (VFD, Laser) |
| [Prolongateur HDMI femelle de façade vers micro-HDMI mâle](https://www.aliexpress.com/w/wholesale-hdmi-panel-mount-micro-hdmi.html) | 1 | 4,46 € (estimé) | nom dans la nomenclature Mekanika : HDMI (female) panel mount to micro HDMI (male) |
| [Prolongateur USB-A mâle/femelle de façade 30 cm](https://www.aliexpress.com/w/wholesale-usb-panel-mount-extension-cable.html) | 2 | 4,96 € (estimé) | nom dans la nomenclature Mekanika : USB-A male to A female panel mount, 30cm |
| [Prolongateur USB-A mâle/femelle de façade 50 cm](https://www.aliexpress.com/w/wholesale-usb-panel-mount-extension-cable.html) | 1 | 2,98 € (estimé) | nom dans la nomenclature Mekanika : USB-A male to A female panel mount, 50cm, Blue (FAB) |
| [Câble USB-A vers USB-B coudé 30 cm](https://www.aliexpress.com/w/wholesale-usb-a-usb-b-angle-cable-30cm.html) | 1 | 2,98 € (estimé) | nom dans la nomenclature Mekanika : USB-A USB-B cable 30cm Elbow type |
| [Toile inox ouverture 0,5 mm, feuille 30×30 cm](https://www.aliexpress.com/w/wholesale-stainless-steel-mesh-sheet-0.5mm.html) | 1 | 6,94 € (estimé) | nom dans la nomenclature Mekanika : Dust Filter Mesh, 13cmx20cmx0.375mm, 0.5mm aperture |

**Reichelt (reichelt.com/be)** : 120,91 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [SUN MF92252V2-1, ventilateur axial 92×92×25 mm 24 V CC, 76,4 m³/h](https://www.reichelt.com/be/fr/shop/produit/ventilateur_axial_92_x_92_x_25_mm_24_v_76_4_m3_h_32_dba-260692) | 1 | 3,83 € | nom dans la nomenclature Mekanika : Axial Fan 24V 92x92mm, panel mount |
| [Grille de protection métallique pour ventilateur 92 mm](https://www.reichelt.com/be/fr/shop/recherche/grille%20ventilateur%2092) | 1 | 1,19 € (estimé) | nom dans la nomenclature Mekanika : Fan cover 92mm |
| [SanDisk Ultra microSDHC 32 Go A1 (SDSQUA4032GGN6MA)](https://www.reichelt.com/be/fr/shop/produit/carte_memoire_microsdhc_32_go_sandisk_ultra-297179) | 1 | 18,89 € | nom dans la nomenclature Mekanika : MicroSD 32GB Samsung Evo+ |
| [Bornier à vis 2 pôles pas 5,08 mm pour CI](https://www.reichelt.com/be/fr/shop/recherche/AKL%20101-02) | 1 | 0,35 € (estimé) | nom dans la nomenclature Mekanika : Screw 2 Way PCB Terminal Block 5mm Pitch |
| [Bornier à ressort (sans vis) 4 pôles pas 3,5 mm pour CI](https://www.reichelt.com/be/fr/shop/recherche/bornier%203,5%204) | 1 | 1,19 € (estimé) | nom dans la nomenclature Mekanika : Screwless 4 Way PCB Terminal Block 3.5mm Pitch |
| [Clé USB 8 Go (plus petite capacité courante)](https://www.reichelt.com/be/fr/shop/recherche/cl%C3%A9%20USB%208%20Go) | 1 | 5,45 € (estimé) | nom dans la nomenclature Mekanika : USB Key 2Gb |
| [Neutrik NC3FAV, embase XLR 3 femelle, CI vertical, SANS contact de masse (NC3FAV2 convient aussi)](https://www.reichelt.com/be/fr/shop/recherche/XLR%203%20femelle) | 6 | 28,56 € (estimé) | nom dans la nomenclature Mekanika : XLR 3 pole female panel, vertical PCB |
| [Fiche banane mâle noire 4 mm à vis, 16 A](https://www.reichelt.com/be/fr/shop/recherche/fiche%20banane%20noire) | 1 | 1,49 € (estimé) | nom dans la nomenclature Mekanika : Black Male Banana Connector - Screw Termination, 50V, 16A |
| [Cosses femelles isolées bleues 4,8×0,5 mm, 1,5–2,5 mm² (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/cosse%20femelle%204,8%20bleu) | 1 | 4,96 € (estimé) | nom dans la nomenclature Mekanika : Blue Insulated Female Spade Connector, Receptacle, 4.8 x 0.5mm Tab Size, 1.5mm² to 2.5mm² |
| [Embase C14 à visser avec porte-fusible 5×20, 10 A](https://www.reichelt.com/be/fr/shop/recherche/embase%20C14%20fusible) | 1 | 3,47 € (estimé) | nom dans la nomenclature Mekanika : C14 Panel Mount 10A fuse |
| [Douille banane femelle 4 mm à languette](https://www.reichelt.com/be/fr/shop/recherche/douille%20banane) | 1 | 1,19 € (estimé) | nom dans la nomenclature Mekanika : Female Banana Socket - Tab Termination |
| [Cosses fourche isolées rouges M4, 0,5–1,5 mm² (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/cosse%20fourche%20M4) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Fork Spade Terminal 0.5mm² to 1.5mm², 22AWG to 16AWG, M4 Stud Size |
| [Fusible 5×20 mm temporisé T 10 A (boîte de 10)](https://www.reichelt.com/be/fr/shop/recherche/fusible%205x20%20T%2010A) | 1 | 2,48 € (estimé) | nom dans la nomenclature Mekanika : Fuse T slow 10A |
| [Embouts de câblage isolés 0,75 mm² (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/embout%20de%20c%C3%A2blage%200,75) | 1 | 2,48 € (estimé) | nom dans la nomenclature Mekanika : Insulated Crimp Bootlace Ferrule |
| [Cosses rondes isolées rouges M4, 0,5–1,5 mm² (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/cosse%20ronde%20M4) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Insulated Ring Terminal 0.5mm² to 1.5mm², 22AWG to 16AWG, M4 Stud Size |
| [Cordon secteur C13 vers fiche CEE 7/7 (Schuko/type E), 2 m, 10 A](https://www.reichelt.com/be/fr/shop/recherche/c%C3%A2ble%20C13) | 1 | 4,46 € (estimé) | nom dans la nomenclature Mekanika : Power Cable C13 IEC to CEE 7/4, Schuko, 2m, 10 A, 250 V |
| [Interrupteur à bascule bipolaire (DPST) de façade, 250 V](https://www.reichelt.com/be/fr/shop/recherche/interrupteur%20%C3%A0%20bascule%20bipolaire) | 2 | 4,36 € (estimé) | nom dans la nomenclature Mekanika : Rocker switch DPST, panel mount |
| [WAGO 221-413, borne de connexion 3 conducteurs](https://www.reichelt.com/be/fr/shop/produit/borne_de_connexion_raccord_3_conducteurs-149799) | 5 | 2,78 € | nom dans la nomenclature Mekanika : Wago 3 connectors |
| [WAGO 221-415, borne de connexion 5 conducteurs](https://www.reichelt.com/be/fr/shop/produit/borne_de_connexion_raccord_5_conducteurs-149800) | 5 | 4,02 € | nom dans la nomenclature Mekanika : Wago 5 connectors |
| [Neutrik NC4FD-L-1, embase XLR 4 femelle (vis M3), plus 4 fils de 18 cm](https://www.reichelt.com/be/fr/shop/recherche/XLR%204%20femelle) | 4 | 21,82 € (estimé) | nom dans la nomenclature Mekanika : XLR 4 pole female panel M3, Pre-wired 18cm breakout |

**PlanetCNC (planet-cnc.com)** : 82,80 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [PlanetCNC controller license (logiciels TNG + CNCUSB)](https://shop.planet-cnc.com/product/planetcnc-controller-license/) | 1 | 82,80 € | code lié à la carte ; sans lui, 25 lignes de programme au plus |

**Découpe laser en ligne (Laserboost / Fractory / Xometry) - devis à faire** : 79,56 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Pièce acier S235 découpée laser 1,5 mm + pliage : Fab_Control_Unit_Base_v50_Base_t1.5mm_x1.step](https://www.laserboost.com) | 1 | 50,41 € (estimé) | fond du boîtier, tôle pliée |
| [Pièce acier S235 découpée laser 1,5 mm + pliage : Fab_Control_Unit_Cover_v14_Cover_t1.5mm_x1.step](https://www.laserboost.com) | 1 | 29,15 € (estimé) | capot du boîtier, tôle pliée |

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
| [Elesa+Ganter DVA.4-15-15-M4-10-55 : pied caoutchouc Ø15 x 15, goujon acier M4 x 10](https://www.tme.eu/fr/details/dva4-15-15-m4/jambes/elesa-ganter/dva-4-15-15-m4-10-55/) | 10 | 6,30 € | nom dans la nomenclature Mekanika : Rubber foot M4 |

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
| [Nutenstein mit Steg I-Typ Nut 6 M5, einschwenkbar, Federkugel (art. 62361-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M5) | 8 | 2,42 € | 118 en tout ; répartition indicative : 10 au chariot, 50 au portique, 50 au châssis, 8 au boîtier |

**JLCPCB** : 2,28 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [5 PCB 2 couches ≤ 100×100 mm, 1,6 mm, HASL (sans composants)](https://jlcpcb.com/) | 1 | 2,28 € (estimé) | nom dans la nomenclature Mekanika : PCB Custom for CNC Limit Switches |

**Total de la section, hors port : 653,27 €**
<!-- /achats:5-boitier -->

Si l'essai 1 bis a été fait, la carte PlanetCNC, les alimentations 24 V et 48 V et l'optocoupleur sont déjà là.

### Documents à joindre

Dans [`5-boitier/documents/`](5-boitier/documents/) :

| Fichier | À qui | Remarque |
|---|---|---|
| `Fab_Control_Unit_Base_v50_Base_t1.5mm_x1.step` et `Fab_Control_Unit_Cover_v14_Cover_t1.5mm_x1.step` | découpeur qui plie | tôle de 1,5 mm pliée ; le développé est à calculer par le découpeur ; écrous à sertir M3 à poser |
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
2. **Présenter chaque composant dans la tôle avant de percer** : driver CL57T, alimentation 48 V, pont du rail DIN, prise de la Makita, 4 presse-étoupes, bouton marche.
3. **Câbler la partie 24 V et la carte PlanetCNC,** avant de fixer l'alimentation 48 V, qui passe près de ses borniers.
4. **Câbler la puissance :** embase et fusible 10 A, interrupteur, disjoncteur, contacteur, puis les alimentations 72 V et 48 V et le relais de la Makita.
5. **Régler les 4 drivers** sur 6400 impulsions par tour, et l'alimentation 48 V à 48 V au plus.
6. **Câbler les alarmes** des 4 drivers en série sur l'entrée IN4.

Trois règles : le driver CL57T ne se branche **jamais** sur le 72 V ; le 24 V reste hors contacteur, pour que la carte garde la position après un arrêt d'urgence ; le fusible de 10 A de l'embase protège tout, Makita comprise.

### Contrôles avant de continuer

À faire sans moteur branché, puis avec.

- [ ] Continuité de la terre entre la broche de terre de l'embase et la tôle, le capot et chaque alimentation.
- [ ] Tensions à vide : 24 V, 48 V (pas plus), 72 V.
- [ ] Le contacteur ne colle qu'après un appui sur le bouton marche, et retombe à l'arrêt d'urgence. Arrêt d'urgence relâché, rien ne repart seul.
- [ ] Arrêt d'urgence enfoncé : plus de 72 V ni de 48 V, plus de tension sur la prise de la Makita, mais la carte et le Pi restent alimentés.
- [ ] PlanetCNC signale l'arrêt d'urgence, et l'alarme quand on débranche le codeur d'un driver.

## 6. Les câbles et les chaînes

Les chaînes porte-câbles de X et de Y, les câbles des moteurs, des codeurs et des capteurs, l'arrêt d'urgence sur le châssis.

### À acheter

<!-- achats:6-cables -->
**Achat local (bricolage / grossiste électrique)** : 81,37 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Goulotte flexible fendue à visser 30 mm (31 x 33), L 500 mm, ex. Hager VK flex M5692](https://hager.com/fr-be/catalogue/produits/m5692-goulot-vk-flex-30-500mm) | 3 | 23,80 € (estimé) | nom dans la nomenclature Mekanika : Cable Trunking D31mm L500mm |
| Chemin de câbles tôle perforée acier galvanisé 100 x 50 mm, longueur 3 m, à recouper en 2 x 1,5 m | 1 | 39,67 € (estimé) | nom dans la nomenclature Mekanika : FAB - Steel cable tray 3000mm (2x1500mm) |
| Console / bras support pour chemin de câbles 100 mm | 2 | 11,90 € (estimé) | nom dans la nomenclature Mekanika : Steel cable tray cantilever arm |
| Gaine spiralée polyéthylène Ø 15 à 20 mm, 2 m (ou 2,5 m) | 1 | 6,00 € (estimé) | nom dans la nomenclature Mekanika : Gaine spiralée pour regrouper les câbles |

**AliExpress** : 80,33 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Câble blindé 3×0,3 mm² (RVVP, équivalent LiYCY 3×0,25), vendu au mètre](https://www.aliexpress.com/w/wholesale-rvvp-3-core-shielded-cable.html) | 25 | 24,79 € (estimé) | 25 m ; en couper un bout pour l'essai au banc si besoin |
| [Câble moteur blindé souple 4×1,0 mm² (TRVVP, pour chaîne porte-câbles), au mètre](https://www.aliexpress.com/w/wholesale-trvvp-4-core-1mm-shielded-cable.html) | 4 | 11,11 € (estimé) | nom dans la nomenclature Mekanika : Motor cable X 340cm, Red (Fab) |
| [Câble moteur blindé souple 4×1,0 mm² (TRVVP, pour chaîne porte-câbles), au mètre](https://www.aliexpress.com/w/wholesale-trvvp-4-core-1mm-shielded-cable.html) | 4 | 11,11 € (estimé) | nom dans la nomenclature Mekanika : Motor cable Y1 340cm, Green (Fab) |
| [Câble moteur blindé souple 4×1,0 mm² (TRVVP, pour chaîne porte-câbles), au mètre](https://www.aliexpress.com/w/wholesale-trvvp-4-core-1mm-shielded-cable.html) | 6 | 16,66 € (estimé) | nom dans la nomenclature Mekanika : Motor cable Y2 530cm, Yellow (Fab) |
| [Câble moteur blindé souple 4×1,0 mm² (TRVVP, pour chaîne porte-câbles), au mètre](https://www.aliexpress.com/w/wholesale-trvvp-4-core-1mm-shielded-cable.html) | 6 | 16,66 € (estimé) | nom dans la nomenclature Mekanika : Motor cable Z 570cm, Blue (Fab) |

**Reichelt (reichelt.com/be)** : 80,17 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Boîtier Molex Micro-Fit 3.0 femelle (43025, nombre de voies à confirmer)](https://www.reichelt.com/be/fr/shop/recherche/micro-fit%203.0) | 4 | 3,57 € (estimé) | nom dans la nomenclature Mekanika : Micro-Fit 3.0 Female Connector Housing |
| [Boîtier Molex Micro-Fit 3.0 mâle (43020/43640, nombre de voies à confirmer)](https://www.reichelt.com/be/fr/shop/recherche/micro-fit%203.0) | 1 | 0,85 € (estimé) | nom dans la nomenclature Mekanika : Micro-Fit 3.0 Male Connector Housing |
| [Contact à sertir Molex Micro-Fit femelle 43030-0007 (20–24 AWG)](https://www.reichelt.com/be/fr/shop/produit/contact_a_sertir_molex_micro-fit_connecteur_femelle-236641) | 14 | 2,08 € | nom dans la nomenclature Mekanika : Micro-Fit Female Crimp Terminal Contact |
| [Contact à sertir Molex Micro-Fit mâle 43031-0008 (20–24 AWG)](https://www.reichelt.com/be/fr/shop/produit/contact_a_sertir_molex_micro-fit_barrette-236644) | 4 | 1,82 € | nom dans la nomenclature Mekanika : Micro-Fit Male Crimp Terminal Contact |
| [Neutrik NC4MXX-B, fiche XLR 4 mâle de câble, noire](https://www.reichelt.com/be/fr/shop/produit/connecteur_de_cable_4_broches_avec_boitier_chrome_noir-414152) | 3 | 17,40 € | nom dans la nomenclature Mekanika : XLR4 Male - NC4MXX-BAG |
| [Colliers de serrage 100×2,5 mm (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/collier%20100%202,5) | 1 | 1,98 € (estimé) | nom dans la nomenclature Mekanika : Cable Tie 100mm x 2.5 mm |
| [Colliers de serrage noirs 200×4,6 mm (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/collier%20200%204,8) | 1 | 3,97 € (estimé) | nom dans la nomenclature Mekanika : Cable Tie 200mm x 4.6 mm, Black |
| [Colliers de serrage blancs 368×4,8 mm (sachet de 100)](https://www.reichelt.com/be/fr/shop/recherche/collier%20370) | 1 | 5,95 € (estimé) | nom dans la nomenclature Mekanika : Cable Tie 368mm x 4.8 mm, White |
| [Neutrik NC4MXX-B, fiche XLR 4 mâle de câble, noire](https://www.reichelt.com/be/fr/shop/produit/connecteur_de_cable_4_broches_avec_boitier_chrome_noir-414152) | 4 | 23,21 € (estimé) | nom dans la nomenclature Mekanika : Fiches XLR 4 mâles pour les câbles moteur (côté boîtier) |
| [Neutrik NC4FXX-B, fiche XLR 4 femelle de câble, noire](https://www.reichelt.com/be/fr/shop/recherche/NC4FXX) | 3 | 19,34 € (estimé) | nom dans la nomenclature Mekanika : Fiches XLR 4 femelles pour les câbles moteur (côté moteur) |

**Motedis (motedis.fr)** : 70,77 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Chaîne porte-câbles CK 24 largeur 60 mm (24 × 60 int., 32 × 75 ext., pas 44 mm), sachets de 1 m + 1 paire d'éléments de connexion](https://www.motedis.fr/fr/Chaine-porte-cables-CK-24-1-sachet-24-maillons-longueur-1m) | 1 | 28,94 € | nom dans la nomenclature Mekanika : Cable chain TEZ25.50K 1200mm |
| [Chaîne porte-câbles CK 24 largeur 60 mm (24 × 60 int., 32 × 75 ext., pas 44 mm), sachets de 1 m + 1 paire d'éléments de connexion](https://www.motedis.fr/fr/Chaine-porte-cables-CK-24-1-sachet-24-maillons-longueur-1m) | 1 | 41,56 € | nom dans la nomenclature Mekanika : Cable chain TEZ25.50K 1800mm |
| [Rondelle DIN 9021 M5, acier zingué (réf. DIN9021-ZN-M5), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M5) | 1 | 0,27 € | nom dans la nomenclature Mekanika : DIN9021 Washer M5x15 |

**StepperOnline (entrepôt DE)** : 38,20 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Câbles codeur longs StepperOnline : 2 × CE3M (2,7 m, pour X et Y1) + 2 × CE5M (4,7 m, pour Y2 et Z)](https://www.omc-stepperonline.com/fr/4-7m-185-cable-d-extension-d-encodeur-pour-moteur-pas-a-pas-en-boucle-fermee-ce5m) | 4 | 38,20 € (estimé) | nom dans la nomenclature Mekanika : Rallonges de câble codeur (boucle fermée) |

**Dold Mechatronik (aluprofile-express.de)** : 18,76 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Abdeckprofil Kunststoff NBR I-Typ Nut 6, ca. 1000 mm (art. 62491)](https://www.aluprofile-express.de/Abdeckprofil-Kunststoff-NBR-I-Typ-Nut-6-ca-1000-mm) | 1 | 5,94 € | nom dans la nomenclature Mekanika : Cable Cover for I-type 6 Profile (2m) |
| [Nutenstein mit Steg I-Typ Nut 6 M4, einschwenkbar, Federkugel (art. 62347-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M4) | 24 | 11,61 € | nom dans la nomenclature Mekanika : I-Type Sliding Nut M4 |
| [Nutenstein mit Steg I-Typ Nut 6 M6, einschwenkbar, Federkugel (art. 62354-VK)](https://www.aluprofile-express.de/Nutenstein-mit-Steg-I-Typ-Nut-6-Gewindedurchmesser-M6) | 4 | 1,21 € | 232 en tout ; répartition indicative : 6 au chariot, 18 au portique, 180 au châssis, 24 aux crémaillères, 4 aux câbles |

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

**Total de la section, hors port : 377,45 €**
<!-- /achats:6-cables -->

- **Chaîne porte-câbles :** le sachet de 1 m était en rupture chez Motedis le 12 décembre 2026.
- **Chaîne imprimée en 3D à la place :** c'est possible, et ça retire environ 70 € d'achats (les deux lignes Motedis ci-dessus, qui restent comptées dans le budget). Il faut 1,2 m pour X et environ 1,1 m pour Y. Ce que le modèle choisi doit respecter :
  - **passage intérieur** d'au moins 25 × 50 mm, celui de la chaîne d'origine Mekanika ;
  - **largeur hors tout** de 75 mm au plus, comme la chaîne chiffrée (les supports acier font 80 mm de large) ;
  - **embouts** percés de 2 trous M5 dans l'axe de la chaîne, espacés de 60 mm au plus : ils tombent dans la fente de 5,6 × 67 mm du support acier (relevée sur le DXF) ;
  - **rayon de courbure :** non vérifié ici. Il dépend de l'écart de hauteur entre le chemin de câbles et le support mobile, à mesurer une fois le portique monté, avant d'imprimer toute la longueur.
- **Câbles codeur : mesurer avant de commander.** Les câbles longs de StepperOnline font 2,7 m et 4,7 m, et remplacent celui de 1,7 m du kit. Poser une ficelle sur le trajet de chaque câble, de son moteur au boîtier en passant par les chaînes : il faut 5 m au plus. Au-delà, il faut rallonger soi-même en câble blindé.
- **Fiches XLR 4 :** 4 mâles au bout des câbles côté boîtier, 3 femelles au bout côté moteur pour X, Y1 et Y2, et 3 mâles sur les fils des moteurs. Le câble de Z finit par un connecteur Micro-Fit.

### Documents à joindre

Dans [`6-cables/documents/`](6-cables/documents/) : `clip-porte-cables-rainure-6_x18.stl`, à imprimer 18 fois ([cad/impression-3d/](../cad/impression-3d/README.md)). Le reste s'achète sur catalogue.

### Montage

Chapitres [9](https://support.mekanika.io/products/fab-cnc/assembly-guide/9-cable-management) et [11](https://support.mekanika.io/products/fab-cnc/assembly-guide/11-machine-connection) du guide.

| Étape | Guide | Ce qu'on monte, et ce qui change |
|---|---|---|
| 6.1 | 9, étapes 1 et 2 | **Les supports de chaîne** à leur place définitive (2 d'entre eux ont servi de cale en 4.1), dont un sur les 2 entretoises M6×90 du chariot, et le chemin de câbles de X sur le portique. |
| 6.2 | 9, étape 3 | **Le chemin de câbles de Y** entre le pied avant et le pied du milieu, à 150 mm sous le longeron. Le guide le met entre le pied du milieu et le pied arrière : l'écart est le même. |
| 6.3 | 9, étapes 4 à 6 | **Les chaînes.** Celle de Y fait environ 1,2 m au lieu de 1,9 m. Son bout fixe est au milieu de la course, environ 0,7 m derrière le pied avant. Vérifier qu'elle suit le portique d'un bout à l'autre avant de serrer. |
| 6.4 | 9, étapes 10b à 13 | **Les câbles,** dans l'ordre du guide : Z, puis Y2 et X+, puis X, Y1 et X−, puis les capteurs Y. Regrouper au bout de l'axe Y dans la gaine spiralée. Chaque câble codeur suit son câble moteur ; blindage relié d'un seul côté, au boîtier. |
| 6.5 | 9, étapes 14 à 16 | **L'arrêt d'urgence** à l'avant gauche, câble vers le bas ; les goulottes ; le fil de terre du châssis. |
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
| Panneau MDF 18 mm 2500×1220 mm (réf. 69130586) | 1 | 49,90 € (estimé) | coupé en deux : une moitié fait le martyr, l'autre attend l'agrandissement |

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

**Achat local (bricolage / grossiste électrique)** : 2,98 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| Chute de MDF ou contreplaqué ~300 x 300 mm | 1 | 2,98 € (estimé) | nom dans la nomenclature Mekanika : Square Plate - First CNC Test |

**Motedis (motedis.fr)** : 1,60 €

| Article | Qté | Prix TTC | À quoi ça sert |
|---|---:|---:|---|
| [Rondelle DIN 9021 M6, acier zingué (réf. DIN9021-ZN-M6), lot de 10](https://www.motedis.fr/fr/Rondelle-DIN-9021-for-M3-M4-M5-M6-M8-M10-and-M12/DIN-9021-x-M6) | 4 | 1,60 € | à joindre à la commande de visserie Motedis |

**Total de la section, hors port : 113,12 €**
<!-- /achats:7-mise-en-route -->

La licence PlanetCNC, comptée en section 5, devient indispensable ici : sans elle, un programme s'arrête après 25 lignes.

### Premiers mouvements

Dans l'ordre de [reglages-planetcnc.md](../docs/reglages-planetcnc.md), « Premier essai » :

1. **Pignons débrayés** de la crémaillère, ou vitesse très basse.
2. **Chaque capteur** essayé à la main avec un objet en acier : l'entrée change d'état.
3. **L'arrêt d'urgence :** la puissance tombe et le logiciel le signale.
4. **Chaque axe :** 10 mm pour le sens, puis 100 mm pour la distance. X : 320 pas par mm ; Y : 271,7 ; Z : 1280.
5. **Les deux moteurs Y tournent dans le même sens,** vus du portique. Sinon, le portique se met en travers : essayer d'abord à très basse vitesse.
6. **Course de Y :** avancer doucement vers l'arrière, noter la position 10 mm avant la butée, et la saisir comme limite logicielle (environ 1170 mm, au lieu de 2700 dans le profil).
7. **Prise d'origine,** la main sur l'arrêt d'urgence, puis mise d'équerre du portique.
8. **Un dessin au feutre** fixé à la place de la Makita : un carré de 300 mm et ses diagonales. Elles doivent être égales à 0,5 mm près.

### Le martyr

1. **Couper le panneau** de MDF de 18 mm en deux : une moitié de 1250 × 1220 mm fait le martyr, l'autre attend l'agrandissement.
2. **Le fixer :** 36 vis M6×25 avec rondelle large, dans 36 écrous coulissants M6 : 6 par traverse de table 60×60 et par profilé latéral. Têtes noyées dans un lamage de 5 mm, loin des zones qu'on usinera.
3. **Poser les 25 inserts M8** pour les brides.
4. **Surfacer** le martyr avec la machine : c'est ce qui le rend parallèle aux axes.

### La Makita et le palpeur

- La Makita se branche sur la prise du boîtier, commandée par la sortie OUT1 à travers le relais de 25 A. Sa vitesse se règle à sa molette.
- Vérifier que le palpeur d'outil fonctionne en 5 V avant de le câbler sur l'entrée IN1.

### Première découpe

Une chute de MDF ou de contreplaqué de 300 × 300 mm, bridée. Fraise de 6 mm, passes de 3 mm, 1500 mm/min pour commencer. Mesurer la pièce : un carré de 100 mm doit faire 100 mm à 0,2 mm près dans les deux sens.

## Ce qui a été vérifié

Vérifications faites le 12 décembre 2026, sur les fichiers de ce dépôt, le guide officiel (ses 97 étapes) et les sites joignables. **Aucune pièce n'a été achetée, montée ni essayée.**

| Vérification | Résultat |
|---|---|
| Régénération de la liste d'achat, des commandes et du dossier de découpe à partir de leurs sources | identiques aux fichiers du dépôt avant correction |
| Ouverture de tous les DXF, unités, dimensions hors tout | conformes à `cad/steel/*/parts.csv`, tous en millimètres |
| Trous des plaques du chariot comparés aux pièces qui s'y fixent (patins HGH20CA et HGW20CC, logement DSG16H, paliers FK12 et FF12, moteur NEMA 23, bouts des profilés) | tous les entraxes concordent |
| Quantités de chaque étape du guide, additionnées, comparées à la liste d'achat | les lots achetés couvrent les besoins, sauf les oublis ci-dessous |
| Prix et stock de 35 lignes chez Motedis et StepperOnline, relus sur les fiches | 30 conformes, 4 prix changés (+5,54 € en tout), 1 estimation remplacée par des références réelles |

**Erreurs trouvées et corrigées :**

- **Deux taraudages faux dans la liste de découpe.** Le trou de Ø10,2 des flasques du portique était donné « à tarauder M12 », et les 4 trous de Ø4,3 des plaques d'entraînement « à tarauder M5 ». Ce sont des trous de passage : la vis de pivot à épaulement Ø10 dans le premier cas, les vis M4 des paliers FF12 dans le second. Taraudés, ils auraient rendu les 4 pièces inutilisables.
- **Fiches XLR des câbles moteur** (≈ 43 €) : Mekanika livre ses câbles avec leurs fiches ; la liste d'achat prenait le câble au mètre sans les 7 fiches de bout de câble.
- **Fixation du martyr** (≈ 12 € pour la demi-Fab) : 36 écrous coulissants et 36 rondelles, que Mekanika fournit avec son martyr et non avec la machine.
- **Gaine spiralée** (≈ 6 €) : utilisée par le guide, absente de la nomenclature.
- **Un sachet de vis M4×16 en trop** (7 €) : elles ne servent qu'au boîtier du variateur, qui n'est pas construit.
- **Câbles codeur :** ce ne sont pas des rallonges de 3 et 5 m, mais des câbles de 2,7 et 4,7 m qui remplacent celui du kit.

Total de la demi-Fab après corrections : **≈ 5 830 € TTC**, au lieu de 5 774 €.

**Défauts connus, non corrigés :**

- **Vue 3D de la demi-Fab :** elle montre 6 goussets au lieu de 8, et dessine les rails de l'axe Z en 200 mm sous l'étiquette « 300 mm ». Les textes et la liste d'achat sont justes ; seul le dessin est en retard. Le régénérer demande de retélécharger les fichiers 3D officiels (280 Mo).
- **Vis M5×20 (sachet de 9 €) :** aucun usage trouvé dans le guide pour la Z350. Laissé dans la liste, faute de certitude.

## Ce qui reste à vérifier

| Point | Pourquoi ce n'est pas fait | Quand le faire |
|---|---|---|
| Prix et stock chez Dold, Sorotec, TME, Reichelt, PlanetCNC, AliExpress, Audiophonics | sites non joignables depuis l'environnement où cette notice a été écrite ; les prix datent du chiffrage de novembre | au panier, avant chaque commande |
| Port d'un petit colis chez les deux boutiques Dold, port d'un kit seul chez StepperOnline | même raison | au panier, pour le pilote |
| Prix de l'acier découpé (≈ 590 € estimés, fourchette 320 à 850 €) | seul un devis le donnera | dès maintenant |
| TVA des prix StepperOnline | les fiches ne disent pas si le prix est hors taxes | au panier |
| Connecteurs des câbles codeur longs, et leur tenue en chaîne porte-câbles | fiches techniques non joignables | avant la section 6 |
| Trous du support Ø65 de la Makita | dépendent du modèle acheté | à la réception, section 1 |
| Dépassement du capteur Z+ | le gabarit officiel n'a pas de plan coté pour cette cote | au premier essai, section 1 bis |
| Démarrage de l'image Mekanika sur un Raspberry Pi 5 | prévue pour le Pi 4B | section 1 bis |
| Dimensions des composants ajoutés dans le boîtier | relevées de mémoire des catalogues | pièces en main, avant de percer |
| Entraxe de la platine des roulettes FM-60 (58 mm) | lu sur le plan PDF de Motedis, pas mesuré | à la réception, section 3 |
