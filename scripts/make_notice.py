"""Build the per-section purchase lists and document folders of notice/.

The assembly manual (notice/README.md) is written by hand. This script fills, from
the demi-Fab BOM (bom/variantes/demi-fab/fab-diy-bom.csv):

- notice/<section>/achats.csv : what to buy for that section, where, at what price ;
- notice/<section>/documents/ : copies of the files needed to order (DXF, STEP, STL,
  Gerber), the laser cut list and the profile cut list restricted to the section,
  and a contact sheet of the DXF (needs ezdxf + matplotlib, skipped otherwise) ;
- the tables between <!-- achats:<section> --> markers in notice/README.md, and the
  <!-- synthese --> and <!-- ports --> tables.

Every BOM line with something to buy belongs to exactly one section, or is split
between sections by purchase quantity (SECTION_OF). Bags of screws are counted in
the first section that needs them. The script fails if a line is not assigned.

Usage (after price_bom.py and make_laser_quote.py):
    .venv/bin/python scripts/make_notice.py
(plain python3 works too, but then the DXF contact sheets are kept as they are)
"""

from __future__ import annotations

import csv
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOM = ROOT / "bom" / "variantes" / "demi-fab" / "fab-diy-bom.csv"
NOTICE = ROOT / "notice"
LASER_LIST = ROOT / "cad" / "steel" / "devis" / "liste-decoupe.csv"
LASER_ZIP = ROOT / "cad" / "steel" / "devis" / "fab-diy-decoupe-laser.zip"
QUOTE_DOC = ROOT / "docs" / "devis-decoupe.md"
WHOLE = NOTICE / "0-commandes-completes"

SECTIONS = {
    "1-chariot": "Le chariot et l'axe Z",
    "1b-essai-au-banc": "Essai du chariot au banc (facultatif)",
    "2-portique": "Le portique (axe X)",
    "3-chassis": "Le châssis sur roulettes",
    "4-axe-y": "Le portique sur le châssis et l'axe Y",
    "5-boitier": "Le boîtier de commande",
    "6-cables": "Les câbles et les chaînes",
    "7-mise-en-route": "La mise en route et le martyr",
}
C, E, P, F, Y, B, K, M = SECTIONS  # short names for the table below

