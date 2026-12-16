"""Delta « Reponse AO TOTAL / RPG — Audit orga » v3 (v2 + chapitres « Pourquoi OCTO » et « Nos convictions », agenda au format du template) : MEME nom et MEME structure (30 slides, sept chapitres) que le PPT importe
(docs/Livrables 1/Imports), reconstruits sur le template OCTO (charte OCTO : navy encre, cyan en aplat, jamais en texte), conviction retravaillee.

    py deck_delta/deck.py delta_AO_TOTAL_v2 --sortie "<chemin>.pptx" --sans-rendu      (depuis docs/cadrage-ppt/)

Contenu repris du PPT importe ; sa charte (palette, surlignages vert/orange, texte noir Arial) n'est PAS reprise.
Les « [à compléter] » du squelette importe sont conserves tels quels. Rendu a regarder avant de dire « fait ».
"""
import os

import deck_base
import deck_draw
import rpg_dessin as R
from pptx import Presentation
from pptx.dml.color import RGBColor  # noqa: F401
from pptx.enum.shapes import MSO_SHAPE
from pptx.opc.packuri import PackURI
from rpg_dessin import BLANC, CYAN, GRIS1, GRIS2, GRIS3, MUTED, NAVY, X0, X1, Y0, Y1, W
from rpg_dessin import MUTED, bandeau, carte, disque, forme, goutte, larg, lignes, onglet, pilule, pointille, tableau, tag, tb, trait

TEMPLATE = os.path.join(deck_base.RACINE, "docs", "cadrage-ppt", "template-octo.pptx")
BASE = TEMPLATE
NOTE = "Deck neuf RPG (audit organisationnel Data) depuis le template OCTO ; rendu à regarder, non validé"
_ids = [s.slide_id for s in Presentation(TEMPLATE).slides]
ID_COUV, ID_CH_A, ID_CH_B = f"id:{_ids[0]}", f"id:{_ids[2]}", f"id:{_ids[4]}"
ID_FIN = f"id:{_ids[8]}"
OPS = [{"slide": f"id:{i}", "op": "supprimer"} for k, i in enumerate(_ids) if k not in (0, 2, 4, 8)]

IMG = os.path.join(deck_base.RACINE, "docs", "cadrage-ppt", "_img")
PHOTOS = {"Contexte": "chap_riverdelta_5_900x900.jpg", "Pourquoi": "chap_wheatfield_0_900x900.jpg", "Convictions": "chap_mountains_900x900.jpg",
          "Globale": "chap_canyon_900x900.jpg", "Détaillée": "chap_forest_900x939.jpg", "Équipe": "chap_dunes_0_900x900.jpg",
          "Pricing": "chap_ocean_0_900x900.jpg", "Références": "chap_sunset_1_900x900.jpg", "Annexes": "chap_canyon_0_900x900.jpg"}
CHAPITRES = [("Contexte", "Contexte et demande"), ("Pourquoi", "Pourquoi OCTO"), ("Convictions", "Nos convictions"),
             ("Globale", "Démarche globale"), ("Détaillée", "Démarche détaillée"), ("Équipe", "Équipe pressentie"),
             ("Pricing", "Pricing"), ("Références", "Nos références"), ("Annexes", "Annexes")]
_n = [100]


def _renommer(s):
    _n[0] += 1
    s.part.partname = PackURI(f"/ppt/slides/slide{_n[0]}.xml")


class Ctx:
    def __init__(self, prs):
        self.prs = prs
        self.ordre = []

    def nouvelle(self, titre):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[5])
        _renommer(s)
        s.shapes.title.text_frame.text = R.typo(titre)
        if len(lignes(titre, 18, True, 8.7)) > 2:
            R.WARN.append(f"titre sur >2 lignes : {titre}")
        self.ordre.append(s)
        return s


# ---------------------------------------------------------------- briques ------------------------------------------------------------------
def rangees_numerotees(s, items, y=Y0, h=None, x=X0, w=W, col1=3.4, accent=None, size_q=11, size_r=9.5, entetes=None):
    """Rangees : goutte numerotee + enonce en gras + precision ; filets pointilles. items = [(enonce, precision)]."""
    n = len(items)
    hh = h or (Y1 - y) / n
    for i, (q, r) in enumerate(items):
        yy = y + i * hh
        d = 0.46
        goutte(s, x, yy + (hh - d) / 2, d, str(i + 1), fill=CYAN if accent == i else NAVY, couleur=NAVY if accent == i else BLANC)
        tb(s, x + 0.7, yy, col1, [q], size=size_q, gras=True, h=hh, ancre="m")
        tb(s, x + 0.7 + col1 + 0.2, yy, w - 0.7 - col1 - 0.2, r if isinstance(r, list) else [r], size=size_r, h=hh, ancre="m", couleur=MUTED)
        if i < n - 1:
            pointille(s, x, yy + hh, x + w, yy + hh)


def colonnes_cartes(s, entetes, blocs, y=Y0, h=Y1 - Y0, x=X0, w=W, gap=0.15, accent=None, size=9, titres_blocs=None):
    """N colonnes : carte blanche a onglet navy ; chaque colonne = liste de (rubrique, texte). La rubrique est en gras."""
    n = len(entetes)
    cw = (w - gap * (n - 1)) / n
    for i, (e, rub) in enumerate(zip(entetes, blocs)):
        cx = x + i * (cw + gap)
        carte(s, cx, y, cw, h, fill=BLANC, kind=MSO_SHAPE.ROUND_2_SAME_RECTANGLE, r=0.12)
        s.shapes[-1].adjustments[0] = 0.12 / min(cw, h)
        hd = 0.55
        onglet(s, cx, y, cw, hd, e, fill=CYAN if accent == i else NAVY, couleur=NAVY if accent == i else BLANC, size=10)
        paras = []
        for k, (r, t) in enumerate(rub):
            paras.append({"t": r, "gras": True, "size": size + 0.5, "apres": 1})
            paras.append({"t": t, "size": size, "apres": 6, "couleur": NAVY})
        tb(s, cx + 0.12, y + hd + 0.1, cw - 0.24, paras, size=size, h=h - hd - 0.15)




