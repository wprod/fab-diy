# Pignon-poulie de l'axe Y : fiche pour l'atelier

> **Décision du 15 décembre 2026 : la pièce d'origine est achetée chez Mekanika** (devis S34566 : 155 € HT pièce, soit 372 € TTC les deux). Mekanika confirme qu'elle est en acier trempé. Les 3 entretoises, la vis à épaulement et le ressort viennent aussi de Mekanika ; les roulements 6301 et 6801 restent chez Dold. Le reste de cette fiche (cotes, version v3 sur plan) sert de référence et de solution de secours.

Il en faut **2, identiques**. C'est une pièce spéciale Mekanika (M01685), introuvable toute faite.
Cette fiche donne les cotes relevées dans le STEP officiel, pour faire fabriquer ou assembler la pièce.

![Coupe du pignon-poulie](img/pignon-poulie.png)

## Cotes relevées dans le STEP

| Élément | Cote |
|---|---|
| Longueur totale | 45 mm |
| **Pignon** | module 2, **15 dents**, Ø34 en tête, Ø25,8 en pied, largeur 25 mm |
| **Poulie** | HTD-5M, **80 dents**, Ø126,18 extérieur, largeur 20 mm, sans flasque |
| Alésage central | Ø12,2 (la pièce tourne librement sur un axe fixe de Ø12) |
| Logement côté poulie | Ø37 × 12 mm de profondeur |
| Logement côté pignon | Ø18 × 4 mm, au fond d'un dégagement de Ø19 × 10,1 mm |

La pièce ne transmet aucun couple à un arbre : la courroie entraîne la poulie, le pignon solidaire roule sur la crémaillère, et l'ensemble tourne fou sur une vis à épaulement M10 de Ø12 × 50 (ISO 7379), fixée dans la plaque d'entraînement.

Réduction : poulie moteur de 20 dents, soit **4:1**. Le diamètre primitif du pignon est de 30 mm : un tour de pignon fait avancer le portique de 94,25 mm.

## Deux versions de la pièce

Le STEP publié et le guide de montage ne décrivent pas la même version. Seuls les alésages changent : la denture, la poulie et la longueur sont identiques.

| | STEP publié (« Q5_03 v6 ») | Guide et nomenclature (« Pinion v2 ») |
|---|---|---|
| Côté poulie | logement Ø37 × 12 → 6301-2RS (12 × 37 × 12) | le même |
| Côté pignon | logement Ø18 × 4 → roulement 12 × 18 × 4 | roulement **6801-ZZ, 12 × 21 × 5** |
| Entre les deux roulements | alésage de Ø12,2 | entretoise C de 12 × 18 × 18, qui passe dans l'alésage |
| Montage | cotes complètes, mesurées | ordre d'empilage décrit dans le guide ([notes-de-montage.md](notes-de-montage.md)) |

**Version retenue : celle du guide (v2).** C'est elle que la nomenclature, la BOM et le guide de montage décrivent, et ses bagues intérieures sont serrées en un seul empilage, ce qui est le montage correct de deux roulements sur un axe fixe.

### Alésages de la version v2

Ces cotes sont **déduites de l'empilage** du guide (3 + 5 + 18 + 12 + 8 mm sur une vis à épaulement de 50 mm) et de la longueur de la pièce. Elles ne sont pas mesurées sur une pièce réelle : à faire valider par l'atelier, roulements et entretoises en main.

| En partant du bout du pignon | Diamètre | Longueur |
|---|---|---|
| Dégagement pour la tête de vis et l'entretoise A | Ø21,5 environ | 10 mm |
| Logement du roulement 6801 | Ø21 H7 | 5 mm |
| Passage de l'entretoise C (Ø18) | Ø19 | 18 mm |
| Logement du roulement 6301 | Ø37 H7 | 12 mm |

Total : 10 + 5 + 18 + 12 = 45 mm, la longueur de la pièce.

**Point de vigilance :** sous les dents du pignon (pied à Ø25,8), il ne reste que 2,4 mm de matière autour du logement de Ø21. C'est le choix de Mekanika pour la v2, mais dans un pignon du commerce en C45 non trempé, l'atelier peut préférer la version du STEP (logement de Ø18, 3,9 mm de matière), avec un roulement 12 × 18 × 4 à la place du 6801.

## Version renforcée (v3) : celle à faire fabriquer

![Demi-coupe du pignon-poulie renforcé](img/pignon-poulie-v3.png)

Même encombrement, mêmes roulements, mêmes entretoises, même vis à épaulement : rien d'autre ne change sur la machine. Ce qui change, c'est la matière et la façon de faire.

| | Assemblage chiffré avant (v2 du commerce) | Version renforcée (v3) |
|---|---|---|
| Denture | pignon Dold C45 **non trempé**, 20 de large | taillée dans l'âme, **25 de large** comme l'original, nitrurée ≥ 600 HV |
| Matière sous les dents | 2,2 à 2,4 mm de C45 | la même épaisseur (imposée par le roulement 6801), mais en 42CrMo4 traité : cœur tenace, surface dure |
| Poulie | poulie 80 dents AliExpress | poulie alu HTD-5M 80 dents d'une marque européenne (Norelem, Dold, Mädler…) |
| Liaison pignon-poulie | pignon emmanché et goupillé dans la poulie | âme acier Ø45 collée Loctite 648 dans la poulie + 3 goupilles à cheval sur le joint |
| Concentricité | dépend de l'emmanchement | logements de roulements finis **en dernier**, pièce assemblée, en prenant la denture comme référence |

