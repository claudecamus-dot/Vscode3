"""Delta « Reponse AO TOTAL / RPG — Audit orga » v8 (v7 : icones OCTO dans les gouttes et les bandeaux, equipe en portraits, reponse en une page en pastilles, planning en barres pales ; formes reprises des decks VSCode9 et du PPT importe) ; v7 (v6 : neuf semaines calendaires a mi-fevrier retablies, phases qui se chevauchent, douze semaines de travail cumulees) ; v6 (v5 : calendrier et notes ramenes a douze semaines de mission) ; v5 (v4 : chapitre « Pourquoi choisir OCTO ? » et demarche redessines avec les formes OCTO des decks VSCode9 et propositions, slide conviction IA) ; v4 (v3 : slides « Pourquoi OCTO » tirees des propositions OCTO, convictions et demarche redessinees, [a completer] renseignes) ; v3 (v2 + chapitres « Pourquoi OCTO » et « Nos convictions », agenda au format du template) : MEME nom et MEME structure (30 slides, sept chapitres) que le PPT importe
(docs/Livrables 1/Imports), reconstruits sur le template OCTO (charte OCTO : navy encre, cyan en aplat, jamais en texte), conviction retravaillee.

    py deck_delta/deck.py delta_AO_TOTAL_v2 --sortie "<chemin>.pptx" --sans-rendu      (depuis docs/cadrage-ppt/)

Contenu repris du PPT importe ; sa charte (palette, surlignages vert/orange, texte noir Arial) n'est PAS reprise.
Les « [à compléter] » du squelette importe sont conserves tels quels. Rendu a regarder avant de dire « fait ».
"""
import os

from pptx.enum.dml import MSO_LINE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Pt

import deck_base
import deck_draw
import rpg_dessin as R
from pptx import Presentation
from pptx.dml.color import RGBColor  # noqa: F401
from pptx.enum.shapes import MSO_SHAPE
from pptx.opc.packuri import PackURI
from rpg_dessin import BLANC, CYAN, GRIS1, GRIS2, GRIS3, MUTED, NAVY, X0, X1, Y0, Y1, W
from rpg_dessin import E as E_

