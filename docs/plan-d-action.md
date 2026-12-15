# Plan d'action : quoi faire, dans quel ordre

Tout ce qui pouvait être vérifié dans les fichiers officiels l'a été. Ce qui reste se fait pièces en main, ou auprès des fournisseurs.

**Version retenue : la [demi-Fab](demi-fab.md) à plat, sur roulettes**, la moitié avant de la machine (1,9 × 1,6 m au sol, ≈ 6 270 € TTC), agrandissable plus tard. Une [variante inclinée](demi-fab-inclinee.md) a été étudiée puis écartée. Ce plan est écrit pour la version à plat :

- **notice de montage et d'achat :** [`notice/`](../notice/README.md), section par section, en commençant par le chariot monté en lot pilote. Elle reprend ce plan dans l'ordre du montage, avec les fichiers à joindre à chaque commande ;
- **listes de commande :** [`bom/variantes/demi-fab/commandes/`](../bom/variantes/demi-fab/commandes/README.md). Celles de [`bom/commandes/`](../bom/commandes/README.md) (Fab complète) et de la variante inclinée ne sont pas à utiliser ;
- **fiche de coupe des profilés :** celle de [demi-fab.md](demi-fab.md), pas celle de profiles-coupe.md ;
- **dossier de découpe laser :** `cad/steel/devis/`, à jour pour la demi-Fab : les plaques de roulette y remplacent les plaques de pied. On découpe tout, y compris les 6 goussets et les 2 plaques de roulette de l'agrandissement.

## Étape 1 : lever les derniers doutes (gratuit, une soirée)

| À faire | Pourquoi | Où regarder |
|---|---|---|
| ~~Compter les profilés 30×60 de 1410 mm~~ | **Fait : 11**, confirmé par le guide officiel | [verifications.md](verifications.md), section 9 |
| ~~Vérifier la pose des boîtiers~~ | **Fait :** à plat sur les deux traverses basses avant, sans patte | [pieces-acier.md](pieces-acier.md) |
| ~~Savoir quel connecteur d'axe pilote X, Y1 et Y2~~ | **Fait :** Axis 1 = X, 2 = Y1, 3 = Z, 4 = Y2, d'après le profil PlanetCNC de Mekanika | [reglages-planetcnc.md](reglages-planetcnc.md) |

## Étape 2 : demander les devis (gratuit, réponses en quelques jours)

| Devis | Dossier prêt |
|---|---|
| Découpe laser de l'acier, auprès de 2 ou 3 découpeurs | [devis-decoupe.md](devis-decoupe.md) : zip, liste et message type |
| Pignon-poulie d'origine (2 pièces) chez Mekanika, devis S34566 reçu ; 2 poulies moteur commandées finies chez Z24.de (alésage 14 mm et rainure de clavette), à vérifier au panier | [pignon-poulie.md](pignon-poulie.md) |
| Sorotec : confirmer par écrit des rails de 1500 mm rectifiés en bout, appairés deux par deux pour être mis bout à bout. Les 4 rails Y s'achètent maintenant, même si 2 attendent l'agrandissement | point 12 de [budget.md](budget.md) |
| Crémaillère provisoire de 0,3 à 0,5 m (2 pièces) : trouver une fiche produit conforme | critères dans [demi-fab.md](demi-fab.md), section « Crémaillères » |

Environ 2 320 € du budget sont encore des estimations, dont l'acier découpé (≈ 590 €) : ces devis décident si le budget tient. Le port DamenCNC ne se demandera qu'à l'agrandissement.

## Étape 3 : les petites commandes qui débloquent la suite (environ 60 €)

1. **6 embases XLR Neutrik NC3FAV et le circuit imprimé des fins de course**, ensemble : le sens des embases est vérifié sur le plan Neutrik ([carte-fins-de-course.md](carte-fins-de-course.md)).
2. **Le support Ø65 de la Makita** : mesurer ses trous, à percer dans la plaque porte-broche.

### À prévoir en plus, hors BOM

La BOM s'arrête à la machine. Pour s'en servir, il faut aussi :

