# Plan de câblage

Deux parties :

1. **Le câblage d'origine**, relevé fil par fil dans les schémas officiels (`upstream/fab/docs/Control Unit FAB.qet` et `VFD unit.qet`).
2. **Ce que change cette version** : moteurs en boucle fermée, alimentation 48 V, coupure de puissance câblée, Makita à la place de la broche.

La partie 1 est lue dans les schémas. La partie 2 est une proposition. Les choix faits sont expliqués en partie 3, et les points à confirmer sur les notices sont en partie 4. Rien de tout cela n'a été câblé ni essayé.

> Le secteur 230 V est mortel. Si tu n'as pas l'habitude de câbler une armoire, fais relire la partie puissance par quelqu'un qui l'a.

## 1. Câblage d'origine

### Secteur et alimentations

| De | Vers |
|---|---|
| Embase C14, phase | fusible → interrupteur (L1 → T1) → L des alimentations 72 V et 24 V |
| Embase C14, neutre | interrupteur (L2 → T2) → N des deux alimentations |
| Embase C14, terre | terre des deux alimentations, tôle du boîtier, douille banane de mise à la terre |
| Alimentation 72 V, + et − | V+ et GND des 4 drivers |
| Alimentation 72 V, − | corps des 4 embases XLR moteur |
| Alimentation 24 V | ventilateur, carte des fins de course, PlanetCNC (+24V, GND), carte PWM (VCC), convertisseur 24 V → 5 V |
| Convertisseur 24 V → 5 V | USB-C du Raspberry Pi |

### Contrôleur vers drivers

Les drivers sont câblés en **cathode commune** : PUL−, DIR− et ENA− sont reliés ensemble au GND du connecteur d'axe ; les signaux arrivent sur PUL+, DIR+ et ENA+.

| Connecteur du PlanetCNC | Driver | Moteur |
|---|---|---|
| Axis 1 (STEP, DIR, ENA, GND) | driver du bas du schéma | **X** |
| Axis 2 | 3e driver | **Y1** |
| Axis 3 | 2e driver, nommé « Z » dans le schéma | **Z** |
| Axis 4 | 1er driver | **Y2** |

Seul l'axe Z est nommé dans le schéma. L'attribution de X et de Y vient du profil PlanetCNC publié par Mekanika, où les sorties 2 et 4 pilotent toutes deux l'axe Y ([reglages-planetcnc.md](reglages-planetcnc.md)).

Les sorties d'alarme des drivers (ALM+, ALM−) ne sont pas câblées dans l'original.

### Drivers vers moteurs (embases XLR 4 broches)