PALE = RGBColor(0xC6, 0xF1, 0xF5)  # cyan pale du template (tear des intercalaires), aplat seulement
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
CHAPITRES = [("Contexte", "Contexte et demande"), ("Pourquoi", "Pourquoi choisir OCTO ?"), ("Convictions", "Nos convictions"),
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
    msgs = [("Sécuriser le RUN", "Services critiques, capacité et responsabilités rendus visibles : le RUN reste protégé pendant Kraken, avec des back-ups et un responsable par service critique.", "bouclier"),
            ("Une démarche éprouvée", "Faits, perceptions et recommandations distingués ; deux à trois scénarios MIRA / BRAVE comparés sur une grille explicite, sans présélection.", "tableau"),
            ("Un engagement ferme", "Un forfait ferme sur cinq phases et onze livrables, neuf semaines calendaires de mi-décembre 2026 à mi-février 2027, une équipe resserrée.", "calendrier")]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    y, h = Y0 + 0.4, 3.3
    for i, (t_, d, ic) in enumerate(msgs):
        cx = X0 + i * (cw + gap)
        acc = i == 1
        carte(s, cx, y, cw, h, fill=NAVY if acc else BLANC, r=0.9)
        coul = BLANC if acc else NAVY
        disque(s, cx + cw / 2 - 0.25, y + 0.25, 0.5, str(i + 1), fill=CYAN, couleur=NAVY, size=13)
        tb(s, cx + 0.3, y + 0.95, cw - 0.6, [{"t": t_, "gras": True, "size": 13, "apres": 6, "align": "c"}, {"t": d, "size": 9.5, "align": "c"}], size=9.5, couleur=coul, h=1.7)
        disque(s, cx + cw / 2 - 0.35, y + h - 0.95, 0.7, fill=BLANC, ligne=NAVY)
        icone(s, ic, cx + cw / 2, y + h - 0.6, 0.46)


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


# ---------------------------------------------------------------- 02 demarche ----------------------------------------------------------------------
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
        goutte_ic(s, cx + 0.2, y + 0.15, 0.55, ["puzzle", "panneau", "alerte"][i])
        tb(s, cx + 0.2, y + 0.8, cw - 0.4, [{"t": t, "gras": True, "size": 11, "apres": 4}, {"t": d, "size": 10}], size=10, couleur=BLANC if i == 0 else NAVY, h=h - 0.9)
    bandeau_ic(s, y + h + 0.25, "Principe retenu : les backlogs RUN, dette technique et BUILD sont distingués. C'est la condition pour que les six autres convictions tiennent.", "alerte", accent=True)


# ---------------------------------------------------------------- 03 phases, planning, livrables ---------------------------------------------------
# ---------------------------------------------------------------- 04 equipe ----------------------------------------------------------------------
# ---------------------------------------------------------------- 05 hypotheses ------------------------------------------------------------------
# ---------------------------------------------------------------- 06 finance ---------------------------------------------------------------------
# ---------------------------------------------------------------- 07 references ------------------------------------------------------------------
# ---------------------------------------------------------------- v4 : briques de forme ----------------------------------------------------------
def mk(texte, **kw):
    """Texte avec **gras** -> paragraphe a runs."""
    runs = []
    for i, seg in enumerate(texte.split("**")):
        if seg:
            runs.append((seg, {"gras": True} if i % 2 else {}))
    d = {"runs": runs}
    d.update(kw)
    return d


def carte_num(s, x, y, w, h, num, titre, corps, accent=False, size=8.5, size_t=10.5, icone_nom=None):
    """Encart arrondi : goutte numerotee + titre en gras ; corps avec mise en gras ; `accent` = aplat navy (un sur N)."""
    carte(s, x, y, w, h, fill=NAVY if accent else BLANC, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.1
    s.shapes[-1].adjustments[1] = 0
    coul = BLANC if accent else NAVY
    if icone_nom:
        goutte_ic(s, x + 0.12, y + 0.1, 0.5, icone_nom)
    else:
        goutte(s, x + 0.15, y + 0.15, 0.4, str(num), fill=CYAN, couleur=NAVY, size=10)
    tb(s, x + (0.75 if icone_nom else 0.65), y + 0.1, w - (0.9 if icone_nom else 0.8), [{"t": titre, "gras": True}], size=size_t, couleur=coul, h=0.5, ancre="m", lsp=1.0)
    tb(s, x + 0.17, y + 0.68, w - 0.34, [mk(c, apres=3) if isinstance(c, str) else c for c in (corps if isinstance(corps, list) else [corps])], size=size, couleur=coul, h=h - 0.75)


def entete_fleche(s, x, y, w, h, texte, fill=NAVY, couleur=BLANC, size=10, pointe=0.18):
    """En-tete en fleche (pentagone) : la sequence se lit de gauche a droite."""
    forme(s, MSO_SHAPE.PENTAGON, x, y, w, h, fill, None if fill == NAVY else NAVY, adj=[min(0.5, pointe / h)])
    tb(s, x + 0.12, y, w - 0.12 - pointe, [{"t": texte, "gras": True}], size=size, couleur=couleur, h=h, ancre="m", lsp=1.0)


def colonne_fleche(s, x, y, w, h, texte, paras, size=8.5, accent=False, hd=0.5):
    entete_fleche(s, x, y, w, hd, texte, fill=CYAN if accent else NAVY, couleur=NAVY if accent else BLANC)
    carte(s, x, y + hd + 0.1, w - 0.1, h - hd - 0.1, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.08
    s.shapes[-1].adjustments[1] = 0
    tb(s, x + 0.12, y + hd + 0.2, w - 0.34, paras, size=size, h=h - hd - 0.3)


# ---------------------------------------------------------------- chapitre 1 : objectifs (affine) ------------------------------------------------
def ctx_objectifs(ctx):
    s = ctx.nouvelle("Trois objectifs : sécuriser le RUN, clarifier la frontière, organiser la cible")
    lead(s, "Ce que RPG aura gagné à la fin de la mission : un RUN protégé, une frontière lisible, une cible décidée.")
    objs = [("Sécuriser le RUN", "Couverture, incidents, continuité, back-ups, pilotage fournisseurs.", "Des services critiques identifiés, couverts et sauvegardés : le RUN tient pendant Kraken."),
            ("Clarifier RUN / BUILD", "Définitions communes, zones de frontière, hypercare, transfert au RUN.", "Une frontière partagée et des critères d'acceptation : plus de transfert subi par le RUN."),
            ("Organiser la cible", "Équipes MIRA, production déléguée à BRAVE, capacité RUN sanctuarisée.", "Un scénario décidé, une trajectoire et des responsables nommés par service critique.")]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    y, h = Y0 + 0.4, 2.8
    for i, (t, d, g) in enumerate(objs):
        cx = X0 + i * (cw + gap)
        carte(s, cx, y, cw, h, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.1
        s.shapes[-1].adjustments[1] = 0
        goutte_ic(s, cx + 0.18, y + 0.15, 0.55, ["bouclier", "chaine", "cible"][i])
        tb(s, cx + 0.9, y + 0.15, cw - 1.05, [{"t": f"{i + 1}. {t}", "gras": True}], size=12, h=0.56, ancre="m", lsp=1.0)
        trait(s, cx + 0.18, y + 0.85, cx + cw - 0.18, y + 0.85)
        tb(s, cx + 0.18, y + 0.95, cw - 0.36, [{"t": "DANS LE CAHIER DES CHARGES", "size": 7, "gras": True, "couleur": MUTED, "apres": 3}, {"t": d, "size": 9.5}], size=9.5, h=0.8)
        carte(s, cx + 0.12, y + h - 1.0, cw - 0.24, 0.88, fill=NAVY, ligne=None, r=0.1)
        tb(s, cx + 0.27, y + h - 1.0, cw - 0.54, [{"t": "À LA FIN DE LA MISSION", "size": 7, "gras": True, "apres": 3}, {"t": g, "size": 9}], size=9, couleur=BLANC, h=0.88, ancre="m")
    bandeau(s, y + h + 0.15, "Les trois objectifs se suivent : on clarifie la frontière une fois le RUN sécurisé, et l'on organise la cible une fois la frontière lisible.", accent=True, size=9, h=0.42)


# ---------------------------------------------------------------- chapitre 2 : pourquoi OCTO ----------------------------------------------------
# ---------------------------------------------------------------- chapitre 3 : convictions ---------------------------------------------------------
def conv_orga(ctx):
    s = ctx.nouvelle("Nos convictions d'organisation et de gouvernance : sept principes pour protéger la continuité de service")
    C = [("La continuité de service est primordiale", "**Back-up organisé** sur les activités RUN et sur les compétences critiques ; sécurité de service."),
         ("Transparence sur le RUN comme sur le BUILD", "Les priorités sont prises en responsabilité ; **les backlogs RUN, dette technique et BUILD sont distingués.**"),
         ("Le RUN est sanctuarisé", "**La sécurité du RUN prime** en situation de conflit opérationnel ; la capacité RUN est visible, mesurée et protégée."),
         ("Gouvernance et responsabilités claires", "**Un responsable par service critique** ; responsabilités explicites France et Belgique ; rien d'intégralement délégué aux fournisseurs."),
         ("La mesure avant tout", "**KPI de delivery** restitués à la gouvernance ; satisfaction des utilisateurs (NPS) ; indicateurs de fiabilité, pas seulement de volume."),
         ("Le SDD comme moyen, le PDLC agentic comme cible", "**La spécification (SDD, Spec-Driven Development) pilote la réalisation**, par des développeurs ou une solution agentic ; mise en production sous critères du RUN.")]
    gap = 0.12
    cw = (W - 2 * gap) / 3
    ch = 1.5
    y0 = Y0 - 0.1
    for i, (t, c) in enumerate(C):
        carte_num(s, X0 + (i % 3) * (cw + gap), y0 + (i // 3) * (ch + gap), cw, ch, i + 1, t, c, accent=(i == 2), size=8.5, size_t=10)
    yb = y0 + 2 * ch + gap + 0.1
    carte(s, X0, yb, W, 0.7, fill=CYAN, ligne=None, r=0.1)
    goutte(s, X0 + 0.2, yb + 0.15, 0.4, "7", fill=NAVY, couleur=BLANC, size=10)
    tb(s, X0 + 0.75, yb, W - 1.0, [mk("**Une gouvernance efficace et simple.** Décisions éclairées par la mesure et les faits (KPI et roadmap) ; organisation cible compatible avec les contraintes budgétaires et capacitaires.")], size=9.5, h=0.7, ancre="m")


def conv_tech(ctx):
    s = ctx.nouvelle("Nos convictions TECH : réduire le RUN à la source et organiser la dette dans le temps")
    T = [("Automatiser le RUN récurrent", "Les **tâches répétitives** (contrôles, relances, reprises) sont outillées plutôt que portées par des personnes.", "Capacité libérée pour la fiabilité"),
         ("Fiabiliser le BUILD réduit le RUN", "**Tests automatisés** côté BUILD et côté RUN : l'acceptation par le RUN est rejouable à chaque mise en production.", "Moins d'incidents transférés"),
         ("Désendetter, décommissionner, innover", "Une stratégie de **désendettement, de décommissionnement et d'obsolescence**, ouverte à l'innovation, en trois horizons.", "Court, moyen et long terme")]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    y, h = Y0 + 0.15, 2.5
    for i, (t, c, e) in enumerate(T):
        cx = X0 + i * (cw + gap)
        carte_num(s, cx, y, cw, h, i + 1, t, [mk(c, apres=6)], accent=(i == 2), size=10.5, size_t=11.5, icone_nom=["engrenages", "bouclier", "graphique"][i])
        pilule(s, cx + 0.15, y + h - 0.55, cw - 0.3, 0.38, e, fill=CYAN, couleur=NAVY, size=9, ligne=None)
    bandeau_ic(s, y + h + 0.15, "Chaque heure de RUN évitée à la source est une heure rendue à la fiabilité et à l'innovation.", "graphique")


# ---------------------------------------------------------------- chapitre 4 : demarche globale -----------------------------------------------------
def dem_methode(ctx):
    s = ctx.nouvelle("Des faits, des perceptions et des recommandations, jamais confondus")
    lead(s, "Trois temps pour qu'une recommandation repose sur des faits partagés, pas sur des opinions.")
    cols = [("Collecter", ["Analyse documentaire", "Données capacitaires et financières", "Entretiens individuels et collectifs", "Observation des pratiques"]),
            ("Analyser", ["Échantillon d'incidents, problèmes, changements, projets", "Cartographie des flux de responsabilité", "Comparaison aux pratiques du marché"]),
            ("Co-construire", ["Ateliers France / Belgique", "Co-construction des scénarios", "Restitutions intermédiaire et finale"])]
    gap = 0.1
    cw = (W - 2 * gap) / 3
    for i, (t, p) in enumerate(cols):
        colonne_fleche(s, X0 + i * (cw + gap), Y0 + 0.4, cw, 2.35, f"{i + 1}. {t}", puces(p), size=9.5, accent=(i == 1), hd=0.5)
    bandeau(s, Y0 + 0.4 + 2.35 + 0.15, "Nos accélérateurs OCTO : grilles d'entretien, modèle de matrice RUN / BUILD, outillage d'analyse capacitaire.", size=9.5, h=0.45)


def dem_grille(ctx):
    s = ctx.nouvelle("Deux à trois scénarios cibles, comparés sur une grille explicite")
    lead(s, "Tous séparent RUN et BUILD et visent les équipes MIRA et la production chez BRAVE.")
    tag(s, X0, Y0 + 0.3, "HYPOTHÈSES DE TRAVAIL, À CONFIRMER UNE FOIS MIRA ET BRAVE DÉFINIS")
    rows = [["Responsabilités RUN, BUILD, transverses", "BRAVE exécute le RUN standardisable ; MIRA conçoit et fait évoluer", "Équipes produit responsables de bout en bout ; BRAVE exécute un périmètre défini", "Différenciées par classe de service : critiques près des services, standard chez BRAVE"],
            ["Modèle d'équipes (FR / BE, interne / externe)", "Standard commun, adaptation locale à préciser", "Risque de dispersion entre domaines à piloter", "Adaptabilité forte, gouvernance commune"],
            ["Transfert BUILD vers RUN", "Dépend de la standardisation des services", "Qualité d'exploitation portée dès la conception", "Transfert par vagues, selon la préparation"],
            ["Capacité et estimation des coûts", "Mutualisation potentielle, coûts lisibles", "Transparence par service, forte sollicitation des équipes produit", "Coût temporaire de double fonctionnement"],
            ["Risques et conditions de réussite", "Dépendance contractuelle, perte de connaissance côté BUILD", "Maturité des owners exigée, SLO par service", "Gouvernance plus complexe, dates de sortie des exceptions"],
            ["Compatibilité avec Kraken", "Risque de bascule concentrée", "Charge répartie chez les équipes produit", "Déploiement échelonné possible"]]
    tableau(s, X0, Y0 + 0.6, [1.85, 2.2, 2.2, 2.28], ["Critère", "A. RUN centralisé", "B. Responsabilité produit", "C. Modèle fédéré"], rows, size=7.5, entete_size=8, mini=0.4, pad_v=0.04)


def pl_calendrier(ctx):
    s = ctx.nouvelle("Neuf semaines, de mi-décembre 2026 à mi-février 2027")
    lead(s, "Un comité de pilotage à chaque fin de phase, un point hebdomadaire, une restitution intermédiaire puis finale.")
    sem = ["S51", "S52", "S1", "S2", "S3", "S4", "S5", "S6", "S7"]
    lab = 1.95
    cw = (W - lab - 0.1) / 9
    y = Y0 + 0.45
    gx = X0 + lab
    carte(s, X0, y, W, 3.15, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.04
    s.shapes[-1].adjustments[1] = 0
    forme(s, MSO_SHAPE.RECTANGLE, gx + 1 * cw, y + 0.45, 2 * cw, 2.3, fill=GRIS1, ligne=None)
    tb(s, gx + 1 * cw, y + 2.5, 2 * cw, [{"t": "Trêve de fin d'année", "size": 7, "couleur": MUTED}], size=7, align="c", h=0.22)
    for k, t in enumerate(sem):
        pilule(s, gx + k * cw + 0.03, y + 0.1, cw - 0.06, 0.26, t, fill=NAVY, couleur=BLANC, size=8, ligne=None)
    phases = [("Cadrage", 0, 2, "Cadrage"), ("Diagnostic", 2, 5, "Entretiens, données"), ("Risques", 4, 6, "Cartographie"), ("Scénarios", 5, 8, "Ateliers, comparaison"), ("Trajectoire", 7, 9, "Feuille de route")]
    for i, (nom, a, b, txt) in enumerate(phases):
        yy = y + 0.5 + i * 0.45
        goutte(s, X0 + 0.15, yy, 0.34, str(i + 1), fill=CYAN if i == 3 else NAVY, couleur=NAVY if i == 3 else BLANC, size=9)
        tb(s, X0 + 0.6, yy, lab - 0.65, [{"t": nom, "gras": True}], size=9.5, h=0.34, ancre="m")
        pointille(s, gx, yy + 0.17, gx + 9 * cw, yy + 0.17)
        pilule(s, gx + a * cw + 0.03, yy + 0.02, (b - a) * cw - 0.06, 0.3, txt, fill=CYAN if i == 3 else PALE, couleur=NAVY, size=8, ligne=NAVY)
    ym = y + 2.85
    forme(s, MSO_SHAPE.DIAMOND, gx + 5 * cw - 0.1, ym, 0.2, 0.2, fill=CYAN, ligne=NAVY)
    forme(s, MSO_SHAPE.DIAMOND, gx + 9 * cw - 0.15, ym, 0.2, 0.2, fill=CYAN, ligne=NAVY)
    tb(s, gx + 5 * cw - 1.5, ym - 0.01, 1.35, [{"t": "Restitution intermédiaire", "size": 7}], size=7, align="r", h=0.22, ancre="m")
    tb(s, gx + 9 * cw - 1.35, ym - 0.01, 1.15, [{"t": "Restitution finale", "size": 7}], size=7, align="r", h=0.22, ancre="m")
    tb(s, X0, y + 3.2, W, [{"t": "Barres indicatives : les phases se chevauchent (douze semaines de travail réparties sur neuf semaines calendaires) ; calendrier à ajuster au cadrage, trêve de fin d'année comprise."}], size=7.5, couleur=MUTED, h=0.2)


def pl_livrables(ctx):
    s = ctx.nouvelle("Onze livrables, chacun rattaché à une phase et à une validation")
    lead(s, "Chaque livrable est validé par RPG en comité de pilotage avant d'engager la phase suivante.")
    L = [("Document de cadrage", "1"), ("Cartographie de l'existant", "2"), ("Matrice des activités RUN / BUILD / transverses", "2"), ("Analyse capacitaire", "2"),
         ("Matrice RACI actuelle et cible", "2 et 4"), ("Diagnostic de maturité", "2"), ("Cartographie des risques", "3"), ("Scénarios d'organisation cible", "4"),
         ("Recommandation finale", "4"), ("Feuille de route de transformation", "5"), ("Support de restitution exécutive", "5")]
    remise = {"1": "Fin de la phase 1", "2": "Fin de la phase 2", "3": "Fin de la phase 3", "4": "Fin de la phase 4", "5": "Fin de la phase 5", "2 et 4": "Fins des phases 2 et 4"}
    tableau(s, X0, Y0 + 0.4, [0.6, 4.6, 1.3, 2.03], ["N°", "Livrable", "Phase", "Remise"], [[str(i + 1), a, p, remise[p]] for i, (a, p) in enumerate(L)], size=8.5, mini=0.27, gras_col0=False, pad_v=0.04)


# ---------------------------------------------------------------- equipe, annexes ------------------------------------------------------------------
def eq_equipe(ctx):
    s = ctx.nouvelle("Une équipe resserrée, qui connaît le RUN comme le BUILD Data")
    lead(s, "Quatre profils complémentaires, mobilisés selon les phases : diagnostic, scénarios, trajectoire.")
    roles = [("Directeur(rice) de mission", "Sponsor, arbitrages, qualité et restitution."), ("Manager", "Pilotage de la mission, entretiens, RACI, scénarios, roadmap."),
             ("Consultant(e) organisation", "Cartographie, capacité, ateliers et gouvernance."), ("Consultant(e) data", "Services, incidents, transférabilité et fiabilité.")]
    cw = 1.55
    dd = 1.15
    for i, (r, d) in enumerate(roles):
        cx = X0 + i * cw
        mx = cx + cw / 2
        disque(s, mx - dd / 2, Y0 + 0.45, dd, fill=BLANC, ligne=NAVY)
        icone(s, f"portrait{i + 1}", mx, Y0 + 0.45 + dd / 2, 0.9)
        tb(s, cx + 0.06, Y0 + 1.8, cw - 0.12, [{"t": r, "gras": True, "size": 10, "apres": 4, "align": "c"}, {"t": d, "size": 8.5, "apres": 4, "align": "c"}, {"t": "[Prénom NOM]", "size": 8.5, "gras": True, "align": "c"}], size=8.5, h=1.7)
    xr = X0 + 4 * cw + 0.2
    carte_onglet(s, xr, Y0 + 0.45, X1 - xr, 2.9, "Modalités d'intervention", [
        mk("**Sur site, France et Belgique.** Selon les ateliers, à caler au kick-off.", apres=8),
        mk("**Gouvernance.** Comité de pilotage, points hebdomadaires.", apres=8),
        mk("**Interlocuteurs RPG.** Delivery leads, PO, tech leads, responsables métier et exploitation, désignés au kick-off.")], size=9)


def eq_cv(ctx):
    s = ctx.nouvelle("CV des intervenants")
    lead(s, "Un CV d'une page par intervenant : parcours, expériences significatives, références comparables.")
    roles = ["Directeur(rice) de mission", "Manager", "Consultant(e) organisation", "Consultant(e) data"]
    gap = 0.12
    cw = (W - 3 * gap) / 4
    for i, r in enumerate(roles):
        cx = X0 + i * (cw + gap)
        carte_onglet(s, cx, Y0 + 0.45, cw, 3.2, r, [{"t": "[Prénom NOM]", "gras": True, "apres": 6}, {"t": "Parcours et expériences significatives", "size": 8.5, "couleur": MUTED}], size=9.5, accent=(i == 0))


def hyp_donnees(ctx):
    s = ctx.nouvelle("Ce dont nous avons besoin, et comment nous protégeons vos données")
    lead(s, "Le fichier capacitaire contient des données individuelles : son usage sera encadré.")
    cols = [("Hypothèses et prérequis", ["Disponibilité des interlocuteurs : ateliers de 1 à 3 h, participants désignés au kick-off", "Accès aux outils (ITSM, imputations) en lecture, dès le cadrage", "Période d'historique opérationnel convenue au cadrage"]),
            ("Données nécessaires", ["Organigrammes, fiches de mission", "Catalogue de services, inventaire", "Données capacitaires et budgétaires", "Historiques d'incidents et de changements", "Backlogs RUN et BUILD"]),
            ("Nos engagements", ["Accès limité aux intervenants", "Aucune réutilisation hors mission", "Suppression ou restitution en fin de mission", "Restitutions par équipe ou rôle, jamais individuelles"])]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    for i, (t, p) in enumerate(cols):
        carte_onglet(s, X0 + i * (cw + gap), Y0 + 0.45, cw, 2.4, t, puces(p), size=9.5, accent=(i == 2))
    bandeau(s, Y0 + 0.45 + 2.4 + 0.15, "Les données individuelles servent à la seule mission, avec un accès restreint, puis sont supprimées ou restituées.", size=9.5, h=0.45)


def fin_forfait(ctx):
    s = ctx.nouvelle("Un forfait ferme pour les phases 1 à 5 et les onze livrables")
    lead(s, "Prix ferme et non révisable ; prix HT et TJM figurent dans l'offre financière chiffrée.")
    rows = [["1. Cadrage", "1", "12 %"], ["2. Diagnostic", "2 à 6", "34 %"], ["3. Risques", "7", "14 %"], ["4. Scénarios cibles", "8 et 9", "25 %"], ["5. Trajectoire", "10 et 11", "15 %"], ["Total forfait", "1 à 11", "100 %"]]
    tableau(s, X0, Y0 + 0.5, [2.2, 1.3, 1.9], ["Phase", "Livrables", "Part de l'effort (indicative)"], rows, size=9, mini=0.4, accent=5)
    xr = X0 + 5.7
    carte_onglet(s, xr, Y0 + 0.5, X1 - xr, 2.9, "Échéancier", [
        mk("**Un jalon de facturation par phase**, à la validation des livrables rattachés.", apres=8),
        mk("**Prix ferme**, non révisable, ventilé par phase et par livrable.", apres=8),
        mk("**TJM par profil** annexés à l'offre financière.")], size=9.5)
    tb(s, X0, Y0 + 3.5, W, [{"t": "La part de l'effort est une clé de ventilation indicative, à affiner après clarification du périmètre."}], size=7.5, couleur=MUTED, h=0.2)


def fin_options(ctx):
    s = ctx.nouvelle("Des options activables à la demande, chiffrées séparément")
    lead(s, "Chacune précise son périmètre, son prix, sa charge et son impact sur le planning.")
    O = [("Scénario cible supplémentaire", "Un scénario au-delà des deux ou trois demandés, instruit sur la même grille.", "Prolonge la phase 4 ; durée précisée au chiffrage."),
         ("Accompagnement à la mise en œuvre", "Pilote BUILD-to-RUN, PMO et coaching de transition, accompagnement des owners et managers.", "Démarre après la restitution finale ; sans effet sur l'audit."),
         ("Ateliers ou restitutions complémentaires", "Ateliers ou restitutions au-delà de ceux prévus à l'offre.", "À planifier avec les parties prenantes."),
         ("Suivi après la fin de mission", "Scorecard de fiabilité et de capacité, reporting régulier des charges, coûts et fournisseurs.", "Après la mission ; sans impact sur le planning.")]
    gap = 0.15
    cw = (W - gap) / 2
    for i, (t, p, im) in enumerate(O):
        carte_onglet(s, X0 + (i % 2) * (cw + gap), Y0 + 0.45 + (i // 2) * 1.8, cw, 1.68, t, [
            mk("**Périmètre.** " + p, apres=3), mk("**Prix HT et charge.** Chiffrés séparément, sur demande.", apres=3), mk("**Impact planning.** " + im)], size=9, accent=(i == 0))


def ref_references(ctx):
    s = ctx.nouvelle("Nous avons déjà réorganisé des équipes Data autour du RUN")
    lead(s, "Trois missions d'organisation et de gouvernance Data menées par OCTO.")
    R_ = [("Groupe de luxe : organisation Data", "Des données difficiles d'accès, des rôles non définis et peu de langage commun entre Business et IT.",
           "Un modèle opératoire inspiré du Data Mesh, l'organisation de la Data Factory, des standards techniques, la sélection d'un data catalog.",
           "Un modèle organisationnel et sa feuille de route, des rôles et processus de gouvernance documentés, le fournisseur du catalogue choisi."),
          ("Groupe de loisirs : organisation Data", "Une Data Factory et une plateforme de données à organiser pour les données marketing clients.",
           "Des ateliers sur les rôles, l'operating model et la comitologie ; un Event Storming pour les data domains ; un kit de déploiement.",
           "Un modèle opérationnel, une organisation en data domains et un client autonome pour déployer la gouvernance."),
          ("Groupe énergie : Data Office", "Un programme pour transformer les entités vers une exploitation systématique de leurs données, sur une plateforme commune.",
           "Un parcours de transformation, un framework de gouvernance, un kit de déploiement, un outil de self-assessment de maturité, des communautés.",
           "Une vingtaine d'entités accompagnées, près de 80 cas d'usage priorisés, une soixantaine d'initiatives en bibliothèque.")]
    gap = 0.12
    cw = (W - 2 * gap) / 3
    for i, (t, c, f, r) in enumerate(R_):
        carte_onglet(s, X0 + i * (cw + gap), Y0 + 0.45, cw, 3.3, t, [mk("**Contexte.** " + c, apres=5), mk("**Ce que nous avons fait.** " + f, apres=5), mk("**Résultat.** " + r)], size=8, accent=(i == 0))



# ---------------------------------------------------------------- v5 : formes reprises des decks VSCode9 / propositions OCTO ----------------------
def coche(s, cx, cy, d=0.38):
    """Pastille cyan avec une coche navy dessinee (pas de glyphe : la police peut ne pas le porter)."""
    disque(s, cx - d / 2, cy - d / 2, d, fill=CYAN, ligne=NAVY)
    k = d / 2
    trait(s, cx - 0.4 * k, cy + 0.02 * k, cx - 0.1 * k, cy + 0.38 * k, lw=1.5)
    trait(s, cx - 0.1 * k, cy + 0.38 * k, cx + 0.5 * k, cy - 0.4 * k, lw=1.5)


def etiquette_verticale(s, x, y, w, h, texte, size=8.5):
    forme(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, NAVY, None, adj=[min(0.5, 0.1 / w)])
    box = s.shapes.add_textbox(E_(x), E_(y), E_(w), E_(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf._txBody.find(qn("a:bodyPr")).set("vert", "vert270")
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = R.typo(texte)
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.italic = False
    r.font.color.rgb = BLANC
    r.font.name = "Outfit"


def colonnes_onglets(s, x, y, w, h, cols, tab_h=0.32, drop=0.6, accent=None, size=9, tab_size=9, numerotee=True):
    """Forme OCTO « goutte + onglet + conteneur a coin diagonal » (decks VSCode9) : une goutte numerotee chevauche l'onglet de chaque colonne,
    le conteneur est un rectangle a deux coins arrondis, les colonnes sont separees par un trait. `cols` = [(titre_onglet, paras)]. `accent` = indice cyan."""
    n = len(cols)
    cw = w / n
    yt = y + drop - tab_h
    ycont = yt + tab_h
    carte(s, x, ycont, w, y + h - ycont, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.07
    s.shapes[-1].adjustments[1] = 0
    for i, col in enumerate(cols):
        t, paras = col[0], col[1]
        cx = x + i * cw
        forme(s, MSO_SHAPE.ROUND_2_SAME_RECTANGLE, cx, yt, cw, tab_h, CYAN if accent == i else BLANC, NAVY, adj=[0.5, 0])
        if len(col) > 2:
            goutte_ic(s, cx, y, drop, col[2])
        else:
            goutte(s, cx, y, drop, str(i + 1) if numerotee else "", fill=NAVY, couleur=BLANC, size=11)
        tb(s, cx + drop + 0.06, yt, cw - drop - 0.12, [{"t": t, "gras": True}], size=tab_size, h=tab_h, ancre="m", lsp=1.0)
        if i:
            trait(s, cx, ycont, cx, y + h)
        tb(s, cx + 0.12, ycont + 0.12, cw - 0.24, paras, size=size, h=y + h - ycont - 0.2)


def pq_en_bref(ctx):
    s = ctx.nouvelle("OCTO en bref : un cabinet de conseil technologique, adossé à Accenture")
    # panneau de chiffres (forme VW « Pourquoi choisir OCTO ? » : bloc a gauche, liste a coches a droite)
    px, py, pw, ph = X0, Y0 + 0.05, 2.7, 3.7
    carte(s, px, py, pw, ph, fill=NAVY, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.12
    s.shapes[-1].adjustments[1] = 0
    kpi = [("28 ans", "d'expertise en conseil technologique, avec un haut niveau de séniorité"), ("150+", "experts Data et IA, avec R&D et livres blancs"),
           ("600+", "experts du réseau OCTO et Accenture : produit, agilité, change, transformation")]
    hh = (ph - 0.3) / 3
    for i, (n, d) in enumerate(kpi):
        yy = py + 0.2 + i * hh
        tb(s, px + 0.25, yy, pw - 0.5, [{"t": n, "gras": True, "size": 22, "apres": 2}, {"t": d, "size": 9}], couleur=BLANC, h=hh - 0.1)
        if i < 2:
            trait(s, px + 0.25, yy + hh - 0.08, px + pw - 0.25, yy + hh - 0.08, couleur=CYAN, lw=1)
    items = [("Une pensée indépendante", "Un regard sans fournisseur à vendre, qui apporte de la valeur à chaque mission."),
             ("Des solutions sur mesure", "Des réponses opérationnelles adaptées à votre environnement, pas un modèle plaqué."),
             ("L'exigence jusqu'au terrain", "Un engagement à aller jusqu'à la réalité de l'exploitation, au-delà du rapport."),
             ("OCTO Academy, un organisme de formation certifié", "Des formations conçues et animées par des consultants de terrain, pour que vos équipes montent en compétence.")]
    ix = px + pw + 0.35
    ih = ph / 4
    for i, (t, d) in enumerate(items):
        yy = py + i * ih
        coche(s, ix + 0.19, yy + 0.3)
        tb(s, ix + 0.6, yy + 0.08, X1 - ix - 0.6, [{"t": t, "gras": True, "size": 11, "apres": 2}, {"t": d, "size": 9.5}], h=ih - 0.1)


def pq_octo(ctx):
    s = ctx.nouvelle("Quatre raisons de confier cet audit à OCTO")
    R_ = [("Des preuves, pas seulement des opinions", "**Mesures, documents, cas observés** et validation collective : une triangulation des preuves plutôt que des entretiens seuls."),
          ("Le RUN et le BUILD Data vus ensemble", "Une équipe resserrée qui connaît **l'exploitation comme la construction**, pour traiter la frontière plutôt que la déplacer."),
          ("De vrais choix, sans scénario décidé d'avance", "**Deux à trois scénarios différenciés**, compatibles MIRA / BRAVE, comparés sur des critères posés avec vous."),
          ("Une approche produit, des coachs augmentés par l'IA", "Des services Data portés **de bout en bout**, avec une assistance IA proportionnée à une mission d'audit.")]
    gap = 0.2
    cw = (W - 3 * gap) / 4
    for i, (t, c) in enumerate(R_):
        cx = X0 + i * (cw + gap)
        d = 0.8
        goutte_ic(s, cx, Y0 + 0.1, d, ["loupe", "chaine", "panneau", "cerveau"][i])
        disque(s, cx + d - 0.1, Y0 + 0.1 + d - 0.1, 0.2, fill=NAVY)
        pointille(s, cx + d, Y0 + 0.1 + d + 0.1, cx + d, Y0 + 1.32)
        tb(s, cx, Y0 + 1.4, cw, [{"t": t, "gras": True, "size": 11.5, "apres": 6}, mk(c, size=10.5)], h=2.1)
    bandeau(s, Y0 + 3.4, "Les preuves d'exécution figurent dans les chapitres « Nos références » et « Équipe pressentie ».", size=9, h=0.4)


def pq_bout_en_bout(ctx):
    s = ctx.nouvelle("De la stratégie à la mise en œuvre réelle, sans rupture entre conception et exécution")
    # piste (forme « chemin » des decks VSCode9) : trois etapes alternees haut / bas, puce cyan, grande fleche
    xs, bw = X0 + 0.3, 2.15
    etapes = ["Concevoir", "Prouver", "Déployer"]
    for i, t in enumerate(etapes):
        bx = xs + i * (bw - 0.3)
        forme(s, MSO_SHAPE.ROUND_2_DIAG_RECTANGLE, bx, Y0 + 0.5, bw, 0.26, BLANC, NAVY, adj=[0.0, 0.5])
        if i % 2 == 0:
            trait(s, bx, Y0 + 0.4, bx, Y0 + 0.5)
            goutte(s, bx - 0.33, Y0 + 0.07, 0.33, str(i + 1), fill=CYAN if i == 1 else BLANC, couleur=NAVY, size=10)
            tb(s, bx + 0.08, Y0 + 0.05, bw - 0.4, [{"t": t, "gras": True}], size=10.5, h=0.35, ancre="m", lsp=1.0)
        else:
            trait(s, bx, Y0 + 0.76, bx, Y0 + 0.86)
            goutte(s, bx - 0.33, Y0 + 0.86, 0.33, str(i + 1), fill=CYAN, couleur=NAVY, size=10)
            tb(s, bx + 0.08, Y0 + 0.84, bw - 0.4, [{"t": t, "gras": True}], size=10.5, h=0.35, ancre="m", lsp=1.0)
    xe = xs + 2 * (bw - 0.3) + bw + 0.12
    disque(s, xe, Y0 + 0.5, 0.26, fill=CYAN)
    forme(s, MSO_SHAPE.RIGHT_ARROW, xe + 0.4, Y0 + 0.05, X1 - xe - 0.4, 1.1, BLANC, NAVY, adj=[0.5, 0.5])
    tb(s, xe + 0.46, Y0 + 0.3, X1 - xe - 1.0, [{"t": "Mise en œuvre réelle", "gras": True}], size=8.5, h=0.6, ancre="m", lsp=1.0)
    cols = [("Le savoir-faire OCTO", [mk("**Data, architecture et produit** : un diagnostic partagé, une cible lisible et des choix assumés.")], "boussole"),
            ("Le test-and-learn", [mk("Des **pilotes** plutôt que des modèles cibles surdimensionnés : la valeur s'active pas à pas, sur de vrais usages.")], "cycle"),
            ("L'industrialisation", [mk("**Passage à l'échelle avec Accenture**, sans rupture de continuité ni d'intention entre l'audit et la mise en œuvre.")], "graphique")]
    colonnes_onglets(s, X0, Y0 + 1.5, W, 1.95, cols, size=10, accent=1)
    bandeau(s, Y0 + 3.6, "Pour RPG : un seul interlocuteur du diagnostic à la trajectoire ; le déploiement reste une option distincte du forfait.", accent=True, size=9.5, h=0.42)


def pq_faire(ctx):
    s = ctx.nouvelle("Nous construisons les capacités avec vous plutôt que de les livrer à votre place")
    lx, ly, lw, lh = X0, Y0 + 0.05, 5.1, 3.3
    carte(s, lx, ly, lw, lh, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.1
    s.shapes[-1].adjustments[1] = 0
    P = [mk("**La théorie n'a de valeur que confrontée au terrain.** Nos consultants conçoivent et mettent en place : ils connaissent les pièges et les leviers.", size=12, apres=11),
         mk("**Une approche systémique.** People, process et technologie traités ensemble, pour une organisation cible qui tient dans la durée, pas seulement sur le papier.", apres=11),
         mk("**Le changement dès la conception.** Coaching, travail en binôme et montée en compétence (OCTO Academy) pour que vos équipes s'approprient ce qui est mis en place.")]
    tb(s, lx + 0.25, ly + 0.25, lw - 0.5, P, size=11, h=lh - 0.4)
    # bulles decalees (forme de la page « Pourquoi choisir OCTO ? » de la proposition Boulanger)
    B = [("La culture du « faire »", 5.95, False), ("Une approche systémique", 6.4, False), ("Le changement dès la conception", 6.85, True)]
    bh = 1.0
    for i, (t, bx, acc) in enumerate(B):
        by = ly + i * (bh + 0.15)
        forme(s, MSO_SHAPE.ROUND_2_DIAG_RECTANGLE, bx, by, X1 - bx, bh, NAVY if acc else BLANC, NAVY, adj=[0.5, 0.0])
        tb(s, bx + 0.25, by, X1 - bx - 0.5, [{"t": t, "gras": True}], size=10.5, couleur=BLANC if acc else NAVY, h=bh, ancre="m", align="c", lsp=1.05)
    bandeau(s, Y0 + 3.55, "Résultat attendu : des équipes RPG autonomes sur les mécanismes mis en place (RACI, scorecards, critères d'acceptation).", size=9.5, h=0.45)


def conv_ia(ctx):
    s = ctx.nouvelle("Notre conviction sur l'IA : augmenter le consultant et rendre le client autonome")
    gap = 0.5
    pw = (W - gap) / 2
    py, ph = Y0 + 0.05, 3.15
    L = [mk("**Assistance, pas délégation.** L'IA accélère l'analyse documentaire, l'exploration du code et la synthèse des entretiens ; l'analyse et la recommandation restent au consultant."),
         mk("**Du temps rendu au terrain.** Le temps gagné va aux ateliers, aux entretiens et à la validation des faits avec les équipes."),
         mk("**Rien de non vérifié dans un livrable.** Chaque production assistée est relue et rattachée à sa source.")]
    Rr = [mk("**Un cadre d'usage clair.** Quelles données, quels outils, quelles règles : décidé avec RPG, dans le périmètre que vous validez."),
          mk("**Des pratiques réutilisables.** Spécifications, critères d'acceptation et tests (SDD) que les équipes RPG reprennent à leur compte."),
          mk("**Des gains mesurés, pas supposés.** Temps libéré sur le RUN et la documentation, suivi par des indicateurs partagés.")]
    for k, (titre, sous, paras) in enumerate([("Pour le consultant", "Un levier, pas un substitut", L), ("Pour RPG", "Une capacité qui reste chez vous", Rr)]):
        px = X0 + k * (pw + gap)
        acc = (k == 0)
        carte(s, px, py, pw, ph, fill=NAVY if acc else BLANC, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.09
        s.shapes[-1].adjustments[1] = 0
        coul = BLANC if acc else NAVY
        tb(s, px + 0.25, py + 0.15, pw - 0.5, [{"t": titre, "gras": True, "size": 13, "apres": 1}, {"t": sous, "size": 9.5}], couleur=coul, h=0.6)
        trait(s, px + 0.25, py + 0.78, px + pw - 0.25, py + 0.78, couleur=CYAN if acc else GRIS3, lw=1)
        tb(s, px + 0.25, py + 0.92, pw - 0.5, [dict(p, apres=7) for p in paras], size=10, couleur=coul, h=ph - 1.05)
    goutte_ic(s, X0 + pw + gap / 2 - 0.34, py + 1.2, 0.68, "cerveau")
    bandeau_ic(s, py + ph + 0.2, "Une IA proportionnée : au service de la qualité de l'audit et de l'autonomie des équipes RPG, jamais un argument en soi.", "cerveau", accent=True)


def conv_horizons(ctx):
    s = ctx.nouvelle("Désendettement, décommissionnement et innovation se séquencent en trois horizons")
    H_ = [("Court terme", "Désendettement", "Traiter la dette technique qui alimente le RUN.", "Moins d'incidents récurrents"),
          ("Moyen terme", "Décommissionnement et obsolescence", "Retirer ce qui n'a plus de valeur, renouveler ce qui vieillit.", "Un parc allégé et à jour"),
          ("Long terme", "Innovation", "Réinvestir la capacité libérée dans de nouveaux usages.", "De la capacité pour innover")]
    gap = 0.12
    cw = (W - 2 * gap) / 3
    fills = [GRIS1, GRIS3, NAVY]
    ys = [Y0 + 0.75, Y0 + 0.4, Y0 + 0.05]  # marches ascendantes : la capacite libree monte
    ytxt = Y0 + 1.45
    for i, (hz, t, d, r) in enumerate(H_):
        cx = X0 + i * (cw + gap)
        forme(s, MSO_SHAPE.PENTAGON, cx, ys[i], cw, 0.6, fills[i], None, adj=[0.3])
        tb(s, cx + 0.2, ys[i], cw - 0.6, [{"t": hz, "gras": True}], size=11, couleur=BLANC if i == 2 else NAVY, h=0.6, ancre="m", lsp=1.0)
        goutte(s, cx + cw - 0.62, ys[i] + 0.1, 0.4, str(i + 1), fill=CYAN, couleur=NAVY, size=10)
        pointille(s, cx + 0.3, ys[i] + 0.6, cx + 0.3, ytxt)
        disque(s, cx + 0.22, ytxt - 0.04, 0.16, fill=CYAN, ligne=NAVY)
        carte(s, cx, ytxt + 0.12, cw - 0.0, 1.55, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.08
        s.shapes[-1].adjustments[1] = 0
        tb(s, cx + 0.15, ytxt + 0.25, cw - 0.3, [{"t": t, "gras": True, "size": 11.5, "apres": 4}, {"t": d, "size": 9.5}], size=9.5, h=0.85)
        pilule(s, cx + 0.15, ytxt + 0.12 + 1.55 - 0.46, cw - 0.3, 0.32, r, fill=BLANC, size=8.5, ligne=NAVY)
    bandeau_ic(s, Y0 + 3.3, "Chaque horizon libère la capacité nécessaire au suivant : le désendettement finance le décommissionnement, qui finance l'innovation.", "cycle", accent=True)


def dem_quatre_phases(ctx):
    s = ctx.nouvelle("Notre proposition de démarche : une étude flash réalisée en quatre phases")
    cols = [("1. Lancement", [mk("**Kick-off**", apres=4)] + puces(["Objectifs et enjeux de la mission pour RPG", "Planning, rendez-vous et intervenants côté RPG", "Logistique, accès à la documentation et au code"])),
            ("2. Analyse", [mk("**Comprendre l'écosystème**", apres=4)] + puces(["Analyse documentaire : architecture, technologies, versioning", "Ateliers (cf. « Ateliers proposés »)", "Difficultés rencontrées, ambitions métier et évolutions demandées"])),
            ("3. Cible", [mk("**Ateliers sur la cible commune des deux équipes**", apres=4)] + puces(["Gouvernance", "Processus build", "Pratiques de développement", "Gestion et transfert des connaissances", "Pratiques agentiques", "Estimations, priorisation, roadmap"])),
            ("4. Restitution", [mk("**Pré-restitution**", apres=3)] + puces(["Éléments mis en évidence", "Préconisations au regard de l'état de l'art", "Remarques et questions"]) + [mk("**Restitution finale**", apres=3)] + puces(["Livrables et conclusions", "Recommandations, livraison finale"]))]
    cols = [(a, b, ic) for (a, b), ic in zip(cols, ["calendrier", "loupe", "cible", "liste"])]
    colonnes_onglets(s, X0, Y0 + 0.05, W, 3.25, cols, size=9.5, tab_size=10, accent=2)
    bandeau(s, Y0 + 3.45, "Quatre phases enchaînées, chacune validée par RPG avant la suivante.", size=9.5, h=0.38)


def dem_cinq_phases(ctx):
    s = ctx.nouvelle("Cinq phases, du cadrage à la trajectoire de transformation")
    ph = [("Cadrage", "Périmètre, interlocuteurs, données, planning. **Dossier de cadrage validé.**", "Kick-off, plan de collecte, pré-kickoff (1 h)", "2 semaines"),
          ("Diagnostic", "Organisation, services, processus RUN / BUILD, capacités, pilotage.", "Entretiens, analyse des données, ateliers produit, architecture, build, code, pilotage, run", "3 semaines"),
          ("Risques", "Cartographie des risques organisationnels et opérationnels.", "Revue des risques avec le sponsor", "2 semaines"),
          ("Scénarios cibles", "**2 à 3 scénarios comparés** sur une grille explicite, recommandation.", "Trois ateliers de 2 h : processus et organisation, agentique, synthèse", "3 semaines"),
          ("Trajectoire", "Actions immédiates, de consolidation, structurantes.", "Feuille de route, restitution finale (2 h)", "2 semaines")]
    lab = 0.34
    gx = X0 + lab + 0.08
    cw = (X1 - gx) / 5
    yh, th = Y0 + 0.5, 0.36
    rows = [("Objectif", 0.95), ("Activités", 1.3), ("Durée", 0.42)]
    ytop = yh + th
    hb = sum(h for _, h in rows)
    carte(s, gx, ytop, X1 - gx, hb, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.05
    s.shapes[-1].adjustments[1] = 0
    yy = ytop
    for k, (nom, h) in enumerate(rows):
        etiquette_verticale(s, X0, yy + 0.03, lab, h - 0.06, nom, size=8.5)
        if k:
            trait(s, gx, yy, X1, yy, couleur=GRIS3, dash=MSO_LINE.ROUND_DOT)
        yy += h
    for i, (t, d, a, du) in enumerate(ph):
        cx = gx + i * cw
        forme(s, MSO_SHAPE.ROUND_2_SAME_RECTANGLE, cx, yh, cw, th, CYAN if i == 3 else NAVY, None if i != 3 else NAVY, adj=[0.5, 0])
        tb(s, cx + 0.05, yh, cw - 0.1, [{"t": f"{i + 1}. {t}", "gras": True}], size=9.5, couleur=NAVY if i == 3 else BLANC, h=th, ancre="m", align="c", lsp=1.0)
        goutte_ic(s, cx + cw / 2 - 0.25, Y0 - 0.03, 0.5, ["liste", "loupe", "alerte", "panneau", "parcours"][i])
        if i:
            trait(s, cx, ytop, cx, ytop + hb)
        y2 = ytop
        for k, txt in enumerate([mk(d), mk(a), mk("**" + du + "**")]):
            tb(s, cx + 0.1, y2 + 0.08, cw - 0.2, [txt], size=8.5, h=rows[k][1] - 0.1, ancre="m" if k == 2 else "t")
            y2 += rows[k][1]
    tb(s, X0, ytop + hb + 0.12, W, [mk("Chaque phase se clôt par **une validation de RPG** : on n'engage la suivante qu'avec des faits partagés. Durées indicatives par phase (douze semaines de travail cumulées) ; les phases se chevauchent dans le planning de neuf semaines calendaires ; à confirmer au cadrage.")], size=8.5, couleur=MUTED, h=0.4)



# ---------------------------------------------------------------- v8 : icones OCTO (jeu des decks VSCode9) ---------------------------------------
ICO = os.path.join(IMG, "icones")


def icone(s, nom, cx, cy, d):
    """Icone OCTO (PNG navy + cyan) centree en (cx, cy), contenue dans un carre de cote d."""
    from PIL import Image
    fichier = os.path.join(ICO, nom + ".png")
    w, h = Image.open(fichier).size
    k = d / max(w, h)
    s.shapes.add_picture(fichier, E_(cx - w * k / 2), E_(cy - h * k / 2), E_(w * k), E_(h * k))


def goutte_ic(s, x, y, d, nom):
    """Goutte blanche a contour navy portant une icone (la pointe est en haut a droite : l'icone est decalee)."""
    forme(s, MSO_SHAPE.TEAR, x, y, d, d, BLANC, NAVY)
    icone(s, nom, x + d * 0.47, y + d * 0.53, d * 0.66)


def bandeau_ic(s, y, texte, nom, accent=False, size=9.5, h=0.52, x=X0, w=W):
    """Bandeau de conclusion avec pastille-icone a gauche (forme des pages de synthese des decks VSCode9)."""
    carte(s, x, y, w, h, fill=CYAN if accent else BLANC, ligne=None if accent else NAVY, r=0.1)
    d = h - 0.12
    disque(s, x + 0.12, y + 0.06, d, fill=BLANC, ligne=NAVY)
    icone(s, nom, x + 0.12 + d / 2, y + h / 2, d * 0.62)
    tb(s, x + d + 0.35, y, w - d - 0.6, [texte], size=size, h=h, ancre="m")
    return y + h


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
    for f in (pq_en_bref, pq_octo, pq_bout_en_bout, pq_faire):
        f(ctx)
    chap(2)
    for f in (conv_risques, conv_orga, conv_tech, conv_ia, conv_horizons):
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