- **un écran HDMI, un clavier et une souris** pour le Raspberry Pi. Le kit officiel propose en option un pavé Bluetooth et un écran tactile ; n'importe quel écran et clavier font l'affaire ;
- **des fraises** à queue de 6 ou 8 mm pour la Makita, dont une fraise à surfacer pour dresser le martyr ;
- **des brides de serrage** (les inserts M8 du martyr sont comptés, pas les brides) ;
- **une aspiration** et des protections : lunettes, casque antibruit, masque à poussières.

## Étape 4 : les grosses commandes

À passer une fois les devis de l'étape 2 reçus. Par ordre de montant :

| Commande | Montant | À préparer avant |
|---|---:|---|
| Profilés et accessoires, Dold (aluprofile-express.de) | ~1 120 € port compris | fiche de coupe de [demi-fab.md](demi-fab.md) : les 2 profilés 30×120 **taraudés aux deux bouts** |
| Rails, patins et paliers, Sorotec | ~900 € port compris | confirmation des rails aboutés ; les 4 rails Y d'un coup |
| Crémaillères de 1 m et pièces mécaniques, Dold Mechatronik | ~750 € port compris | — |
| Acier découpé | ~590 € estimés, port compris | devis retenu |
| Moteurs, drivers et rallonges de câble codeur, StepperOnline | ~450 € | stock : 2 kits NEMA 23 seulement à l'entrepôt allemand le 12 décembre 2026 |
| Contrôleur et licence, PlanetCNC | ~240 € | — |
| Vis à billes X et Z et autres pièces, AliExpress (entrepôt UE) | ~129 € estimés pour 8 articles | celle de X en **1500 mm hors tout**, pas 1450 ([verifications.md](verifications.md), section 6) |

Le reste (visserie, électricité, câbles) représente une quinzaine de petites commandes.

### Étaler les achats en 4 fois

On peut acheter au fur et à mesure du montage. Les commandes sont réparties par fournisseur : chacun n'est commandé qu'une fois, donc pas de frais de port en plus. Montants TTC, port compris, au 13 décembre 2026.

| Vague | Fournisseurs | Montant | Ce qu'on peut faire ensuite |
|---|---|---:|---|
| 1. Châssis | profilés et cornières (Dold, aluprofile-express.de), tout l'acier découpé, visserie, roulettes et chaînes porte-câbles (Motedis.fr, TME) | ≈ 2 120 € | monter le châssis, le mettre d'équerre et sur roulettes ; préparer les plaques (taraudages) |
| 2. Axes | rails et patins (Sorotec), crémaillères et pièces mécaniques (Dold Mechatronik), pignon-poulie d'origine (Mekanika), vis à billes (AliExpress), crémaillère provisoire, poulies moteur (Z24.de) | ≈ 2 360 € | poser les rails, monter le portique et l'axe Z : tout doit glisser à la main, sans point dur |
| 3. Électronique | moteurs (StepperOnline), carte et licence PlanetCNC, alimentations, câbles, capteurs, arrêt d'urgence, et les petites commandes de l'étape 3 | ≈ 1 680 € | faire bouger la machine, régler la prise d'origine et l'équerrage, dessiner au feutre fixé à la place de la Makita |
| 4. Usinage | martyr MDF et inserts, palpeur | ≈ 100 € | premières découpes |

