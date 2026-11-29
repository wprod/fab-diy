# Carte des fins de course

Mekanika ne publie que le schéma de cette carte (`upstream/fab/docs/PCB-limits.qet`, QElectroTech), pas de Gerber.
Elle est redessinée ici à partir du schéma et des perçages de la tôle du boîtier.

- **Fichiers de fabrication :** [`cad/pcb-fins-de-course/fab-fins-de-course-gerber.zip`](../cad/pcb-fins-de-course/)
- **Générateur :** `scripts/make_limits_pcb.py` (il vérifie les isolements et la continuité avant d'écrire les fichiers)

![Aperçu de la carte](../cad/pcb-fins-de-course/apercu.png)

**État : dessinée, vérifiée par le script, sur le plan Neutrik et par un lecteur Gerber indépendant. Prête à commander, pas encore fabriquée ni essayée.**

## Ce que fait la carte

La carte est **passive** : aucun composant actif, seulement 6 embases XLR, 2 borniers et des pistes.
L'optocoupleur du schéma est un module séparé (M00712), placé entre la carte et le contrôleur.

- Elle distribue le 24 V et le 0 V aux 6 capteurs inductifs (PNP, normalement fermés).
- Elle met **en série** les deux capteurs X, et les deux capteurs Y1 : la sortie du premier alimente le second. Si l'un des deux s'ouvre, la sortie tombe à 0.
- Elle ramène 4 signaux vers le contrôleur : X, Y1, Z, Y2.

Comme les deux embases d'un même axe sont en série, on peut brancher X− et X+ dans l'une ou l'autre : le schéma d'origine le précise.

### Brochage des embases XLR (vue de face, loquet en haut)

| Broche | Position | Rôle | Fil du capteur LJ12A3 |
|---|---|---|---|
| 1 | à droite | sortie du capteur | noir |
| 2 | à gauche | 0 V | bleu |
| 3 | en bas | alimentation du capteur | brun |

Les couleurs sont celles du standard des capteurs 3 fils : à confirmer sur l'étiquette du capteur reçu.

### Équipotentielles

| Net | Relie |
|---|---|
| 0 V | broche 2 des 6 embases, borne « − » |
| +24 V | broche 3 des 4 embases du haut, borne « + » |
| X série | broche 1 de l'embase X du haut → broche 3 de l'embase X du bas |
| Y1 série | broche 1 de l'embase Y1 du haut → broche 3 de l'embase Y1 du bas |
| Sortie 1 | broche 1 de l'embase X du bas |
| Sortie 2 | broche 1 de l'embase Y1 du bas |
| Sortie 3 | broche 1 de l'embase Z |
| Sortie 4 | broche 1 de l'embase Y2 |

## Câblage dans le boîtier

Relevé dans `upstream/fab/docs/Control Unit FAB.qet` :

| Carte | Va vers |
|---|---|
| « + » et « − » | alimentation 24 V du boîtier |
| Sorties 1, 2, 3, 4 | entrées In1 à In4 du module optocoupleur |
| Sorties V1 à V4 de l'optocoupleur | entrées LIM1 à LIM4 du contrôleur PlanetCNC |
| G de l'optocoupleur, côté sortie | GND du contrôleur |

- **Masse côté entrée de l'optocoupleur :** le schéma d'origine ne la montre pas reliée. Elle doit aller au 0 V du 24 V, sinon le courant des capteurs ne se referme pas.
- **Module optocoupleur :** prendre la version à entrées **24 V**. La version 3,3/5 V a des résistances trop faibles pour du 24 V.
- **Logique :** capteur au repos = sortie à 24 V = optocoupleur passant = entrée LIM tirée à la masse. Un fil coupé ou un capteur débranché se voit donc comme un fin de course atteint. Régler la polarité des entrées dans PlanetCNC en conséquence.

## Mécanique

Entraxes relevés dans `cad/steel/fab-cu/step/Fab_Control_Unit_Base_v50_Base_t1.5mm_x1.step` :

- 6 perçages de Ø22,1 mm au pas de **27 mm** : 4 en haut, 2 en bas ;
- 2 trous de fixation de Ø3,2 mm par embase, en diagonale à ±9,9 mm de l'axe.

Vue de l'extérieur du boîtier, la rangée du haut porte X, Y1, Z, Y2 de gauche à droite. La rangée du bas porte X et Y1, sous les deux premières. C'est la disposition de la page « Back Side » du schéma, et celle du plan de raccordement du guide officiel : X, Y1, Z, Y2 en partant du ventilateur.

La carte fait **99,5 × 51 mm**, en 2 couches. Les embases sont sur la face avant (vers la tôle), les borniers se soudent sur la face arrière (vers l'intérieur du boîtier). Les 6 embases vissées à la tôle tiennent la carte : il n'y a pas d'autre fixation.

## Composants

| Réf. | Composant | Qté | Remarque |
|---|---|---:|---|
| M00917 | Embase Neutrik **NC3FAV** (XLR 3 femelle, CI vertical) | 6 | Sans contact de masse. NC3FAV2 convient aussi : un trou isolé est prévu pour son contact de masse |
| M00790 | Bornier à vis 2 pôles, pas 5,08 mm | 1 | Trous de 1,3 mm |
| M00791 | Bornier à ressort 4 pôles, pas 3,5 mm | 1 | Trous de 1,2 mm |
| M00714 | Circuit imprimé | 1 | Lot de 5 chez JLCPCB, 1,6 mm, options par défaut |

**Ne pas prendre de NC3FAV1 ni de NC3FAV1-0.** Ces variantes relient la broche 1 au corps de la fiche et à la face avant, donc au châssis. Or la broche 1 porte le signal du capteur : les 4 sorties seraient en court-circuit avec la tôle. La BOM désignait une NC3FAV1-0 ; elle est corrigée.

## Vérifications faites

1. **Sens des embases : conforme au plan du fabricant.** Plan Neutrik ST-NC3FAV (indice C) et modèle 3D de neutrik.com, lus le 29 novembre 2026 :
   - la carte est parallèle à la tôle, à 19,5 mm derrière elle, et les broches sortent droit vers l'arrière ;
   - vue côté composants, c'est-à-dire depuis l'extérieur du boîtier : broche 2 à gauche, broche 1 à droite, à ±3,81 mm de l'axe, broche 3 à 4,45 mm en dessous ;
   - perçages : Ø1,6 pour les broches 1 et 2, Ø1,2 pour la broche 3. Ce sont ceux de la carte ;
   - loquet en haut, trous de fixation en haut à gauche et en bas à droite vus de face, à 19,8 mm d'entraxe : c'est la tôle (±9,9 mm) ;
   - montage par l'arrière de la tôle, sans contact de masse : c'est bien la NC3FAV qu'il faut.
2. **Lecture indépendante des Gerber.** Les fichiers du zip ont été relus par la bibliothèque gerbonara, qui n'a rien à voir avec le script qui les écrit. Le cuivre des deux faces, la sérigraphie et le contour sont identiques à l'aperçu ci-dessus. Le fichier de perçage contient 30 trous : 12 de Ø1,6, 16 de Ø1,2 et 2 de Ø1,3, tous dans le contour. JLCPCB affiche aussi un aperçu à l'import : y jeter un œil reste utile.
3. **Borniers :** vérifier le pas et le diamètre des broches des modèles achetés.
4. **Sérigraphie :** la face arrière porte les repères 1 à 4, « + », « − » et le nom des axes.

## Sans circuit imprimé

La carte ne contient que des fils. Une plaque à pastilles ne convient pas (les broches des embases ne sont pas au pas de 2,54 mm), mais on peut câbler en volant 6 embases XLR à cosses à souder (NC3FD-L-1) en suivant le tableau des équipotentielles. Il faut alors des trous de Ø24 mm au lieu de Ø22,1 dans la tôle.
