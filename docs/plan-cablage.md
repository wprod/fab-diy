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

Câbles moteur d'origine : X 340 cm, Y1 340 cm, Y2 530 cm, Z 570 cm. Mekanika les livre avec leurs fiches ; ici le câble est acheté au mètre. Il faut donc **12 fiches XLR 4 de câble** : 4 mâles (NC4MXX) pour le bout côté boîtier, 4 femelles (NC4FXX) pour le bout côté moteur, et 4 mâles sur les fils des 4 moteurs. En façade, les embases sont dans l'ordre X, Y1, Z, Y2 en partant du ventilateur (plan de raccordement du guide officiel).

- **Le moteur Z passe en XLR 4 comme les trois autres** (correction du 13 décembre 2026). Dans l'original, le câble Z finit par un connecteur Micro-Fit ; ses contacts n'acceptent que du fil de 0,2 à 0,5 mm², et le câble moteur acheté ici fait 4 × 1,0 mm². Les 4 lignes Micro-Fit sont retirées de la liste d'achat, la pince à sertir spéciale aussi.
- **Ne jamais brancher ni débrancher une fiche moteur sous tension.** Les XLR sont données pour moins de 50 V et servent ici sous 72 V, comme chez Mekanika : elles ne sont pas faites pour couper ce courant, et un driver dont le moteur est débranché en marche peut être détruit.
- **Diamètre du câble moteur :** le serre-câble des fiches XLR Neutrik accepte de 3,5 à 8 mm. Vérifier sur l'annonce que le câble 4 × 1,0 mm² blindé fait 8 mm au plus ; sinon prendre du 4 × 0,75 mm².
- **À regarder à la réception des kits :** si les fils des moteurs portent déjà une fiche ronde à visser (GX16), deux possibilités : la couper pour souder la fiche XLR mâle, comme prévu ; ou la garder et acheter chez StepperOnline les rallonges moteur qui s'y vissent, à faire entrer dans le boîtier par un presse-étoupe. Je n'ai pas pu lire les fiches produit pour trancher.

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
  C14[C14 + fusible 10 A] --> SW[Interrupteur]
  SW --> A24[Alimentation 24 V]
  SW --> K[Contacteur 25 A]
  K --> A72[Alimentation 72 V]
  K --> A48[Alimentation 48 V]
  K --> R[Relais 25 A]
  R --> M[Prise de la Makita]
  A24 --> CTRL[PlanetCNC, Pi, capteurs, ventilateur]
  A72 --> D86[3 drivers CL86T : X, Y1, Y2]
  A48 --> D57[Driver CL57T : Z]
