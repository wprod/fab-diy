# Demi-Fab inclinée : la table de la demi-Fab sur un berceau à roulettes

**Variante étudiée, non retenue.** La version retenue est la [demi-Fab](demi-fab.md) à plat, sur roulettes : l'inclinaison ne gagnait qu'environ 1 m² au sol une fois compté l'espace pour travailler, pour 420 € de plus, une conception non éprouvée, un frein sur l'axe X et une plaque à brider systématiquement. Cette page reste valable si le besoin d'incliner la machine se confirme un jour.

Ici, la table de la demi-Fab est posée, sans pieds, sur un berceau à roulettes incliné à 70°, contre un mur du garage. C'est le berceau qui la tient.

![Demi-Fab inclinée, vue de côté](img/demi-fab-inclinee.png)

| | Demi-Fab inclinée | Demi-Fab à plat |
|---|---|---|
| Au sol | **1,31 m depuis le mur** × 1,6 m le long du mur | ≈ 1,9 × 1,6 m, plus un passage sur au moins deux côtés |
| Place à prévoir | ≈ 2,0 m depuis le mur (machine + 0,7 m pour se tenir devant) × 1,6 m | ≈ 2,5 × 2,2 m |
| Hauteur | **2,13 m**, soit 27 cm sous ton plafond de 2,40 m | ≈ 1,4 m |
| Zone de travail | 1330 × 1170 mm, de 0,74 m à 1,77 m de haut | la même, à plat, à ≈ 0,8 m du sol |
| Accès | par l'avant seulement | tout autour |
| Prix TTC estimé | **≈ 6 200 €** | ≈ 5 770 € |

Les cotes viennent de `scripts/make_cradle.py`, à partir du modèle 3D et de la fiche des moteurs NEMA 34 (134,5 mm de long, codeur compris).

**Ces cotes datent de l'axe Z250.** La machine est passée depuis en Z350 ([notes-de-montage.md](notes-de-montage.md)) : le chariot dépasse de 10 cm de plus au-dessus de la table, donc vers la pièce une fois la machine inclinée. Recalculé avec `make_cradle.py` et le chariot allongé : environ 1,38 m depuis le mur au lieu de 1,31, et 2,16 m de haut au lieu de 2,13. Les jeux, les angles de basculement et la zone de travail ne changent pas. Les images et le reste de la page ne sont pas mis à jour : à refaire si cette variante revient.

## Le principe : le berceau tient la table

Sur la Fab à plat, la table repose sur 4 pieds de 600 mm. Les longerons bas, les traverses basses et les 8 goussets ne servent qu'à empêcher ces pieds de se déformer.

Ici, il n'y a plus de pieds. **La table** (les 2 longerons 30×120, les 5 traverses, les rails et les crémaillères) **est posée sur le berceau par 6 cales de 120 mm** : 4 aux coins, 2 au milieu des longerons.

- **120 mm est le minimum.** Les ensembles moteur Y du bas et du haut passent juste derrière la table. Avec 120 mm, le berceau reste à 33 mm d'eux ; le script vérifie ce jeu à chaque calcul.
- **Pieds, longerons bas, traverses basses et goussets disparaissent** de la liste d'achat et du dossier de découpe laser.

### Pourquoi le berceau suffit à tenir la table

- **Le poids qui appuie la table vers l'arrière** (34 % du poids, à 70°) est porté par les longerons 30×120 sur leur grande hauteur, comme à plat. Ils portent donc 3 fois moins qu'à plat, et la crémaillère reste en face de son rail.
- **Le poids qui tire la table vers le bas de la pente** (94 %) passe par les traverses de la table, puis par les cales jusqu'au berceau. Des cales de 120 mm plient beaucoup moins que des pieds de 600, ou même de 340 mm.
- **Le berceau est rigide par construction** : deux triangles aux bouts, et un cadre arrière en 60×60 (les deux poutres inclinées et deux longerons sous la table), relié au sol par trois longerons.
- **Les cales permettent de régler la table** : une fine cale de réglage sous une cale corrige un vrillage au montage.

**À savoir :** c'est une conception propre à ce projet. Mekanika ne l'a ni dessinée ni essayée. La planéité de la table se vérifie au montage (voir plus bas), avant de poser les rails.

## Pourquoi 70°

| Angle | Profondeur depuis le mur | Part du poids de la plaque qui l'appuie sur la table |
|---|---:|---:|
| 60° | ≈ 1,57 m | 50 % |
| 65° | ≈ 1,44 m | 42 % |
| **70°** | **≈ 1,31 m** | **34 %** |
| 75° | ≈ 1,19 m | 26 % |

