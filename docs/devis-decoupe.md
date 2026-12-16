# Découpe laser : dossier de demande de devis

Tout est prêt dans [`cad/steel/devis/`](../cad/steel/devis/) :

- **`fab-diy-decoupe-laser.zip`** : les fichiers rangés par épaisseur (DXF pour les plaques, STEP pour les tôles pliées) et la liste ;
- **`liste-decoupe.csv`** : une ligne par pièce, avec l'épaisseur, la quantité, les trous plus petits que l'épaisseur (comptés dans le DXF) et les reprises à prévoir.

Pour le régénérer : `python3 scripts/make_laser_quote.py`.

**Demi-Fab :** on découpe tout dès maintenant, y compris les 6 goussets et les 2 plaques de roulette qui ne serviront qu'à l'agrandissement : les faire découper seuls plus tard coûterait plus cher ([demi-fab.md](demi-fab.md)). Les 6 plaques de roulette (acier 8 mm, `cad/steel/diy/`) remplacent les 6 plaques de pied de 10 mm de Mekanika : la machine est sur roulettes.

Pour la [variante inclinée](demi-fab-inclinee.md), écartée : retirer les goussets et les plaques de roulette, ajouter les 8 goussets du berceau (`cad/steel/berceau/dxf/`). Pour une Fab sur pieds réglables : remettre les 6 plaques de pied (`cad/steel/fab/dxf/Foot_Plate_3060_M6_v2_t10mm_x6.dxf`).

## Contenu

| Épaisseur | Références | Pièces |
|---|---:|---:|
| 10 mm | 1 | 2 |
| 8 mm | 11 | 34 |
| 3 mm | 2 | 6 |
| 1,5 mm | 2 | 2 |
| **Total** | **16** | **44** |

Acier S235 partout (la nuance n'est pas indiquée par Mekanika : voir [pieces-acier.md](pieces-acier.md)).

Ne sont pas dans le dossier :
- les deux tôles du boîtier VFD, reportées tant que la Makita sert de broche ;
- le gabarit de montage, imprimé en 3D (`cad/impression-3d/`) ;
- le circuit imprimé des fins de course, qui se commande chez un fabricant de circuits ;
- la patte de blocage des boîtiers, facultative.

## Où demander

Les découpeurs en ligne donnent un prix dès le téléversement des fichiers : Laserboost, Xometry ou Fractory. Les trois font aussi le pliage à partir du STEP : il en faut un qui plie, au moins pour le boîtier de commande. Si celui que tu choisis ne plie pas, les 4 supports de chaîne peuvent se plier à l'étau à partir du développé à plat (voir [pieces-acier.md](pieces-acier.md)). Un métallier ou un chaudronnier local est souvent moins cher pour un lot comme celui-ci, et il peut faire les taraudages. Demander au moins deux devis : la fourchette estimée va de 320 à 850 €.

## Message à joindre

> Bonjour,
>
> Je souhaite un devis pour la découpe laser d'un lot de pièces en acier S235, pour une machine CNC que je construis à titre personnel.
>
> Le lot comprend 44 pièces en 16 références : 2 pièces en 10 mm, 34 en 8 mm, 6 en 3 mm et 2 en 1,5 mm. Les fichiers sont joints, rangés par épaisseur, avec la liste des quantités (liste-decoupe.csv).
>
> - Les plaques sont fournies en DXF à l'échelle 1, en millimètres.
> - Trois références sont des tôles pliées, fournies en STEP 3D : un support en 3 mm à 1 pli (4 pièces) et les 2 tôles d'un boîtier en 1,5 mm. Merci de me dire si vous faites le pliage, et le développé à partir du STEP.
> - Le fond du boîtier porte 6 écrous à sertir M3, dans ses 6 trous de Ø4,22. Pouvez-vous les poser ?
> - Presque toutes les plaques ont des trous plus petits que leur épaisseur : de Ø4,3 à Ø6,6 dans le 8 mm, de Ø5,5 à Ø8,5 dans le 10 mm. La liste les compte pièce par pièce (colonne « trous_plus_petits_que_l_epaisseur »). Les découpez-vous au diamètre ? Sinon, merci de les pointer au laser : je les percerai moi-même.
> - Reprises (colonne « reprises » de la liste) : 32 trous à tarauder M6 (8 sur la plaque Z, 4 sur chacune des 6 plaques de roulette) et 12 fraisures à 90° pour des vis M6 à tête fraisée (2 par plaque de roulette). Merci de les chiffrer à part : je peux les faire moi-même.
> - Finition : brut, ébavuré. Merci de chiffrer en option un thermolaquage noir, taraudages masqués.
>
> Pouvez-vous m'indiquer le prix, le délai et les frais de livraison pour la France ?
>
> Merci d'avance.

## Avant d'envoyer

1. **Plaque porte-broche :** elle n'a pas d'alésage central. Ses 8 trous de Ø6,5 servent à la visser sur la plaque Z, et ses 8 trous de Ø9 logent les têtes des vis M5 de la plaque Z : aucun ne sert à fixer une broche. Les trous du support Ø65 de la Makita sont à percer à la main dans la plaque, une fois le support reçu ([notice, étape 1.12](../notice/README.md#montage)). On ne modifie donc pas le DXF.
2. **Boîtier de commande :** aucune modification des tôles n'est nécessaire avant la découpe ([boitier-commande.md](boitier-commande.md)).
3. **Logo :** la plaque arrière du portique porte le logo Mekanika découpé, suivi d'un « + » (`cad/steel/diy/Gantry_back_plate_plus_t8mm_x1.dxf`). À garder pour un usage personnel, à retirer du DXF si tu comptes vendre la machine.
4. **Si le découpeur ne plie pas :** garder un autre découpeur pour les deux tôles du boîtier. Pour les 4 supports de chaîne, remplacer le STEP par le développé `cad/steel/diy/Cable_chain_support_deplie_t3mm_x4.dxf` et préciser que le calque `PLI_NE_PAS_DECOUPER` est le trait de pliage : il ne se découpe pas.
5. **Thermolaquage :** c'est la finition des plaques du kit Mekanika. Faire masquer les taraudages, ou les repasser au taraud après. Sans thermolaquage, peindre ou huiler soi-même : l'acier brut rouille.
6. **Pattes des boîtiers :** elles ne sont plus dans le dossier. Le boîtier se pose à plat sur deux traverses, sans patte ([pieces-acier.md](pieces-acier.md)). La patte de blocage de `cad/steel/diy/` est facultative : l'ajouter au devis si tu veux visser le boîtier.