```

- **Tout passe par l'embase C14 et son fusible de 10 A**, Makita comprise (environ 3 A). C'est la seule protection, et elle suffit : tout le câblage en aval est en 1,5 mm². L'interrupteur d'origine reste en tête.
- **Pas de disjoncteur** (correction du 13 décembre 2026). Celui de 15 A de la nomenclature Mekanika appartient au boîtier du variateur, qui n'est pas construit. La tôle du boîtier de commande n'a aucun perçage pour lui, et derrière un fusible de 10 A il ne protégeait rien. Il est retiré de la liste d'achat.
- **Le 24 V reste hors contacteur** : après un arrêt d'urgence, le contrôleur, le Pi et les capteurs restent alimentés et la position est gardée.
- **Le 0 V de l'alimentation 24 V est relié à la terre, en un seul point** (la barrette de terre du boîtier). Sans cela, un fil du circuit de la bobine qui frotterait contre la tôle pourrait maintenir le contacteur collé malgré l'arrêt d'urgence. Avec, le même défaut fait sauter le fusible de 1 A ci-dessous.
- **Un fusible de 1 A sur le +24 V qui part vers le bouton d'arrêt d'urgence :** ce fil sort du boîtier, il doit être protégé à sa mesure.
- **Auto-maintien du contacteur :** la bobine est alimentée à travers le contact NF n° 1 de l'arrêt d'urgence, puis par le bouton marche (NO) en parallèle avec un contact NO du contacteur. Après une coupure, rien ne repart sans appui sur le bouton marche.
- **Pôles du contacteur** (4 contacts NO) : pôles 1 et 2 pour la phase et le neutre, pôle 3 laissé vide, pôle 4 pour l'auto-maintien en 24 V. Le pôle vide sépare le secteur du 24 V ; à confirmer sur la notice du contacteur acheté, qui peut demander un contact auxiliaire à part.
- **La Makita ne peut pas repartir seule à la remise en marche** (ajout du 13 décembre 2026, voir « Makita » plus bas) : le bouton marche n'agit que si la commande de broche est à l'arrêt.
- **Contact NF n° 2 de l'arrêt d'urgence :** vers l'entrée E-Stop du PlanetCNC, par le connecteur GX12 2 broches d'origine.
- **Tout ce circuit de commande est en 24 V** : la bobine du contacteur est en 24 V CC, alimentée par le 24 V du boîtier. Une diode 1N4007 en inverse sur chaque bobine (contacteur et relais 25 A), si elles n'en ont pas d'origine, ménage les contacts qui les coupent.

### Drivers en boucle fermée

| Liaison | Câblage |
|---|---|
| Signaux STEP, DIR, ENA | comme l'original, en cathode commune sur les mêmes connecteurs d'axe |
| Puissance des 3 CL86T | alimentation 72 V, comme l'original |
| Puissance du CL57T | alimentation **48 V** séparée. Ne jamais le relier au 72 V |
| Moteurs | comme l'original, par les XLR 4 broches : A+, A−, B+, B− |
| Codeurs | câble codeur long CE5M (4,7 m, à la place du câble de 1,7 m du kit), jusqu'au bornier codeur de chaque driver, par presse-étoupe (voir [boitier-commande.md](boitier-commande.md)) |
| Alarmes | les 4 sorties ALM **en série** sur **IN4**, retour au GND : IN4 → ALM+ du 1er driver, son ALM− → ALM+ du 2e, et ainsi de suite jusqu'à l'ALM− du 4e → GND. La boucle est fermée quand tout va bien, et s'ouvre dès qu'un driver est en défaut ou hors tension |

- **Câbles codeur :** le câble du kit ne fait que 1,7 m, trop court pour les 4 axes. StepperOnline vend le même en 2,7 m (CE3M) et en 4,7 m (CE5M) : il **remplace** le câble du kit, il ne s'y ajoute pas bout à bout (déduit des fiches le 12 décembre 2026, connecteurs non lus). Avec les 0,3 m de fil côté moteur, la longueur utile est de 3 m ou de 5 m. La liste d'achat prend **4 × CE5M** (correction du 13 décembre 2026) : X et Y1 ont des trajets de 3,4 m dans la Fab complète, trop longs pour le CE3M ; le surplus se love dans le boîtier. **Mesurer quand même les 4 trajets sur la machine avant de commander :** rien ne garantit que Z tienne en 5 m ; au-delà, il faut rallonger soi-même en câble blindé. Les faire passer dans les chaînes avec les câbles moteur, blindage relié d'un seul côté, au boîtier. Les fiches ne disent rien de leur tenue en chaîne porte-câbles.
- **Alarme :** c'est le gain principal de la boucle fermée sur un portique à deux moteurs. Si un driver décroche, la machine s'arrête au lieu de se mettre en travers.
- **Alarme, à mesurer au premier câblage :** 4 sorties en série ajoutent leurs chutes de tension. Tout allant bien, mesurer la tension entre IN4 et GND : elle doit rester sous 0,8 V environ pour que l'entrée se lise « fermée ». Sinon, mettre 2 drivers sur IN4 et 2 sur IN3, qui est libre. Puis essayer pour de bon : bloquer un axe contre une cale de bois à vitesse lente, le logiciel doit s'arrêter.

### Arrêt d'urgence et bouton marche

On appelle **P** le fil qui revient du bouton d'arrêt d'urgence : il est au +24 V tant que le bouton n'est pas enfoncé.

| De | Vers |
|---|---|
| +24 V | fusible 1 A → GX12 « Input 3 » broche 1 → contact NF n° 1 de l'arrêt d'urgence → broche 2 = **P** |
| P | contact NO du contacteur (pôle 4, auto-maintien) → bobine du contacteur (A1) |
| P | commun (COM) du module relais 5 V de la Makita |
| Module relais 5 V, contact repos (NC) | bouton marche (NO) → bobine du contacteur (A1) |
| Module relais 5 V, contact travail (NO) | bobine du relais 25 A de la Makita ; retour au 0 V |
| Bobine du contacteur, A2 | 0 V |
| 0 V de l'alimentation 24 V | barrette de terre, en un seul point |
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
| P (le +24 V après l'arrêt d'urgence) | commun du module relais 5 V ; son contact travail (NO) → bobine du relais 25 A ; retour au 0 V |
| Prise de la Makita | rallonge 3G1,5 mm² de 6 m jusqu'au chariot, par les deux chaînes, où se branche le cordon de la Makita |

**Pourquoi le module relais est câblé ainsi** (correction du 13 décembre 2026). Dans la première version, la bobine du relais 25 A venait du +24 V permanent. Après un arrêt d'urgence, si la commande de broche restait active, le relais restait collé : au premier appui sur le bouton marche, la Makita repartait toute seule. Le module relais 5 V a un contact inverseur, et on se sert maintenant de ses deux côtés :

| Situation | Ce qui se passe |
|---|---|
| Broche à l'arrêt (OUT1 inactive), appui sur marche | le courant passe par le contact repos du module : le contacteur colle et se maintient |
| Broche demandée (OUT1 active) | le module bascule : le relais 25 A colle, la Makita tourne ; le contacteur reste maintenu par son propre contact |
| Arrêt d'urgence | P tombe : le contacteur **et** le relais 25 A retombent |
| Arrêt d'urgence relâché, broche encore demandée | le relais 25 A recolle, mais le contacteur est ouvert et le bouton marche est sans effet : la prise reste hors tension. Il faut d'abord arrêter la broche dans le logiciel |

Cela ne coûte rien : mêmes pièces, deux fils placés autrement. L'interrupteur de la Makita reste sur « marche », sa molette règle la vitesse. **À faire relire avec le reste de la partie puissance, et à essayer avant la première fraise** (contrôles de la notice, section 5).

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
- **Sections :** 1,5 mm² pour tout le secteur derrière le fusible de 10 A et pour le 72 V jusqu'aux drivers, 0,25 à 0,5 mm² pour les signaux. Embouts sertis sur tous les fils souples.
- **Alimentation 72 V :** elle a un sélecteur 110/220 V. Le vérifier sur 220 V avant la première mise sous tension.
- **Alimentation 48 V :** la régler à 46 ou 47 V. Le driver CL57T est donné pour 48 V au plus, et le moteur renvoie de la tension quand il freine.
- **Capteurs LJ12A3-4 :** ils ne sont pas « noyables ». Leur face doit dépasser du métal qui les porte, sinon ils détectent leur propre support.
