# Récapitulatif du projet

État au 18 décembre 2026. Ce document résume où en est le projet ; le détail est dans les documents cités à la fin.

## La machine

Une **demi-Fab** : la moitié avant de la CNC open source Mekanika Fab, construite à partir de leurs plans.

| | |
|---|---|
| Zone de travail | 1330 × 1170 mm |
| Encombrement au sol | 1,9 × 1,6 m, sur 4 roulettes à patin |
| Broche | fraiseuse Makita, sur un axe Z de 350 mm |
| Moteurs | 3 NEMA 34 en boucle fermée (X et les deux Y), 1 NEMA 23 en boucle fermée (Z) |
| Commande | carte PlanetCNC Mk3/4, boîtier posé à plat sous la table |
| Évolution prévue | agrandissement en Fab complète (≈ 1 600 €), vraie broche à la place de la Makita |

Rien n'est encore monté : tout est vérifié sur les plans, le guide officiel et les fiches des fournisseurs.

## Budget

**≈ 6 460 € TTC, port compris.** Sur ce total, 4 146 € sont des prix lus sur une fiche ou un devis ; le reste (≈ 2 320 €) est estimé.

| Poste | Montant |
|---|---:|
| Guidage et transmission (rails, patins, crémaillères, vis à billes, pignons) | 2 143 € |
| Moteurs et électronique | 1 073 € |
| Structure en aluminium | 769 € |
| Visserie et fixations | 574 € |
| Pièces en acier découpées | 541 € |
| Frais de port | 478 € |
| Câblage et connectique | 406 € |
| Chaînes et chemins de câbles | 170 € |
| Capteurs et sécurité | 160 € |
| Divers (martyr, impression 3D, support de la Makita) | 150 € |

Les plus gros fournisseurs : Dold Mechatronik (≈ 1 290 €), Mekanika (1 105 €), Sorotec (≈ 900 €), la découpe laser (≈ 590 €), StepperOnline (≈ 450 €).

## Où en sont les commandes

| Commande | État | Montant |
|---|---|---:|
| **Mekanika** : 2 pignons-poulies en acier trempé, crémaillères de 1 m et de 500 mm, vis à billes X, entretoises, vis à épaulement, ressorts | **commandée** (devis S34566) | 1 105,37 € TTC |
| **Découpe laser** : 44 pièces en 16 références | devis Laserboost LBP1050AYU reçu, **à compléter** | 432,38 € HT, hors port |
| Tout le reste | pas encore commandé | |

**Devis Laserboost, ce qu'il reste à corriger avant de payer :**
- ajouter les 6 plaques de roulette (`Plaque_roulette_t8mm_x6.dxf`, 8 mm, DD11) ;
- passer le support de chaîne de 3 à 4 pièces ;
- lire le port et la TVA à la dernière étape. L'ordre de grandeur attendu est de 700 € TTC livré, à confirmer.

Matières retenues sur ce site : DD11 pour le 8 et le 10 mm, DC01 pour les cales de 3 mm, inox 304L pour les 3 tôles pliées (le site ne plie pas l'acier ordinaire). Le devis est valable jusqu'au 16 janvier 2027.

## Les décisions prises

| Sujet | Décision | Pourquoi |
|---|---|---|
| Taille | demi-Fab, agrandissable | la place dans le garage |
| Rallonge détachable, version inclinée au mur | étudiées, non retenues | gain faible pour le coût et le risque |
| Pignon-poulie | pièce d'origine Mekanika | acier trempé, déjà validée sur la machine |
| Crémaillères et vis à billes X | Mekanika | moitié prix de Dold pour les crémaillères ; plus de pièce AliExpress sur l'axe Y |
| Moteurs | boucle fermée, StepperOnline | détecte les pas perdus sur un portique à deux moteurs |
| Poulies moteur | Z24.de, livrées en alésage 14 mm avec rainure de clavette | arbre de 14 mm des moteurs ; clavette gardée, pas de collage seul |
| Alimentation 72 V | Ampul, vendue en Europe | pièce branchée sur le secteur ; ≈ 255 € de plus que le générique |
| Makita | câblage simple, sans verrouillage au redémarrage | une vraie broche est prévue ensuite |
| Plaque arrière du portique | logo Mekanika suivi d'un « + » | |
| Chaînes porte-câbles | achetées, impression 3D possible | |

## Ce qu'il reste à vérifier

- **Alimentation Ampul :** son prix (relevé par recherche web) et surtout ses dimensions et ses trous de fixation par rapport au fond du boîtier.
- **Poulies Z24.de :** alésage 14 H7, rainure de 5 mm et flasques, à lire au panier.
- **Rails Sorotec :** leur confirmation écrite que les rails de 1500 mm se mettent bout à bout.
- **Crémaillère de 500 mm :** sa longueur réelle, pour 502,7 mm de libre sur la machine.
- **Vis à billes X :** que son écrou entre dans le logement Dold DSG16H.
- **Courroie Y :** elle se monte presque sans mou ; laisser les vis du moteur desserrées pour la poser.
- **Électronique :** le plan de câblage n'a jamais été monté ; l'image Mekanika n'est pas testée sur le Raspberry Pi 5 ; la carte des fins de course, redessinée, n'a jamais été fabriquée.
- **Rallonges de câble codeur :** expédiées de Chine seulement, délai plus long que les moteurs.

## Prochaines étapes

1. **Finir le devis de découpe laser** et le comparer à un ou deux ateliers locaux de tôlerie fine.
2. **Écrire à Sorotec** pour la confirmation sur les rails.
3. **Commander le support Ø65 de la Makita :** ses cotes décident de deux perçages du chariot.
4. **Commander les embases XLR et la carte des fins de course** (≈ 60 €).
5. **Commander les poulies Z24.de.**
6. **Monter le chariot en lot pilote** dès que l'acier est là : il valide le découpeur, le guidage et la chaîne électronique avant les grosses commandes.

Ensuite, les achats se font en quatre vagues : châssis (≈ 2 120 €), axes (≈ 2 300 €, dont la commande Mekanika déjà passée), électronique (≈ 1 930 €), usinage (≈ 100 €).

## Où trouver quoi

| Besoin | Fichier |
|---|---|
| Notice de montage et d'achat, section par section | [`notice/README.md`](../notice/README.md) |
| Dossier pour le découpeur (zip, liste, message de devis, PDF des pièces) | [`notice/0-commandes-completes/`](../notice/0-commandes-completes/) |
| Liste d'achat complète de la demi-Fab | [`bom/variantes/demi-fab/fab-diy-bom.csv`](../bom/variantes/demi-fab/fab-diy-bom.csv) |
| Listes par fournisseur | [`bom/variantes/demi-fab/commandes/`](../bom/variantes/demi-fab/commandes/) |
| Budget détaillé et historique des changements | [`budget.md`](budget.md) |
| Ordre des achats | [`plan-d-action.md`](plan-d-action.md) |
| Câblage du boîtier | [`plan-cablage.md`](plan-cablage.md) |
| Vue 3D | [`cad/modele-3d/index.html`](../cad/modele-3d/index.html) |
