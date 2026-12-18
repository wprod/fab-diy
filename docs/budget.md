# Budget DIY : chiffrage pour la France

Chiffrage ligne par ligne de [`bom/fab-diy-bom.csv`](../bom/fab-diy-bom.csv) : 191 lignes, plus quelques ajouts et les frais de port.
Prix **TTC pour un particulier en France (TVA 20 %)**, livraison en France. Prix relevés le 8 novembre 2026.
Les recherches sont dans [`bom/chiffrage/`](../bom/chiffrage/), rangées en lots appliqués dans l'ordre. Un lot plus récent remplace les prix d'un lot plus ancien :

| Lot | Contenu |
|---|---|
| A, B, C, D | Premier chiffrage : structure, guidage, électronique, visserie et acier |
| E | Matériel déjà possédé : Makita, Raspberry Pi 5 |
| F | Fournisseurs alternatifs à qualité égale : crémaillères, rails |
| G | France : frais de port, prises au standard français |
| H | Visserie livrée en France |
| I | Moteurs en boucle fermée, martyr |
| J | Revue finale : arrêt d'urgence câblé, relais 25 A pour la Makita, poulies clavetées |
| K | Choix de câblage : contacteur à bobine 24 V, relais et prise de la Makita dans le boîtier de commande, boîtier VFD reporté |
| L | Axe Z350 (course de Z de 210 mm au lieu de 110), martyr d'une seule épaisseur |
| M | Clips et gabarit imprimés en 3D |
| N | Vérification finale du 12 décembre 2026 : prix Motedis et StepperOnline relus, fiches XLR des câbles moteur, gaine spiralée, fixation du martyr |
| O | Relecture du 13 décembre 2026 : tige filetée des entretoises et des butées, butées à trou taraudé, boîte d'arrêt d'urgence, fiches XLR des capteurs, moteur Z en XLR 4, câbles codeur de 4,7 m, rallonge de la Makita, petit matériel de câblage, lots de visserie trop justes, disjoncteur retiré |
| P | Pignon-poulie renforcé (v3) : âme 42CrMo4 nitrurée, denture de 25 mm, poulie alu de marque, fait sur plan par un atelier d'engrenages |
| Q | Pièces d'origine achetées chez Mekanika (devis S34566 du 15 décembre 2026, 1 105,37 € TTC port compris) : pignon-poulie, ses entretoises, vis à épaulement et ressorts, crémaillères de 1 m et de 500 mm, vis à billes X |
| R | Poulies moteur livrées finies par Z24.de (alésage 14 mm et rainure de clavette), à la place de la rainure faite par un atelier |

Pour tout recalculer : `python3 scripts/price_bom.py`. Pour un chiffrage belge : `FAB_PAYS=BE python3 scripts/price_bom.py`.

## Total

**Version retenue : la [demi-Fab](demi-fab.md) à plat, sur roulettes, ≈ 6 460 € TTC.** Les chiffres ci-dessous sont ceux de la Fab complète : la demi-Fab en retire 1 408 €, roulettes comprises, détaillés dans sa page.