Plus la machine est droite, moins elle prend de place, mais moins la plaque tient seule et plus le haut de la zone de travail monte. À 70°, la plaque repose encore franchement sur la table et le haut de la zone de travail reste à 1,77 m. La hauteur ne limite pas : 2,13 m à 70°, 2,14 m à 75°.

## Ce qui change dans la liste d'achat

Chiffrage dans [`bom/chiffrage/variantes/demi-fab-inclinee.csv`](../bom/chiffrage/variantes/demi-fab-inclinee.csv), qui part de celui de la demi-Fab. Listes de commande : [`bom/variantes/demi-fab-inclinee/commandes/`](../bom/variantes/demi-fab-inclinee/commandes/README.md).

| Poste | Écart avec la demi-Fab à plat |
|---|---:|
| Berceau : 6 profilés 60×60 (les deux cadres en triangle) | + 343 € |
| Cadre arrière et longerons au sol, à la place des longerons et traverses basses | + 21 € |
| Cales de 120 mm à la place des pieds de 600 mm | − 56 € |
| Goussets : 8 pour le berceau à la place des 14 de la machine | − 87 € (estimé) |
| Sans plaques de roulette ni consoles | − 38 € |
| Cornières, écrous, vis du berceau | + 82 € |
| Moteur X à frein, relais et câble du frein | + 68 € (estimé) |
| Butée de plaque, ancrage au mur | + 20 € (estimé) |
| Port des profilés : tranche jusqu'à 120 kg | + 20 € |
| Roulettes de 100 mm sous le berceau, à la place des FM-60 | + 49 € (estimé) |
| **Total** | **+ 421 €** |

Les roulettes du berceau ne sont pas les FM-60 de la demi-Fab à plat : leur hauteur de 100 mm est prise en compte dans les cotes, et elles se vissent sous les poutres au sol.

Pour remettre un jour la machine à plat, il faudrait racheter les pieds, le cadre bas et les goussets (environ 350 €).

## Le berceau

![Berceau vu de dessus et goussets](img/berceau-dessus-goussets.png)

- **2 cadres en triangle**, un à chaque bout de la table. Chacun : une poutre inclinée, un poteau arrière vertical et une poutre au sol, en 60×60.
- **Le cadre arrière** : les deux poutres inclinées et 2 longerons 60×60 de 1410 mm, juste derrière les longerons de la table. Les longerons se fixent aux poutres inclinées par 2 cornières de 60 à chaque bout.
- **Les assemblages en biais** se font par des goussets en acier de 3 mm, un de chaque côté du profilé, vissés par 8 vis M6×12 dans des écrous coulissants. Le pied du poteau est tenu par 2 cornières de 60.
- **3 longerons 30×60 de 1410 mm** relient les deux cadres : 2 au sol, qui portent le boîtier de commande comme les traverses de la demi-Fab à plat, et 1 entre les poteaux, à mi-hauteur.
- **6 cales 30×60 de 120 mm**, chacune tenue par 2 cornières de 30 à chaque bout. **Toujours côté intérieur ou sur les côtés, jamais sur la face extérieure** des cales du bas et du haut : les pignons Y passent à 7 mm de cette face, comme le long des pieds de la Fab d'origine.
- **4 roulettes à patin de calage**, sous les bouts des poutres au sol. Le patin se descend pour travailler : la machine ne doit jamais usiner sur ses roues.

Les DXF des goussets sont dans `cad/steel/berceau/dxf/` ; ils font partie du dossier de découpe laser.

## Fiche de coupe des profilés (version complète, à envoyer à Dold)

Mêmes consignes que pour la Fab : coupe en série et d'équerre, ébavurée ; taraudage M6 sur au moins 15 mm.

| Réf. | Section | Longueur | Qté | Taraudage en bout | Rôle |
|---|---|---:|---:|---|---|
| M00058 | 30×120 | 1530 mm | 2 | 4 × M6, **les deux bouts** | Longerons de la table (axe Y) |
| M00061 | 60×60 | 1530 mm | 2 | 4 × M6, les deux bouts | Poutres du portique |
| M00060 | 60×60 | 1410 mm | **5** | aucun | 3 traverses de table, 2 longerons du cadre arrière |
| M00059 | 30×60 | 1410 mm | **5** | aucun | 2 traverses de table, 3 longerons au sol |
| — | 30×60 | **120 mm** | **6** | aucun | Cales |
| M00055 | 30×30 | 340 mm | 2 | 1 × M6, les deux bouts | Supports de rail de l'axe Z (Z350) |
| Berceau | 60×60 | 1823 mm | 2 | aucun | Poutres inclinées |
| Berceau | 60×60 | 1581 mm | 2 | aucun | Poteaux arrière |
| Berceau | 60×60 | 1286 mm | 2 | aucun | Poutres au sol |

