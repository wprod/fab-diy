# Découpe laser : dossier de demande de devis

Tout est prêt dans [`cad/steel/devis/`](../cad/steel/devis/) :

- **`fab-diy-decoupe-laser.zip`** : les fichiers rangés par épaisseur (DXF pour les plaques, STEP pour les tôles pliées) et la liste ;
- **`liste-decoupe.csv`** : une ligne par pièce, avec l'épaisseur, la quantité et les reprises à prévoir.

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
> - Certains trous font moins que l'épaisseur de la tôle (Ø4,3 à Ø5,5 dans du 8 mm). Pouvez-vous les pointer au laser, ou les percer ?
> - Quelques trous sont à tarauder (M5, M6, M12 : voir la colonne « reprises » de la liste). Merci de chiffrer cette option à part.
> - Finition : brut, ébavuré. Merci de chiffrer en option un thermolaquage noir.
>
> Pouvez-vous m'indiquer le prix, le délai et les frais de livraison pour la France ?
>
> Merci d'avance.

## Avant d'envoyer

1. **Plaque porte-broche :** elle est dessinée pour une broche Ø80. Avec la Makita, les trous du support Ø65 sont à percer à la main dans la plaque de 8 mm, une fois le support reçu.
2. **Boîtier de commande :** aucune modification des tôles n'est nécessaire avant la découpe ([boitier-commande.md](boitier-commande.md)).
3. **Logo :** la plaque arrière du portique porte le logo Mekanika découpé. À garder pour un usage personnel, à retirer du DXF si tu comptes vendre la machine.
4. **Pattes des boîtiers :** elles ne sont plus dans le dossier. Le boîtier se pose à plat sur deux traverses, sans patte ([pieces-acier.md](pieces-acier.md)). La patte de blocage de `cad/steel/diy/` est facultative : l'ajouter au devis si tu veux visser le boîtier.