# BOM line (ref_mekanika, or the start of the designation when there is no ref)
# -> section, or {section: purchase quantity}.
SECTION_OF: dict[str, str | dict[str, float]] = {
    # --- acier découpé ---
    "M00360": C, "M00361": C, "M00358": C, "M00359": C, "Spindle plate": C,
    "M00354": C, "M00364": C,  # 2 pièces chacune : la 2e sert au portique
    "M00284": P, "M00285": P,
    "M00281": F, "Plaques de roulette": F,
    "M00283": Y, "M00282": Y, "M00278": Y,
    "M00279": B, "M00280": B,
    # --- impression 3D ---
    "M00716": C, "M01551": K,
    # --- profilés ---
    "M00055": C, "M00061": P, "M00058": F, "M00059": F, "M00930": F, "M00060": F,
    # --- moteurs et électronique ---
    "M00697": C, "M00699": {P: 1, Y: 2},
    "M00367": E, "M00931": E, "Alimentation 48 V": E, "M00712": E,
    # petit matériel du boîtier, avancé à l'essai au banc : sans lui l'essai ne peut pas se câbler
    "M00663": E, "M00851": E, "M00007": E, "M00107": E, "M00530": E, "M00865": E, "M00866": E, "M01070": E,
    "M00368": B, "M00010": B, "M00074": B, "M00515": B, "M00714": B,
    "M00790": B, "M00791": B, "M00748": B, "M00848": B, "M00853": B, "M00917": B,
    "Ventilateur actif": B, "Relais de puissance": B,
    # --- guidage et transmission ---
    "M00081": C, "M00518": C, "M00624": C,
    "M00704": {C: 1, P: 1}, "M00512": {C: 1, P: 1}, "M00511": {C: 1, P: 1, Y: 4},
    "M00621": {C: 2, Y: 4}, "M00622": P, "M00626": {P: 2, F: 4},
    "M00080": P, "M00519": P,
    "M00078": Y, "M00084": Y, "M00947": Y, "M00948": Y, "M00411": Y, "M01685": Y,
    "M01684": Y, "M00708": Y, "M00733": Y, "M01692": Y, "M01691": Y, "M01690": Y,
    "M00832": Y, "M00831": Y, "M00882": Y, "Jauge de raccord": Y,
    # --- capteurs et sécurité ---
    "M00591": C, "M01078": M,
    "M00406": B, "M00482": B, "Contacteur de puissance": B, "Bouton marche": B,
    # --- câblage et connectique ---
    "M00086": B, "M01237": B, "M00502": B, "M00984": B, "M00527": B,
    "M00536": B, "M00537": B, "M01077": B, "M00540": B, "M00542": B,
    "M00609": B, "M00726": B, "M00744": B, "M00852": B,
    "M01392": B, "M00918": B,
    "Prise de façade": B, "Rail DIN": B, "Câble d'arrêt d'urgence": B, "Presse-étoupes": B,
    "Petit matériel de câblage": B,
    "M01002": K, "M00659": K, "M00660": K, "M00661": K, "M00662": K,
    "M00691": K, "M00692": K, "M00693": K, "M00694": K, "M00919": K,
    "Rallonges de câble codeur": K, "Fiches XLR 4 mâles": K, "Fiches XLR 4 femelles": K,
    "Fiches XLR 3 mâles": K, "Rallonge secteur de la Makita": K,
    # --- gestion des câbles ---
    "M00391": K, "M00392": K, "M00383": K, "M00389": K, "M00390": K, "M00973": K,
    "M00956": K, "M00826": K, "M00827": K, "Gaine spiralée": K,
    # --- visserie : au premier usage ---
    "M00062": F, "M00063": {P: 2, F: 28}, "M00064": Y,
    "M00407": K, "M00408": K, "M00409": K, "M00410": K,
    "M00423": C, "M00424": P, "M01694": {C: 1, P: 1, F: 15},
    "M01697": B, "M00430": C, "M00939": Y, "M00432": P, "M00433": C,
    "M00435": B, "M00436": C, "M00437": C, "M01731": C, "M00439": C, "M00442": C,
    "M00444": Y, "M00445": P, "M01718": K, "M01704": C, "M00451": C, "M01748": P,
    "M00552": B, "M00553": B, "M00554": K,
    "M00555": {C: 14, P: 50, F: 46, B: 8},
    "M00556": {C: 10, P: 18, F: 176, Y: 24, K: 4},
    "M00561": Y, "M00560": Y, "M01693": B, "M01715": B, "M00566": Y, "M00568": Y,
    "M00613": Y, "M00627": Y, "M00629": C, "M00632": C, "M00630": C, "M00631": Y,
    "M01702": B, "M00745": Y, "M00746": B, "M00795": C, "M00796": C, "M00798": Y,
    "M00800": C, "M00837": B,
    "Roulettes à patin": F, "Vis M6×20 à tête fraisée": F,
    "Tiges filetées M6 et M8": {C: 1, Y: 1},
    # --- broche, martyr, divers ---
    "Support de broche": C, "M01533": B, "M00823": M,
    "Martyr : panneaux": M, "Inserts filetés": M,
    "Fixation du martyr : écrous": M, "Fixation du martyr : rondelles": M,
    "Fixation du martyr : vis à tête bombée": M,
}