| | Montant TTC |
|---|---|
| **Total chiffré, port compris** | **≈ 7 870 €** |
| dont prix lus sur la page produit | 5 412 € (69 %) |
| dont estimations | 2 459 € (acier découpé, sécurité électrique, articles AliExpress, port) |
| Avec 10 % d'imprévus (outillage, oublis) | ≈ 8 400 € |
| Variante économique (voir plus bas) | ≈ 6 090 € |
| [Demi-Fab](demi-fab.md) : moitié avant, 1330 × 1170 mm, sur roulettes, agrandissable | ≈ 6 460 € (+ ≈ 1 600 € pour l'agrandir) |
| [Demi-Fab inclinée](demi-fab-inclinee.md) (variante écartée) : la même, sans pieds, à 70° sur un berceau | ≈ 6 860 € |
| Avec le kit broche 2,2 kW + VFD au lieu de la Makita | ≈ 8 100 € (boîtier VFD compris) |
| **Kit officiel Mekanika**, « Pack Fab dès 12 463 € HT » | ≈ 14 960 € TTC |

**Ce qui a changé depuis le premier chiffrage (~7 530 €) :**

| Changement | Effet |
|---|---:|
| Makita et Raspberry Pi 5 déjà possédés (lot E) | ≈ −215 € |
| Crémaillères Gambini de 2 m chez DamenCNC (lot F) | ≈ −296 € |
| Rails, patins et paliers chez Sorotec (lot F) | ≈ −131 € |
| TVA française à 20 % au lieu de 21 % | ≈ −57 € |
| Frais de port vers la France (lot G) | ≈ +17 € |
| Visserie chez TME et Motedis.fr au lieu de Wegertseder (lot H) | ≈ −90 € |
| Moteurs en boucle fermée et martyr (lot I) | ≈ +288 € |
| Revue finale : arrêt d'urgence câblé, relais 25 A, poulies clavetées (lot J) | ≈ +181 € |
| Choix de câblage : boîtier VFD reporté, pattes retirées, 4e sachet de chaîne (lot K) | ≈ −84 € |
| Quantités corrigées d'après le modèle 3D : 11 profilés 30×60 au lieu de 9, 14 goussets au lieu de 12 | ≈ +79 € |
| Axe Z350 (+14 €) et martyr d'une seule épaisseur (−50 €) (lot L) | ≈ −35 € |
| Gabarit de montage imprimé en 3D au lieu d'une commande laser à part, masse réelle des clips (lot M) | ≈ −15 € |
| Vérification finale (lot N) : fiches XLR des câbles moteur (+43 €), fixation du martyr (+28 €), gaine spiralée (+6 €), prix relus (−3 €), sachet de vis M4×16 inutile sans boîtier VFD (−7 €) | ≈ +67 € |
| Relecture du 13 décembre 2026 (lot O) : petit matériel de câblage (+35 €), fiches XLR 3 des capteurs (+23 €), rallonge de la Makita (+20 €), moteur Z en XLR 4 (+12 €), câbles codeur de 4,7 m (+9 €), boîte d'arrêt d'urgence (+7 €), tiges filetées (+6 €), vis à tête bombée du martyr (+7 €), autre visserie (+3 €) ; retirés : connecteurs Micro-Fit, disjoncteur, un interrupteur et un connecteur en double, 2e sachet de vis M6×25 (−25 €) | ≈ +97 € |
| Pignon-poulie renforcé v3 au lieu de l'assemblage pignon C45 non trempé + poulie AliExpress (lot P, estimation) | ≈ +322 € |
| Pignon-poulie d'origine Mekanika en acier trempé au lieu de la v3 (lot Q, devis reçu : 372 € + 42 € de port) | ≈ −46 € |
| Poulies moteur livrées finies par Z24.de, port compris (lot R, prix à vérifier au panier) | ≈ +41 € |
| Crémaillères, vis à billes X et petites pièces du pignon achetées chez Mekanika (lot Q complété, devis reçu) : crémaillères de 1 m à 150 € au lieu de 296 €, port Mekanika porté de 42 à 91 € | ≈ −20 € (−63 € sur la demi-Fab) |
| Alimentation 72 V 1500 W vendue en Europe (Ampul, marquée CE) au lieu du générique AliExpress, port compris (lot S, prix relevé par recherche web) | ≈ +255 € |

## Matériel déjà possédé

**Raspberry Pi 5 16 Go, déjà équipé d'un SSD,** à la place du Pi 4 2 Go :
- PlanetCNC TNGv2 a une version « RaspberryPi 5 (64bit) » (version du 2026-08-12).
- Mêmes trous de fixation que le Pi 4.
- Deux ajouts : un convertisseur 24 V → 5 V **5 A** (avec 3 A, l'USB est bridé à 600 mA ; le SSD tient aussi dans ces 5 A) et un ventilateur actif.
- **Le système tourne sur le SSD**, plus fiable qu'une carte SD, qui s'use et supporte mal les coupures. La carte microSD de la liste sert à essayer l'image Mekanika sans effacer le SSD, puis reste dans le boîtier comme carte de secours ([reglages-planetcnc.md](reglages-planetcnc.md)).

**Affleureuse Makita** à la place du kit broche 2,2 kW + VFD :
- **Hypothèse :** RT0701C/RT0702C, corps Ø65 mm. À confirmer.
- **Ajouts :**
  - un support alu Ø65 mm (à vérifier : un vrai 65,0 mm d'alésage) ;
  - une prise de façade 2P+T.
- **Plaque de broche :** elle n'a pas d'alésage central. Les trous du support Ø65 se percent à la main, support en main ; commander le support en premier ([notice](../notice/README.md), étape 1.12).
- **Pas de boîtier VFD pour l'instant (lot K).** Le relais 25 A et la prise de la Makita sont dans le boîtier de commande. PlanetCNC (M3/M5) pilote le module relais 5 V d'origine, qui commande le relais 25 A. Ce relais est en aval du contacteur d'arrêt d'urgence : **l'arrêt d'urgence coupe la Makita électriquement**, sans dépendre du logiciel. Les tôles du boîtier VFD seront à découper le jour où la broche 2,2 kW arrive.
- **Limites :**
  - 710 W, 3 fois moins de puissance ;
  - vitesse réglée à la main, minimum 10 000 tr/min ;
  - plus bruyante (charbons) ;
  - fraises de 8 mm de queue maximum.
- **Usage :** très bien pour démarrer sur bois, MDF et plastiques. La broche reste l'évolution naturelle.

## Fournisseurs alternatifs, à qualité égale

| Poste | Avant | Après | Pourquoi c'est équivalent |
|---|---:|---:|---|
| Crémaillères | 1 684 € (Dold, 6 × 1 m) | 1 403 € port compris (DamenCNC 2 × 2 m + Dold 2 × 1 m) | Gambini (Italie), qualité 6, rectifiée sur toutes les faces, dents trempées à 56-60 HRC. **Le STEP du vendeur a été mesuré** : 24×24, ligne primitive 22 mm, même perçage que Dold. Une jonction de moins par côté |
| Rails, patins, paliers | 1 013 € (Dold) | 897 € port compris (Sorotec Blue Line) | Dold ne vend pas du HIWIN mais un compatible HGR sans marque (classe P, précharge moyenne). Sorotec Blue Line est du même niveau |
| Visserie | ~408 € (Wegertseder) | 321 € port compris (TME + Motedis.fr) | DIN 912 en 8.8 minimum : **Bossard** noirci chez TME, zingué blanc chez Motedis (même résistance, l'aspect seul change). Les deux livrent les particuliers en France |

**Non retenu :**
- **Motedis** pour les cornières et écrous : prix de déstockage avec 0 pièce disponible à ce prix.
- **Profilés :** Dold reste le moins cher avec coupe et taraudage.
- **Misumi :** rainure 8 et vente aux professionnels seulement.
- **Wegertseder :** ne livre pas tous les particuliers hors Allemagne et Autriche.
- **Vrai HIWIN :** ~100 € de plus. C'est une montée en qualité possible, pas une économie.

## Moteurs en boucle fermée (lot I)

La commande reste **PlanetCNC Mk3/4 + licence sur le Raspberry Pi 5**, comme l'original : tout le boîtier, la carte des fins de course et le câblage de la Fab sont conçus pour elle. Les drivers en boucle fermée acceptent ses signaux step/dir 5 V. Seuls les moteurs changent, en gardant le niveau de l'original ou mieux :

| Poste | Avant | Après | Pourquoi |
|---|---|---|---|
| X, Y1, Y2 | 3 NEMA 34 8,2 N·m en boucle ouverte + drivers 2DM860H | **3 kits StepperOnline 1-CL86T-S90-V41** : NEMA 34 **9 N·m** en boucle fermée + driver CL86T, 94 € le kit | Plus de couple, et un moteur qui ne perd plus de pas sans le dire. Arbre Ø14 claveté inchangé, driver 24-110 V : l'alimentation 72 V reste |
| Z | NEMA 23 3 N·m + 2DM860H sous 72 V | **Kit 1-CL57T-S30A-V41** neuf (NEMA 23 3 N·m en boucle fermée), 71 €, + **alimentation Mean Well LRS-350-48** (40 €) | La XE-PRO garde son moteur. Le driver CL57T monte à 48 V au maximum, d'où l'alimentation 48 V séparée. Arbre Ø8 inchangé |
| Martyr | — | 1 panneau MDF 18 mm 2500×1220 en une seule épaisseur (2 avant le lot L) + 50 inserts M8 acier, ~85 € | N'était pas dans la nomenclature Mekanika |

**À savoir :**
- Les kits n'ont que 1,7 m de câble codeur : 4 câbles codeur longs sont comptés (4 × CE5M de 4,7 m, ~47 € ; les CE3M de 2,7 m étaient trop courts pour X et Y1). Ils remplacent le câble du kit, ils ne s'y ajoutent pas. Stock en Chine seulement ; tenue en chaîne porte-câbles non précisée. Mesurer les 4 trajets avant de commander : 5 m au plus.
- Relier la sortie alarme des 4 drivers à une entrée du contrôleur PlanetCNC, pour arrêter la machine dès qu'un driver signale une erreur de suivi. C'est le vrai gain de la boucle fermée sur un portique à deux moteurs. Nombre d'entrées libres sur la Mk3/4 à vérifier.
- grblHAL (carte Flexi-HAL, ~171 €) a été étudié puis écarté : il aurait fallu changer les capteurs, la carte des fins de course, le relais et redessiner le boîtier.
- Le MDF 18 mm des enseignes couvre 1220 des 1330 mm de course X. Pour tout couvrir : MDF 19 mm en 2800×2070 chez un négoce bois, sur devis.

## Sécurité électrique (lot J)

La revue finale a trouvé que la nomenclature n'avait **aucune coupure de puissance câblée**. L'arrêt d'urgence allait seulement au contrôleur : il dépendait du logiciel, ce qui n'est pas une sécurité. Chaîne retenue :

`C14 + fusible 10 A → interrupteur → contacteur 25 A (bobine 24 V CC, auto-maintien) → alimentations 72 V et 48 V, relais Makita (et plus tard VFD)`

- **Arrêt d'urgence Schneider XB5 à 2 contacts NF :** le premier coupe la bobine du contacteur, le second va à l'entrée arrêt d'urgence de PlanetCNC.
- **Bouton marche vert :** après un arrêt d'urgence ou une coupure secteur, rien ne redémarre seul.
- **Alimentation 24 V hors contacteur :** la carte, le Pi et les capteurs restent alimentés et gardent la position.
- **Relais Makita 25 A à bobine 24 V :** le module relais 5 V d'origine ne doit pas couper le secteur d'un moteur universel (ses contacts collent au courant d'appel). Il commande la bobine du relais 25 A.
- **Relecture du 13 décembre 2026 :** pas de disjoncteur (celui de 15 A n'a ni perçage dans la tôle ni utilité derrière le fusible de 10 A) ; le 0 V du 24 V est relié à la terre en un point ; un fusible de 1 A protège le fil qui part vers le bouton d'arrêt d'urgence. Au réarmement, la Makita repart si la broche est encore demandée dans le logiciel : c'est accepté, l'affleureuse étant provisoire. Détail dans [plan-cablage.md](plan-cablage.md).

## Par poste

| Poste | TTC | Commentaire |
|---|---:|---|
| Guidage & transmission | 2 632 € | Crémaillères Q6 rectifiées : **1 277 €**. Rails HGR20 Sorotec : 441 €. Poulies Y clavetées |
| Structure alu | 1 199 € | Profilés coupés et taraudés M6 chez Dold. 11 profilés 30×60 de 1410 mm, comme dans le STEP (la nomenclature en compte 9) |
| Moteurs & électronique | 833 € | Kits en boucle fermée (NEMA 34 9 N·m ×3, NEMA 23), alimentations 72, 48 et 24 V, PlanetCNC (carte + licence 226 €), relais 25 A. Raspberry Pi déjà possédé |
| Visserie & fixations | 759 € | Cornières et écrous coulissants chez Dold, vis chez TME et Motedis.fr |
| Pièces acier découpées | 517 € | **Estimation**, fourchette ~320 à ~850 € selon le découpeur. Sans les tôles du boîtier VFD, reportées |
| Frais de port | 506 € | ~15 envois, dont 126 € chez DamenCNC (barres de 2 m, estimation prudente) et 52 € chez StepperOnline |
| Câblage & connectique | 406 € | Prises et multiprise au standard français, câbles codeur longs, fiches XLR des câbles moteur et des capteurs, fils et barrette de terre du boîtier, rallonge de la Makita |
| Gestion des câbles | 191 € | Chaînes, chemin de câbles, goulottes, gaine spiralée |
| Capteurs & sécurité | 160 € | 6 inductifs M12 PNP, palpeur, arrêt d'urgence 2 NF dans sa boîte, contacteur de puissance, bouton marche |
| Broche | 20 € | Makita déjà possédée : seulement le support Ø65 |
| Martyr, gabarits, impression 3D, divers | 96 € | Dont martyr MDF et inserts acier : 85 €. Clips et gabarit imprimés en PETG : ~1 € de filament |

**Fournisseurs principaux :**
- Dold Mechatronik : ~2 650 €, en deux commandes (profilés via aluprofile-express.de, et mécanique : 2 crémaillères de 1 m, poulies moteur, accouplements).
- Sorotec : 897 € (rails, patins, paliers, port compris).
- DamenCNC : ~810 € (2 crémaillères de 2 m, port compris).
- Découpe laser : ~590 € (acier, plaques de pied et port estimé ; ≈ 590 € aussi pour la demi-Fab, avec les plaques de roulette).
- AliExpress : ~350 €.
- Ampul : ~335 € (alimentation 72 V 1500 W, port estimé compris).
- StepperOnline : 451 € (4 kits en boucle fermée, câbles codeur longs, port des kits compris).
- PlanetCNC : 240 € (carte Mk3/4, licence, port).
- Motedis : 265 € (visserie sur motedis.fr, chaînes porte-câbles et pieds).
- Reichelt : ~260 €.
- Matériel électrique de sécurité (Reichelt, RS ou Conrad) : ~167 € (contacteur, relais 25 A, arrêt d'urgence dans sa boîte, bouton marche, rail DIN).
- TME : 145 €.

## Fournisseurs moins chers à qualité égale : recherche du 8 décembre 2026

Revue des plus gros postes de la demi-Fab (≈ 5 790 € à cette date). **Aucun changement retenu : les fournisseurs actuels restent les moins chers à qualité égale.** Prix TTC France.

| Poste (demi-Fab) | Actuel | Alternative regardée | Verdict |
|---|---|---|---|
| Crémaillères Q6 de 1 m (592 €) | Dold, 294 € pièce | DamenCNC (Gambini Q6) : seulement en 2010,6 mm, 300 € HT, 285 € HT dès 2, soit ~150 € HT le mètre contre 245 € HT chez Dold. Schneeberger Q6 1005,3 mm denture droite : boutique réservée aux professionnels, sans trous | **Remplacé le 15 décembre 2026 : crémaillères d'origine Mekanika,** 125 € HT pièce (150 € TTC), devis S34566. Les 500 mm viennent aussi de Mekanika (85 € HT pièce) |
| Profilés 30×60 coupés (263 €) | Dold, 21,9 €/m coupe comprise | Motedis 30x60L type I rainure 6 : 15,25 € HT/m coupé, soit 18,3 € TTC | Environ 30 € de moins sur les 6 traverses, mais un colis de profilés en plus : **garder Dold** |
| Profilés 30×120 (153 €) | Dold, 49,9 €/m taraudage compris | Motedis : 47,46 € HT/m, soit 57 € TTC, taraudage en plus | **Dold moins cher** |
| Profilés 60×60 (338 €) | Dold, 36,7 €/m coupe comprise | Motedis : pas de coupe à l'unité, barre de 6 m entière à 38,05 € HT/m | **Dold moins cher** |
| Rails HGR20 de 1,5 m (441 €) | Sorotec Blue Line, 73,5 € pièce | HIWIN d'origine chez DamenCNC : 121 €/m, soit ~180 € le rail | Meilleure qualité mais 2,5 fois plus cher : **garder Sorotec** |

**Ce qui peut encore baisser :**
- **L'acier découpé (≈ 540 € hors port, ≈ 590 € port compris ; estimation, fourchette 320 à 850 €).** C'est le plus gros poste encore incertain. Demander 3 devis en ligne et 1 à un atelier proche ([devis-decoupe.md](devis-decoupe.md)).
- **Les crémaillères**, si DamenCNC accepte une longueur de 1 m (voir le tableau) : 150 à 200 € de moins, port compris, à confirmer.
- **La carte microSD (19 €)** ne sert plus qu'à l'essai et au secours, le Pi ayant un SSD : une carte de 32 Go se trouve à moins de 10 €.

**Nouvelle passe du 14 décembre 2026 (recherche web ; Mädler, Dold, Sorotec et aluprofile24 non joignables directement d'ici) :**
- **Rien de moins cher à qualité égale** sur les crémaillères (Dold 293,79 € TTC DE dès 2, toujours le seul Q6 droit 24×24 de 1 m trouvé ; la Dold hélicoïdale à 157 € imposerait un autre pignon), les rails et patins (Sorotec 72,90 € le rail ; les HIWIN d'origine coûtent 50 à 85 € le patin, les kits à 60-90 € sont des copies sans marque), l'alimentation 72 V (aucune 72 V de marque sous 270 € HT), le contacteur (Lovato 4 NO à ≈ 48 € HT), le relais (Finder 22.32 à ≈ 30 € HT) et le bouton d'arrêt d'urgence (Schneider XALK178 à ≈ 38 €, en stock chez TME : peut rejoindre la commande TME).
- **Un seul panier Dold (≈ −58 €, à vérifier au panier).** Les profilés existent aussi sur dold-mechatronik.de. Si leur prix y est le même que sur aluprofile-express.de, tout commander sur un seul site met profilés, crémaillères et petites pièces dans un seul colis GLS (≈ 75 kg, tranche jusqu'à 90 kg à 89,90 €) au lieu de deux ports.
- **Profilés chez aluprofile24.de (piste, non retenue).** Prix affichés coupe comprise : 30×60 Nut 6I ≈ 16 €/m et 60×60 ≈ 26 €/m TTC DE, contre 21,9 et 36,7 €/m chez Dold, soit 150 à 200 € de moins sur la demi-Fab. Mais le taraudage est facturé 2 € le trou, l'envoi au-delà de 40 kg part en messagerie sur devis, et la tolérance de ces profilés n'est pas connue alors que les rails et crémaillères s'y vissent directement. À ne retenir qu'avec un devis port compris et la fiche de tolérance (rectitude, torsion) équivalente à Dold.

## Variante économique (≈ −1 545 €, avec perte de qualité)

| Changement | Économie | Contrepartie |
|---|---:|---|
| Crémaillères M2 chinoises au lieu des Q6 rectifiées | ≈ −1 060 € | Plus de jeu et d'erreur de pas sur Y (2,7 m). C'est le compromis le plus visible sur la précision. Il faut reprendre la section 24×24, la hauteur primitive de 22 mm et le perçage d'origine (voir verifications.md) |
| Rails HGR20 et patins AliExpress au lieu de Sorotec | ≈ −485 € | Qualité et précharge variables d'un lot à l'autre |

## À régler avant de commander

1. **Arbres moteurs.** Les NEMA 34 en boucle fermée (34HS46-6004D-E1000, 9 N·m) ont un arbre Ø14 mm claveté au lieu de 12,7, et le NEMA 23 un arbre Ø8 au lieu de 6,35. **Lot J :** l'accouplement X passe à moyeux serrants. **Lot R (15 décembre) :** les 2 poulies Y sont commandées finies chez Z24.de, avec alésage 14 H7 et rainure de clavette de 5 mm, à vérifier au panier ; secours : poulie Dold et rainure brochée par un atelier.
2. ~~**NEMA23 à 72 V.**~~ **Réglé :** le driver CL57T a sa propre alimentation 48 V. **Stock :** il ne restait que 2 kits NEMA 23 à l'entrepôt allemand le 8 novembre.
3. **Pignon-poulie de l'axe Y.** **Réglé le 15 décembre : pièce d'origine achetée chez Mekanika** (devis S34566, 155 € HT pièce, acier trempé). La v3 ci-dessous reste la solution de secours. Version renforcée v3 étudiée le 14 décembre (denture nitrurée de 25 mm, poulie alu de marque, ≈ 230 € l'ensemble, estimation à faire chiffrer par 2 ateliers d'engrenages). Fiche pour l'atelier dans [pignon-poulie.md](pignon-poulie.md) : denture et poulie mesurées dans le STEP (M2 de 15 dents, HTD-5M de 80 dents), alésages de la version v2 déduits de l'empilage décrit dans le guide officiel. À faire valider par l'atelier.
4. **Vis à billes X de 1500 mm.** Beaucoup de vendeurs plafonnent à 1450 mm. **Vérifié dans le STEP : il faut bien 1500 mm hors tout**, une 1450 n'atteint pas le palier libre ([verifications.md](verifications.md), section 6). L'écrou SFS1620 doit faire Ø28 pour entrer dans le boîtier DSG16H. **Réglé le 15 décembre 2026 :** la vis d'origine est achetée chez Mekanika (95 € HT), qui confirme les extrémités usinées pour FK12 et FF12.
5. ~~**Rainure du 60×60.**~~ **Vérifié** ([verifications.md](verifications.md)) : tout est en rainure 6, et les crémaillères Dold et Gambini sont identiques à celle du STEP.
6. **Licence PlanetCNC.** Elle est vendue à part, incluse dans les 240 €. Sans elle, la carte est limitée à 25 lignes de G-code. **TVA StepperOnline :** le panier n'ajoute aucune ligne de TVA depuis l'entrepôt allemand ; les prix sont lus comme TTC, à confirmer au paiement.
7. ~~**Visserie Wegertseder.**~~ **Réglé :** TME et Motedis.fr livrent les particuliers en France.
   - Rupture de stock chez TME : DIN 912 M4×45 (prix estimé). L'ISO 7379 M10×50, aussi en rupture, vient désormais de Mekanika. La M4×55 n'existe que par 200, à 26 €.
   - ISO 7380 M3×4 : uniquement en inox A2. Ça suffit pour les vis de capot des boîtiers.
8. **Port DamenCNC** pour des barres de 2 m : estimé à 126 €, non publié. **Demander un devis de port** avant de commander.
9. **Chaîne porte-câbles.** Chiffrée en 24×60 au lieu de 25×50 : vérifier les embouts face aux supports acier. Le guide officiel monte la chaîne Y en **1900 mm** (1500 + 400), et non 1800 : un 4e sachet de 1 m est ajouté.
10. **Acier.** Seul un vrai devis donnera le prix. Le dossier est prêt : zip, liste des pièces et message type dans [devis-decoupe.md](devis-decoupe.md). Presque toutes les plaques ont des trous plus petits que l'épaisseur de la tôle (Ø4,3 à Ø6,6 dans le 8 mm, Ø5,5 à Ø8,5 dans le 10 mm) : la liste de découpe les compte pièce par pièce, et le message demande au découpeur s'il les perce ou s'il les pointe.
11. **Boîtier de commande (tôles M00279/M00280).** Étudié dans [boitier-commande.md](boitier-commande.md) : le CL57T, l'alimentation LRS-350-48, le contacteur et le relais tiennent, **sans modifier les tôles avant la découpe**. Les perçages en plus se font à la main dans la tôle de 1,5 mm. Les dimensions des pièces ajoutées restent à confirmer sur leurs fiches, et le pont du rail DIN est à fabriquer.
12. **Rails Y aboutés.** L'original achète des rails « docking », appairés pour être mis bout à bout. Le guide officiel le confirme : chaque rail a un bout à arête vive, qui sert à l'aboutage, et un bout ébavuré, par lequel on enfile les patins. Faire confirmer par écrit à Sorotec des rails rectifiés en bout, marqués par paire, avec un pas de trous continu à la jonction. Sinon, il y aura une marche à chaque raccord.
13. ~~**Plan de câblage.**~~ **Rédigé** dans [plan-cablage.md](plan-cablage.md), choix faits (lot K) : contacteur à bobine 24 V CC, relais et prise de la Makita dans le boîtier de commande, bouton marche en façade, presse-étoupes pour les câbles codeur. L'attribution des axes est confirmée par le profil PlanetCNC de Mekanika ([reglages-planetcnc.md](reglages-planetcnc.md)). Restent deux points à confirmer sur les notices : palpeur en 5 V, sortie alarme des drivers.
14. **Fins de course :** la carte est redessinée, Gerber prêts ([carte-fins-de-course.md](carte-fins-de-course.md)). Elle est passive ; l'optocoupleur est un module séparé, à prendre en version 24 V. **Embases XLR 3 : NC3FAV et non NC3FAV1-0**, qui mettrait les signaux au châssis. Le sens des embases est vérifié sur le plan Neutrik : le circuit peut être commandé.
15. **Alimentation 48 V :** son potentiomètre monte jusqu'à ~52,8 V. La régler à 46 ou 47 V (le CL57T est donné pour 48 V au plus, et le moteur renvoie de la tension quand il freine). Le lien exact du kit NEMA 23 est dans la liste d'achat depuis le 12 décembre 2026.
16. ~~**Goussets.**~~ **Réglé :** 14, comme dans le modèle 3D. Les 14 positions sont relevées dans [verifications.md](verifications.md), section 5. La ligne est chiffrée pour 14.
17. ~~**Profilés 30×60 de 1410 mm.**~~ **Réglé : 11.** Le guide de montage officiel en utilise 11 (6 traverses et 5 longerons), comme le modèle 3D. La nomenclature publiée, qui en compte 9, est en retard sur le guide ([verifications.md](verifications.md), section 9).
18. **Jauge de raccord des crémaillères (option conseillée).** La BOM prévoit une crémaillère Dold en C45 non trempé, 20×20, comme jauge (27 €). DamenCNC vend le vrai gabarit de raccord Gambini : Q6, 24×24, 250 mm, dents trempées, fait pour aligner deux crémaillères bout à bout (art. 4897, 50 € HT, soit 60 € TTC, lu le 29 novembre 2026). Pour la Fab complète, il s'ajoute à la commande DamenCNC déjà prévue, sans port en plus : environ 33 € de plus que la jauge Dold, pour des raccords plus justes. Pour la demi-Fab, la jauge Dold suffit ; à l'agrandissement, les 2 crémaillères Mekanika de 500 mm démontées servent de jauges Q6.

## Ce que le DIY ne remplace pas

Le kit officiel inclut ce que ce budget ne compte pas :
- la garantie de 5 ans et le support ;
- des pièces livrées prêtes à monter : pignon-poulie, crémaillères et profilés appairés ;
- un montage annoncé à ~25 h, contre plusieurs semaines de sourcing et d'usinage en DIY.

L'économie réelle tourne autour de **6 330 à 7 090 €** (imprévus compris ou non), ou **~8 890 €** en variante économique. Avec la Makita, la machine n'est pas tout à fait équivalente : compter ~145 € de plus pour la broche 2,2 kW.
