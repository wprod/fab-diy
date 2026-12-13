# Réglages PlanetCNC

Mekanika publie ses profils PlanetCNC, c'est-à-dire tous les réglages du logiciel pour chaque machine.
Cette page résume celui de la Fab Z350, la hauteur d'axe Z retenue, et dit ce qu'il faut adapter pour cette version.

- **Source :** « PlanetCNC Mekanika Profiles (for v4.x) », fichier `FAB-Z350 261005-V4_2.zip`, sur le [centre de téléchargement Mekanika](https://support.mekanika.io/download-center/cnc-milling). Lu le 14 novembre 2026, revu le 6 décembre 2026. Il ne diffère du profil `FAB-Z250` que par la course de Z : 210 mm au lieu de 110 (capteur d'origine à 215 au lieu de 115, retour à 205 au lieu de 105, hauteur de changement d'outil à 205 au lieu de 105).
- Le profil n'est pas copié dans ce dépôt : il appartient à Mekanika, et il contient un fichier de licence lié à leur contrôleur. Télécharge-le chez eux.
- Il demande PlanetCNC TNG du 24 novembre 2025 ou plus récent.

**Le plus simple :** importer ce profil dans PlanetCNC, activer ta propre licence, puis corriger les quelques points de la dernière section.

## Installer le logiciel sur le Raspberry Pi 5

Mekanika publie aussi une image toute prête pour la carte SD (« Raspberry Pi Mekanika Image v4.2 »). Ses notes de version précisent qu'elle est faite pour le **Raspberry Pi 4B** (système Trixie, Debian 13, 64 bits). Ce projet utilise un Pi 5 : rien ne garantit qu'elle y démarre.

| Voie | Avantage | Limite |
|---|---|---|
| 1. Essayer l'image Mekanika sur le Pi 5 | tout est déjà installé et réglé | prévue pour le Pi 4B ; à essayer, sans garantie |
| 2. Raspberry Pi OS 64 bits, puis PlanetCNC TNG pour Pi 5, puis import du profil | fonctionne sur le Pi 5 | l'installation est à faire soi-même ; le profil appelle des scripts Python dont le chemin (`/usr/local/lib/libpython3.11.so.1.0`) peut être à corriger |

Commencer par la voie 1 : elle ne coûte qu'une carte SD à écrire. Si le Pi 5 ne démarre pas dessus, passer à la voie 2.

**Le Pi a déjà un SSD.** C'est là que le système doit tourner au final : une carte SD s'use et supporte mal les coupures de courant.

1. **Essai de la voie 1 sur la carte SD, sans toucher au SSD.** Réglé d'usine, le Pi 5 démarre d'abord sur la carte SD quand elle est présente. S'il démarre quand même sur le SSD, c'est que son ordre de démarrage a été changé : le remettre dans `raspi-config`, menu *Advanced Options*, *Boot Order*.
2. **Une fois que tout marche, passer sur le SSD :** soit en copiant la carte sur le SSD avec l'outil *SD Card Copier* de Raspberry Pi OS (le SSD est alors effacé), soit en suivant la voie 2 directement sur le SSD.
3. **Garder la carte SD qui marche dans le boîtier**, comme système de secours : si le SSD lâche, on la remet et on repart en quelques minutes.
4. **Toujours éteindre le Pi depuis son menu avant de couper l'interrupteur général.** L'arrêt d'urgence, lui, ne coupe pas le Pi : le 24 V reste hors contacteur.

Dans les deux cas, il faut PlanetCNC du 24 novembre 2025 ou plus récent, et ta propre licence.

## Quel connecteur pilote quel axe

C'était la dernière question ouverte du plan de câblage.

| Sortie moteur du contrôleur | Axe | Sens inversé |
|---|---|---|
| Axis 1 | **X** | non |
| Axis 2 | **Y** (moteur Y1) | oui |
| Axis 3 | **Z** | oui |
| Axis 4 | **Y** (moteur Y2, esclave) | non |

Les sorties 2 et 4 pilotent toutes deux l'axe Y : c'est le réglage du profil, et les notes de version de Mekanika parlent bien des « sorties d'axe 2 et 4 » pour la mise d'équerre du portique. Que la sortie 2 soit Y1 et la 4 Y2 se déduit des fins de course (Y1 sur l'entrée 2, Y2 sur l'entrée 4) ; le schéma ne le dit pas noir sur blanc. Si la mise d'équerre du portique bouge le mauvais côté, il suffit d'échanger les deux fiches moteur Y.

## Pas par millimètre : les drivers à 6400 impulsions par tour

| Axe | Pas par mm | D'où ça vient |
|---|---:|---|
| X | 320 | vis à billes au pas de 20 mm : 6400 / 20 |
| Y | 271,7 | pignon de 30 mm de diamètre primitif, réduction de 4 : 6400 × 4 / (π × 30) = 271,62 |
| Z | 1280 | vis à billes au pas de 5 mm : 6400 / 5 |

Ces valeurs supposent des drivers réglés sur **6400 impulsions par tour** (micropas 32). C'est le réglage à reproduire sur les CL86T et le CL57T, avec leurs interrupteurs.

Pour Y, le profil dit 271,7 et le calcul 271,62 : l'écart fait 0,3 mm par mètre. Garder la valeur du profil pour commencer, puis la départager en mesurant un déplacement de 1 m sur une règle.

Elles confirment aussi la mécanique : vis X au pas de 20 (SFS1620), vis Z au pas de 5 (SFU1605), pignon de 15 dents au module 2 et réduction de 4.

## Vitesses et courses

| Réglage | X | Y | Z |
|---|---:|---:|---:|
| Vitesse maximale | 250 mm/s (15 000 mm/min) | 250 mm/s | 50 mm/s (3 000 mm/min) |
| Accélération | 250 mm/s² | 250 mm/s² | 250 mm/s² |
| Course logicielle | 5 à 1335 mm | 5 à 2700 mm | 0 à 210 mm |

Vitesse de déplacement rapide du programme : 18 000 mm/min.

## Entrées et sorties

| Fonction | Réglage du profil |
|---|---|
| Fins de course X (les 2 capteurs en série) | entrée LIM1, inversée |
| Fins de course Y1 | entrée LIM2, inversée |
| Fin de course Z (en haut) | entrée LIM3, inversée |
| Fin de course Y2 | entrée LIM4, inversée ; sert à la mise d'équerre du portique |
| Un fin de course atteint | déclenche l'arrêt d'urgence logiciel |
| Arrêt d'urgence | activé, inversé (contact normalement fermé) |
| Palpeur d'outil | entrée IN1, vitesse de palpage 150 mm/min |
| Marche broche | sortie OUT1, temporisation de 5 s au démarrage et à l'arrêt |
| Vitesse de broche | sortie OUT6 en PWM, 24 000 tr/min au maximum |

Tout cela correspond au [plan de câblage](plan-cablage.md) et à la [carte des fins de course](carte-fins-de-course.md).

## Prise d'origine

- Ordre : Z d'abord (vers le haut), puis X, puis Y.
- Vitesses : 2000 mm/min en approche, 1000 mm/min en reprise. À 2000 mm/min et 250 mm/s², un axe met 2,2 mm à s'arrêter, et les capteurs ne préviennent que 2 à 3 mm avant les butées : pour les premières prises d'origine, baisser l'approche à 500 mm/min.
- Après la prise d'origine : X et Y reculent à 10 mm, Z redescend à 205 mm.
- Changement d'outil : la broche monte à 205 mm.
- Mise d'équerre du portique : sur l'axe Y, à 300 mm/min, avec un recul de 10 mm.

## Ce qu'il faut adapter pour cette version

| Réglage | Dans le profil | À faire |
|---|---|---|
| Licence | celle de Mekanika | activer la tienne (achetée chez PlanetCNC) |
| Micropas des drivers | 6400 impulsions par tour | régler les CL86T et le CL57T sur 6400 |
| Sens des moteurs | sorties 2 et 3 inversées | à vérifier au premier essai : les moteurs en boucle fermée peuvent tourner dans l'autre sens que ceux d'origine |
| Vitesse de broche | PWM sur OUT6, 24 000 tr/min | sans effet avec la Makita : sa vitesse se règle à la molette |
| Marche broche | OUT1, 5 s de temporisation | inchangé : OUT1 commande le relais de la Makita |
| Alarme des drivers | absente | les 4 sorties en série sur IN4 ([plan-cablage.md](plan-cablage.md)) : affecter IN4 à l'arrêt d'urgence logiciel, active quand la boucle s'ouvre |
| Frein du moteur X, variante inclinée seulement | absent | le module relais du frein suit la sortie ENA de l'axe X : vérifier que ENA tombe à chaque arrêt, avec les tests de [demi-fab-inclinee.md](demi-fab-inclinee.md) |
| Vitesses et accélérations | prévues pour des moteurs en boucle ouverte | garder ces valeurs pour commencer, ne les augmenter qu'après essais |
| Course Y, en [demi-Fab](demi-fab.md) | 5 à 2700 mm | environ 5 à 1170 mm, à relever au premier essai |
| Limite basse de Z | 0, pour un capteur d'origine à 215 | le modèle 3D donne environ 216 mm de course utile sous le capteur : à Z = 0, il ne resterait que 1 mm avant la butée basse. Mesurer la course utile ([notice](../notice/README.md), étape 1.13), puis mettre la limite basse à 215 − course mesurée + 5 mm (4 mm pour 216) |
| Vitesse d'approche de la prise d'origine | 2000 mm/min | 500 mm/min pour les premières ; remonter ensuite si les capteurs déclenchent bien avant les butées |
| Capteurs de fin de course | cote non écrite dans le guide, donnée par son gabarit | face du capteur à 30 mm de la plaque qui le porte sur X et Y, à 29,5 mm sur Z : c'est la cote du gabarit officiel ([notice](../notice/README.md), étapes 1.13 et 4.8) |

## Essai au banc du chariot seul

Avec le seul axe Z branché, le profil reste en arrêt d'urgence : il attend des contacts fermés sur toutes ses entrées de sécurité. Poser un pont de fil vers GND sur E-Stop, LIM1, LIM2 et LIM4, à retirer au câblage définitif. Détail dans la [notice](../notice/README.md), section 1 bis.

## Premier essai, portique libre

1. Débrayer les deux pignons de la crémaillère, ou commencer à très basse vitesse.
2. Vérifier chaque fin de course à la main (un objet en acier devant le capteur) : l'entrée doit changer d'état dans PlanetCNC.
3. Vérifier l'arrêt d'urgence : la puissance doit tomber et le logiciel doit le signaler.
4. Déplacer chaque axe de 10 mm et vérifier le sens, puis la distance réelle sur 100 mm.
5. Seulement ensuite, lancer une prise d'origine, la main sur l'arrêt d'urgence.