# What the line is used for in its section, and where else the same bag is used.
USAGE: dict[str, str] = {
    "M00360": "plaque du chariot X : porte les 2 profilés de l'axe Z et, plus tard, les 4 patins de l'axe X",
    "M00359": "plaque du haut : moteur Z, palier fixe FK12, capteur Z+",
    "M00358": "plaque du bas : palier libre FF12",
    "M00361": "plaque mobile de l'axe Z ; 8 trous à tarauder M6",
    "Spindle plate": "plaque d'interface de la broche ; elle se visse sur la plaque Z, les trous du support de la Makita s'y percent à la main",
    "M00354": "2 pièces découpées ensemble : 1 ici (écrou de la vis Z), 1 pour le portique (écrou de la vis X)",
    "M00364": "2 pièces découpées ensemble : 1 ici (palier du bas), 1 pour le portique",
    "M00716": "gabarit de 60 × 60 × 3 mm, à imprimer",
    "M00055": "2 profilés 30×30 de 340 mm, un taraudage M6 à chaque bout",
    "M00697": "moteur Z et son driver CL57T (48 V au plus)",
    "M00081": "vis à billes de 350 mm, écrou monté ; ne jamais sortir l'écrou de la vis",
    "M00518": "accouplement 8 mm (moteur) / 10 mm (vis)",
    "M00624": "2 rails de 300 mm, 5 trous",
    "M00704": "2 en tout : 1 pour la vis Z (section 1), 1 pour la vis X (section 2)",
    "M00512": "2 en tout : 1 en haut de la vis Z (section 1), 1 pour la vis X (section 2)",
    "M00511": "6 en tout : 1 en bas de la vis Z (section 1), 1 pour la vis X (section 2), 4 pour les deux blocs pignon (section 4)",
    "M00621": "6 en tout : 2 pour l'axe Z (section 1), 4 sous le portique pour l'axe Y (section 4)",
    "M00591": "lot de capteurs : 1 ici (Z+), 5 autres en section 4 ; 4 de rechange",
    "Support de broche": "collier Ø65 de la Makita ; à commander en premier : ses cotes décident des perçages de la plaque de broche",
    "M00423": "4 ici ; sert aussi aux sections 2 et 6",
    "M00430": "4 ici (palier FF12 du bas)",
    "M00433": "4 ici (palier FK12), 4 en section 2 ; vendue seulement par 200",
    "M00436": "8 ici (patins de l'axe Z) ; ne pas prendre plus long : le taraudage des patins est peu profond",
    "M00437": "10 ici (rails Z) ; 2 sachets pour toute la machine (environ 130 vis)",
    "M00439": "4 ici (écrou de la vis Z), 4 en section 2",
    "M00442": "4 ici (moteur Z)",
    "M01718": "8 pour les supports de chaîne et les chemins de câbles",
    "M01704": "6 ici, plus 8 pour la plaque de broche ; 3 sachets pour toute la machine (châssis surtout)",
    "M00451": "4 ici ; le reste en sections 2 et 4",
    "M01748": "4 ici (cornières des flasques) ; le reste pour les crémaillères. Le guide en met 8 sur la plaque de broche : avec la Makita, elle se visse en M6×16",
    "M00555": "118 en tout ; répartition indicative : 14 au chariot (10 nécessaires), 50 au portique, 46 au châssis, 8 au boîtier",
    "M00556": "232 en tout ; répartition indicative : 10 au chariot (6 nécessaires), 18 au portique, 176 au châssis, 24 aux crémaillères, 4 aux câbles",
    "M00629": "8 ici ; le reste en sections 2 et 4",
    "M00632": "4 ici ; le reste en sections 2, 4 et 6 (3 lots : 20 écrous nécessaires)",
    "M00795": "4 ici (moteur Z), 4 en section 2 (palier libre de la vis X) ; 20 mm au lieu de 19",
    "M00796": "4 ici (palier FK12), 8 en section 2",
    "M00800": "2 entretoises de 90 mm : une douille de 40 et une de 50, enfilées sur une tige filetée M6 de 115 mm",
    "M00367": "la carte seule suffit pour l'essai",
    "M00931": "alimente la carte et les capteurs",
    "Alimentation 48 V": "alimente le driver CL57T du moteur Z, et lui seul",
    "M00712": "interface entre le capteur 24 V et l'entrée de la carte",
    "M00368": "code lié à la carte ; sans lui, 25 lignes de programme au plus",
    "M00699": "3 kits en tout : 1 pour l'axe X (section 2), 2 pour l'axe Y (section 4)",
    "M00626": "6 rails en tout : 2 pour le portique (section 2) ; 4 pour l'axe Y (section 3), dont 2 rangés pour l'agrandissement",
    "M00063": "30 en tout : 2 au portique, 26 au châssis, 2 de rechange",
    "M01694": "17 lots en tout : 8 rondelles sous les vis de la plaque de broche (section 1), 8 au portique (section 2), le reste au châssis et aux câbles",
    "M01731": "6 ici (logement d'écrou de la vis Z), 6 en section 2 (vis X). Le texte du guide dit M5×16 ; le modèle 3D et la nomenclature Mekanika disent M5×20",
    "M00281": "14 découpés : 8 montés, 6 rangés pour l'agrandissement",
    "Plaques de roulette": "6 découpées : 4 montées, 2 rangées pour l'agrandissement",
    "M00278": "servent d'abord de cale pour poser le portique, puis de supports de chaîne",
    "M00831": "2 crémaillères de 1 m d'origine Mekanika (devis S34566)",
    "M00832": "2 crémaillères de 500 mm, montées à la suite de celles de 1 m ; jauges de raccord après l'agrandissement",
    "M01002": "25 m de câble blindé pour chaîne porte-câbles ; en couper un bout pour l'essai au banc",
    "Fixation du martyr : écrous": "à joindre à la commande de profilés de la section 3, pour ne pas payer un second port",
    "Fixation du martyr : rondelles": "à joindre à la commande de visserie Motedis",
    "Fixation du martyr : vis à tête bombée": "35 vis du martyr : tête basse, à 5 mm sous la surface ; à joindre à la commande de visserie Motedis",
    "M00622": "les 4 patins à bride de l'axe X ; retirer leurs graisseurs",
    "M00080": "vis à billes d'origine Mekanika, 1500 mm, extrémités usinées pour FK12 et FF12",
    "M00519": "accouplement 14 mm à clavette (moteur) / 10 mm (vis) ; l'arbre du moteur est plus long que prévu : voir l'étape 2.9",
    "M00284": "les 2 flasques du portique ; aucun taraudage",
    "M00285": "plaque arrière du portique",
    "M00283": "les 2 plaques d'entraînement ; aucun taraudage",
    "M00282": "les 4 supports de capteurs de fin de course",
    "M00279": "fond du boîtier, tôle pliée", "M00280": "capot du boîtier, tôle pliée",
    "M01685": "pignon-poulie d'origine Mekanika, en acier trempé (devis S34566)",
    "M00733": "poulies moteur de 20 dents, livrées finies : alésage 14 mm et rainure de clavette",
    "Jauge de raccord": "sert à régler le raccord entre la crémaillère de 1 m et celle de 500 mm",
    "Roulettes à patin": "sachet de 4 roulettes FM-60",
    "Martyr : panneaux": "coupé à 1500 mm : le morceau de 1500 × 1220 fait le martyr, celui de 1000 × 1220 attend l'agrandissement",
    "Inserts filetés": "pour les brides de serrage",
    "M00630": "4 ici (tiges filetées des entretoises de 90 mm) ; le reste en sections 2 et 4",
    "Tiges filetées M6 et M8": "la tige M6 donne les 2 tiges de 115 mm des entretoises de 90 mm (section 1) ; la tige M8, les 6 goujons de 50 mm des butées (section 4)",
    "M00745": "6 butées à trou taraudé M8, chacune sur un goujon de 50 mm coupé dans la tige filetée M8",
    "M00746": "4 pieds sous le boîtier de commande : ils l'encadrent sur les 2 traverses basses avant ; 6 de rechange",
    "M00424": "8 pour les chemins de câbles (section 6) ; le reste pour reculer le moteur X si son arbre gêne l'accouplement (étape 2.9)",
    "M00482": "boîte à bouton complète, à visser sur un profilé ; 2 contacts NF",
    "M00391": "3 sachets de 1 m : 1,2 m pour la chaîne de X, le reste pour celle de Y",
    "M00392": "une paire d'embouts par chaîne",
    "M00919": "4 fiches mâles à souder sur les fils des 4 moteurs",
    "Fiches XLR 4 mâles": "bout des 4 câbles moteur, côté boîtier",
    "Fiches XLR 4 femelles": "bout des 4 câbles moteur, côté moteur",
    "Fiches XLR 3 mâles": "une par câble de capteur, côté boîtier",
    "Rallonges de câble codeur": "4 câbles de 4,7 m, qui remplacent ceux de 1,7 m des kits",
    "Rallonge secteur de la Makita": "de la prise du boîtier au chariot, par les deux chaînes",
    "Petit matériel de câblage": "fils internes, barrette de terre, fusible de 1 A : Mekanika livre le boîtier câblé, sa nomenclature ne les liste pas",
    "Vis M6×20 à tête fraisée": "2 par pied, à travers la plaque de roulette, dans les taraudages du bout du pied",
    "M00663": "pour essayer l'image Mekanika sans toucher au SSD du Pi",
    "M00851": "relie la carte PlanetCNC au Raspberry Pi",
    "M00007": "cordon secteur, à brancher sur une multiprise à interrupteur pendant l'essai",
    "M00107": "entrée secteur avec son fusible ; sert telle quelle à l'essai, puis se monte sur le boîtier",
    "M00530": "fusibles de l'embase secteur",
    "M00865": "pour répartir phase, neutre et terre vers les alimentations",
    "M00866": "idem, en 5 conducteurs",
    "M01070": "embouts à sertir sur les fils souples",
    "M01078": "vérifier qu'il fonctionne en 5 V",
}

