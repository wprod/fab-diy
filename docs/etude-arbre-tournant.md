# Étude : pignon sur arbre tournant (variante, non retenue à ce stade)

Question posée : au lieu de faire fabriquer le pignon-poulie sur plan ([pignon-poulie.md](pignon-poulie.md), version v3), peut-on monter un pignon **du commerce** sur un **arbre qui tourne**, comme les entraînements par crémaillère du commerce ?

Réponse courte : **oui, ça rentre, et c'est mécaniquement meilleur, mais ce n'est ni plus simple ni moins cher**, et un montage 100 % catalogue est impossible : la bague de serrage du pignon du commerce ne tient pas le couple. Détail ci-dessous.

![Demi-coupe de la variante à arbre tournant](img/arbre-tournant.png)

## 1. Géométrie relevée dans le STEP (entraînement droit, repère du modèle 3D, mm)

| Élément | Position |
|---|---|
| Plaque d'entraînement (8 mm) | X 1515 à 1523 |
| Pignon-poulie d'origine | X 1462 à 1507 (denture 1462-1487, poulie 1487-1507) |
| Crémaillère 24 × 24 | X 1455 à 1479 : **17 mm de denture en prise** (1462-1479) |
| Axe moteur | à 101,5 mm de l'axe du pignon |
| Corps du NEMA 34 (côté arrière de la plaque) | **à 54 mm de l'axe du pignon** au plus près |
| Contour de la plaque autour de l'axe | à 73 mm au moins ; trou d'axe actuel Ø12,2 |
| Équerres 3030 du châssis sous le 30×120 | jusqu'à X 1454, aux deux bouts de la course Y : **rien ne doit dépasser X 1462**, le bout actuel du pignon |
| Pivot, ressort, galets tendeurs | à 76 mm et plus de l'axe : pas de conflit |

## 2. Efforts

- Couple au pignon au calage : 9 N·m (NEMA 34) × 4 (courroie 20/80) = **36 N·m**.
- Effort sur la denture : 36 / 0,015 = 2,4 kN tangentiel, 0,87 kN radial (angle de pression 20°), soit **2,55 kN** au total. C'est le cas extrême (blocage, choc) ; en usinage normal, l'effort est de l'ordre de quelques centaines de newtons.

## 3. Premier constat : pas de montage tout catalogue

Le pignon du commerce le plus adapté est le **DamenCNC art. 4534** : Q6 trempé et rectifié, M2 Z15, 20 mm de denture, 49,99 € HT, fait pour les crémaillères Q6. Il se monte avec une bague de serrage **BK61 10 × 20** (art. 1618, 10,50 € HT) sur un arbre de Ø10.

- **Couple transmissible de la BK61 : 20 N·m** (fiche DamenCNC), contre 36 N·m possibles au pignon. Au premier blocage, un des deux pignons glisse sur son arbre et le portique se met de travers. DamenCNC l'utilise en prise directe sur le moteur, sans réduction 4:1.
- Un arbre de Ø10 sous le pignon serait aussi trop sollicité en flexion : environ 430 MPa au calage.

**Il faut donc un arbre de Ø20 et un pignon collé dessus**, ce qui oblige à réaléser à Ø20 le moyeu du pignon, percé à Ø10,2. Ce n'est faisable que si ce moyeu n'est pas trempé : **à demander à DamenCNC**. Le pignon est orienté denture vers le bout libre, pour garder les 17 mm de prise sans dépasser X 1462.

## 4. Montage proposé

| Pièce | Description | Origine |
|---|---|---|
| Pignon | DamenCNC 4534, moyeu réalésé Ø20 H7 de part en part, collé Loctite 648 sur l'arbre (capacité de l'ordre de 100 N·m) | catalogue + reprise |
| Arbre | Ø20, 42CrMo4 traité, k6 sous le pignon, rainure de clavette 6 × 6 sous la poulie, filet M20 × 1 pour l'écrou | à tourner |
| Poulie | alu HTD-5M 80 dents, 20 de large, à la même place qu'aujourd'hui (la courroie ne bouge pas), alésée Ø20 H7 et clavetée | catalogue + reprise |
| Paliers | 2 roulements 6004-2RS (20 × 42 × 12), écartés de 38 mm, dans une **cartouche** acier tournée : corps Ø52 qui traverse la plaque, collerette Ø80 boulonnée par 4 M5 sur la face arrière | 2 roulements catalogue + cartouche à tourner |
| Écrou | KM4 + rondelle MB4 | catalogue |
| Plaque d'entraînement | trou Ø12,2 porté à **Ø52**, plus 4 trous Ø5,5 sur un cercle de Ø66 | **DXF à modifier avant la découpe** |