**Pourquoi c'est mieux :**
- **La denture ne s'use plus avant la crémaillère.** Le pignon fait 15 dents : chaque dent travaille bien plus souvent qu'une dent de la crémaillère, qui est trempée. Un pignon non trempé était la pièce d'usure de la machine.
- **Toute la largeur de la crémaillère porte**, quel que soit le calage : 25 mm de denture au lieu de 20.
- **La paroi mince sous les dents ne casse pas.** La nitruration durcit une couche de quelques dixièmes et laisse le cœur tenace ; une trempe à cœur de cette paroi de 2,2 mm la rendrait cassante. C'est aussi pour ça que le pignon trempé-rectifié Q6 de DamenCNC (art. 4534, 49,99 € HT) n'est pas retenu : son alésage de Ø20 et son moyeu obligeraient à réaléser une pièce trempée jusqu'à la même paroi.
- **La nitruration déforme très peu** : la denture taillée avant traitement reste dans sa classe, sans rectification.

**Cahier des charges pour l'atelier d'engrenages :**

1. **Âme** en 42CrMo4 traité (+QT, ≈ 300 HB), une seule pièce : denture M2 Z15 (Ø primitif 30, Ø34 en tête, **Ø25,8 en pied comme l'original**, pas plus creux : c'est ce qui laisse 2,2 mm sous les dents), droite, sans déport, qualité 7 au moins (DIN 3962), 25 de large, au ras du bout libre. Diamètre Ø45 h6 sur 20 mm côté plaque.
2. **Alésages** (en partant du bout libre) : Ø21,5 × 10 ; Ø21 H7 × 5 (6801) ; Ø19 × 18 (entretoise C) ; Ø37 H7 × 12 (6301). Total 45.
3. **Nitruration gazeuse** de la denture, couche ≥ 0,3 mm, ≥ 600 HV. Épargner les deux logements de roulements, ou les reprendre après.
4. **Poulie** alu HTD-5M 80 dents pour courroie de 15, 20 de large, sans flasque, alésée Ø45 H7. Collage Loctite 648 sur l'âme, puis 3 goupilles Ø4 × 16 percées à cheval sur le joint, côté plaque, à 120°.
5. **Finition** des logements Ø21 H7 et Ø37 H7 en une seule prise, pièce assemblée. **Faux-rond du cercle primitif par rapport à l'axe des logements ≤ 0,02 mm.** C'est cette cote qui fait la régularité de l'axe Y.
6. Livrer avec un relevé du faux-rond.

Coût : **≈ 230 € par ensemble, estimation non chiffrée** (fourchette 150 à 300 € : taillage, nitruration en sous-traitance, poulie ≈ 45 €). Ce qui est chiffré dans la liste d'achat de la demi-Fab.

**Toujours avant de lancer :** demander à Mekanika le prix et la matière de la pièce d'origine. Si elle est trempée ou nitrurée, et à un prix proche, elle reste le meilleur choix : elle est déjà validée sur la machine.

## Les deux façons étudiées avant

1. **Assemblage de pièces du commerce (~70 € par ensemble), abandonné au profit de la v3.** Un pignon M2 Z15 du commerce (Dold, C45, largeur 20) et une poulie HTD-5M 80 dents du commerce, usinés puis assemblés : alésages et logements ci-dessus, pignon emmanché, collé et goupillé dans la poulie.
   - Le pignon du commerce fait 20 mm de large au lieu de 25 : **placer sa denture au ras du bout libre de la pièce,** moyeu côté poulie. D'après le modèle 3D, la crémaillère ne recouvre que les 16,8 derniers millimètres de ce bout : 20 mm de denture suffisent s'ils sont là, pas s'ils sont décalés vers la poulie.
   - Le pignon C45 n'est pas trempé : c'est une pièce d'usure, à surveiller.
2. **Pièce monobloc sur plan**, taillée par un atelier d'engrenages : c'est la base de la v3.

## Avant de lancer l'usinage

Demander à Mekanika le prix de la pièce d'origine (M01685, « FAB - Pinion v2 - 2M Z15 80T ») : leur notice dit que toutes les pièces se vendent à l'unité. Si le prix est proche des 70 € estimés par ensemble, la pièce d'origine supprime le plus gros risque de la machine.

## À donner à l'atelier

- cette fiche et le dessin de la v3 (`img/pignon-poulie-v3.png`) ; le premier dessin montre les alésages de la version du STEP ;
- une vis à épaulement ISO 7379 Ø12 × 50 M10, les deux roulements et les trois entretoises, pour ajuster les logements ;
- la tolérance attendue : logements de roulements en H7, concentricité de la denture du pignon par rapport aux logements meilleure que 0,05 mm. C'est elle qui fait la régularité de l'axe Y.

## Poulies moteur

Pour mémoire, les poulies côté moteur (M00733) sont des HTD-5M de 20 dents : Ø30,69 extérieur, flasques de Ø36, 17 mm entre flasques, 26 mm de long. L'original a un alésage de 12,7 mm ; cette version les prend en alésage 14 H7 avec une rainure de clavette de 5 mm, pour les arbres Ø14 clavetés des moteurs en boucle fermée.