# Files needed to order, per section.
STEEL = "cad/steel"
DOCS: dict[str, list[str]] = {
    C: [f"{STEEL}/fab/dxf/Fab_XL_X_Bearing_blocks_nuts_v10_t8mm_x1.dxf",
        f"{STEEL}/fab/dxf/Fab_XL_X_Motor_Z_v1_t8mm_x1.dxf",
        f"{STEEL}/fab/dxf/Fab_XL_X_Bearing_Z_v1_t8mm_x1.dxf",
        f"{STEEL}/fab/dxf/Fab_XL_Z_plate_v4_t8mm_x1.dxf",
        f"{STEEL}/fab/dxf/Spindle_plate_t8mm_x1.dxf",
        f"{STEEL}/fab/dxf/Nut_Offset_bracket_v2_t8mm_x2.dxf",
        f"{STEEL}/fab/dxf/Bearing_Support_Offset_Plate_v7_t3mm_x2.dxf",
        "cad/impression-3d/gabarit-de-montage-3mm_x1.stl",
        "cad/gabarits/FAB_Mounting_Gauge.dxf"],
    E: [],
    P: [f"{STEEL}/fab/dxf/Gantry_V2_v25_t10mm_x2.dxf",
        f"{STEEL}/diy/Gantry_back_plate_plus_t8mm_x1.dxf"],
    F: [f"{STEEL}/fab/dxf/Triangulation_v6_t8mm_x14.dxf",
        f"{STEEL}/diy/Plaque_roulette_t8mm_x6.dxf"],
    Y: [f"{STEEL}/fab/dxf/Rack_Pinion_drive_plate_04_v21_t8mm_x2.dxf",
        f"{STEEL}/fab/dxf/Limit_switches_support_02_v15_t8mm_x4.dxf",
        f"{STEEL}/fab/step/Cable_chain_support_02_v4_Component1_t3mm_x4.step",
        f"{STEEL}/diy/Cable_chain_support_deplie_t3mm_x4.dxf"],
    B: [f"{STEEL}/fab-cu/step/Fab_Control_Unit_Base_v50_Base_t1.5mm_x1.step",
        f"{STEEL}/fab-cu/step/Fab_Control_Unit_Cover_v14_Cover_t1.5mm_x1.step",
        "cad/pcb-fins-de-course/fab-fins-de-course-gerber.zip"],
    K: ["cad/impression-3d/clip-porte-cables-rainure-6_x18.stl"],
    M: [],
}
# Laser-cut lines : the file that goes with the line, shown in the purchase tables.
STEEL_FILE = {
    "M00360": "Fab_XL_X_Bearing_blocks_nuts_v10_t8mm_x1.dxf", "M00359": "Fab_XL_X_Motor_Z_v1_t8mm_x1.dxf",
    "M00358": "Fab_XL_X_Bearing_Z_v1_t8mm_x1.dxf", "M00361": "Fab_XL_Z_plate_v4_t8mm_x1.dxf",
    "Spindle plate": "Spindle_plate_t8mm_x1.dxf", "M00354": "Nut_Offset_bracket_v2_t8mm_x2.dxf",
    "M00364": "Bearing_Support_Offset_Plate_v7_t3mm_x2.dxf", "M00284": "Gantry_V2_v25_t10mm_x2.dxf",
    "M00285": "Gantry_back_plate_plus_t8mm_x1.dxf", "M00281": "Triangulation_v6_t8mm_x14.dxf",
    "Plaques de roulette": "Plaque_roulette_t8mm_x6.dxf",
    "M00283": "Rack_Pinion_drive_plate_04_v21_t8mm_x2.dxf",
    "M00282": "Limit_switches_support_02_v15_t8mm_x4.dxf",
    "M00278": "Cable_chain_support_02_v4_Component1_t3mm_x4.step",
    "M00279": "Fab_Control_Unit_Base_v50_Base_t1.5mm_x1.step",
    "M00280": "Fab_Control_Unit_Cover_v14_Cover_t1.5mm_x1.step",
}
# Not part of the laser order (alternative file, drawing, print).
NOT_LASER = ("Cable_chain_support_deplie", "FAB_Mounting_Gauge")