Environ 78 kg de profilés. La plus longue pièce fait 1,82 m : le colis reste sous 2 m.

## Stabilité

| | Chariot en bas | Chariot en haut |
|---|---|---|
| Masse totale estimée (machine, berceau, boîtier) | ≈ 239 kg | ≈ 239 kg |
| Hauteur du centre de gravité | 1,05 m | 1,13 m |
| Basculement vers l'avant | à partir de 35° d'inclinaison | à partir de 34° |
| Basculement vers l'arrière | à partir de 28° | à partir de 25° |

La machine tient donc seule, avec une bonne marge. **Pendant le travail, la relier au mur** par deux équerres en haut des poteaux, patins descendus : elle ne peut plus ni basculer ni rouler. Pour la déplacer, défaire l'ancrage, relever les patins, et la pousser à deux, chariot en bas, par le bas du berceau.

Les masses sont estimées pièce par pièce, et les deux cas couvrent les positions extrêmes du chariot.

## Le frein du moteur X : la sécurité

À 70°, l'axe X est presque vertical. La vis à billes au pas de 20 mm ne retient rien : **dès que le moteur X n'est plus alimenté, le chariot, l'axe Z et la Makita (≈ 15 kg) descendent jusqu'en butée.** C'est ce qui arriverait à chaque arrêt d'urgence. D'où le moteur à frein, comme sur le support incliné de Onefinity.

**Ce qu'il faut :** le frein se libère seulement quand la machine est sous tension **et** activée par PlanetCNC. Dans tous les autres cas, il serre.

**Câblage proposé :**

1. **Le driver X reste toujours actif.** Son entrée ENA n'est pas branchée : d'après la notice du CL86T, il est alors actif dès qu'il est alimenté. Le moteur X tient donc sa position même quand PlanetCNC s'arrête.
2. **Alimentation du frein en 24 V**, à travers deux contacts en série :
   - le contact libre du contacteur de puissance, qui ne se ferme qu'après l'appui sur le bouton marche ;
   - un module relais 5 V commandé par le signal ENA de l'axe X du PlanetCNC, câblé comme le relais de la Makita.
3. **Câble du frein** : 2 × 0,5 mm², du boîtier au moteur par les chaînes, sur le connecteur GX12 « Input 2 », libre en façade.

**Ce que ça donne :**

| Situation | Frein |
|---|---|
| Arrêt d'urgence (bouton coup de poing) | serre : le contacteur coupe la puissance et le frein |
| Coupure de courant | serre |
| Arrêt logiciel, fin de course atteint | serre ; le moteur X tient aussi, son driver restant actif |
| Défaut d'un driver | serre : les alarmes des 4 drivers, en série, arrivent sur IN4, réglée en arrêt d'urgence logiciel ; PlanetCNC s'arrête et coupe ENA. Le chariot peut glisser de quelques millimètres avant que le frein ne prenne |

**À tester avant de monter la Makita**, chariot au milieu de sa course : appuyer sur l'arrêt d'urgence, couper le courant, déclencher un arrêt logiciel, puis provoquer un défaut du driver X en débranchant son codeur. **Le chariot ne doit descendre dans aucun cas.** Si le frein réagit à l'envers (libéré machine arrêtée), corriger le niveau actif de la sortie ENA dans PlanetCNC, puis refaire tous les tests.

**À vérifier sur la fiche du moteur à frein :** la puissance du frein. Jusqu'à environ 1 A en 24 V, l'alimentation 24 V du boîtier (3,2 A) suffit encore ; au-delà, passer à une Mean Well LRS-100-24.

## Chaînes porte-câbles

- **Chaîne Y :** le chemin de câbles de 1,5 m repose simplement sur les deux poutres au sol du berceau, sous le bord bas de la machine et en retrait de la zone où tombent les copeaux. La chaîne fait environ 1,2 m. Son bout mobile est à déplacer, du bout du portique vers l'arrière de l'ensemble moteur Y du bas, au-dessus du chemin de câbles : une petite équerre à adapter au montage.
- **Chaîne X :** à 70°, elle travaille presque à la verticale. La monter **boucle vers le bas** : point fixe au milieu de la course, la chaîne descend dans sa goulotte. Montée boucle vers le haut, elle s'effondrerait sur elle-même.