| Borne du driver | Broche XLR 4 |
|---|---|
| A+ | 2 |
| A− | 1 |
| B+ | 3 |
| B− | 4 |
| *(corps de l'embase)* | − de l'alimentation 72 V |

Câbles moteur d'origine : X 340 cm, Y1 340 cm, Y2 530 cm, Z 570 cm. Mekanika les livre avec leurs fiches ; ici le câble est acheté au mètre, il faut donc **7 fiches XLR 4 de câble en plus** des 3 fiches mâles des moteurs : 4 mâles (NC4MXX) pour le bout côté boîtier, 3 femelles (NC4FXX) pour le bout côté moteur de X, Y1 et Y2. Le câble Z se termine par un connecteur Micro-Fit. En façade, les embases sont dans l'ordre X, Y1, Z, Y2 en partant du ventilateur (plan de raccordement du guide officiel) ; les fiches métalliques sont celles des moteurs.

### Fins de course

Voir [carte-fins-de-course.md](carte-fins-de-course.md). En résumé :

| Carte des fins de course | Optocoupleur | PlanetCNC |
|---|---|---|
| Sortie 1 (les 2 capteurs X en série) | In1 → V1 | LIM1 |
| Sortie 2 (les 2 capteurs Y1 en série) | In2 → V2 | LIM2 |
| Sortie 3 (Z) | In3 → V3 | LIM3 |
| Sortie 4 (Y2) | In4 → V4 | LIM4 |
| | G côté sortie | GND |

Câbles capteurs d'origine : Y1− 180 cm, Y2− 270 cm, Y1+ 330 cm, X− 350 cm, X+ 530 cm, Z+ 580 cm.

### Entrées et sorties en façade (connecteurs GX12)

| Connecteur | Broche | Va vers |
|---|---|---|
| Arrêt d'urgence (2 broches) | 1 | GND du PlanetCNC |
| | 2 | entrée E-Stop du PlanetCNC, et broche 3 du connecteur laser |
| Palpeur Z (3 broches) | 1 | GND |
| | 2 | IN1 |
| | 3 | **+5 V** |
| Input 2 (2 broches) | 1 / 2 | IN2 / GND |
| Input 3 (2 broches) | 1 / 2 | IN3 / GND |
| Commande VFD (5 broches) | 1 | libre |
| | 2 | GND de la carte PWM |
| | 3 | sortie 0-10 V de la carte PWM (consigne de vitesse) |
| | 4 | OUT1 (marche broche) |
| | 5 | +5 V |
| Commande laser (5 broches) | 1 | OUT6, relié aussi à l'entrée PWM de la carte PWM |
| | 2 | GND |
| | 3 | ligne d'arrêt d'urgence |
| | 4 | OUT2 |

IN4 est libre. Le PlanetCNC est relié au Raspberry Pi par son port USB-B.

### Boîtier VFD d'origine

| De | Vers |
|---|---|
| C14 avec filtre → interrupteur → disjoncteur 10 A | entrées R et S du variateur |
| Variateur U, V, W | embase Speakon vers la broche ; terre sur la 4e broche |
| GX12 broche 2 | ACM du variateur et masse du module relais 5 V |
| GX12 broche 3 | VI du variateur (consigne 0-10 V) |
| GX12 broche 4 | entrée IN du module relais |
| GX12 broche 5 | alimentation 5 V du module relais |
| Contact du module relais (COM, NO) | DCM et FOR du variateur (marche avant) |

## 2. Ce que change cette version

### Chaîne de puissance

```mermaid
flowchart LR
  C14[C14 + fusible 10 A] --> SW[Interrupteur] --> DJ[Disjoncteur 15 A]
  DJ --> A24[Alimentation 24 V]
  DJ --> K[Contacteur 25 A]
  K --> A72[Alimentation 72 V]
  K --> A48[Alimentation 48 V]
  K --> R[Relais 25 A]
  R --> M[Prise de la Makita]
  A24 --> CTRL[PlanetCNC, Pi, capteurs, ventilateur]
  A72 --> D86[3 drivers CL86T : X, Y1, Y2]
  A48 --> D57[Driver CL57T : Z]
```

- **Tout passe par l'embase C14 et son fusible de 10 A**, Makita comprise (environ 3 A). C'est ce fusible qui fixe la limite : le disjoncteur de 15 A, placé derrière, n'ajoute pas de protection, il sert de coupure réarmable. L'interrupteur d'origine reste en tête.
- **Le 24 V reste hors contacteur** : après un arrêt d'urgence, le contrôleur, le Pi et les capteurs restent alimentés et la position est gardée.
- **Auto-maintien du contacteur :** la bobine est alimentée à travers le contact NF n° 1 de l'arrêt d'urgence, puis le bouton marche (NO) en parallèle avec un contact auxiliaire NO du contacteur. Après une coupure, rien ne repart sans appui sur le bouton marche.
- **Contact NF n° 2 de l'arrêt d'urgence :** vers l'entrée E-Stop du PlanetCNC, par le connecteur GX12 2 broches d'origine.
- **Tout ce circuit de commande est en 24 V** : la bobine du contacteur est en 24 V CC, alimentée par le 24 V du boîtier.

### Drivers en boucle fermée

| Liaison | Câblage |
|---|---|
| Signaux STEP, DIR, ENA | comme l'original, en cathode commune sur les mêmes connecteurs d'axe |
| Puissance des 3 CL86T | alimentation 72 V, comme l'original |
| Puissance du CL57T | alimentation **48 V** séparée. Ne jamais le relier au 72 V |
| Moteurs | comme l'original, par les XLR 4 broches : A+, A−, B+, B− |
| Codeurs | câble codeur long (CE3M ou CE5M, à la place du câble de 1,7 m du kit), jusqu'au bornier codeur de chaque driver, par presse-étoupe (voir [boitier-commande.md](boitier-commande.md)) |
| Alarmes | les 4 sorties ALM **en série** sur **IN4**, retour au GND : la boucle est fermée quand tout va bien, et s'ouvre dès qu'un driver est en défaut ou hors tension |

- **Câbles codeur :** le câble du kit ne fait que 1,7 m, trop court pour les 4 axes. StepperOnline vend le même en 2,7 m (CE3M) et en 4,7 m (CE5M) : il **remplace** le câble du kit, il ne s'y ajoute pas bout à bout (déduit des fiches le 12 décembre 2026, connecteurs non lus). Avec les 0,3 m de fil côté moteur, la longueur utile est de 3 m ou de 5 m. X et Y1 ont des câbles moteur de 3,4 m dans la Fab complète, Y2 et Z de 5,3 et 5,7 m : **mesurer les 4 trajets sur la machine avant de commander.** La demi-Fab raccourcit le trajet le long de Y, mais rien ne garantit que Z tienne en 5 m ; au-delà, il faut rallonger soi-même en câble blindé. Les faire passer dans les chaînes avec les câbles moteur, blindage relié d'un seul côté, au boîtier. Les fiches ne disent rien de leur tenue en chaîne porte-câbles.
- **Alarme :** c'est le gain principal de la boucle fermée sur un portique à deux moteurs. Si un driver décroche, la machine s'arrête au lieu de se mettre en travers.

### Arrêt d'urgence et bouton marche

| De | Vers |
|---|---|
| +24 V | GX12 « Input 3 » broche 1 → contact NF n° 1 de l'arrêt d'urgence → broche 2 |
| GX12 « Input 3 » broche 2 | bouton marche (NO), en parallèle avec le contact auxiliaire NO du contacteur |
| Sortie du bouton marche | bobine du contacteur (A1) ; A2 au 0 V |
| GX12 « E-Stop » broches 1 et 2 | contact NF n° 2 de l'arrêt d'urgence, comme l'original |

- Le connecteur « Input 3 » ne va donc plus à l'entrée IN3 du PlanetCNC : il sert à la boucle de la bobine. « Input 2 » reste libre ; dans la [variante inclinée](demi-fab-inclinee.md), il alimenterait le frein du moteur X.
- Un seul câble de 4 conducteurs part du bouton d'arrêt d'urgence et se termine par deux fiches GX12 2 broches.
- Le bouton marche est sur le boîtier de commande (perçage Ø22).

### Variante inclinée seulement : frein du moteur X

Si la machine est un jour inclinée à 70°, le chariot X descendrait à chaque coupure sans frein. Détail et tests dans [demi-fab-inclinee.md](demi-fab-inclinee.md). Rien de tout cela pour la version retenue, à plat.

| De | Vers |
|---|---|
| +24 V | contact NO libre du contacteur → contact du module relais 5 V « frein » → GX12 « Input 2 » broche 1 → frein du moteur X → broche 2 → 0 V |
| ENA de l'axe X et +5 V du PlanetCNC | module relais 5 V « frein » (entrée IN et alimentation) |
| ENA+ et ENA− du driver X | **non branchés** : le driver reste actif tant qu'il est alimenté |

### Makita

Il n'y a pas de boîtier relais : tout est dans le boîtier de commande.

| De | Vers |
|---|---|
| Sortie du contacteur, phase et neutre | contacts du relais 25 A → prise 2P+T de la Makita, sur la paroi du fond |
| Terre | directement à la prise |
| OUT1 et +5 V du PlanetCNC | module relais 5 V (entrée IN et alimentation), comme dans le boîtier VFD d'origine |
| +24 V | contact du module relais 5 V → bobine du relais 25 A ; retour au 0 V |

Les connecteurs « Commande VFD » et la carte PWM ne servent pas avec la Makita. Ils restent utiles le jour où la broche 2,2 kW et son variateur remplacent l'affleureuse : il faudra alors découper le boîtier VFD et le câbler comme l'original.

## 3. Choix faits, et pourquoi

1. **Contacteur à bobine 24 V CC**, et non 230 V. Le bouton d'arrêt d'urgence est déporté au bout d'un câble : avec une bobine 230 V, ce câble et son connecteur GX12 porteraient le secteur. En 24 V, rien de dangereux ne sort du boîtier par ce câble.
2. **Arrêt d'urgence sur deux GX12 2 broches** déjà présents (« E-Stop » et « Input 3 »). Aucun connecteur à ajouter, seulement un câble de 4 conducteurs.
3. **Relais et prise de la Makita dans le boîtier de commande.** Un boîtier relais séparé aurait demandé une liaison secteur entre les deux boîtiers, avec une embase de sortie en plus. On économise aussi les tôles du boîtier VFD (environ 70 € avec son embase), reportées au jour où il y aura un variateur.
4. **Bouton marche sur le boîtier de commande.** Le mettre près de l'arrêt d'urgence serait un peu plus pratique, mais ajouterait 2 conducteurs et un boîtier de bouton.

Ces choix sont dans `bom/chiffrage/lot-K-cablage.csv`. Pour revenir en arrière, il suffit de supprimer ce fichier et de relancer `python3 scripts/price_bom.py`.

## 4. À confirmer sur les notices

- **Palpeur Z :** l'original l'alimente en **5 V**. Celui de la BOM est annoncé « 24 V, 3 fils ». Vérifier qu'il fonctionne en 5 V, ou l'alimenter en 24 V et s'assurer que sa sortie ne renvoie pas 24 V sur IN1.
- **Sortie alarme des drivers : réglé d'après la notice du CL86T** (version 3.0, la seule publiée ; le kit est en 4.1). La sortie ALM est passante en marche normale et s'ouvre en défaut ; ce sens se change par logiciel. D'où le câblage des 4 sorties en série. À relire sur la notice livrée, avec les noms et l'ordre des bornes codeur.
- **Entrées du PlanetCNC :** niveau actif de IN4 et de E-Stop, et type des sorties OUT1 (peut-elle commander directement le module relais ?).
- **Sections :** 1,5 mm² pour le secteur et le 72 V jusqu'aux drivers, 2,5 mm² entre contacteur, relais et prise de la Makita, 0,25 à 0,5 mm² pour les signaux. Embouts sertis sur tous les fils souples.