# Profile cut list of the demi-Fab (docs/demi-fab.md), per section.
PROFILES = [
    (C, "M00055", "30×30", 340, 2, "1 × M6, les deux bouts", "Supports de rail de l'axe Z (Z350)"),
    (P, "M00061", "60×60", 1530, 2, "4 × M6, les deux bouts", "Poutres du portique (axe X)"),
    (F, "M00058", "30×120", 1530, 2, "4 × M6, les deux bouts", "Longerons hauts de l'axe Y"),
    (F, "M00060", "60×60", 1410, 4, "aucun", "3 traverses de table, 1 traverse basse à la jonction"),
    (F, "M00059", "30×60", 1410, 6, "aucun", "2 longerons bas, 2 traverses basses (boîtier), 2 traverses de table"),
    (F, "M00930", "30×60", 600, 4, "2 × M6, les deux bouts", "Pieds avant et milieu"),
]

OUT_FIELDS = ["fournisseur", "article", "ref_mekanika", "designation_mekanika", "quantite_a_acheter",
              "total_ttc_eur", "prix", "lien", "a_quoi_ca_sert"]


def num(text: str) -> float:
    return float(text) if text else 0.0


def key_of(row: dict) -> str | None:
    if row["ref_mekanika"] in SECTION_OF:
        return row["ref_mekanika"]
    for k in SECTION_OF:
        if not row["ref_mekanika"] and row["designation"].startswith(k):
            return k
    return None