## Copeaux et poussière

- Ils glissent sur le martyr et tombent devant la machine, au sol. Prévoir un bac ou une bâche à cet endroit.
- **Le rail et la crémaillère du bas sont peu exposés :** à 70°, leurs faces de travail sont presque verticales, en retrait derrière le bord du martyr. Les brosses de 30 mm du guide restent en place.
- L'aspiration à la fraise reste indispensable, comme sur la machine à plat.

## Tenir la plaque

Seul un tiers de son poids l'appuie sur la table. Elle repose sur une **butée** (cornière alu vissée le long du bord bas du martyr) puis se **bride** avant tout usinage. Le martyr se surface comme à plat.

## Montage, dans l'ordre

Les étapes du guide officiel restent valables pièce par pièce ; seul l'ordre change. Aucune pièce lourde n'est à soulever d'un bloc.

1. **Le berceau.** Assembler les 2 cadres en triangle à plat au sol, avec leurs goussets, puis les relever et les relier : 3 longerons au sol et les 2 longerons du cadre arrière. Poser les roulettes, descendre les patins, ancrer au mur.
2. **Les 6 cales** sur le cadre arrière : 4 aux bouts des poutres inclinées, sous les coins de la table, et 2 au milieu des longerons du cadre arrière.
3. **La table** (longerons 30×120 et traverses, environ 30 kg), assemblée à plat au sol, diagonales vérifiées, puis posée à deux sur les cales.
4. **Vérifier la planéité de la table** avant tout le reste : les deux longerons 30×120 doivent être dans le même plan. Avec une règle et des cales d'épaisseur, ou deux fils tendus en croix d'un coin à l'autre, qui doivent se frôler au centre. Corriger par de fines cales de réglage sous les cales de 120 mm.
5. **Rails, crémaillères, supports de capteurs**, sur place.
6. **Le portique, pièce par pièce :** patins sur les rails d'abord, puis les flasques avec leurs ensembles moteur Y, les poutres, la plaque arrière, les rails X, la vis X, le moteur X à frein, le chariot et l'axe Z. Aucune pièce ne dépasse une quinzaine de kilos.
7. **Les tests du frein** (ci-dessus), puis la Makita.
8. **Le martyr** (un demi-panneau d'environ 20 kg, à deux) et sa butée.
9. **Le boîtier de commande** sur ses deux longerons, sous la machine, connecteurs vers le bout gauche. L'arrêt d'urgence se fixe sur la face extérieure de la traverse d'extrémité gauche, vers 1 m de haut.

## Réglages

- **PlanetCNC** : comme pour la demi-Fab ([reglages-planetcnc.md](reglages-planetcnc.md)), course Y d'environ 1170 mm. X− est en bas : la prise d'origine de X se fait vers le bas.
- **Pression des pignons sur les crémaillères** (chapitre 8, étape 8) : la gravité ne pousse plus les pignons contre les crémaillères comme à plat. Serrer un peu plus les ressorts, en gardant 2 à 3 mm de course.

## Ce qui reste à vérifier

1. **Le moteur X à frein** chez StepperOnline : son existence, son prix (surcoût estimé à 60 €) et la puissance du frein. Le site refuse les robots : la fiche n'a pas pu être lue. Critères : NEMA 34 à bride de 86 mm, arbre Ø14, codeur compatible CL86T, frein 24 V qui serre hors tension, au moins 4,5 N·m.
2. **Les roulettes** : au moins 100 kg chacune, platine à 4 trous, patin de calage intégré, environ 100 mm de haut.
3. **L'attache de la chaîne Y** : à adapter au montage.
4. **La notice du driver** : celle qui est publiée est pour la version 3.0, le kit est en 4.1. À relire à la réception pour l'entrée ENA et la sortie alarme.
5. **La planéité de la table sur le berceau**, au montage, avant de poser les rails (étape 4).

## Agrandir plus tard

Le long du mur, la Fab complète fait 3,15 m : tes 4 m suffisent. Il faudra la moitié arrière de la table, un troisième cadre de berceau, 2 longerons de cadre arrière, 3 longerons au sol et 4 cales de plus, en plus des barres de crémaillère de 2 m. Compter environ 1 800 € : estimation à refaire le moment venu.