La vis à épaulement, les roulements 6301 et 6801 et les trois entretoises disparaissent. Le pivot, le ressort, les galets tendeurs et le moteur ne changent pas. Le côté gauche est le symétrique.

## 5. Comparaison

| | Axe fixe (Mekanika v2, et v3 renforcée) | Arbre tournant (cette étude) |
|---|---|---|
| Pignon | v2 : C45 non trempé ; v3 : taillé puis nitruré, qualité 7 | **Q6 trempé et rectifié**, du catalogue, remplaçable |
| Roulement le plus chargé au calage | 6801 : ≈ 2,9 kN pour une charge statique de base ≈ 1 kN (**× 2,7**) | 6004 avant : ≈ 5,6 kN pour ≈ 5 kN (**× 1,1**) |
| Flèche au pignon au calage (arbre ou vis seuls) | vis Ø12 en porte-à-faux de 44,5 mm : ≈ 0,35 mm au plus | arbre Ø20, 45,5 mm : ≈ 0,05 mm |
| Contrainte dans l'axe au calage | vis Ø12 classe 12.9 : ≈ 670 MPa | arbre Ø20 : ≈ 150 MPa |
| Pièces non catalogue | 1 (le pignon-poulie, chez un atelier d'engrenages) | 3 à tourner (arbre, cartouche, reprises du pignon et de la poulie), chez un atelier d'usinage ordinaire |
| Plaque d'entraînement | inchangée | DXF modifié |
| Validé sur une machine | oui (la v2) | **non** |
| Coût pour les 2 côtés (estimation) | v3 : ≈ 460 € | **≈ 560 à 720 €** |

Détail du coût par côté, en estimation : pignon ≈ 60 €, reprise du moyeu 20 à 40 €, arbre 60 à 90 €, cartouche 50 à 80 €, 2 roulements de marque ≈ 20 €, écrou et rondelle ≈ 8 €, poulie alésée et clavetée ≈ 60 €. S'y ajoute le port de DamenCNC.

Les valeurs de roulements sont les charges statiques de base usuelles des catalogues (6801 ≈ 1,0 kN, 6004 ≈ 5,0 kN), à revérifier sur la fiche du fabricant retenu. Les flèches sont calculées sur l'arbre ou la vis seuls, encastrés au roulement ou à la plaque : c'est une comparaison, pas une prévision.

## 6. Constat en passant : le petit roulement d'origine est surchargé au calage

Dans le montage d'origine, le 6801 est juste sous la denture : il reprend **plus que la totalité de l'effort** (≈ 1,13 fois, le 6301 étant de l'autre côté). Au calage, c'est ≈ 2,9 kN sur un roulement de ≈ 1 kN de charge statique : risque de marquer les pistes, donc de jeu. La v3 garde ce roulement, imposé par l'empilage. En usinage normal, il travaille largement dans sa plage.

## 7. Verdict

- **Mécaniquement, l'arbre tournant est meilleur** : pignon Q6 trempé et rectifié, roulements environ 2,5 fois moins surchargés au calage, flèche environ 7 fois plus faible.
- **Mais il n'est ni plus simple ni moins cher** que la v3 : environ 100 à 260 € de plus pour les deux côtés, trois pièces à faire au lieu d'une, une plaque modifiée, et un montage jamais essayé.
- **Il dépend d'une réponse de DamenCNC** : si le moyeu du pignon est trempé, il ne se réalèse pas, et la variante tombe.

**Ce qu'il faudrait faire pour la retenir :**
1. Demander à DamenCNC si le moyeu du pignon 4534 est trempé.
2. Faire chiffrer l'arbre, la cartouche et les reprises par un atelier d'usinage, et la v3 par un atelier d'engrenages, pour comparer de vrais prix.
3. Si elle est retenue : modifier le DXF de la plaque d'entraînement (trou Ø52 et 4 trous Ø5,5), puis l'ajouter au modèle 3D pour vérifier les jeux en mouvement, notamment au passage des équerres du châssis.

Figure : `scripts/draw_arbre_tournant.py`. Géométrie relevée dans `cad/source/FAB V1.0.stp` et dans le DXF `cad/steel/fab/dxf/Rack_Pinion_drive_plate_04_v21_t8mm_x2.dxf`.