def fmt_qty(q: float) -> str:
    return f"{q:g}".replace(".", ",")


def euro(v: float) -> str:
    return f"{v:,.2f}".replace(",", " ").replace(".", ",") + " €"


def allocate() -> tuple[dict[str, list[dict]], list[dict], list[str]]:
    """Split the BOM into sections. Returns (rows per section, shipping rows, errors)."""
    with open(BOM, newline="") as fh:
        rows = list(csv.DictReader(fh))
    per: dict[str, list[dict]] = {s: [] for s in SECTIONS}
    ports, errors = [], []
    for r in rows:
        total, qty = num(r["total_ttc_eur"]), num(r["quantite_achat"])
        if r["categorie"] == "Frais de port":
            if total:
                ports.append(r)
            continue
        if not total:
            continue  # nothing to buy (owned, postponed, cut from another line)
        k = key_of(r)
        if k is None:
            errors.append(f"ligne sans section : {r['ref_mekanika']} {r['designation']}")
            continue
        target = SECTION_OF[k]
        shares = {target: qty} if isinstance(target, str) else target
        if abs(sum(shares.values()) - qty) > 1e-6:
            errors.append(f"{k} : répartition {sum(shares.values()):g} ≠ quantité achetée {qty:g}")
            continue
        for section, q in shares.items():
            per[section].append({
                "fournisseur": r["fournisseur"],
                "article": f"{r['produit']} : {STEEL_FILE[k]}" if k in STEEL_FILE else r["produit"],
                "ref_mekanika": r["ref_mekanika"], "designation_mekanika": r["designation"],
                "quantite_a_acheter": fmt_qty(q), "total_ttc_eur": f"{total * q / qty if qty else total:.2f}",
                "prix": "lu sur la fiche" if r["confiance"] == "vérifié" else "estimé",
                "lien": r["lien"],
                "a_quoi_ca_sert": USAGE.get(k) or f"nom dans la nomenclature Mekanika : {r['designation']}",
            })
    return per, ports, errors


