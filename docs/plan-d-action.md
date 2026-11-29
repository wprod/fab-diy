# Plan d'action : quoi faire, dans quel ordre

Tout ce qui pouvait être vérifié dans les fichiers officiels l'a été. Ce qui reste se fait pièces en main, ou auprès des fournisseurs.

**Version retenue : la [demi-Fab inclinée](demi-fab-inclinee.md)** : la moitié avant de la machine, posée à 70° sur un berceau à roulettes contre un mur (1,49 m depuis le mur × 1,6 m, 2,13 m de haut, ≈ 6 420 € TTC). Ce plan est écrit pour elle :

- **listes de commande :** [`bom/variantes/demi-fab-inclinee/commandes/`](../bom/variantes/demi-fab-inclinee/commandes/README.md). Les autres listes (`bom/commandes/` pour la Fab complète, `bom/variantes/demi-fab/` pour la demi-Fab à plat) ne sont pas à utiliser ;
- **fiche de coupe des profilés :** celle de [demi-fab-inclinee.md](demi-fab-inclinee.md), berceau compris ;
- **dossier de découpe laser :** `cad/steel/devis/`, déjà à jour pour la version inclinée (goussets du berceau ajoutés, plaques de pied retirées).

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
| Pignon-poulie (2 pièces) et brochage des 2 poulies moteur, auprès d'un atelier d'usinage | [pignon-poulie.md](pignon-poulie.md) |
| Sorotec : confirmer par écrit des rails de 1500 mm rectifiés en bout, appairés deux par deux pour être mis bout à bout. Les 4 rails Y s'achètent maintenant, même si 2 attendent l'agrandissement | point 12 de [budget.md](budget.md) |
| Crémaillère provisoire de 0,5 m (2 pièces) : trouver une fiche produit conforme | critères dans [demi-fab.md](demi-fab.md), section « Crémaillères » |
| Moteur X à frein, chez StepperOnline : existence, prix, puissance du frein | critères dans [demi-fab-inclinee.md](demi-fab-inclinee.md), « Ce qui reste à vérifier » |
| 4 roulettes à patin de calage, 100 kg chacune | idem |

Environ 2 300 € du budget sont encore des estimations, dont l'acier découpé (≈ 600 €) : ces devis décident si le budget tient. Le port DamenCNC ne se demandera qu'à l'agrandissement.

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
| Profilés et accessoires, berceau compris, Dold (aluprofile-express.de) | ~1 600 € port compris | fiche de coupe de [demi-fab-inclinee.md](demi-fab-inclinee.md) : les 2 profilés 30×120 **taraudés aux deux bouts**, les pieds en **340 mm** |
| Rails, patins et paliers, Sorotec | ~890 € port compris | confirmation des rails aboutés ; les 4 rails Y d'un coup |
| Crémaillères de 1 m et pièces mécaniques, Dold Mechatronik | ~750 € port compris | — |
| Acier découpé, goussets du berceau compris | ~600 € estimés, port compris | devis retenu |
| Moteurs et drivers, StepperOnline | ~510 € | lien exact du kit NEMA 23 ; stock ; **le moteur X en version à frein** |
| Contrôleur et licence, PlanetCNC | ~240 € | — |
| Vis à billes X et Z et autres pièces, AliExpress (entrepôt UE) | ~127 € estimés pour 8 articles | celle de X en **1500 mm hors tout**, pas 1450 ([verifications.md](verifications.md), section 6) |

Le reste (visserie, électricité, câbles) représente une quinzaine de petites commandes.

## Étape 5 : à la réception, avant de monter

- **Profilés :** vérifier que les pièces d'une même longueur sont identiques entre elles.
- **Boîtier de commande :** présenter l'alimentation 48 V, le driver CL57T, le contacteur et la prise de la Makita dans la tôle avant de percer ([boitier-commande.md](boitier-commande.md)).
- **Palpeur Z :** vérifier qu'il fonctionne en 5 V.
- **Drivers :** les régler sur 6400 impulsions par tour, et vérifier sur leur notice que la sortie alarme est bien passante en marche normale (c'est le cas sur la notice de la version 3.0).
- **Pieds en caoutchouc :** mesurer leur diamètre (17 mm attendus).

## Étape 6 : montage

Suivre le guide officiel Mekanika (support.mekanika.io), avec [notes-de-montage.md](notes-de-montage.md), [demi-fab.md](demi-fab.md) et [demi-fab-inclinee.md](demi-fab-inclinee.md) à côté : ces pages listent tout ce qui diffère pour cette machine. En résumé :

- **ordre de montage de la version inclinée :** le berceau d'abord, puis la caisse (table, pieds de 340 mm, cadre bas, goussets) montée à plat au sol et posée à deux sur le berceau, puis le portique pièce par pièce ([demi-fab-inclinee.md](demi-fab-inclinee.md), « Montage, dans l'ordre ») ;
- **demi-Fab :** seulement la moitié avant du châssis (4 pieds, 8 goussets), supports de capteurs arrière au bout côté jonction des 30×120 ([demi-fab.md](demi-fab.md), section « Montage ») ;
- **le châssis est l'ancienne version** : aux étapes 2, 9 et 12 du chapitre 1, le « support du boîtier de commande » n'est pas monté à 500 mm de haut, il devient une troisième traverse basse ([verifications.md](verifications.md), section 9) ;
- le boîtier de commande se pose sur les deux longerons du berceau, sous la machine ;
- pour l'agrandissement plus tard : l'axe Y est en deux moitiés ([verifications.md](verifications.md), section 4), et les positions des 14 goussets sont relevées ([verifications.md](verifications.md), section 5) ;
- les gabarits se font soi-même : 2 barres de MDF de 18 mm longues de 322,5 mm, et le petit gabarit PMMA de `cad/gabarits/` ;
- la partie 230 V est à faire relire avant la première mise sous tension ([plan-cablage.md](plan-cablage.md)).

## Étape 7 : logiciel et premier essai

Installer PlanetCNC sur le Raspberry Pi 5 (l'image de Mekanika est prévue pour le Pi 4B : deux voies sont décrites), importer le profil de Mekanika, puis suivre [reglages-planetcnc.md](reglages-planetcnc.md) : ce qu'il faut adapter, et l'ordre des vérifications avant la première prise d'origine. En demi-Fab, la course Y est d'environ 1170 mm au lieu de 2700.

**Version inclinée : tester le frein du moteur X avant de monter la Makita**, chariot au milieu de sa course : arrêt d'urgence, coupure de courant, arrêt logiciel, défaut du driver. Le chariot ne doit descendre dans aucun cas ([demi-fab-inclinee.md](demi-fab-inclinee.md)).
