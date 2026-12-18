# Fab DIY

Construire soi-même une CNC grand format à partir des fichiers open source de la
**[Mekanika Fab](https://www.mekanika.io/fr/products/fab)** : surface de travail 1330 × 2700 mm,
rails HGR20, vis à billes sur X et Z, double crémaillère module 2 sur Y,
NEMA34, contrôleur PlanetCNC, broche 2,2 kW.
Cette version s'écarte de l'original sur quatre points : moteurs en boucle fermée, affleureuse Makita en attendant la broche, arrêt d'urgence câblé, axe Z en version Z350 (210 mm de course au lieu de 110).

- Dépôt officiel : <https://github.com/mekanika-dev/fab>
- Guide de montage : <https://support.mekanika.io/products/fab-cnc>
- Modèle 3D d'origine dans le navigateur : [Fab](https://a360.co/4mOqgvm), [boîtier de commande](https://a360.co/46sqwel) ; celui de cette machine : [`cad/modele-3d/`](cad/modele-3d/README.md)
- Discord Mekanika : <https://discord.gg/n7RsBtUdGc>

## Contenu

```
fab-diy/
├── notice/                  Notice de montage et d'achat, section par section, en commençant par le chariot
│   ├── README.md            La notice : achats, documents à joindre, montage et contrôles de chaque section
│   ├── 0-commandes-completes/  Dossier de découpe laser complet et fiche de coupe de tous les profilés
│   └── 1-chariot/ … 7-mise-en-route/  achats.csv et documents/ (DXF, STEP, STL, Gerber) de chaque section (générés)
├── bom/
│   ├── commandes/           Listes de commande par fournisseur (générées)
│   ├── variantes/           BOM et listes de commande de la demi-Fab (retenue) et de la variante inclinée (générées)
│   ├── fab-diy-bom.csv      Liste d'achat chiffrée : 191 lignes d'origine + ajouts et port, fournisseur, lien, prix TTC
│   └── chiffrage/           Recherche de prix par lots A à O, appliqués dans l'ordre (détail dans docs/budget.md) ; variantes/ : demi-Fab
├── cad/
│   ├── source/              STEP officiels (Git LFS, ~280 Mo, non versionnés)
│   ├── pcb-fins-de-course/  Carte des fins de course : Gerber, perçage, aperçu
│   ├── gabarits/            Gabarit de montage officiel (DXF, PMMA 3 mm, 60 × 60 mm)
│   ├── impression-3d/       Pièces à imprimer (STL) : 18 clips porte-câbles, gabarit de montage
│   ├── modele-3d/           Modèle 3D de cette machine (demi-Fab, Z350, Makita, roulettes) et sa visionneuse
│   └── steel/               Pièces acier extraites des STEP
│       ├── fab/             Machine : 13 DXF + STEP par pièce + parts.csv
│       ├── fab-cu/          Boîtier de commande : base + capot (tôle pliée)
│       ├── vfd-cu/          Boîtier du variateur : base + capot (tôle pliée)
│       ├── berceau/         Berceau de la variante inclinée : goussets (DXF), liste de coupe des profilés
│       ├── devis/           Dossier de demande de devis : zip des fichiers et liste des pièces
│       ├── diy/             Pièces redessinées : plaques de roulette, pattes de fixation des boîtiers, support de chaîne déplié
│       └── preview.png      Aperçu de tous les DXF
├── docs/
│   ├── recapitulatif.md     Où en est le projet : machine, budget, commandes, décisions, prochaines étapes
│   ├── notes-de-montage.md  Ce qui diffère du guide de montage officiel pour cette machine, gabarits à faire
│   ├── plan-d-action.md     Par où commencer : vérifications, devis, commandes, dans l'ordre
│   ├── demi-fab.md          Version retenue : la moitié avant (1,9 × 1,6 m), sur roulettes, agrandissable plus tard
│   ├── demi-fab-inclinee.md Variante écartée : la table de la demi-Fab, sans pieds, à 70° sur un berceau à roulettes
│   ├── budget.md            Synthèse du chiffrage France (~7 870 € TTC), fournisseurs alternatifs, variantes, points à régler
│   ├── verifications.md     Mesures dans le STEP : rainures, cornières, crémaillère, axe Y en tronçons, comptages
│   ├── profiles-coupe.md    Fiche de coupe et de taraudage des profilés, à joindre au devis
│   ├── devis-decoupe.md     Demande de devis pour la découpe laser : contenu du dossier, message type
│   ├── pignon-poulie.md     Fiche d'usinage du pignon-poulie de l'axe Y, cotes relevées dans le STEP
│   ├── reglages-planetcnc.md  Réglages du profil PlanetCNC de Mekanika, adaptations, premier essai
│   ├── plan-cablage.md      Câblage d'origine relevé dans les schémas, modifications, décisions à prendre
│   ├── boitier-commande.md  Implantation des ajouts de la boucle fermée dans le boîtier de commande
│   ├── carte-fins-de-course.md  Schéma décodé, câblage, composants, points à vérifier
│   └── pieces-acier.md      Correspondance nomenclature ↔ DXF, écarts, conseils de découpe
├── scripts/
│   ├── flatten_bom.py       Nomenclatures ERP imbriquées → liste d'achat
│   ├── price_bom.py         Fusionne bom/chiffrage/ dans la liste d'achat et totalise
│   ├── make_limits_pcb.py   Génère la carte des fins de course (Gerber) et vérifie les isolements
│   ├── make_orders.py       Listes de commande par fournisseur, à partir de la BOM
│   ├── make_laser_quote.py  Dossier de devis laser : liste des pièces et zip des fichiers
│   ├── make_notice.py       Notice : listes d'achat et documents par section, tableaux de notice/README.md
│   ├── make_3d_prints.py    STL des pièces à imprimer : clip porte-câbles (depuis le STEP), gabarit (depuis le DXF)
│   ├── make_cu_bracket.py   Patte de fixation des boîtiers : DXF et plan de pose
│   ├── make_caster_plate.py Plaque de roulette (pied 30×60 → roulette Motedis FM-60) : DXF et aperçu
│   ├── make_cradle.py       Berceau de la variante inclinée : cotes, stabilité, goussets, plans
│   ├── extract_steel.py     STEP → DXF (plaques, chaque trou à son plus petit diamètre) / STEP (tôles pliées)
│   ├── step_to_mesh.py      STEP → maillages en cache (étape 1 du modèle 3D)
│   ├── make_3d_model.py     Modèle 3D de cette machine (étape 2) → cad/modele-3d/fab-diy.glb
│   └── preview_dxf.py       Planche d'aperçu des DXF
├── upstream/fab/            Clone du dépôt officiel (nomenclatures, schémas, notice)
└── LICENSES/                CERN-OHL-S-2.0 et CC-BY-SA-4.0 (licences d'origine)
```

## Régénérer

```bash
# 1. Sources officielles (sans git-lfs : on prend les STEP via media.githubusercontent.com)
git clone https://github.com/mekanika-dev/fab.git upstream/fab
mkdir -p cad/source && cd cad/source && for f in "FAB V1.0.stp" "FAB-CU V1.0.stp" "VFD-CU V1.2.stp" "Cable Clip for I-type Groove 6mm.step"; do
  curl -fL -o "$f" "https://media.githubusercontent.com/media/mekanika-dev/fab/main/cad/${f// /%20}"; done; cd ../..

# 2. Environnement Python (OpenCascade + ezdxf)
uv venv .venv --python 3.12 && uv pip install --python .venv/bin/python -r requirements.txt

# 3. Liste d'achat, puis chiffrage (les prix viennent de bom/chiffrage/*.csv)
#    (produit aussi les variantes de bom/chiffrage/variantes/ dans bom/variantes/)
python3 scripts/flatten_bom.py && python3 scripts/price_bom.py && python3 scripts/make_orders.py

# 4. Pièces acier (~1 min et ~2 Go de RAM pour le STEP principal)
.venv/bin/python scripts/extract_steel.py "cad/source/FAB V1.0.stp"   cad/steel/fab
.venv/bin/python scripts/extract_steel.py "cad/source/FAB-CU V1.0.stp" cad/steel/fab-cu
.venv/bin/python scripts/extract_steel.py "cad/source/VFD-CU V1.2.stp" cad/steel/vfd-cu
.venv/bin/python scripts/preview_dxf.py cad/steel cad/steel/preview.png

# 5. Pièces redessinées et dossiers à envoyer
.venv/bin/python scripts/make_limits_pcb.py    # carte des fins de course : Gerber, perçage, aperçu
.venv/bin/python scripts/make_cradle.py        # berceau de la variante inclinée : cotes, goussets, plans
.venv/bin/python scripts/make_cu_bracket.py    # patte de boîtier facultative : DXF, plan de pose
.venv/bin/python scripts/make_caster_plate.py  # plaque de roulette : DXF, aperçu
.venv/bin/python scripts/make_chain_support_flat.py  # support de chaîne déplié, à plier à l'étau : DXF, aperçu
python3 scripts/make_laser_quote.py            # dossier de devis laser : liste et zip
.venv/bin/python scripts/make_notice.py        # notice : achats et documents par section (après les étapes 3 et 5)
.venv/bin/python scripts/make_3d_prints.py "cad/source/Cable Clip for I-type Groove 6mm.step"  # STL à imprimer : clips, gabarit

# 6. Modèle 3D de la machine (~4 min pour l'étape 1, quelques secondes pour l'étape 2)
.venv/bin/python scripts/step_to_mesh.py "cad/source/FAB V1.0.stp" /tmp/fab-mesh.pkl
.venv/bin/python scripts/make_3d_model.py /tmp/fab-mesh.pkl
```

## Feuille de route

**Par où commencer : la [notice de montage et d'achat](notice/README.md)**, qui suit l'ordre du montage en commençant par le chariot. Le [plan d'action](docs/plan-d-action.md) donne l'ordre des devis et des commandes par fournisseur.

**Version retenue : la [demi-Fab](docs/demi-fab.md) à plat, sur roulettes** : la moitié avant de la machine, 1,9 × 1,6 m au sol, 1330 × 1170 mm de zone de travail, ≈ 6 460 € TTC. Elle se range dans un coin du garage et s'agrandit plus tard en Fab complète (≈ 1 620 €). Ses listes de commande sont dans `bom/variantes/demi-fab/commandes/`. Une [variante inclinée](docs/demi-fab-inclinee.md) a été étudiée puis écartée.

- [x] Récupérer les fichiers officiels (nomenclatures, STEP, schémas, notice)
- [x] Liste d'achat aplatie avec catégories
- [x] DXF des plaques acier + STEP des tôles pliées
- [x] Chiffrer la liste d'achat pour la France : ~7 870 € TTC pour la Fab complète, ≈ 6 460 € pour la demi-Fab sur roulettes, ≈ 6 860 € pour la variante inclinée, voir `docs/budget.md`
- [x] Goussets : 14, positions relevées dans le STEP (`docs/verifications.md`)
- [x] Profilés 30×60 de 1410 mm : 11, confirmé par le guide de montage officiel (`docs/verifications.md`, section 9)
- [x] Fixation des boîtiers : posés à plat sur les deux traverses basses avant, comme dans le guide officiel pour ce châssis. Pattes facultatives, voir `docs/pieces-acier.md`
- [x] Vérifier rainures, cornières et crémaillère dans le STEP : voir `docs/verifications.md`
- [ ] Régler les points restants de `docs/budget.md`. Faits : vis X (1500 mm confirmés), poulie Y (5M 80 dents), implantation du boîtier. Plan de câblage rédigé (`docs/plan-cablage.md`, choix faits dans le lot K). Fiche d'usinage du pignon-poulie (`docs/pignon-poulie.md`). Restent : trouver l'atelier (pignon-poulie, brochage des poulies moteur), devis de port
- [ ] Devis réel découpe laser et pliage. Dossier prêt à envoyer : `docs/devis-decoupe.md`
- [x] Choix de la version : demi-Fab à plat, sur roulettes, pour un garage (`docs/demi-fab.md`). Variante inclinée étudiée puis écartée (`docs/demi-fab-inclinee.md`)
- [ ] Profilés : coupe à longueur + taraudage M6 aux extrémités. Fiche de la demi-Fab prête dans `docs/demi-fab.md`
- [ ] Électronique : carte des fins de course. Redessinée, Gerber prêts et vérifiés sur le plan Neutrik (`docs/carte-fins-de-course.md`) : à faire fabriquer
- [x] Choix du contrôle : PlanetCNC Mk3/4 sur le Raspberry Pi 5 (comme l'original), moteurs en boucle fermée
- [x] Réglages du logiciel : profil PlanetCNC de Mekanika résumé et adapté (`docs/reglages-planetcnc.md`)
- [ ] Gabarits de montage : cotes relevées (`docs/notes-de-montage.md`). 2 barres de MDF à couper, gabarit à imprimer en 3D (`cad/impression-3d/`)
- [ ] Montage en suivant le guide officiel et `docs/notes-de-montage.md`

## Points ouverts

- **La broche est remplacée par une affleureuse Makita** déjà possédée, sur un support Ø65. La broche 2,2 kW et son variateur restent l'évolution prévue ; les tôles du boîtier VFD sont reportées à ce moment-là.
- **Le châssis suit l'ancienne version**, celle du modèle 3D publié. Le guide de montage en ligne décrit la nouvelle : les écarts sont listés dans `docs/notes-de-montage.md`.
- **Carte des fins de course :** Mekanika ne publie que le schéma. La carte est redessinée dans `cad/pcb-fins-de-course/`, mais elle n'a pas encore été fabriquée ni essayée.
- **PlanetCNC n'est pas libre.** Le contrôleur Mk3/4 et sa licence sont à acheter chez PlanetCNC. Le projet le garde, comme l'original : grblHAL a été étudié puis écarté (voir `docs/budget.md`).

## Licence

Les fichiers d'origine sont © 2025 Mekanika SRL :
- **CAO :** CERN-OHL-S-2.0.
- **Nomenclatures et docs :** CC-BY-SA-4.0.

Les DXF/STEP extraits ici sont des dérivés et restent sous **CERN-OHL-S-2.0**. Usage personnel libre. Si tu distribues ou vends une machine dérivée, tu dois publier tes sources modifiées sous la même licence.
Le nom et le logo Mekanika ne sont pas couverts par ces licences.