# ---------------------------------------------------------------- couverture, intercalaires --------------------------------------------------
def couverture(ctx, sl):
    ph = {p.placeholder_format.idx: p for p in sl.placeholders}
    deck_draw.set_run(ph[0], "Audit organisationnel des équipes Data")
    deck_draw.set_run(ph[1], "RUN sécurisé, RUN / BUILD clarifiés")
    deck_draw.set_run(ph[2], "12.2026")
    deck_draw.set_run(ph[3], "Soutenance")
    ctx.ordre.append(sl)


def photo(sl, fichier):
    """Remplace l'image du cadre goutte natif (geometrie du cadre inchangee) par une photo recadree au carre."""
    import io

    from PIL import Image
    from pptx.oxml.ns import qn
    im = Image.open(fichier).convert("RGB")
    w, h = im.size
    m = min(w, h)
    im = im.crop(((w - m) // 2, (h - m) // 2, (w - m) // 2 + m, (h - m) // 2 + m))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=90)
    b.seek(0)
    pic = [s for s in sl.shapes if s.shape_type == 13][0]
    blip = pic._element.xpath(".//a:blip")[0]
    ancien = blip.get(qn("r:embed"))
    _, rid = sl.part.get_or_add_image_part(b)
    blip.set(qn("r:embed"), rid)
    for sr in pic._element.xpath(".//a:srcRect"):
        for k in list(sr.attrib):
            del sr.attrib[k]
    if ancien != rid:
        sl.part.drop_rel(ancien)


def intercalaire(ctx, modele, cle, nom, num, copie=True):
    if copie:
        sl = ctx.copy(modele)
    else:
        sl = modele
    ph = {p.placeholder_format.idx: p for p in sl.placeholders}
    deck_draw.set_run(ph[0], nom)
    deck_draw.set_run(ph[1], num)
    photo(sl, os.path.join(IMG, PHOTOS[cle]))
    ctx.ordre.append(sl)




# ---------------------------------------------------------------- briques propres a ce deck -----------------------------------------------------
PH = "[à compléter"


def lead(s, texte):
    tb(s, X0, Y0 - 0.05, W, [{"t": texte, "size": 11, "gras": True}], h=0.35)


def carte_onglet(s, x, y, w, h, titre, paras, size=9, accent=False, hd=0.45):
    carte(s, x, y, w, h, fill=BLANC, kind=MSO_SHAPE.ROUND_2_SAME_RECTANGLE, r=0.12)
    s.shapes[-1].adjustments[0] = 0.12 / min(w, h)
    onglet(s, x, y, w, hd, titre, fill=CYAN if accent else NAVY, couleur=NAVY if accent else BLANC, size=10)
    tb(s, x + 0.12, y + hd + 0.08, w - 0.24, paras, size=size, h=h - hd - 0.12)


def puces(lst):
    return [{"t": t, "puce": True} for t in lst]


# ---------------------------------------------------------------- ouverture --------------------------------------------------------------------
def agenda(ctx):
    """Format de l'agenda du PPT importe : layout natif « Table des matieres » (pastilles numerotees, deux colonnes)."""
    lay = [x for x in ctx.prs.slide_layouts if x.name.startswith("97 - Table des mati")][0]
    s = ctx.prs.slides.add_slide(lay)
    _renommer(s)
    ph = {p.placeholder_format.idx: p for p in s.placeholders}
    ph[0].text_frame.text = "Agenda"
    for k, (_, nom) in enumerate(CHAPITRES):
        ph[k + 1].text_frame.text = R.typo(nom)
    ctx.ordre.append(s)


def reponse_une_page(ctx):
    s = ctx.nouvelle("Notre réponse en une page")
    lead(s, "Séparer RUN et BUILD n'est pas un point de départ : c'est la conséquence d'une responsabilité de service.")
    msgs = [("Sécuriser le RUN", "Services critiques, capacité et responsabilités rendus visibles : le RUN reste protégé pendant Kraken, avec des back-ups et un responsable par service critique."),
            ("Une démarche éprouvée", "Faits, perceptions et recommandations distingués ; deux à trois scénarios MIRA / BRAVE comparés sur une grille explicite, sans présélection."),
            ("Un engagement ferme", "Un forfait ferme sur cinq phases et onze livrables, neuf semaines de mi-décembre 2026 à mi-février 2027, une équipe resserrée.")]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    y = Y0 + 0.5
    for i, (t, d) in enumerate(msgs):
        cx = X0 + i * (cw + gap)
        carte(s, cx, y, cw, 2.7, fill=NAVY if i == 1 else BLANC, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        coul = BLANC if i == 1 else NAVY
        goutte(s, cx + 0.25, y + 0.25, 0.55, str(i + 1), fill=CYAN, couleur=NAVY, size=13)
        tb(s, cx + 0.25, y + 1.0, cw - 0.5, [{"t": t, "gras": True, "size": 13, "apres": 6}, {"t": d, "size": 10}], size=10, couleur=coul, h=1.6)


# ---------------------------------------------------------------- 01 contexte ----------------------------------------------------------------------
def ctx_enjeux(ctx):
    """Format de la slide 3 du PPT Covea (VSCode8) : surtitre, chapo, carte Contexte / Demande a deux rangees, panneau « reponse en trois temps »,
    bandeau d'engagement. Forme seule reprise, charte OCTO (navy, cyan en aplat) et contenu RPG."""
    s = ctx.nouvelle("Kraken arrive : le RUN Data doit être protégé avant qu'il ne capte les équipes")
    tb(s, X0, 0.1, W, [{"t": "CONTEXTE ET DEMANDE · VOTRE DEMANDE, NOTRE RÉPONSE"}], size=7, couleur=MUTED, h=0.2)
    tb(s, X0, Y0 - 0.1, W, [{"t": "Notre compréhension de votre contexte et de votre demande, et la réponse que nous vous proposons.", "size": 10.5, "gras": True}], h=0.3)
    y0, h = Y0 + 0.28, 2.8
    wl = 5.85
    carte(s, X0, y0, wl, h, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.1
    s.shapes[-1].adjustments[1] = 0
    rh = h / 2
    trait(s, X0 + 0.15, y0 + rh, X0 + wl - 0.15, y0 + rh)
    trait(s, X0 + 1.4, y0 + 0.2, X0 + 1.4, y0 + h - 0.2)
    lignes_ = [
        ("i", "Contexte", [
            {"runs": [("Programme Kraken lancé en septembre 2026 : ", {"gras": True}), ("il cible les équipes MIRA et délègue la production à BRAVE.", {})], "puce": True},
            {"runs": [("RUN et BUILD dans les mêmes équipes", {"gras": True}), (", ressources partagées, responsabilités croisées France / Belgique, internes et externes.", {})], "puce": True},
            {"runs": [("Capacité RUN difficile à mesurer", {"gras": True}), (", dépendances à des personnes clés et à des fournisseurs.", {})], "puce": True}]),
        ("?", "Demande", [
            {"runs": [("Sécuriser le RUN, clarifier la frontière RUN / BUILD, organiser la cible", {"gras": True}), (" avant que Kraken ne capte les équipes.", {})], "puce": True},
            {"runs": [("Deux à trois scénarios", {"gras": True}), (" comparés sur une grille explicite, et une trajectoire de transformation.", {})], "puce": True},
            {"runs": [("Onze livrables", {"gras": True}), (" rattachés à cinq phases, pour un forfait ferme.", {})], "puce": True}]),
    ]
    for k, (glyphe, nom, paras) in enumerate(lignes_):
        yy = y0 + k * rh
        disque(s, X0 + 0.45, yy + 0.3, 0.5, glyphe, fill=NAVY, couleur=BLANC, size=13)
        tb(s, X0 + 0.1, yy + 0.88, 1.2, [{"t": nom, "gras": True}], size=10, align="c", h=0.3)
        tb(s, X0 + 1.55, yy + 0.08, wl - 1.75, paras, size=8.5, h=rh - 0.16, ancre="m", apres=4)
    forme(s, MSO_SHAPE.CHEVRON, X0 + wl + 0.08, y0 + h / 2 - 0.14, 0.14, 0.28, fill=CYAN, ligne=None)
    xr = X0 + wl + 0.3
    wr = X1 - xr
    carte(s, xr, y0, wr, h, fill=NAVY, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.1
    s.shapes[-1].adjustments[1] = 0
    tb(s, xr + 0.15, y0 + 0.1, wr - 0.3, [{"t": "NOTRE RÉPONSE EN TROIS TEMPS", "gras": True}], size=7.5, couleur=BLANC, h=0.25)
    temps = [("Ph. 1-2", "Un constat partagé", "services, capacité et responsabilités de l'existant"),
             ("Ph. 3-4", "Des risques priorisés et des scénarios comparés", "sur des critères explicites"),
             ("Ph. 5", "Une trajectoire de transformation", "actions immédiates, de consolidation, structurantes")]
    for k, (d, a, b) in enumerate(temps):
        yy = y0 + 0.42 + k * 0.66
        disque(s, xr + 0.15, yy, 0.42, d, fill=CYAN, couleur=NAVY, size=6.5)
        if k < 2:
            trait(s, xr + 0.36, yy + 0.42, xr + 0.36, yy + 0.66, couleur=BLANC)
        tb(s, xr + 0.68, yy - 0.04, wr - 0.78, [{"t": a, "gras": True, "size": 8.5, "apres": 1}, {"t": b, "size": 7.5}], size=8, couleur=BLANC, h=0.62)
    tb(s, xr + 0.15, y0 + h - 0.42, wr - 0.3, [{"t": "Nous préparons chaque décision ; RPG arbitre.", "gras": True}], size=8.5, couleur=BLANC, h=0.36, ancre="m")
    yb = y0 + h + 0.12
    carte(s, X0, yb, W, 0.5, fill=NAVY, ligne=None, r=0.1)
    tb(s, X0 + 0.2, yb, 1.5, [{"t": "NOTRE ENGAGEMENT", "gras": True}], size=8, couleur=BLANC, h=0.5, ancre="m")
    engs = ["Protéger le RUN pendant Kraken", "Comparer de vrais scénarios, sans présélection", "Distinguer faits, perceptions et recommandations"]
    cw = (W - 1.85) / 3
    for k, e in enumerate(engs):
        cx = X0 + 1.75 + k * cw
        disque(s, cx, yb + 0.19, 0.12, "", fill=CYAN)
        tb(s, cx + 0.2, yb, cw - 0.25, [e], size=8, couleur=BLANC, h=0.5, ancre="m")
    tb(s, X0, yb + 0.55, W, [{"t": "Calendrier à confirmer : démarrage mi-décembre 2026 selon le cahier des charges."}], size=7, couleur=MUTED, h=0.2)


def ctx_objectifs(ctx):
    s = ctx.nouvelle("Trois objectifs : sécuriser le RUN, clarifier la frontière, organiser la cible")
    lead(s, "[à compléter : ce que RPG aura gagné à la fin de la mission]")
    objs = [("Sécuriser le RUN", "Couverture, incidents, continuité, back-ups, pilotage fournisseurs."),
            ("Clarifier RUN / BUILD", "Définitions communes, zones de frontière, hypercare, transfert au RUN."),
            ("Organiser la cible", "Équipes MIRA, production déléguée à BRAVE, capacité RUN sanctuarisée.")]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    y = Y0 + 0.5
    for i, (t, d) in enumerate(objs):
        cx = X0 + i * (cw + gap)
        carte(s, cx, y, cw, 2.3, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        goutte(s, cx + 0.25, y + 0.25, 0.55, str(i + 1), fill=CYAN if i == 0 else NAVY, couleur=NAVY if i == 0 else BLANC, size=13)
        tb(s, cx + 0.25, y + 1.0, cw - 0.5, [{"t": t, "gras": True, "size": 12, "apres": 5}, {"t": d, "size": 10, "apres": 8}, {"t": "[à compléter]", "size": 10}], size=10, h=1.6)


# ---------------------------------------------------------------- 02 demarche ----------------------------------------------------------------------
def dem_quatre_phases(ctx):
    s = ctx.nouvelle("Notre proposition de démarche : une étude flash réalisée en quatre phases")
    cols = [
        ("Lancement", [{"t": "Kick-off", "gras": True, "apres": 3}] + puces([
            "S'accorder sur les objectifs et enjeux de la mission pour RPG", "Fixer le planning d'intervention, les rendez-vous et la liste détaillée des intervenants côté RPG",
            "Planifier la logistique et l'accès à la documentation disponible et au code"])),
        ("Analyse de l'existant", [{"t": "Comprendre l'écosystème", "gras": True, "apres": 3}] + puces([
            "Analyse documentaire : dossier d'architecture, technologies, versioning", "Ateliers (cf. « Ateliers proposés »)",
            "Compréhension des difficultés rencontrées, des ambitions du métier et des demandes d'évolution réalisées"])),
        ("Définition de la cible", [{"t": "Ateliers d'échanges sur la cible commune des deux équipes", "gras": True, "apres": 3}, {"t": "Sujets couverts :", "apres": 2}] + puces([
            "Gouvernance", "Processus build", "Pratiques de développement", "Gestion et transfert des connaissances", "Pratiques agentiques",
            "Estimations, priorisation", "Fiabilisation de la roadmap"])),
        ("Restitution et recommandations", [{"t": "Pré-restitution", "gras": True, "apres": 2}] + puces([
            "Éléments mis en évidence", "Préconisations sur les constats techniques, au regard de l'état de l'art", "Prise en compte des remarques et questions"]) +
            [{"t": "Réunion de restitution", "gras": True, "apres": 2}] + puces(["Présentation des livrables et des conclusions", "Proposition de recommandations", "Livraison finale"])),
    ]
    gap = 0.12
    cw = (W - 3 * gap) / 4
    for i, (t, p) in enumerate(cols):
        carte_onglet(s, X0 + i * (cw + gap), Y0 - 0.05, cw, 3.7, t, p, size=8, accent=(i == 2))


def dem_ateliers(ctx):
    s = ctx.nouvelle("Ateliers proposés")
    tb(s, X0, Y0 - 0.1, W, [{"t": "Participants à ajuster lors du kick-off : RPG désigne les bons interlocuteurs pour chaque sujet. Les boucles retour avec les parties prenantes ne sont pas incluses.", "size": 8.5}], h=0.35, couleur=MUTED)
    rows = [
        ["1", "1 h", "Pré-kickoff : alignement sur les attendus et le contenu à présenter au kickoff", "Responsables de la mission"],
        ["2", "1 h", "Interviews des interlocuteurs RPG : retour sur le fonctionnement des équipes", "Delivery leads"],
        ["2", "3 h", "Produit et fonctionnalités (à réaliser en premier) : description fonctionnelle et métier, démonstration, volumétrie, flux et interactions avec le SI ; exigences fonctionnelles, SLA, performance, disponibilité, sécurité, KPI", "Responsables métier, PO, chef de projet"],
        ["2", "3 h", "Architecture et flux : architecture applicative, flux et mécanismes d'aiguillage, dépendances et adhérences, données et interfaces", "Architectes, tech lead"],
        ["2", "3 h", "Build : CI/CD, tests, qualité, contraintes techniques, GenAI et agentique (actuelle ou à venir), packaging, versioning, documentation et gestion de la connaissance", "Tech lead, développeurs, PO, testeurs"],
        ["2", "2 h", "Code : organisation, composants et dépendances, pratiques de développement et GenAI, documentation, partage de connaissance, exemples de code produit avec GenAI / agentique", "Développeurs"],
        ["2", "2 h", "Pilotage et gouvernance : équipes et responsabilités, processus de conception et de réalisation, évolutions, dépendances entre équipes, prestataires, gestion de la connaissance", "Chefs de projet, PO, tech lead"],
        ["2", "2 h", "Run : supervision, incidents, capacity planning, haute disponibilité / PRA, people, skills, incidentologie, support", "Exploitation, CP, PO"],
        ["2 max", "2 h max", "Ateliers complémentaires si nécessaire", "À définir"],
        ["3", "2 h", "Propositions de cible et recommandation, que OCTO apporte à challenger : 1. processus et organisation, 2. agentique, 3. synthèse globale", "Tous les participants aux ateliers précédents"],
        ["1", "2 h", "Restitution finale : conclusions, cible, trajectoire, recommandations, risques et décisions à prendre", "Parties prenantes et décideurs"],
    ]
    tableau(s, X0, Y0 + 0.25, [0.6, 0.65, 5.2, 2.08], ["Nombre", "Durée", "Sujet", "Participants"], rows, size=7, entete_size=8, mini=0.26, gras_col0=False, h_max=3.8, pad_v=0.03)


def dem_cinq_phases(ctx):
    s = ctx.nouvelle("Cinq phases, du cadrage à la trajectoire de transformation")
    lead(s, "[à compléter : le principe directeur de la démarche]")
    ph = [("1. Cadrage", "Périmètre, interlocuteurs, données, planning. Dossier de cadrage validé."),
          ("2. Diagnostic", "Organisation, services, processus RUN / BUILD, capacités, pilotage."),
          ("3. Risques", "Cartographie des risques organisationnels et opérationnels."),
          ("4. Scénarios cibles", "2 à 3 scénarios comparés sur une grille explicite, recommandation."),
          ("5. Trajectoire", "Actions immédiates, de consolidation, structurantes.")]
    gap = 0.1
    cw = (W - 4 * gap) / 5
    for i, (t, d) in enumerate(ph):
        cx = X0 + i * (cw + gap)
        pilule(s, cx, Y0 + 0.5, cw, 0.5, t, fill=CYAN if i == 3 else NAVY, couleur=NAVY if i == 3 else BLANC, size=10, ligne=None)
        carte(s, cx, Y0 + 1.1, cw, 2.2)
        tb(s, cx + 0.1, Y0 + 1.2, cw - 0.2, [{"t": d, "apres": 8}, {"t": "[à compléter] activités, ateliers, durée"}], size=9, h=2.0)


def dem_methode(ctx):
    s = ctx.nouvelle("Des faits, des perceptions et des recommandations, jamais confondus")
    lead(s, "[à compléter : la valeur de notre méthode pour RPG]")
    cols = [("Collecter", ["Analyse documentaire", "Données capacitaires et financières", "Entretiens individuels et collectifs", "Observation des pratiques"]),
            ("Analyser", ["Échantillon d'incidents, problèmes, changements, projets", "Cartographie des flux de responsabilité", "Comparaison aux pratiques du marché"]),
            ("Co-construire", ["Ateliers France / Belgique", "Co-construction des scénarios", "Restitutions intermédiaire et finale"])]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    for i, (t, p) in enumerate(cols):
        carte_onglet(s, X0 + i * (cw + gap), Y0 + 0.45, cw, 2.35, t, puces(p), size=9.5, accent=(i == 1))
    bandeau(s, Y0 + 0.45 + 2.35 + 0.15, "[à compléter] Nos accélérateurs OCTO : grilles d'entretien, modèle de matrice RUN / BUILD, outillage d'analyse capacitaire", size=9.5, h=0.5)


def dem_grille(ctx):
    s = ctx.nouvelle("Deux à trois scénarios cibles, comparés sur une grille explicite")
    lead(s, "Tous séparent RUN et BUILD et visent les équipes MIRA et la production chez BRAVE.")
    crit = ["Responsabilités RUN, BUILD, transverses", "Modèle d'équipes (FR / BE, interne / externe)", "Transfert BUILD vers RUN", "Capacité et estimation des coûts",
            "Risques et conditions de réussite", "Compatibilité avec Kraken"]
    tableau(s, X0, Y0 + 0.45, [2.9, 1.877, 1.877, 1.876], ["Critère", "Scénario A", "Scénario B", "Scénario C"], [[c, PH + "]", PH + "]", PH + "]"] for c in crit], size=9, mini=0.4)


def pq_octo(ctx):
    s = ctx.nouvelle("Quatre raisons de confier cet audit à OCTO")
    items = [
        ("Des preuves, pas seulement des opinions", "Mesures, documents, cas observés et validation collective : une triangulation des preuves plutôt que des entretiens seuls."),
        ("Le RUN et le BUILD Data vus ensemble", "Une équipe resserrée qui connaît l'exploitation comme la construction, pour traiter la frontière plutôt que la déplacer."),
        ("De vrais choix, sans scénario décidé à l'avance", "Deux à trois scénarios réellement différenciés, compatibles MIRA / BRAVE, comparés sur des critères posés avec vous."),
        ("Une approche produit, des coachs augmentés par l'IA", "Des services Data portés de bout en bout, avec une assistance IA proportionnée à une mission d'audit."),
    ]
    rangees_numerotees(s, items, y=Y0, h=0.82, col1=3.3, size_q=11, size_r=9.5, accent=0)
    bandeau(s, Y0 + 4 * 0.82 + 0.1, "Les preuves d'exécution figurent dans les chapitres « Nos références » et « Équipe pressentie ».", size=9, h=0.38)


# ---------------------------------------------------------------- conviction (retravaillee) ------------------------------------------------------
def conv_risques(ctx):
    s = ctx.nouvelle("Sans backlogs distingués, trois risques menacent le RUN")
    risques = [("Éclatement des responsabilités", "Personne ne porte le service de bout en bout."),
               ("Difficulté à prioriser", "RUN, dette technique et BUILD se disputent le même backlog."),
               ("Capacité à faire non sécurisée", "La bande passante réelle des équipes n'est ni mesurée ni protégée.")]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    y, h = Y0 + 0.25, 1.9
    for i, (t, d) in enumerate(risques):
        cx = X0 + i * (cw + gap)
        carte(s, cx, y, cw, h, fill=NAVY if i == 0 else BLANC, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        goutte(s, cx + 0.2, y + 0.2, 0.42, str(i + 1), fill=CYAN, couleur=NAVY, size=11)
        tb(s, cx + 0.2, y + 0.8, cw - 0.4, [{"t": t, "gras": True, "size": 11, "apres": 4}, {"t": d, "size": 10}], size=10, couleur=BLANC if i == 0 else NAVY, h=h - 0.9)
    bandeau(s, y + h + 0.25, "Principe retenu : les backlogs RUN, dette technique et BUILD sont distingués. C'est la condition pour que les six autres convictions tiennent.", accent=True, size=10, h=0.5)


def conv_orga(ctx):
    s = ctx.nouvelle("Nos convictions d'organisation et de gouvernance : sept principes pour protéger la continuité de service")
    items = [
        ("La continuité de service est primordiale", "Back-up organisé sur les activités RUN et sur les compétences critiques ; sécurité de service."),
        ("Transparence et visibilité sur le RUN comme sur le BUILD", "Les priorités sont prises en responsabilité ; les backlogs RUN, dette technique et BUILD sont distingués."),
        ("Le RUN est sanctuarisé", "La sécurité du RUN prime en situation de conflit opérationnel ; la capacité RUN est visible, mesurée et protégée."),
        ("Gouvernance et responsabilités claires", "Un responsable identifié par service critique ; responsabilités explicites France et Belgique ; rien n'est intégralement délégué aux fournisseurs."),
        ("La mesure avant tout", "KPI de delivery restitués à la gouvernance ; satisfaction des utilisateurs (NPS, questionnaire) ; indicateurs de fiabilité, pas seulement de volume."),
        ("Le SDD (Spec-Driven Development) comme cible", "La spécification pilote la réalisation, par des développeurs ou une solution agentic ; mise en production sous critères d'acceptation du RUN."),
        ("Une gouvernance efficace et simple", "Décisions éclairées par la mesure et les faits (KPI et roadmap) ; organisation cible compatible avec les contraintes budgétaires et capacitaires."),
    ]
    rangees_numerotees(s, items, y=Y0 - 0.1, h=0.55, col1=3.0, size_q=10, size_r=9, accent=4)


def conv_tech(ctx):
    s = ctx.nouvelle("Nos convictions TECH : réduire le RUN à la source et organiser la dette dans le temps")
    items = [
        ("Automatiser le RUN récurrent", "Les tâches répétitives (contrôles, relances, reprises) sont outillées plutôt que portées par des personnes ; la capacité libérée revient à la fiabilité."),
        ("Fiabiliser le BUILD réduit le RUN", "Tests automatisés côté BUILD et côté RUN : moins d'incidents transférés, acceptation par le RUN rejouable à chaque mise en production."),
        ("Une stratégie de désendettement, de décommissionnement et d'obsolescence, ouverte à l'innovation", "Séquencée en trois horizons, court, moyen et long terme (slide suivante)."),
    ]
    rangees_numerotees(s, items, y=Y0, col1=3.4, size_q=11, size_r=9.5, accent=2)


def conv_horizons(ctx):
    s = ctx.nouvelle("Désendettement, décommissionnement et innovation se séquencent en trois horizons")
    cols = [("Court terme", "Désendettement", "Traiter la dette technique qui alimente le RUN."),
            ("Moyen terme", "Décommissionnement et obsolescence", "Retirer ce qui n'a plus de valeur, renouveler ce qui vieillit."),
            ("Long terme", "Innovation", "Réinvestir la capacité libérée dans de nouveaux usages.")]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    h = 1.5
    for i, (hz, t, d) in enumerate(cols):
        cx = X0 + i * (cw + gap)
        pilule(s, cx, Y0 + 0.1, cw, 0.45, hz, fill=NAVY, couleur=BLANC, size=11, ligne=None)
        carte(s, cx, Y0 + 0.7, cw, h)
        tb(s, cx + 0.2, Y0 + 0.85, cw - 0.4, [{"t": t, "gras": True, "size": 12, "apres": 6}, {"t": d, "size": 10}], size=10, h=h - 0.3)
    bandeau(s, Y0 + 0.7 + h + 0.3, "Chaque horizon libère la capacité nécessaire au suivant : le désendettement finance le décommissionnement, qui finance l'innovation.", size=9.5, h=0.4)


# ---------------------------------------------------------------- 03 phases, planning, livrables ---------------------------------------------------
def pl_calendrier(ctx):
    s = ctx.nouvelle("Neuf semaines, de mi-décembre 2026 à mi-février 2027")
    lead(s, "[à compléter : jalons de validation et instances de pilotage]")
    sem = ["S51", "S52", "S1", "S2", "S3", "S4", "S5", "S6", "S7"]
    lab = 1.9
    cw = (W - lab) / 9
    y = Y0 + 0.5
    for k, t in enumerate(sem):
        tb(s, X0 + lab + k * cw, y, cw, [t], size=8.5, gras=True, align="c", h=0.25)
    trait(s, X0, y + 0.3, X1, y + 0.3)
    phases = [("1. Cadrage", 0, 2, "Cadrage"), ("2. Diagnostic", 2, 5, "Entretiens, données"), ("3. Risques", 4, 6, "Cartographie"),
              ("4. Scénarios", 5, 8, "Ateliers, comparaison"), ("5. Trajectoire", 7, 9, "Feuille de route")]
    for i, (nom, a, b, txt) in enumerate(phases):
        yy = y + 0.45 + i * 0.5
        tb(s, X0, yy, lab, [nom], size=10, gras=True, h=0.36, ancre="m")
        pilule(s, X0 + lab + a * cw + 0.02, yy, (b - a) * cw - 0.04, 0.36, txt, fill=CYAN if i == 3 else NAVY, couleur=NAVY if i == 3 else BLANC, size=8, ligne=None)
        if i < 4:
            pointille(s, X0, yy + 0.43, X1, yy + 0.43)
    bandeau(s, y + 0.45 + 5 * 0.5 + 0.1, "[à ajuster] Barres indicatives ; prévoir la trêve de fin d'année et les restitutions intermédiaire et finale.", size=9, h=0.4)


def pl_livrables(ctx):
    s = ctx.nouvelle("Onze livrables, chacun rattaché à une phase et à une validation")
    lead(s, "[à compléter : modalités de validation par RPG]")
    L = [("Document de cadrage", "1"), ("Cartographie de l'existant", "2"), ("Matrice des activités RUN / BUILD / transverses", "2"), ("Analyse capacitaire", "2"),
         ("Matrice RACI actuelle et cible", "2 et 4"), ("Diagnostic de maturité", "2"), ("Cartographie des risques", "3"), ("Scénarios d'organisation cible", "4"),
         ("Recommandation finale", "4"), ("Feuille de route de transformation", "5"), ("Support de restitution exécutive", "5")]
    tableau(s, X0, Y0 + 0.4, [0.6, 5.0, 1.3, 1.63], ["N°", "Livrable", "Phase", "Remise"], [[str(i + 1), a, p, PH + "]"] for i, (a, p) in enumerate(L)], size=8.5, mini=0.27, gras_col0=False, pad_v=0.04)


# ---------------------------------------------------------------- 04 equipe ----------------------------------------------------------------------
def eq_equipe(ctx):
    s = ctx.nouvelle("Une équipe resserrée, qui connaît le RUN comme le BUILD Data")
    lead(s, "[à compléter : pourquoi cette équipe pour RPG]")
    roles = ["Directeur(rice) de mission", "Manager", "Consultant(e) organisation", "Consultant(e) data"]
    gap = 0.12
    cw = 2.35
    for i, r in enumerate(roles):
        cx = X0 + (i % 2) * (cw + gap)
        cy = Y0 + 0.5 + (i // 2) * 1.75
        carte(s, cx, cy, cw, 1.6, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        goutte(s, cx + 0.2, cy + 0.2, 0.45, str(i + 1), fill=CYAN if i == 0 else NAVY, couleur=NAVY if i == 0 else BLANC, size=11)
        tb(s, cx + 0.2, cy + 0.75, cw - 0.4, [{"t": r, "gras": True, "size": 10, "apres": 3}, {"t": "[Nom]"}, {"t": "[à compléter]"}], size=9, h=0.8)
    xr = X0 + 2 * cw + gap + 0.25
    carte_onglet(s, xr, Y0 + 0.5, X1 - xr, 3.35, "Modalités d'intervention", [
        {"runs": [("Sur site France et Belgique : ", {"gras": True}), ("[à compléter]", {})], "apres": 6},
        {"runs": [("Gouvernance : ", {"gras": True}), ("comité de pilotage, points hebdomadaires", {})], "apres": 6},
        {"runs": [("Interlocuteurs RPG : ", {"gras": True}), ("[à compléter]", {})]}], size=9.5)


def eq_cv(ctx):
    s = ctx.nouvelle("CV")
    carte(s, X0, Y0 + 0.3, W, 3.2)
    tb(s, X0, Y0 + 0.3, W, [{"t": "[à compléter : un CV d'une page par intervenant]", "size": 12, "gras": True}], align="c", h=3.2, ancre="m")


# ---------------------------------------------------------------- 05 hypotheses ------------------------------------------------------------------
def hyp_donnees(ctx):
    s = ctx.nouvelle("Ce dont nous avons besoin, et comment nous protégeons vos données")
    lead(s, "Le fichier capacitaire contient des données individuelles : son usage sera encadré.")
    cols = [("Hypothèses et prérequis", ["Disponibilité des interlocuteurs : [à compléter]", "Accès aux outils (ITSM, imputations) : [à compléter]", "[à compléter]"]),
            ("Données nécessaires", ["Organigrammes, fiches de mission", "Catalogue de services, inventaire", "Données capacitaires et budgétaires", "Historiques d'incidents et de changements", "Backlogs RUN et BUILD"]),
            ("Nos engagements", ["Accès limité aux intervenants", "Aucune réutilisation hors mission", "Suppression ou restitution en fin de mission", "Restitutions par équipe ou rôle, jamais individuelles"])]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    for i, (t, p) in enumerate(cols):
        carte_onglet(s, X0 + i * (cw + gap), Y0 + 0.45, cw, 2.4, t, puces(p), size=9.5, accent=(i == 2))
    bandeau(s, Y0 + 0.45 + 2.4 + 0.15, "[à compléter : notre engagement de confidentialité en une phrase]", size=9.5, h=0.45)


# ---------------------------------------------------------------- 06 finance ---------------------------------------------------------------------
def fin_forfait(ctx):
    s = ctx.nouvelle("Un forfait ferme pour les phases 1 à 5 et les onze livrables")
    lead(s, "[à compléter : prix global forfaitaire, en euros hors taxes]")
    rows = [["1. Cadrage", "1"], ["2. Diagnostic", "2 à 6"], ["3. Risques", "7"], ["4. Scénarios cibles", "8 et 9"], ["5. Trajectoire", "10 et 11"], ["Total forfait", "1 à 11"]]
    tableau(s, X0, Y0 + 0.45, [1.9, 1.0, 1.3, 1.1], ["Phase", "Livrables", "Jours / profil", "Prix HT"], [r + [PH + "]", PH + "]"] for r in rows], size=8.5, mini=0.4, accent=5)
    xr = X0 + 5.5
    carte_onglet(s, xr, Y0 + 0.45, X1 - xr, 2.9, "Échéancier", [
        {"t": "Facturation à la validation des livrables :", "apres": 6}, {"t": "[à compléter]", "apres": 3}, {"t": "[à compléter]", "apres": 3}, {"t": "[à compléter]", "apres": 8},
        {"runs": [("TJM par profil : ", {"gras": True}), ("[à compléter]", {})]}], size=9.5)


def fin_options(ctx):
    s = ctx.nouvelle("Des options activables à la demande, chiffrées séparément")
    lead(s, "Chacune précise son périmètre, son prix, sa charge et son impact sur le planning.")
    opts = ["Scénario cible supplémentaire", "Accompagnement à la mise en œuvre", "Ateliers ou restitutions complémentaires", "Suivi après la fin de mission"]
    gap = 0.15
    cw = (W - gap) / 2
    for i, t in enumerate(opts):
        cx = X0 + (i % 2) * (cw + gap)
        cy = Y0 + 0.45 + (i // 2) * 1.75
        carte_onglet(s, cx, cy, cw, 1.6, t, [{"runs": [("Périmètre. ", {"gras": True}), ("[à compléter]", {})], "apres": 3}, {"runs": [("Prix HT. ", {"gras": True}), ("[à compléter]", {})], "apres": 3},
                                            {"runs": [("Charge. ", {"gras": True}), ("[à compléter]", {})], "apres": 3}, {"runs": [("Impact planning. ", {"gras": True}), ("[à compléter]", {})]}], size=9.5, accent=(i == 0))


# ---------------------------------------------------------------- 07 references ------------------------------------------------------------------
def ref_references(ctx):
    s = ctx.nouvelle("Nous avons déjà réorganisé des équipes Data autour du RUN")
    lead(s, "[à compléter : nos références les plus proches du contexte RPG]")
    gap = 0.15
    cw = (W - 2 * gap) / 3
    for i in range(3):
        carte_onglet(s, X0 + i * (cw + gap), Y0 + 0.45, cw, 2.6, f"Référence {i + 1}", [
            {"t": "[Client anonymisé, secteur]", "gras": True, "apres": 8}, {"runs": [("Contexte. ", {"gras": True}), ("[à compléter]", {})], "apres": 8},
            {"runs": [("Ce que nous avons fait. ", {"gras": True}), ("[à compléter]", {})], "apres": 8}, {"runs": [("Résultat. ", {"gras": True}), ("[à compléter]", {})]}], size=9.5, accent=(i == 0))


# ---------------------------------------------------------------- assemblage ---------------------------------------------------------------------
def construire(prs):
    core = deck_base.core()
    R.WARN.clear()
    ctx = Ctx(prs)
    cov, ch_a, ch_b, fin = list(prs.slides)

    def copie(modele):
        n = core.copier_slide(prs, modele)
        _renommer(n)
        return n

    ctx.copy = copie
    couverture(ctx, cov)
    for f in (agenda, reponse_une_page):
        f(ctx)

    def chap(k):
        cle, nom = CHAPITRES[k]
        if k == 0:
            intercalaire(ctx, ch_a, cle, nom, "01", copie=False)
        elif k == 1:
            intercalaire(ctx, ch_b, cle, nom, "02", copie=False)
        else:
            intercalaire(ctx, ch_a if k % 2 == 0 else ch_b, cle, nom, f"0{k + 1}")

    chap(0)
    for f in (ctx_enjeux, ctx_objectifs):
        f(ctx)
    chap(1)
    pq_octo(ctx)
    chap(2)
    for f in (conv_risques, conv_orga, conv_tech, conv_horizons):
        f(ctx)
    chap(3)
    for f in (dem_quatre_phases, dem_cinq_phases, pl_calendrier, pl_livrables):
        f(ctx)
    chap(4)
    for f in (dem_ateliers, dem_methode, dem_grille):
        f(ctx)
    chap(5)
    eq_equipe(ctx)
    chap(6)
    for f in (fin_forfait, fin_options):
        f(ctx)
    chap(7)
    ref_references(ctx)
    chap(8)
    for f in (hyp_donnees, eq_cv):
        f(ctx)
    ctx.ordre.append(fin)
    lst = prs.slides._sldIdLst
    elems = {sl.slide_id: e for e in lst for sl in prs.slides if sl.slide_id == int(e.get("id"))}
    ordonne = [elems[sl.slide_id] for sl in ctx.ordre]
    for e in list(lst):
        lst.remove(e)
    for e in ordonne:
        lst.append(e)
    if R.WARN:
        print("ALERTES DE MESURE (" + str(len(R.WARN)) + ") :")
        for w in R.WARN:
            print("  -", w)


ETAPES = [{"declarer": [ID_COUV, ID_CH_A, ID_CH_B, ID_FIN], "f": construire, "nouvelles_max": 80, "nom": "construire le deck Reponse AO"}]