- **Monter seulement X, Y et l'électronique d'abord n'étale presque rien :** ensemble, c'est 95 % du budget. Les pièces mécaniques de l'axe Z viennent des mêmes fournisseurs que celles de X et Y, et coûtent peu : autant les prendre avec.
- **Ne pas couper une commande en deux** (l'acier surtout) : chaque envoi a son port, et le découpeur facture un forfait de mise en route par commande. Seule exception assumée : le lot pilote du chariot de la [notice](../notice/README.md), qui paie quelques ports en plus pour valider le découpeur et l'électronique avant le reste.
- **Les devis de l'étape 2 sont à demander dès le départ,** même pour la vague 2 : l'usinage du pignon-poulie prend plusieurs semaines.
- **Vérifier le stock des moteurs** avant la vague 3 : si StepperOnline n'en a presque plus, avancer cette commande.
- **Pour commencer à bricoler avant tout :** souder la carte des fins de course (étape 3, ≈ 60 €), imprimer les clips, installer PlanetCNC sur le Pi, apprendre à dessiner et à préparer un usinage sur ordinateur.

## Étape 5 : à la réception, avant de monter

- **Profilés :** vérifier que les pièces d'une même longueur sont identiques entre elles.
- **Boîtier de commande :** présenter l'alimentation 48 V, le driver CL57T, le contacteur et la prise de la Makita dans la tôle avant de percer ([boitier-commande.md](boitier-commande.md)).
- **Palpeur Z :** vérifier qu'il fonctionne en 5 V.
- **Drivers :** les régler sur 6400 impulsions par tour, et vérifier sur leur notice que la sortie alarme est bien passante en marche normale (c'est le cas sur la notice de la version 3.0) : les 4 sorties se câblent en série.
- **Roulettes FM-60 :** vérifier l'entraxe des 4 trous de leur platine (58 mm attendus) avant de tarauder les plaques de roulette.
- **Pieds en caoutchouc du boîtier :** Ø15 chiffrés au lieu de Ø17 : le boîtier garde 2 mm de jeu entre les deux traverses basses, sans conséquence. Ne pas prendre plus gros que Ø17 : ils ne passeraient plus de part et d'autre des traverses.
- **Support Ø65 de la Makita :** mesurer sa largeur et l'entraxe de ses trous avant tout perçage de la plaque de broche ([notice](../notice/README.md), étape 1.12).
- **Capteurs inductifs :** vérifier au banc que chacun change d'état quand on approche une lame d'acier à moins de 4 mm ([notice](../notice/README.md), section 1b).

## Étape 6 : montage

Suivre le guide officiel Mekanika (support.mekanika.io), avec [notes-de-montage.md](notes-de-montage.md) et [demi-fab.md](demi-fab.md) à côté : ces pages listent tout ce qui diffère pour cette machine. En résumé :

- **demi-Fab :** seulement la moitié avant du châssis (4 pieds, 8 goussets), supports de capteurs arrière au bout côté jonction des 30×120, chemin de câbles Y entre le pied avant et le pied du milieu ([demi-fab.md](demi-fab.md), section « Montage ») ;
- **le châssis est l'ancienne version** : aux étapes 2, 9 et 12 du chapitre 1, le « support du boîtier de commande » n'est pas monté à 500 mm de haut, il devient une troisième traverse basse ([verifications.md](verifications.md), section 9) ;
- le boîtier de commande se pose à plat sur les deux traverses basses avant ;
- les 4 roulettes se vissent sous les plaques de roulette, elles-mêmes vissées au bout des pieds, à la place des pieds réglables : mise à niveau une fois pour toutes avec les patins, à l'endroit où la machine travaillera ([demi-fab.md](demi-fab.md), « Sur roulettes ») ;
- pour l'agrandissement plus tard : l'axe Y est en deux moitiés ([verifications.md](verifications.md), section 4), et les positions des 14 goussets sont relevées ([verifications.md](verifications.md), section 5) ;
- les gabarits se font soi-même : 2 barres de MDF de 18 mm longues de 322,5 mm, et le petit gabarit de 60 × 60 mm, à imprimer en 3D (`cad/impression-3d/`) ;
- la partie 230 V est à faire relire avant la première mise sous tension ([plan-cablage.md](plan-cablage.md)).

## Étape 7 : logiciel et premier essai

Installer PlanetCNC sur le Raspberry Pi 5 (l'image de Mekanika est prévue pour le Pi 4B : deux voies sont décrites), importer le profil de Mekanika, puis suivre [reglages-planetcnc.md](reglages-planetcnc.md) : ce qu'il faut adapter, et l'ordre des vérifications avant la première prise d'origine. En demi-Fab, la course Y est d'environ 1170 mm au lieu de 2700.