def write_documents(section: str) -> list[str]:
    """Copy the order files of `section`; returns the names written."""
    folder = NOTICE / section / "documents"
    sheet = folder / "apercu-des-plaques.png"
    old_sheet = sheet.read_bytes() if sheet.exists() else None
    if folder.exists():
        shutil.rmtree(folder)
    files = [ROOT / f for f in DOCS[section]]
    profiles = [p for p in PROFILES if p[0] == section]
    if not files and not profiles:
        return []
    folder.mkdir(parents=True)
    for f in files:
        shutil.copy2(f, folder / f.name)
    names = [f.name for f in files]

    with open(LASER_LIST, newline="") as fh:
        reader = csv.DictReader(fh)
        laser = [r for r in reader if r["fichier"] in names]
        fields = reader.fieldnames or []
    if laser:
        with open(folder / "liste-decoupe.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            w.writerows(laser)
        names.append("liste-decoupe.csv")
    if profiles:
        with open(folder / "fiche-de-coupe-profiles.csv", "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["ref_mekanika", "section_mm", "longueur_mm", "quantite", "taraudage_en_bout", "role"])
            w.writerows(p[1:] for p in profiles)
        names.append("fiche-de-coupe-profiles.csv")

    dxf = [f for f in files if f.suffix == ".dxf" and not f.name.startswith(NOT_LASER)]
    if dxf:
        try:
            preview(dxf, sheet)
        except ImportError:  # keep the committed sheet rather than dropping it
            if old_sheet:
                sheet.write_bytes(old_sheet)
            print(f"  {section} : aperçu des DXF non régénéré (ezdxf et matplotlib absents)", file=sys.stderr)
        if sheet.exists():
            names.append(sheet.name)
    return names


def write_whole_orders() -> None:
    """Folder with what is needed to order the whole machine at once."""
    pdf = WHOLE / "pieces-acier.pdf"
    old_pdf = pdf.read_bytes() if pdf.exists() else None
    if WHOLE.exists():
        shutil.rmtree(WHOLE)
    WHOLE.mkdir(parents=True)
    shutil.copy2(LASER_ZIP, WHOLE / LASER_ZIP.name)
    shutil.copy2(LASER_LIST, WHOLE / LASER_LIST.name)
    try:  # une page par pièce ; sans les bibliothèques de dessin, on garde le PDF déjà là
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import make_parts_pdf
        make_parts_pdf.main()
    except ImportError:
        if old_pdf:
            pdf.write_bytes(old_pdf)
    # The message to the laser cutter is the quoted block of docs/devis-decoupe.md.
    quote = [line[2:] if line.startswith("> ") else "" for line in QUOTE_DOC.read_text().splitlines()
             if line.startswith(">")]
    if not quote:
        sys.exit(f"message de devis introuvable dans {QUOTE_DOC}")
    (WHOLE / "message-devis-decoupe.md").write_text("\n".join(quote).strip() + "\n")
    with open(WHOLE / "fiche-de-coupe-profiles.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["ref_mekanika", "section_mm", "longueur_mm", "quantite", "taraudage_en_bout", "role"])
        w.writerows(p[1:] for p in PROFILES)


def preview(files: list[Path], out: Path) -> None:
    import math

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import preview_dxf

    cols = min(4, len(files))
    rows = math.ceil(len(files) / cols)
    fig, axes = plt.subplots(rows, cols, figsize=(cols * 4, rows * 3.4), squeeze=False)
    for ax in axes.flat:
        ax.axis("off")
    for ax, f in zip(axes.flat, files):
        preview_dxf.draw(ax, f)
        ax.set_title(f.stem.replace("_", " "), fontsize=8)
    fig.savefig(out, dpi=110, facecolor="white", bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


def table(rows: list[dict]) -> str:
    """Markdown purchase table of a section, grouped by supplier."""
    by_supplier: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by_supplier[r["fournisseur"]].append(r)
    out = []
    order = sorted(by_supplier, key=lambda s: -sum(num(r["total_ttc_eur"]) for r in by_supplier[s]))
    for supplier in order:
        lines = by_supplier[supplier]
        subtotal = sum(num(r["total_ttc_eur"]) for r in lines)
        out += [f"**{supplier}** : {euro(subtotal)}", "",
                "| Article | Qté | Prix TTC | À quoi ça sert |", "|---|---:|---:|---|"]
        for r in lines:
            name = r["article"].replace("|", "/")
            if r["lien"]:
                name = f"[{name}]({r['lien']})"
            price = euro(num(r["total_ttc_eur"])) + ("" if r["prix"] == "lu sur la fiche" else " (estimé)")
            out.append(f"| {name} | {r['quantite_a_acheter']} | {price} | {r['a_quoi_ca_sert']} |")
        out.append("")
    total = sum(num(r["total_ttc_eur"]) for r in rows)
    out.append(f"**Total de la section, hors port : {euro(total)}**")
    return "\n".join(out)


def replace_block(text: str, name: str, body: str) -> str:
    pattern = re.compile(rf"(<!-- {re.escape(name)} -->\n)(?:.*?\n)?(<!-- /{re.escape(name)} -->)", re.S)
    if not pattern.search(text):
        print(f"  repère absent de notice/README.md : {name}", file=sys.stderr)
        return text
    return pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)


def main() -> None:
    shipped = {Path(f).name for files in DOCS.values() for f in files}
    missing = sorted(set(STEEL_FILE.values()) - shipped)
    if missing:
        sys.exit("fichiers de découpe absents des dossiers documents/ : " + ", ".join(missing))
    per, ports, errors = allocate()
    if errors:
        sys.exit("\n".join(errors))

    write_whole_orders()
    blocks = {}
    for section, rows in per.items():
        folder = NOTICE / section
        folder.mkdir(parents=True, exist_ok=True)
        with open(folder / "achats.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=OUT_FIELDS)
            w.writeheader()
            w.writerows(sorted(rows, key=lambda r: (r["fournisseur"], r["article"])))
        docs = write_documents(section)
        blocks[f"achats:{section}"] = table(rows)
        total = sum(num(r["total_ttc_eur"]) for r in rows)
        print(f"{section:18s} {len(rows):3d} lignes {total:9.2f} EUR  {len(docs)} documents")

    items = sum(num(r["total_ttc_eur"]) for rows in per.values() for r in rows)
    shipping = sum(num(r["total_ttc_eur"]) for r in ports)
    lines = ["| Section | Achats TTC, hors port |", "|---|---:|"]
    for section, rows in per.items():
        lines.append(f"| [{section.split('-')[0]}. {SECTIONS[section]}](#{anchor(section)}) | "
                     f"{euro(sum(num(r['total_ttc_eur']) for r in rows))} |")
    lines += [f"| Frais de port, toutes commandes | {euro(shipping)} |",
              f"| **Total de la demi-Fab** | **{euro(items + shipping)}** |"]
    blocks["synthese"] = "\n".join(lines)

    first: dict[str, str] = {}
    amount: dict[str, float] = defaultdict(float)
    for section, rows in per.items():
        for r in rows:
            first.setdefault(r["fournisseur"], section)
            amount[r["fournisseur"]] += num(r["total_ttc_eur"])
    lines = ["| Fournisseur | Port de la commande complète | | Première section concernée | Achats chez lui |",
             "|---|---:|---|---|---:|"]
    for r in sorted(ports, key=lambda r: -num(r["total_ttc_eur"])):
        s = r["fournisseur"]
        if s not in first:  # "Sorotec" pays the shipping of "Sorotec (Blue Line)"
            s = next((k for k in first if k.startswith(s + " (")), s)
        where = first.get(s, "")
        lines.append(f"| {r['fournisseur']} | {euro(num(r['total_ttc_eur']))} | "
                     f"{'lu' if r['confiance'] == 'vérifié' else 'estimé'} | "
                     f"{where.split('-')[0] if where else '—'} | {euro(amount.get(s, 0))} |")
    blocks["ports"] = "\n".join(lines)

    readme = NOTICE / "README.md"
    if readme.exists():
        text = readme.read_text()
        for name, body in blocks.items():
            text = replace_block(text, name, body)
        readme.write_text(text)
    print(f"Total : {items:.2f} + {shipping:.2f} de port = {items + shipping:.2f} EUR")

    with open(BOM, newline="") as fh:
        bom_total = sum(num(r["total_ttc_eur"]) for r in csv.DictReader(fh))
    if abs(bom_total - items - shipping) > 0.05:
        sys.exit(f"Écart avec la nomenclature : {bom_total:.2f} EUR")


def anchor(section: str) -> str:
    """GitHub anchor of the section heading '## N. Title'."""
    title = f"{section.split('-')[0]}. {SECTIONS[section]}".lower()
    return re.sub(r"[^\w\- ]", "", title).replace(" ", "-")


if __name__ == "__main__":
    main()
