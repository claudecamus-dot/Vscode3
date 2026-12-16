"""[v2 : + convictions orga & gouvernance et TECH, remarques du PPT importé (1)] Delta « RPG — audit organisationnel des équipes Data : proposition » : deck NEUF construit sur le template OCTO vierge.

    py deck_delta/deck.py delta_RPG_data --sortie "<chemin>.pptx" --sans-rendu      (depuis docs/cadrage-ppt/)

Voie retenue : BASE = template-octo.pptx (chemin) ; des ops `supprimer` ne conservent que la couverture et deux intercalaires du template (leur cadre photo en goutte et
leur numerotation natifs) ; une ETAPE de dessin declare ces trois slides, copie les intercalaires, ajoute les slides de contenu sur le layout natif
« 04 - Titre seul » et range le tout. Source du fond : docs/Livrables 1/Imports/analyse_strategique_consultation_RPG_Data.md (paragraphes cites en commentaire).
Charte : navy encre, cyan en aplat seulement (jamais en texte), « un sur N en accent », traits 0,75 pt, aucune ombre, aucun italique ; un chapitre se cite par son NOM.
Reserves de la source reprises sur les slides : hypotheses != constats ; scenarios A/B/C = hypotheses de travail ; enveloppe 45-65 JH, ponderations, exemple a
100 unites = ILLUSTRATIFS ; date de remise du 28 novembre 2026 depassee = a confirmer. Aucun nom, prix, reference ou resultat chiffre invente.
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
from rpg_dessin import bandeau, carte, disque, goutte, larg, lignes, onglet, pilule, pointille, tableau, tag, tb, trait

TEMPLATE = os.path.join(deck_base.RACINE, "docs", "cadrage-ppt", "template-octo.pptx")
BASE = TEMPLATE
NOTE = "Deck neuf RPG (audit organisationnel Data) depuis le template OCTO ; rendu à regarder, non validé"
_ids = [s.slide_id for s in Presentation(TEMPLATE).slides]
ID_COUV, ID_CH_A, ID_CH_B = f"id:{_ids[0]}", f"id:{_ids[2]}", f"id:{_ids[4]}"
OPS = [{"slide": f"id:{i}", "op": "supprimer"} for k, i in enumerate(_ids) if k not in (0, 2, 4)]

IMG = os.path.join(deck_base.RACINE, "docs", "cadrage-ppt", "_img")
PHOTOS = {"Contexte et demande": "chap_riverdelta_5_900x900.jpg", "Conviction OCTO": "chap_mountains_900x900.jpg",
          "Démarche globale": "chap_canyon_900x900.jpg", "Démarche détaillée": "chap_forest_0_900x939.jpg"}
CHAPITRES = ["Contexte et demande", "Conviction OCTO", "Démarche globale", "Démarche détaillée"]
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


# ---------------------------------------------------------------- couverture, sommaire, intercalaires --------------------------------------
def couverture(ctx, sl):
    ph = {p.placeholder_format.idx: p for p in sl.placeholders}
    deck_draw.set_run(ph[0], "Audit organisationnel des équipes Data")
    deck_draw.set_run(ph[1], "Proposition de démarche pour RPG France et Belgique")
    deck_draw.set_run(ph[2], "12.2026")
    deck_draw.set_run(ph[3], "Version de travail")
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


def intercalaire(ctx, modele, nom, num, copie=True):
    if copie:
        sl = ctx.copy(modele)
    else:
        sl = modele
    ph = {p.placeholder_format.idx: p for p in sl.placeholders}
    deck_draw.set_run(ph[0], nom)
    deck_draw.set_run(ph[1], num)
    photo(sl, os.path.join(IMG, PHOTOS[nom]))
    ctx.ordre.append(sl)


def sommaire(ctx):
    s = ctx.nouvelle("Quatre temps mènent de la demande de RPG à une mission prête à décider")
    contenu = [
        ("Contexte et demande", ["Ce que RPG demande et les cinq décisions à éclairer", "Tensions sous-jacentes (hypothèses)", "Points à clarifier avant tout chiffrage"]),
        ("Conviction OCTO", ["Positionnement et convictions", "Trois scénarios MIRA/BRAVE à arbitrer", "Approche produit et coachs augmentés par l'IA"]),
        ("Démarche globale", ["Cinq phases, onze livrables, calendrier", "Gouvernance de mission", "Forfait, options et enveloppe illustrative"]),
        ("Démarche détaillée", ["Travaux et sorties de chaque phase", "BUILD-to-RUN, transférabilité, RACI", "Capacité, scorecard, risques, trajectoire"]),
    ]
    n = 4
    gap = 0.15
    cw = (W - gap * 3) / n
    for i, (nom, pts) in enumerate(contenu):
        cx = X0 + i * (cw + gap)
        carte(s, cx, Y0, cw, 3.7, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        goutte(s, cx + 0.2, Y0 + 0.2, 0.55, f"0{i + 1}", fill=CYAN if i == 0 else NAVY, couleur=NAVY if i == 0 else BLANC, size=12)
        tb(s, cx + 0.2, Y0 + 0.98, cw - 0.4, [nom], size=13, gras=True, h=0.6)
        trait(s, cx + 0.2, Y0 + 1.62, cx + cw - 0.2, Y0 + 1.62)
        tb(s, cx + 0.2, Y0 + 1.8, cw - 0.4, [{"t": p, "puce": True} for p in pts], size=10.5, apres=8, h=1.85)


# ---------------------------------------------------------------- contexte et demande ---------------------------------------------------------
def ctx_demande(ctx):
    s = ctx.nouvelle("RPG veut sécuriser le RUN Data sans freiner la transformation portée par Kraken")
    carte(s, X0, Y0, W, 1.2, fill=NAVY, ligne=None, kind=MSO_SHAPE.ROUND_1_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.2
    tb(s, X0 + 0.3, Y0, W - 0.6, [{"t": "La demande en une phrase", "size": 8.5, "gras": True, "couleur": BLANC, "apres": 3},
                                   {"t": "« Comment mettre sous contrôle le RUN Data France/Belgique tout en créant une organisation et un modèle de responsabilités assez clairs pour soutenir le BUILD, la cible MIRA/BRAVE et le programme Kraken, sans dégrader la continuité de service ni perdre la maîtrise des coûts ? »", "size": 10.5, "couleur": BLANC}],
       h=1.2, ancre="m")
    cartes = [("Sécuriser la production", "Le RUN est exposé aux arbitrages projets ; services critiques, couverture et responsabilités sont à sécuriser."),
              ("Rendre les responsabilités explicites", "RUN, BUILD et transverse cohabitent, avec des interfaces croisées ; périmètres explicites et RACI exploitable sont attendus."),
              ("Préparer la délégation vers BRAVE", "La frontière BUILD-to-RUN reste à préciser : contrat de service et critères d'acceptation avant tout transfert."),
              ("Préserver la capacité de transformer", "Kraken, lancé en septembre 2026, mobilise des ressources rares ; la roadmap doit protéger le RUN.")]
    gap = 0.15
    cw = (W - 3 * gap) / 4
    y = Y0 + 1.4
    for i, (t, d) in enumerate(cartes):
        cx = X0 + i * (cw + gap)
        carte(s, cx, y, cw, 1.7, fill=CYAN if i == 3 else BLANC, ligne=NAVY if i != 3 else None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        tb(s, cx + 0.15, y + 0.14, cw - 0.3, [{"t": t, "gras": True, "size": 10.5, "apres": 4}, {"t": d, "size": 9}], h=1.5)
    tb(s, X0, y + 1.85, W, [{"runs": [("Repères. ", {"gras": True}), ("RUN : exploitation courante des services. BUILD : construction et évolution. MIRA et BRAVE : cibles d'organisation que le cahier des charges ne définit pas (voir les points à clarifier). RACI : matrice qui désigne qui réalise (R), qui décide (A, accountable), qui est consulté (C) et qui est informé (I).", {})]}],
       size=8.5, couleur=MUTED, h=0.5)


def ctx_decisions(ctx):
    s = ctx.nouvelle("L'audit doit éclairer cinq décisions, pas seulement décrire l'existant")
    rangees_numerotees(s, [
        ("Quels services Data protéger en priorité ?", "Criticité métier, niveaux de service attendus, risques de rupture."),
        ("Qui est responsable de quoi, de bout en bout ?", "Propriété du service, exploitation, résolution experte, évolutions, sécurité, architecture, gouvernance."),
        ("Quelle capacité est réellement disponible pour le RUN et le BUILD ?", "Au-delà des imputations déclaratives : charge récurrente, interruptions, capacité non planifiée, points de saturation."),
        ("Quelles activités transférer à BRAVE, et à quelles conditions ?", "Frontières de responsabilité, critères d'éligibilité, prérequis, engagements, mécanismes de retour arrière."),
        ("Quel modèle cible retenir, et comment y parvenir ?", "Deux à trois scénarios concrets comparés ; trajectoire, coût, risques et premiers jalons."),
    ], accent=4)


def ctx_frontieres(ctx):
    s = ctx.nouvelle("Huit cas frontières entre RUN et BUILD doivent devenir décidables par des règles explicites")
    rows = [
        ["Anomalie ou évolution", "Un écart au service convenu est-il corrigé, ou la promesse modifiée ?", "Correctif d'un service existant : RUN ; nouvelle capacité métier : BUILD, sauf petits changements"],
        ["Maintenance évolutive ou projet", "L'activité change-t-elle le périmètre, le risque ou la valeur ?", "Seuils de coût, complexité, dépendances et impacts définis collectivement"],
        ["Automatisation du RUN", "Qui finance et réalise ce qui réduit le travail récurrent ?", "Backlog de fiabilité dédié, capacité réservée, arbitrage selon valeur et risque"],
        ["Réduction de dette technique", "Maintenance ou investissement ?", "Classer selon objectif, criticité, récurrence, impact ; ne pas masquer la dette dans le RUN"],
        ["Hypercare", "Quand le projet cesse-t-il d'être responsable ?", "Durée, critères de sortie et responsabilités de crise formalisés"],
        ["Mise en production", "Qui donne l'accord d'acceptation opérationnelle ?", "Checklist et décision tracée, avec possibilité de refus motivé"],
        ["Contribution du RUN à un projet", "Comment éviter de sacrifier la production ?", "Capacité dédiée, réservation anticipée, droit d'escalade en cas d'incident critique"],
        ["Demandes métiers hors projet", "Service standard, petite évolution ou nouvelle demande produit ?", "Catalogue, typologie, seuils et file de priorisation partagés"],
    ]
    b = tableau(s, X0, Y0, [2.0, 3.0, 3.53], ["Cas frontière", "Question de décision à formaliser", "Règle de départ à tester"], rows, size=8.5, mini=0.3, h_max=3.7, pad_v=0.04)
    tb(s, X0, b + 0.12, W, [{"runs": [("Argument clé : ", {"gras": True}), ("la séparation des responsabilités doit être opérationnelle et contractuelle, pas seulement comptable ou organigrammique. Hypercare : suivi renforcé d'un service après sa mise en production.", {})]}], size=9, h=0.45)
    tb(s, X0, Y1 - 0.02, W, ["Hypercare : suivi renforcé d'un service après sa mise en production."], size=8, couleur=MUTED, h=0.2) if False else None


def ctx_tensions(ctx):
    s = ctx.nouvelle("Six tensions expliquent la demande, mais ce sont des hypothèses à confirmer en entretien")
    tag(s, X0, Y0 - 0.02, "INTERPRÉTATION STRATÉGIQUE, PAS UN CONSTAT D'AUDIT")
    T = [
        ("La production concurrence les projets", "le RUN s'exécute par interruptions plutôt que sur une capacité planifiée.", "mesurer la charge RUN incompressible, puis protéger les services selon leur criticité."),
        ("La cible MIRA/BRAVE est orientée, pas encore opérable", "l'intention est fixée ; responsabilités, sourcing et critères de transfert restent à stabiliser.", "définir d'abord services et aptitude à exploiter, comparer ensuite les variantes."),
        ("La transversalité France/Belgique crée des coûts cachés", "des décisions se prennent selon le pays ou les personnes, sans cadre commun.", "harmoniser catalogue, incidents, règles BUILD-to-RUN, indicateurs ; garder local le légal, le métier, les horaires."),
        ("La capacité annoncée n'est pas la capacité utile", "les données de temps et d'imputation sont partielles ou hétérogènes.", "construire une base de capacité réconciliée avant toute décision sur les effectifs."),
        ("La dépendance aux personnes et aux fournisseurs menace le transfert", "certains services ne sont pas transférables sans reconstituer connaissances, accès et escalades.", "évaluer la transférabilité service par service, pas en « tout ou rien »."),
        ("La qualité Data dépasse la disponibilité de la plateforme", "les indicateurs actuels sont peut-être centrés sur les tickets et les composants techniques.", "ajouter fraîcheur, complétude, exactitude et réussite des pipelines au pilotage du RUN."),
    ]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    top = Y0 + 0.32
    ch = (Y1 - top - gap) / 2
    for i, (t, hyp, rep) in enumerate(T):
        cx = X0 + (i % 3) * (cw + gap)
        cy = top + (i // 3) * (ch + gap)
        carte(s, cx, cy, cw, ch, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.1
        s.shapes[-1].adjustments[1] = 0
        goutte(s, cx + 0.12, cy + 0.12, 0.34, str(i + 1), size=9)
        tb(s, cx + 0.56, cy + 0.08, cw - 0.68, [t], size=9.5, gras=True, h=0.52, ancre="m", lsp=1.0)
        tb(s, cx + 0.14, cy + 0.66, cw - 0.28, [{"runs": [("Hypothèse : ", {"gras": True}), (hyp, {})], "apres": 4},
                                                {"runs": [("Réponse : ", {"gras": True}), (rep, {})]}], size=8.5, h=ch - 0.7)


def ctx_clarifier(ctx):
    s = ctx.nouvelle("Quatre points critiques conditionnent le périmètre, le prix et la recevabilité de l'offre")
    P = [
        ("Périmètre : trois équipes annoncées, deux détaillées", "Le texte annonce trois équipes (p. 3) mais n'en détaille que deux (p. 4) ; les SRE (Site Reliability Engineering) figurent en couverture.", "Obtenir la liste nominative des équipes et le degré d'analyse des SRE avant chiffrage ferme."),
        ("MIRA et BRAVE ne sont pas définis", "Impossible de concevoir un modèle de délégation sans connaître mandats et limites.", "Demander mandats, catalogue BRAVE, droits de décision, modèle de facturation et niveaux de service existants."),
        ("Date de remise du 28 novembre 2026 : passée, à confirmer", "La remise annoncée est dépassée au 2 décembre 2026 ; les soutenances sont prévues la première semaine de décembre.", "Confirmer immédiatement avec RPG la recevabilité d'une réponse et le calendrier de soutenance."),
        ("Critères d'évaluation des offres absents", "Annoncés au sommaire, ils manquent au corps du cahier des charges : pondération prix, méthode, équipe inconnue.", "Solliciter la grille et les modalités d'évaluation officielles."),
    ]
    gap = 0.15
    cw = (W - gap) / 2
    ch = 1.58
    for i, (t, c, p) in enumerate(P):
        cx = X0 + (i % 2) * (cw + gap)
        cy = Y0 + (i // 2) * (ch + gap)
        acc = i == 2
        carte(s, cx, cy, cw, ch, fill=CYAN if acc else BLANC, ligne=None if acc else NAVY, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.1
        s.shapes[-1].adjustments[1] = 0
        tb(s, cx + 0.2, cy + 0.12, cw - 0.4, [{"t": t, "gras": True, "size": 10.5, "apres": 4},
                                              {"runs": [("Constat : ", {"gras": True}), (c, {})], "apres": 3},
                                              {"runs": [("Position : ", {"gras": True}), (p, {})]}], size=9, h=ch - 0.2)
    y = Y0 + 2 * ch + gap + 0.1
    bandeau(s, y, "Priorité élevée : volumétrie inconnue, disponibilité des données « sous réserve », engagement des managers et articulation avec les jalons Kraken. Un forfait crédible énonce volumes, échantillonnage et points de validation, sans réduire silencieusement le périmètre.", size=9, h=0.62)


# ---------------------------------------------------------------- conviction OCTO -----------------------------------------------------------------
def conv_positionnement(ctx):
    s = ctx.nouvelle("Notre positionnement : un audit décisionnel et la conception d'un modèle d'exploitation Data fiable")
    tb(s, X0, Y0 - 0.02, W, [{"t": "L'audit ne vaut que par les décisions qu'il permet de prendre et la transition qu'il sécurise.", "size": 11, "gras": True}], h=0.4)
    piliers = [("Objectiver", "Mesurer le fonctionnement réel des services, la capacité, les coûts et les dépendances."),
               ("Concevoir", "Co-construire plusieurs modèles d'exploitation compatibles MIRA/BRAVE, comparés selon des critères explicites."),
               ("Sécuriser", "Préparer une trajectoire progressive : critères de transférabilité, décisions, responsables, indicateurs de résultat.")]
    gap = 0.15
    cw = (W - 2 * gap) / 3
    y = Y0 + 0.4
    for i, (t, d) in enumerate(piliers):
        cx = X0 + i * (cw + gap)
        carte(s, cx, y, cw, 1.75, fill=NAVY if i == 1 else BLANC, ligne=None if i == 1 else NAVY, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        coul = BLANC if i == 1 else NAVY
        goutte(s, cx + 0.2, y + 0.18, 0.42, str(i + 1), fill=CYAN, couleur=NAVY, size=11)
        tb(s, cx + 0.75, y + 0.18, cw - 0.9, [t], size=13, gras=True, couleur=coul, h=0.42, ancre="m")
        tb(s, cx + 0.2, y + 0.72, cw - 0.4, [d], size=9.5, couleur=coul, h=1.0)
    y2 = y + 1.75 + 0.15
    carte(s, X0, y2, W, 1.1, kind=MSO_SHAPE.ROUND_1_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.2
    tb(s, X0 + 0.25, y2, W - 0.5, [{"t": "Proposition de valeur", "size": 8.5, "gras": True, "apres": 3},
                                    {"t": "« En huit à neuf semaines calendaires environ, nous transformons un paysage RUN/BUILD difficile à lire en décisions démontrables : services critiques et risques priorisés, capacité objectivée, responsabilités de bout en bout, deux à trois modèles MIRA/BRAVE évalués, puis trajectoire de bascule sécurisée et chiffrable. »", "size": 9.5}], h=1.1, ancre="m")
    tb(s, X0, y2 + 1.17, W, [{"runs": [("Promesse d'approche, non garantie. ", {"gras": True}), ("Durée et amélioration opérationnelle ne sont pas garanties : calendrier, moyens, données et périmètre restent à confirmer.", {})]}], size=8.5, couleur=MUTED, h=0.3)


ARGS = [
    ("Nous partons des services critiques, pas de l'organigramme", "Cartographie : services, criticité, propriétaire, chaîne technique, couverture de support, risques, dépendances.", "Des arbitrages justifiés par les impacts métier et la continuité d'activité."),
    ("Nous rendons la capacité RUN visible et défendable", "Rapprochement des temps, incidents, astreintes, activités récurrentes, changements et échantillons observés.", "Un dialogue factuel sur la capacité incompressible, la marge d'imprévu et la disponibilité pour Kraken."),
    ("Nous clarifions la responsabilité de bout en bout, même déléguée", "RACI par activité et par scénario, modèle d'escalade, responsable de service, engagements fournisseurs.", "Fin des « trous dans la raquette » et des renvois de responsabilité."),
    ("Nous sécurisons le BUILD-to-RUN avant d'accélérer le BUILD", "Dossier d'exploitabilité, critères d'acceptation, hypercare (suivi renforcé après mise en production), critères de sortie.", "Moins de dette d'exploitation transférée, des projets plus prévisibles."),
    ("Nous proposons de vrais choix, pas un scénario décidé à l'avance", "Trois scénarios distincts, grille multicritère pondérée, coûts et risques, recommandation motivée.", "Arbitrer sur des compromis visibles plutôt que valider un organigramme théorique."),
    ("Notre trajectoire protège Kraken et les équipes", "Feuille de route : quick wins, dépendances Kraken, charge de transformation, séquences de bascule par service.", "Éviter la double surcharge, préserver les compétences clés, limiter les régressions."),
    ("Nous produisons des mécanismes qui vivent après l'audit", "Matrices réutilisables, registre de décisions, scorecards de fiabilité et de capacité, backlog d'actions priorisées.", "Appropriation interne, pilotage régulier, moindre dépendance au cabinet."),
]


def conv_args_a(ctx):
    s = ctx.nouvelle("Quatre arguments ancrent la mission dans les services, la capacité et les responsabilités")
    entetes = [f"{i + 1}. " + a[0] for i, a in enumerate(ARGS[:4])]
    conv = ["Réorganiser sans identifier les services à protéger déplace les risques au lieu de les réduire.",
            "Une répartition déclarative des personnes entre RUN et BUILD ne suffit pas à protéger la production.",
            "Déléguer à BRAVE n'efface ni la responsabilité de service ni le besoin d'expertise.",
            "L'industrialisation commence avant la mise en production, pas après un incident."]
    blocs = [[("Conviction", conv[i]), ("Preuve à proposer", a[1]), ("Bénéfice pour RPG", a[2])] for i, a in enumerate(ARGS[:4])]
    colonnes_cartes(s, entetes, blocs, h=3.4, accent=0, size=8.5)
    bandeau(s, Y0 + 3.4 + 0.2, "« La séparation RUN/BUILD n'est pas notre point de départ : c'est la conséquence d'une responsabilité de service clarifiée. »", accent=True, size=9.5, h=0.4)


def conv_args_b(ctx):
    s = ctx.nouvelle("Trois arguments rendent les choix réels, la trajectoire sûre et les acquis durables")
    rh = (Y1 - Y0 - 0.3) / 3
    for k, (a, pr, be) in enumerate(ARGS[4:]):
        y = Y0 + k * (rh + 0.15)
        carte(s, X0, y, 3.0, rh, fill=NAVY if k == 2 else CYAN, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE) if False else None
        carte(s, X0, y, 2.9, rh, fill=NAVY, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        goutte(s, X0 + 0.18, y + (rh - 0.42) / 2, 0.42, str(k + 5), fill=CYAN, couleur=NAVY, size=11)
        tb(s, X0 + 0.75, y, 2.0, [a], size=10.5, gras=True, couleur=BLANC, h=rh, ancre="m")
        cx = X0 + 3.1
        carte(s, cx, y, W - 3.1, rh)
        tb(s, cx + 0.2, y, 2.7, [{"t": "Preuve à proposer", "gras": True, "apres": 2}, pr], size=9, h=rh, ancre="m")
        trait(s, cx + 3.1, y + 0.15, cx + 3.1, y + rh - 0.15)
        tb(s, cx + 3.3, y, W - 3.1 - 3.5, [{"t": "Bénéfice pour RPG", "gras": True, "apres": 2}, be], size=9, h=rh, ancre="m")


def conv_orga(ctx):
    s = ctx.nouvelle("Sept convictions d'organisation et de gouvernance protègent la continuité de service")
    items = [
        ("La continuité de service est primordiale", "Back-up organisé sur les activités RUN et sur les compétences critiques ; sécurité de service."),
        ("Transparence et visibilité sur le RUN comme sur le BUILD", "Les priorités sont prises en responsabilité ; les backlogs RUN, dette technique et BUILD sont distingués."),
        ("Le RUN est sanctuarisé", "La sécurité du RUN prime en situation de conflit opérationnel ; la capacité RUN est visible, mesurée et protégée."),
        ("Gouvernance et responsabilités claires", "Un responsable identifié par service critique ; responsabilités explicites France et Belgique ; rien n'est intégralement délégué aux fournisseurs."),
        ("La mesure avant tout", "KPI de delivery restitués à la gouvernance ; satisfaction des utilisateurs (NPS, questionnaire) ; indicateurs de fiabilité, pas seulement de volume."),
        ("Le SDD (Spec-Driven Development) comme cible", "La spécification pilote la réalisation, par des développeurs ou une solution agentic ; mise en production sous critères d'acceptation du RUN."),
        ("Une gouvernance efficace et simple", "Décisions éclairées par la mesure et les faits (KPI et roadmap) ; organisation cible compatible avec les contraintes budgétaires et capacitaires."),
    ]
    rangees_numerotees(s, items, y=Y0, h=0.5, col1=3.0, size_q=10, size_r=9)
    bandeau(s, Y0 + 7 * 0.5 + 0.08, "Sans ces points : éclatement des responsabilités, difficulté à prioriser, capacité à faire et bande passante non sécurisées.", size=9, h=0.38)


def conv_tech(ctx):
    s = ctx.nouvelle("Trois convictions TECH réduisent le RUN à la source et organisent la dette dans le temps")
    items = [
        ("Automatiser le RUN récurrent", "Les tâches répétitives (contrôles, relances, reprises) sont outillées plutôt que portées par des personnes ; la capacité libérée revient à la fiabilité."),
        ("Fiabiliser le BUILD réduit le RUN", "Tests automatisés côté BUILD et côté RUN : moins d'incidents transférés, acceptation par le RUN rejouable à chaque mise en production."),
        ("Une stratégie de désendettement, de décommissionnement et d'obsolescence, ouverte à l'innovation",
         [{"runs": [("Court terme : ", {"gras": True}), ("désendettement du socle existant.", {})], "apres": 2},
          {"runs": [("Moyen terme : ", {"gras": True}), ("décommissionnement et traitement de l'obsolescence.", {})], "apres": 2},
          {"runs": [("Long terme : ", {"gras": True}), ("innovation, financée par la capacité libérée.", {})]}]),
    ]
    rangees_numerotees(s, items, y=Y0, col1=3.4, size_q=11, size_r=9.5)


def conv_scenarios(ctx):
    s = ctx.nouvelle("Trois scénarios MIRA/BRAVE sont proposés comme hypothèses de travail pour les ateliers")
    tag(s, X0, Y0 - 0.02, "HYPOTHÈSES DE TRAVAIL, À CONFIRMER UNE FOIS MIRA ET BRAVE DÉFINIS")
    E_ = ["A. RUN centralisé et industrialisé autour de BRAVE", "B. Responsabilité produit de bout en bout, exécution déléguée", "C. Modèle fédéré selon criticité et transférabilité"]
    B = [
        [("Principe", "BRAVE prend l'essentiel de la production standardisable ; MIRA se concentre sur conception, évolutions et expertise."),
         ("Avantages", "Clarté d'exécution, mutualisation, standardisation, lisibilité des coûts."),
         ("Limites", "Plus d'interfaces ; dépendance contractuelle ; perte de connaissance côté BUILD."),
         ("À privilégier si", "Le RUN est largement standardisable et BRAVE maîtrise les technologies Data.")],
        [("Principe", "Des équipes produit restent responsables de bout en bout ; BRAVE exécute un périmètre d'exploitation défini."),
         ("Avantages", "Lien entre valeur et exploitation ; incitation à automatiser."),
         ("Limites", "Forte sollicitation des équipes produit ; maturité des owners exigée."),
         ("À privilégier si", "Les services ont des propriétaires identifiables.")],
        [("Principe", "Hybride par service : BRAVE assure la production industrialisable, le RUN spécialisé reste près des services critiques."),
         ("Avantages", "Moindre risque de rupture ; transition pragmatique ; apprentissage progressif."),
         ("Limites", "Gouvernance plus complexe ; double fonctionnement coûteux ; exceptions durables."),
         ("À privilégier si", "La maturité est hétérogène et Kraken limite le risque d'une bascule rapide.")],
    ]
    colonnes_cartes(s, E_, B, y=Y0 + 0.3, h=Y1 - Y0 - 0.3, accent=None, size=9)


def conv_grille(ctx):
    s = ctx.nouvelle("Une grille pondérée, validée avec les décideurs, comparera les scénarios sans en présélectionner un")
    tag(s, X0, Y0 - 0.02, "ILLUSTRATIF : PONDÉRATIONS INITIALES À DISCUTER, SUPPORT D'ATELIER")
    rows = [
        ["Protection immédiate des services critiques", "", "Dépend de la maturité de BRAVE", "Bonne si les équipes produit sont disponibles", "Favorable à une transition progressive"],
        ["Clarté des responsabilités", "", "Forte si contrats et RACI solides", "Forte si ownership explicite", "Forte si la segmentation est bien gouvernée"],
        ["Compatibilité Kraken et charge de transition", "", "Risque de bascule concentrée", "Charge répartie chez les équipes produit", "Déploiement échelonné possible"],
        ["Maîtrise des coûts et des capacités", "", "Mutualisation potentielle", "Transparence par service", "Coût de coexistence temporaire"],
        ["Transférabilité vers BRAVE", "", "Dépend de la standardisation", "Transfert partiel, sous responsabilité produit", "Transfert par vagues selon la préparation"],
        ["Robustesse France/Belgique", "", "Standard commun, adaptation locale à préciser", "Risque de dispersion à piloter", "Adaptabilité forte, gouvernance commune"],
    ]
    poids = [25, 20, 20, 15, 10, 10]
    colw = [1.95, 1.0, 1.86, 1.86, 1.86]
    y0 = Y0 + 0.3
    b = tableau(s, X0, y0, colw, ["Critère", "Poids", "A. RUN centralisé", "B. Responsabilité produit", "C. Modèle fédéré"], rows, size=8.5, mini=0.46, h_max=3.2)
    # barres de poids (piste + remplissage) posees sur la colonne 2, alignees sur les lignes mesurees
    cy = y0 + 0.3
    for i, p in enumerate(poids):
        n = max(len(lignes(rows[i][0], 8.5, True, colw[0] - 0.16)), *(len(lignes(c, 8.5, False, colw[k + 2] - 0.16)) for k, c in enumerate(rows[i][2:])))
        need = max(0.46, n * 8.5 * 1.2 * 1.15 / 72 + 0.14)
        bx = X0 + colw[0] + 0.1
        tb(s, bx, cy, 0.4, [f"{p} %"], size=8.5, gras=True, h=need, ancre="m")
        pilule(s, bx + 0.42, cy + need / 2 - 0.07, 0.5 * p / 25, 0.14, "", fill=CYAN if i == 0 else GRIS2, ligne=None)
        cy += need
    bandeau(s, b + 0.12, "Recommandation provisoire : instruire le scénario C comme hypothèse de transition, comparer sérieusement A et B comme modèles de référence ou d'aboutissement, sans présélectionner le gagnant. Préférence conditionnelle, à confirmer ou infirmer par les faits.", size=9)


def conv_produit(ctx):
    s = ctx.nouvelle("L'approche produit permet de déléguer l'exécution à BRAVE sans perdre la responsabilité de bout en bout")
    # boucle BUILD -> RUN -> apprentissage -> BUILD
    cx0, cy0 = X0, Y0
    tb(s, cx0, cy0, 3.7, [{"t": "Une boucle d'apprentissage à préserver", "gras": True, "size": 10.5}], h=0.25)
    pts = [(cx0 + 0.05, cy0 + 0.4, "BUILD"), (cx0 + 2.35, cy0 + 0.4, "RUN"), (cx0 + 1.2, cy0 + 1.45, "Apprentissage")]
    for i, (x, y, t) in enumerate(pts):
        pilule(s, x, y, 1.3, 0.5, t, fill=CYAN if i == 2 else NAVY, couleur=NAVY if i == 2 else BLANC, size=10, ligne=None)
    trait(s, cx0 + 1.4, cy0 + 0.65, cx0 + 2.3, cy0 + 0.65, fleche=True)
    trait(s, cx0 + 2.85, cy0 + 0.95, cx0 + 2.35, cy0 + 1.42, fleche=True)
    trait(s, cx0 + 1.2, cy0 + 1.6, cx0 + 0.6, cy0 + 0.95, fleche=True)
    tb(s, cx0, cy0 + 2.0, 3.7, [{"t": "Chaque service Data devient un engagement envers des consommateurs identifiés :", "apres": 3},
                                 {"t": "catalogue de services lisible par les métiers", "puce": True},
                                 {"t": "propriétaire responsable du cycle de vie et du coût", "puce": True},
                                 {"t": "engagements de service (SLO, objectifs de niveau de service) fondés sur la consommation réelle", "puce": True},
                                 {"t": "backlog de fiabilité et de dette articulé avec la roadmap", "puce": True}], size=8.5, apres=1, h=1.5)
    # cinq conditions
    xr = X0 + 4.1
    tb(s, xr, Y0, W - 4.1, [{"t": "Cinq conditions d'un modèle produit", "gras": True, "size": 10.5}], h=0.25)
    conds = ["Un responsable de service clairement nommé.", "Des engagements de service et de qualité Data compris par les métiers.",
             "Un contrat d'interface entre la production opérée et l'évolution du service.", "Une capacité explicite pour incidents, fiabilité et dette.",
             "Un droit d'arbitrage aligné sur la criticité du service, pas seulement sur le calendrier des projets."]
    rh = 0.56
    for i, c in enumerate(conds):
        y = Y0 + 0.4 + i * rh
        goutte(s, xr, y + 0.06, 0.4, str(i + 1), size=10)
        tb(s, xr + 0.55, y, W - 4.1 - 0.55, [c], size=9.5, h=rh - 0.04, ancre="m")
    bandeau(s, Y1 - 0.55, "« Nous ne transformons pas une équipe RUN en centre de tickets ; nous renforçons sa capacité à délivrer des services Data fiables, lisibles et pilotables. »", h=0.55, accent=True, size=9.5)


def conv_ia(ctx):
    s = ctx.nouvelle("Des coachs augmentés par l'IA accélèrent la préparation, sous réserve de l'accord de RPG")
    gap = 0.15
    cw = (W - 2 * gap) / 3
    h = 3.3
    cols = [
        ("Ce que l'assistance peut faire", ["Structurer une taxonomie RUN/BUILD sur exemples anonymisés", "Synthétiser des verbatims validés et expurgés", "Repérer trous et doubles responsabilités dans les RACI", "Mettre en forme scénarios, fiches de risque, plans d'action", "Contrôler la cohérence entre chiffres et recommandations"]),
        ("Garde-fous non négociables", ["Accord préalable de RPG sur outils, hébergement et données", "Respect du RGPD et des politiques de sécurité", "Aucun fichier confidentiel dans un outil non approuvé", "Aucun pouvoir d'écriture sur la production, aucune action autonome", "Aucune décision automatisée sur des individus"]),
        ("Positionnement commercial", ["Inclure, si autorisé, une assistance méthodologique à faible risque", "Proposer en option un prototype délimité, sur données synthétiques ou anonymisées", "Valeur de l'offre démontrable sans dépendance à l'IA", "Le consultant garde interprétation, facilitation et recommandations"]),
    ]
    for i, (t, pts) in enumerate(cols):
        cx = X0 + i * (cw + gap)
        carte(s, cx, Y0, cw, h, kind=MSO_SHAPE.ROUND_2_SAME_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.08
        onglet(s, cx, Y0, cw, 0.5, t, fill=CYAN if i == 1 else NAVY, couleur=NAVY if i == 1 else BLANC, size=10)
        tb(s, cx + 0.14, Y0 + 0.68, cw - 0.28, [{"t": p, "puce": True} for p in pts], size=10, apres=8, h=h - 0.75)
    bandeau(s, Y0 + h + 0.15, "Ne pas promettre que l'IA remplace la collecte, la validation humaine ou la compréhension de la culture France/Belgique.", size=9.5)


# ---------------------------------------------------------------- demarche globale ----------------------------------------------------------------
PHASES = [
    ("Cadrer et sécuriser la preuve", "Éliminer les ambiguïtés de périmètre et aligner la gouvernance.", 1, 1),
    ("Diagnostiquer le fonctionnement réel", "Révéler les écarts entre modèle formel et activités réellement exécutées.", 2, 4),
    ("Prioriser les risques et les quick wins", "Distinguer les défauts structurels des menaces immédiates pour la production.", 4, 5),
    ("Co-construire et évaluer les modèles cibles", "Créer une vraie base d'arbitrage pour la cible MIRA/BRAVE.", 5, 7),
    ("Construire la trajectoire et faire décider", "Transformer la cible en décisions et chantiers exécutables.", 7, 9),
]


def glob_phases(ctx):
    s = ctx.nouvelle("En neuf semaines, cinq phases font passer des preuves aux arbitrages puis à la trajectoire")
    gx, gw = 5.15, 4.0
    wk = gw / 9
    for k in range(9):
        tb(s, gx + k * wk, Y0, wk, [str(k + 1)], size=8.5, gras=True, align="c", h=0.2)
    tb(s, X0, Y0, 3, [{"t": "Semaines", "size": 8.5, "couleur": MUTED}], h=0.2)
    trait(s, X0, Y0 + 0.25, X1, Y0 + 0.25)
    rh = 0.58
    for i, (n, o, a, b) in enumerate(PHASES):
        y = Y0 + 0.32 + i * rh
        goutte(s, X0, y + 0.05, 0.4, str(i + 1), fill=CYAN if i == 3 else NAVY, couleur=NAVY if i == 3 else BLANC, size=10)
        tb(s, X0 + 0.55, y, 4.35, [{"t": n, "gras": True, "size": 10, "apres": 1}, {"t": o, "size": 8.5, "couleur": MUTED}], h=rh - 0.04, ancre="m", lsp=1.1)
        for k in range(9):
            if k:
                trait(s, gx + k * wk, y + 0.05, gx + k * wk, y + rh - 0.1, couleur=GRIS2)
        pilule(s, gx + (a - 1) * wk + 0.02, y + 0.12, (b - a + 1) * wk - 0.04, 0.26, f"S{a}" if a == b else f"S{a} à S{b}", fill=CYAN if i == 3 else NAVY, couleur=NAVY if i == 3 else BLANC, size=8, ligne=None)
        if i < 4:
            pointille(s, X0, y + rh - 0.02, X1, y + rh - 0.02)
    y = Y0 + 0.32 + 5 * rh + 0.12
    bandeau(s, y, "Fil conducteur : preuves, arbitrages, trajectoire. Dispositif : un responsable de mission, un expert organisation RUN/BUILD, une expertise DataOps et SRE, un appui capacitaire et financier, une direction de mission ponctuelle ; les rôles peuvent se cumuler.", size=9)


LIVRABLES = [
    ("Document de cadrage", "Valider périmètre, plan de mission, critères d'analyse", [1]),
    ("Cartographie de l'existant", "Qui fait quoi, sur quels services, à quelles interfaces", [2]),
    ("Matrice RUN/BUILD/transverse", "Langage et règles d'arbitrage partagés", [2]),
    ("Analyse capacitaire", "Charge, disponibilité, fragilité et coût", [2]),
    ("RACI actuelle et cible", "Responsables et points de décision clarifiés", [2, 4]),
    ("Diagnostic de maturité", "Pratiques d'exploitation et de gouvernance", [2]),
    ("Cartographie des risques", "Prioriser les menaces pour continuité et transformation", [3]),
    ("Scénarios d'organisation cible", "Comparer des options différentes et réalistes", [4]),
    ("Recommandation finale", "Arbitrer modèle, dimensionnement et gouvernance", [4]),
    ("Feuille de route de transformation", "Actions, responsables, échéances et prérequis", [5]),
    ("Restitution exécutive", "Obtenir les décisions nécessaires à l'exécution", [5]),
]


def glob_livrables(ctx):
    s = ctx.nouvelle("Onze livrables jalonnent les cinq phases ; le RACI est livré deux fois, état actuel puis cible")
    colw = [0.35, 2.4, 2.8]
    ph = ["Cadrage", "Diagnostic", "Risques", "Scénarios", "Roadmap"]
    pw = (W - sum(colw)) / 5
    hh = 0.34
    R.forme(s, MSO_SHAPE.ROUND_2_SAME_RECTANGLE, X0, Y0, W, hh, NAVY, None, adj=[0.3, 0])
    for t, x_, w_ in [("N°", X0, colw[0]), ("Livrable", X0 + colw[0], colw[1]), ("Finalité de décision", X0 + colw[0] + colw[1], colw[2])]:
        tb(s, x_ + 0.08, Y0, w_ - 0.1, [t], size=9, gras=True, couleur=BLANC, h=hh, ancre="m", lsp=1.0)
    for k, p in enumerate(ph):
        tb(s, X0 + sum(colw) + k * pw - 0.03, Y0, pw + 0.06, [p], size=8, gras=True, couleur=BLANC, h=hh, ancre="m", align="c", lsp=1.0)
    rh = (Y1 - Y0 - hh - 0.02) / 11
    for i, (n, f, ps) in enumerate(LIVRABLES):
        y = Y0 + hh + i * rh
        tb(s, X0 + 0.08, y, colw[0] - 0.1, [str(i + 1)], size=8.5, gras=True, h=rh, ancre="m")
        tb(s, X0 + colw[0] + 0.08, y, colw[1] - 0.1, [n], size=8.5, gras=True, h=rh, ancre="m", lsp=1.0)
        tb(s, X0 + colw[0] + colw[1] + 0.08, y, colw[2] - 0.1, [f], size=8.5, h=rh, ancre="m", lsp=1.0)
        for p in ps:
            disque(s, X0 + sum(colw) + (p - 1) * pw + pw / 2 - 0.08, y + rh / 2 - 0.08, 0.16, fill=CYAN if i == 8 else NAVY, ligne=NAVY if i == 8 else None)
        if i < 10:
            pointille(s, X0, y + rh, X1, y + rh)
    trait(s, X0, Y1 - 0.02, X1, Y1 - 0.02)


def glob_calendrier(ctx):
    s = ctx.nouvelle("La restitution exécutive est visée au plus tard à la mi-février 2027")
    J = [("Mi-décembre 2026", "Cadrage, données et plan de collecte", "Go diagnostic"),
         ("Fin décembre à début janvier", "Collecte documentaire et analyses asynchrones, compatibles avec les congés", "Qualité des données connue"),
         ("Janvier 2027, première moitié", "Entretiens, cas réels, capacité et maturité", "Diagnostic factuel partagé"),
         ("Janvier 2027, seconde moitié", "Risques, quick wins, ateliers sur les cibles", "Scénarios comparables"),
         ("Début février 2027", "Recommandation, dimensionnement et roadmap", "Arbitrages préparés"),
         ("Au plus tard mi-février 2027", "Restitution exécutive", "Validation finale")]
    n = len(J)
    cw = W / n
    ly = Y0 + 0.5
    trait(s, X0 + cw / 2, ly, X0 + W - cw / 2, ly, lw=1.5)
    for i, (p, sq, jl) in enumerate(J):
        cx = X0 + i * cw
        disque(s, cx + cw / 2 - 0.12, ly - 0.12, 0.24, fill=CYAN if i == n - 1 else NAVY, ligne=NAVY if i == n - 1 else None)
        tb(s, cx + 0.05, Y0 - 0.02, cw - 0.1, [p], size=8.5, gras=True, align="c", h=0.4, lsp=1.0)
        carte(s, cx + 0.05, ly + 0.3, cw - 0.1, 1.25, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        tb(s, cx + 0.14, ly + 0.4, cw - 0.28, [sq], size=9.5, h=1.3)
        pilule(s, cx + 0.05, ly + 1.75, cw - 0.1, 0.5, jl, fill=CYAN if i == n - 1 else BLANC, size=8.5)
    tb(s, X0, ly + 1.75, 2, [{"t": "Jalon", "size": 8, "gras": True, "couleur": MUTED}], h=0.2) if False else None
    bandeau(s, Y0 + 2.85 + 0.1, "Ce calendrier décrit la mission souhaitée, pas un accord de participation à la consultation : la date de remise annoncée, le 28 novembre 2026, est passée et reste à confirmer avec RPG.", size=9.5, accent=False)


def glob_gouvernance(ctx):
    s = ctx.nouvelle("Quatre instances cadencent les validations et protègent les créneaux des équipes")
    rows = [["Sponsor et comité de pilotage", "Direction Data/IT France et Belgique, référents MIRA et BRAVE, sponsor Kraken si pertinent", "Début, jalon intermédiaire, arbitrage de la cible, clôture", "Priorités, validation, compromis"],
            ["Comité opérationnel", "Managers, Service Owners (responsables de service), Data, SRE, BRAVE", "Hebdomadaire", "Disponibilités, collecte, avancement, risques"],
            ["Ateliers de conception", "Représentants métiers et experts des services", "Selon les jalons", "Scénarios, processus, critères de transfert"],
            ["Groupe données et capacité", "Finance et contrôle de gestion, RH, managers, fournisseurs autorisés", "Collecte, puis revue de cohérence", "Qualité, hypothèses et limites des analyses"]]
    b = tableau(s, X0, Y0, [1.9, 2.9, 1.9, 1.83], ["Instance", "Participants à confirmer", "Rythme indicatif", "Décision attendue"], rows, size=9, mini=0.55, h_max=2.5)
    y = b + 0.2
    tb(s, X0, y, W, [{"t": "Trois facteurs d'efficacité pendant la mission", "gras": True, "size": 10.5}], h=0.25)
    F = [("Jalons courts", "de validation, plutôt qu'un diagnostic découvert à la restitution finale"),
         ("Collecte dès le cadrage", "avec un propriétaire par source de données ; entretiens limités aux écarts non observables"),
         ("Échantillonnage stratifié", "critiques ou non, France ou Belgique, historiques ou nouveaux, avec ou sans BRAVE, stables ou instables")]
    cw = (W - 0.3) / 3
    for i, (t, d) in enumerate(F):
        cx = X0 + i * (cw + 0.15)
        carte(s, cx, y + 0.32, cw, 1.0, fill=CYAN if i == 2 else BLANC, ligne=None if i == 2 else NAVY, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        tb(s, cx + 0.15, y + 0.4, cw - 0.3, [{"t": t, "gras": True, "size": 10, "apres": 2}, {"t": d, "size": 8.5}], h=0.88)


def glob_offre(ctx):
    s = ctx.nouvelle("Le forfait couvre les cinq phases et les onze livrables ; le déploiement reste en option")
    lw = 4.6
    carte(s, X0, Y0, lw, 3.2, kind=MSO_SHAPE.ROUND_2_SAME_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.06
    onglet(s, X0, Y0, lw, 0.45, "Forfait de base, ferme sous hypothèses explicites", size=10)
    items = ["Phases 1 à 5 dans leur intégralité et livrables 1 à 11", "Deux à trois scénarios cibles, comme demandé",
             "Analyse capacitaire et financière dans le périmètre confirmé", "Restitutions et ateliers tels que précisés dans l'offre",
             "Prix HT ventilé par phase et par livrable, jours-hommes par profil et TJM", "Facturation liée à la validation des livrables",
             "Confidentialité, gouvernance, limites d'interprétation documentées"]
    tb(s, X0 + 0.15, Y0 + 0.62, lw - 0.3, [{"t": t, "puce": True} for t in items], size=10, apres=7, h=2.55)
    ox = X0 + lw + 0.15
    ow = W - lw - 0.15
    carte(s, ox, Y0, ow, 3.2, kind=MSO_SHAPE.ROUND_2_SAME_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.06
    onglet(s, ox, Y0, ow, 0.45, "Options indépendantes", size=10, fill=GRIS2, couleur=NAVY)
    O = ["Pilote BUILD-to-RUN", "PMO et coaching de transition", "Observabilité et scorecard Data", "Capacité et sourcing : reporting régulier", "Accompagnement des owners et managers", "Assistant IA de contrôle documentaire"]
    for i, o in enumerate(O):
        pilule(s, ox + 0.15, Y0 + 0.6 + i * 0.41, ow - 0.3, 0.33, o, fill=BLANC, size=9, gras=False, align="l")
    bandeau(s, Y0 + 3.35, "Inclus au forfait, un kit de mise en mouvement sans exécution technique : fiches de rôle, checklist d'acceptation RUN, grille de transférabilité, tableau de suivi et priorisation des dix premières décisions. L'accompagnement au déploiement n'est pas inclus dans le diagnostic.", size=9, accent=True)


def glob_volumes(ctx):
    s = ctx.nouvelle("Des bornes de volumétrie encadrent le forfait sans exclure aucun service de la cartographie")
    tag(s, X0, Y0 - 0.02, "HYPOTHÈSES DE CONSTRUCTION DU DEVIS, PAS DES VOLUMES RPG CONFIRMÉS")
    rows = [["Équipes directement auditées", "Les deux équipes détaillées ; périmètre SRE à clarifier", "Liste et mandats validés au cadrage"],
            ["Pays", "France et Belgique", "Gouvernance transfrontalière, ateliers mixtes"],
            ["Entretiens", "Environ 20 à 30 entretiens ciblés", "Panel validé par le sponsor"],
            ["Ateliers", "Environ 4 à 6 ateliers collectifs", "Participants et durée convenus au lancement"],
            ["Services analysés en profondeur", "Échantillon d'environ 10 à 15 services représentatifs", "Criticité et sélection stratifiée approuvées"],
            ["Historique opérationnel", "Période convenue selon qualité et disponibilité", "Période significative et comparable"],
            ["Fournisseurs", "BRAVE et autres acteurs réellement contributifs", "Accès aux contrats et interlocuteurs désignés"],
            ["Scénarios", "Deux à trois scénarios cibles différenciés", "Grille de comparaison actée en phase 1"],
            ["Restitutions", "Intermédiaire et finale, avec comités convenus", "Calendrier et validation contractuels"]]
    b = tableau(s, X0, Y0 + 0.3, [2.4, 3.4, 2.73], ["Élément", "Hypothèse de travail", "Modalité de sécurisation"], rows, size=8.5, mini=0.28, h_max=3.3)
    tb(s, X0, b + 0.1, W, [{"runs": [("Exhaustivité et profondeur sont distinctes : ", {"gras": True}), ("l'inventaire reste complet, seule la profondeur d'analyse des cas opérationnels est bornée. Cette distinction doit être approuvée contractuellement.", {})]}], size=8.5, h=0.4)


def glob_enveloppe(ctx):
    s = ctx.nouvelle("À titre illustratif, une enveloppe de 45 à 65 jours-hommes servirait de point de départ au chiffrage")
    tag(s, X0, Y0 - 0.02, "ILLUSTRATIF ET NON CONTRACTUEL : NI DEVIS NI GARANTIE DE FAISABILITÉ")
    P = [("Directeur de mission, expert senior", 4, 6), ("Responsable de mission, expert organisation", 20, 26), ("Expert SRE, DataOps, RUN-BUILD", 10, 15),
         ("Analyste capacité, finance, sourcing", 8, 12), ("Facilitation, conduite du changement", 3, 6)]
    tb(s, X0, Y0 + 0.3, 4, [{"t": "Fourchette de jours-hommes par profil", "gras": True, "size": 10}], h=0.25)
    ax, aw, sc = X0 + 3.1, 5.2, 5.2 / 30
    for k in (0, 10, 20, 30):
        trait(s, ax + k * sc, Y0 + 0.6, ax + k * sc, Y0 + 0.6 + 5 * 0.34, couleur=GRIS2)
        tb(s, ax + k * sc - 0.2, Y0 + 0.6 + 5 * 0.34 + 0.03, 0.4, [str(k)], size=8, align="c", couleur=MUTED, h=0.18)
    for i, (n, lo, hi) in enumerate(P):
        y = Y0 + 0.6 + i * 0.34
        tb(s, X0, y, 3.0, [n], size=8.5, h=0.32, ancre="m", lsp=1.0)
        pilule(s, ax + lo * sc, y + 0.06, (hi - lo) * sc, 0.22, "", fill=CYAN if i == 1 else NAVY, ligne=None)
        tb(s, ax + hi * sc + 0.08, y, 0.8, [f"{lo} à {hi}"], size=8.5, gras=True, h=0.32, ancre="m")
    y2 = Y0 + 0.6 + 5 * 0.34 + 0.3
    tb(s, X0, y2, W, [{"t": "Clé de ventilation de l'effort par phase, à affiner (total 100 %)", "gras": True, "size": 10}], h=0.25)
    K = [("1 Cadrage", 12), ("2 Diagnostic", 34), ("3 Risques", 14), ("4 Scénarios et choix", 25), ("5 Roadmap et restitution", 15)]
    x = X0
    for i, (n, p) in enumerate(K):
        w_ = W * p / 100
        R.forme(s, MSO_SHAPE.RECTANGLE, x, y2 + 0.32, w_ - 0.03, 0.34, CYAN if i == 1 else (NAVY if i % 2 == 0 else GRIS2), None)
        tb(s, x, y2 + 0.32, w_ - 0.03, [f"{p} %"], size=9, gras=True, couleur=NAVY if i == 1 or i % 2 else BLANC, align="c", h=0.34, ancre="m")
        tb(s, x, y2 + 0.72, w_ - 0.03, [n], size=8, align="c", h=0.4, lsp=1.0)
        x += w_
    tb(s, X0, y2 + 1.05, W, [{"runs": [("Dépend de : ", {"gras": True}), ("nombre réel d'équipes et de services, accès aux données, temps de mobilisation des acteurs, revue contractuelle, profondeur d'analyse. Frais, TJM, prix par livrable et marge de risque restent à intégrer.", {})]}], size=8.5, couleur=MUTED, h=0.4)


# ---------------------------------------------------------------- demarche detaillee --------------------------------------------------------------
PH_DETAIL = [
    ("Dès la première semaine, le cadrage fixe périmètre, gouvernance et protocole de preuve", 0, "Semaine 1",
     ["Réunion sponsor France/Belgique et revue des attentes de BRAVE et MIRA", "Validation des équipes, services, plateformes, pays, fournisseurs et échantillons",
      "Cartographie des acteurs et calendrier des entretiens et ateliers", "Inventaire des sources de données ; protocole d'accès et de confidentialité",
      "Critères de maturité, de criticité, de transférabilité et de comparaison des scénarios", "Comité de décision et jalons validés"],
     "Livrable 1 : dossier de cadrage validé, registre initial des hypothèses et des données manquantes", [1]),
    ("Semaines 2 à 4 : le diagnostic confronte le modèle formel aux activités réellement exécutées", 1, "Semaines 2 à 4",
     ["Entretiens ciblés : managers, responsables de services, métiers, SRE, équipes Data, BRAVE et Kraken", "Revue de services de criticités et de maturités différentes",
      "Échantillon de tickets, problèmes, changements, mises en production et services Data", "Observation des rituels d'exploitation et d'arbitrage",
      "Réconciliation des données d'activité, de capacité, de coûts et de couverture des compétences", "Cartographie des services, des flux de responsabilité et des transferts",
      "Diagnostic de maturité organisationnelle et DataOps"],
     "Livrables 2, 3, 4, 5 (RACI actuelle) et 6, avec niveaux de confiance explicites", [2, 3, 4, 5, 6]),
    ("Semaines 4 à 5 : les risques sont priorisés et un paquet de mesures immédiates est défini", 2, "Semaines 4 à 5",
     ["Qualification des risques : continuité, compétences, sécurité, dette, sourcing, surcharges, transferts", "Atelier de challenge France/Belgique : probabilité, impacts, maîtrise existante",
      "Paquet de mesures immédiates : owners, back-ups, alertes critiques, séparation des backlogs, règles temporaires d'arbitrage", "Validation des risques et des mesures prioritaires avec le sponsor"],
     "Livrable 7 : cartographie des risques et plan de sécurisation à court terme", [7]),
    ("Semaines 5 à 7 : deux à trois scénarios sont co-construits, testés sur des situations critiques et chiffrés", 3, "Semaines 5 à 7",
     ["Ateliers de conception du modèle d'exploitation et des frontières RUN, BUILD, transverse", "Deux à trois scénarios différenciés : équipes, responsabilités, sourcing, gouvernance, interfaces",
      "Évaluation de la capacité RUN et du besoin de transition par scénario", "Simulation de situations critiques : incident majeur, mise en production, demande métier urgente, transfert BRAVE",
      "Chiffrage comparatif par ordre de grandeur ; impacts humains et contractuels", "Critères de choix pondérés et recommandation motivée"],
     "Livrables 5 (RACI cible), 8 et 9", [5, 8, 9]),
    ("Semaines 7 à 9 : la cible devient une roadmap, validée par le sponsor et restituée aux décideurs", 4, "Semaines 7 à 9",
     ["Roadmap en trois horizons : immédiat, consolidation, structurant", "Jalons de transfert, contrats d'interface et indicateurs",
      "Prérequis, dépendances Kraken, responsables, capacités et enveloppes de mise en œuvre", "Revue contradictoire des options et validation avec le sponsor",
      "Restitution exécutive : décisions attendues et arbitrages à trancher"],
     "Livrables 10 et 11, avec validation du plan d'action et registre des décisions", [10, 11]),
]


def det_phase(ctx, i):
    titre, idx, sem, travaux, sortie, livs = PH_DETAIL[i]
    s = ctx.nouvelle(titre)
    n, obj, _, _ = PHASES[idx]
    rw = 2.35
    carte(s, X0, Y0, rw, 3.2, fill=NAVY, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.14
    s.shapes[-1].adjustments[1] = 0
    goutte(s, X0 + 0.22, Y0 + 0.22, 0.6, str(idx + 1), fill=CYAN, couleur=NAVY, size=16)
    tb(s, X0 + 0.22, Y0 + 1.0, rw - 0.44, [{"t": f"Phase {idx + 1}", "size": 9, "couleur": BLANC, "apres": 1}, {"t": n, "gras": True, "size": 12, "couleur": BLANC, "apres": 6},
                                           {"t": sem, "gras": True, "size": 9, "couleur": BLANC, "apres": 6}, {"t": "Objectif : " + obj[0].lower() + obj[1:], "size": 9, "couleur": BLANC}], h=2.1)
    cx = X0 + rw + 0.18
    cw = W - rw - 0.18
    carte(s, cx, Y0, cw, 3.2, kind=MSO_SHAPE.ROUND_2_SAME_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.06
    sz = 9.5
    for cand in (13, 12.5, 12, 11.5, 11, 10.5, 10, 9.5):
        need = sum(len(lignes(t_, cand, False, cw - 0.4 - 0.14)) * cand * 1.2 * 1.15 / 72 + 0.09 for t_ in travaux) + 0.35
        if need <= 2.95:
            sz = cand
            break
    tb(s, cx + 0.2, Y0 + 0.15, cw - 0.4, [{"t": "Travaux", "gras": True, "size": 10.5, "apres": 6}] + [{"t": t, "puce": True} for t in travaux], size=sz, apres=7, h=2.95)
    y = Y0 + 3.2 + 0.18
    carte(s, X0, y, W, 0.58, fill=CYAN, ligne=None, kind=MSO_SHAPE.ROUND_1_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.2
    tb(s, X0 + 0.25, y, W - 0.5, [{"runs": [("Sorties. ", {"gras": True}), (sortie, {})]}], size=9.5, h=0.58, ancre="m")


def det_preuves(ctx):
    s = ctx.nouvelle("Chaque constat est typé et tracé : un fait n'est jamais confondu avec une perception")
    tb(s, X0, Y0 - 0.02, W, [{"t": "Registre continu, à chaque entrée", "gras": True, "size": 10}], h=0.25)
    T = ["Fait", "Perception", "Inférence", "Hypothèse", "Décision"]
    pw = (W - 4 * 0.1) / 5
    for i, t in enumerate(T):
        pilule(s, X0 + i * (pw + 0.1), Y0 + 0.28, pw, 0.36, t, fill=CYAN if i == 0 else BLANC, size=10, ligne=NAVY if i else None)
    y = Y0 + 0.85
    lw = 4.5
    carte(s, X0, y, lw, 2.65, kind=MSO_SHAPE.ROUND_2_SAME_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.06
    onglet(s, X0, y, lw, 0.4, "Fiche de constat factuel", size=10)
    champs = ["Question traitée", "Fait observé et sources de preuve : tickets, données, entretiens, observation", "Période et périmètre", "Niveau de fiabilité : fort, moyen ou faible",
              "Perceptions divergentes et analyse contradictoire", "Hypothèse explicative", "Recommandation et données encore nécessaires", "Statut : confirmé, contesté ou non confirmé"]
    tb(s, X0 + 0.15, y + 0.5, lw - 0.3, [{"t": c, "puce": True} for c in champs], size=8.5, apres=3, h=2.1)
    rx = X0 + lw + 0.15
    rw = W - lw - 0.15
    carte(s, rx, y, rw, 2.65, kind=MSO_SHAPE.ROUND_2_SAME_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.06
    onglet(s, rx, y, rw, 0.4, "Triangulation des preuves", size=10)
    tri = [("Données déclaratives", "imputations, feuilles de temps, plannings, allocations RH"), ("Traces opérationnelles", "incidents, demandes, changements, escalades"),
           ("Observation et entretiens", "semaines types, activités invisibles dans les outils"), ("Données financières", "contrats, taux, enveloppes projet et exploitation")]
    tb(s, rx + 0.15, y + 0.5, rw - 0.3, [{"runs": [(a + " : ", {"gras": True}), (b, {})], "puce": True} for a, b in tri] + [{"t": "Nombre de tickets et charge réelle ne se confondent pas : la gravité varie et les tâches critiques ne sont pas toutes tracées.", "gras": True, "apres": 0}], size=8.5, apres=4, h=2.1)


def det_arbre(ctx):
    s = ctx.nouvelle("Trois questions successives classent chaque activité en RUN, BUILD, fiabilité ou transverse")
    Q = ["L'activité restaure-t-elle un engagement de service existant ?", "Modifie-t-elle l'engagement, la fonction ou l'architecture ?", "Est-ce une amélioration de fiabilité ou une automatisation ?"]
    S = ["RUN : correction, selon les responsabilités convenues", "BUILD : évolution, sauf règle de petite évolution", "Backlog de fiabilité, avec capacité et arbitrage dédiés"]
    qx, qw, sx, sw = X0, 3.7, X0 + 5.1, 3.43
    bh, dy = 0.56, 0.84
    for i in range(3):
        y = Y0 + i * dy
        carte(s, qx, y, qw, bh, fill=NAVY, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.25
        s.shapes[-1].adjustments[1] = 0
        tb(s, qx + 0.18, y, qw - 0.36, [Q[i]], size=9.5, gras=True, couleur=BLANC, h=bh, ancre="m", lsp=1.05)
        trait(s, qx + qw, y + bh / 2, sx, y + bh / 2, fleche=True)
        tb(s, qx + qw + 0.15, y + bh / 2 - 0.24, 0.6, [{"t": "Oui", "gras": True}], size=9, h=0.2)
        carte(s, sx, y, sw, bh, fill=CYAN if i == 2 else BLANC, ligne=None if i == 2 else NAVY, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.25
        s.shapes[-1].adjustments[1] = 0
        tb(s, sx + 0.18, y, sw - 0.36, [S[i]], size=9.5, gras=True, h=bh, ancre="m", lsp=1.05)
        yn = y + bh
        trait(s, qx + 0.5, yn, qx + 0.5, yn + dy - bh, fleche=True)
        tb(s, qx + 0.62, yn + 0.02, 0.6, [{"t": "Non", "gras": True}], size=9, h=0.2)
    y = Y0 + 3 * dy
    carte(s, qx, y, qw, bh, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.25
    s.shapes[-1].adjustments[1] = 0
    tb(s, qx + 0.18, y, qw - 0.36, ["Activité transverse ou demande de service à qualifier"], size=9.5, gras=True, h=bh, ancre="m")
    tb(s, X0, y + bh + 0.15, W, [{"runs": [("Quel que soit le type : ", {"gras": True}), ("préciser responsable, financement, urgence, risque, capacité et critères d'acceptation avant mise en production. Aide au dialogue : les cas hybrides (sécurité, dette, réglementaire) demandent des règles d'escalade validées par RPG.", {})]}], size=8.5, h=0.7)


def det_delegation(ctx):
    s = ctx.nouvelle("La délégation d'un service à BRAVE suit sept étapes, de l'inventaire à la sortie d'hypercare")
    E_ = ["Inventaire et criticité", "Évaluation de l'exploitabilité et des risques", "Plan de comblement des écarts et documentation", "Binômage entre MIRA, l'équipe en place et BRAVE",
          "Simulation d'incident, transfert des accès, validation des objectifs de service", "Acceptation formelle, hypercare et filet de sécurité", "Runbook (procédures d'exploitation) tenu à jour, indicateurs suivis, sortie d'hypercare"]
    rh = (Y1 - Y0) / 7
    lw = 5.7
    trait(s, X0 + 0.23, Y0 + rh / 2, X0 + 0.23, Y0 + 6.5 * rh, couleur=GRIS3, lw=1.5)
    for i, e in enumerate(E_):
        y = Y0 + i * rh
        goutte(s, X0, y + (rh - 0.46) / 2, 0.46, str(i + 1), fill=CYAN if i == 5 else NAVY, couleur=NAVY if i == 5 else BLANC, size=10)
        tb(s, X0 + 0.7, y, lw - 0.7, [e], size=10, gras=i == 5, h=rh, ancre="m", lsp=1.05)
        if i < 6:
            pointille(s, X0 + 0.7, y + rh, X0 + lw, y + rh)
    rx = X0 + lw + 0.25
    rw = W - lw - 0.25
    carte(s, rx, Y0, rw, 1.75, fill=NAVY, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.12
    s.shapes[-1].adjustments[1] = 0
    tb(s, rx + 0.18, Y0, rw - 0.36, [{"t": "Pas de transfert silencieux", "gras": True, "size": 11, "couleur": BLANC, "apres": 4}, {"t": "Une dérogation à un critère bloquant est acceptée formellement par le responsable habilité, avec mesure compensatoire et date de résorption.", "size": 9, "couleur": BLANC}], h=1.75, ancre="m")
    carte(s, rx, Y0 + 1.95, rw, 1.8, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.12
    s.shapes[-1].adjustments[1] = 0
    tb(s, rx + 0.18, Y0 + 1.95, rw - 0.36, [{"t": "Dans le forfait, hors forfait", "gras": True, "size": 10.5, "apres": 4}, {"t": "La mission définit et priorise ce protocole. La réalisation industrielle de toutes les bascules se chiffre comme une phase d'exécution distincte.", "size": 9}], h=1.8, ancre="m")


def det_transferabilite(ctx):
    s = ctx.nouvelle("Sept critères notés de 0 à 3 évaluent la transférabilité vers BRAVE service par service")
    C = [("Stabilité", "récurrence des incidents, anomalies ouvertes, dette bloquante"), ("Observabilité", "détection rapide d'une défaillance opérationnelle ou Data"),
         ("Exploitabilité", "documentation, procédures de reprise, automatisation"), ("Transférabilité des savoirs", "couverture des compétences, binômage, accès"),
         ("Clarté des responsabilités", "owner, niveaux de support, engagements, escalade"), ("Sécurité et continuité", "contrôles, habilitations, procédures, plans de continuité"),
         ("Adéquation contractuelle", "périmètre BRAVE, horaires, niveaux de service, changements, volumes")]
    lw = 5.5
    rh = (Y1 - Y0 - 0.35) / 7
    for k in range(4):
        tb(s, X0 + lw - 1.32 + k * 0.35, Y0, 0.2, [str(k)], size=8.5, gras=True, couleur=MUTED, h=0.2, align="c")
    for i, (n, d) in enumerate(C):
        y = Y0 + 0.3 + i * rh
        goutte(s, X0, y + (rh - 0.36) / 2, 0.36, str(i + 1), size=9)
        tb(s, X0 + 0.5, y, lw - 1.9, [{"t": n, "gras": True, "size": 9.5, "apres": 1}, {"t": d, "size": 8.5, "couleur": MUTED}], h=rh, ancre="m", lsp=1.05)
        for k in range(4):
            disque(s, X0 + lw - 1.32 + k * 0.35, y + rh / 2 - 0.1, 0.2, fill=BLANC, ligne=NAVY)
        if i < 6:
            pointille(s, X0, y + rh, X0 + lw, y + rh)
    rx = X0 + lw + 0.3
    rw = W - lw - 0.3
    tb(s, rx, Y0, rw, [{"t": "Trois sorties possibles", "gras": True, "size": 10.5}], h=0.25)
    O = ["Transférable", "Transférable sous réserves et plan de sécurisation", "Non transférable à ce stade"]
    for i, o in enumerate(O):
        y = Y0 + 0.4 + i * 0.85
        carte(s, rx, y, rw, 0.7, fill=CYAN if i == 1 else BLANC, ligne=None if i == 1 else NAVY, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.2
        s.shapes[-1].adjustments[1] = 0
        tb(s, rx + 0.15, y, rw - 0.3, [o], size=9.5, gras=True, h=0.7, ancre="m")
    tb(s, rx, Y0 + 3.0, rw, [{"t": "Échelle et seuils à valider au cadrage, pas imposés sans connaître le contexte de RPG.", "size": 8.5, "couleur": MUTED}], h=0.6)


def det_dor(ctx):
    s = ctx.nouvelle("Aucun service ne passe en exploitation sans dossier d'exploitabilité : quatorze critères")
    I = ["Service, propriétaire métier et responsable de service identifiés", "Criticité, plage de service, SLO, SLA (accord de niveau de service) et impacts documentés",
         "Architecture et dépendances amont et aval accessibles aux opérateurs autorisés", "Supervision, alerting et observabilité démontrés en préproduction",
         "Procédures de reprise, rejeu, correction, retour arrière testées", "Contrôles de qualité Data ; détection des données absentes ou périmées",
         "Accès nécessaires inventoriés, exigences de sécurité appliquées", "Capacités, volumes, fenêtres batch et limites de performance documentés",
         "Modèle de support L1, L2, L3 (niveaux de support) et astreinte validé", "Consignes d'escalade et contacts de crise testés",
         "Dépendances fournisseurs et obligations contractuelles vérifiées", "Formation, transfert de connaissance et simulation de traitement effectués",
         "Hypercare, responsabilité du BUILD et critères de sortie définis", "Décision d'acceptation tracée ; réserves avec propriétaire et échéance"]
    cw = (W - 0.3) / 2
    rh = 0.46
    for i, t in enumerate(I):
        col, row = divmod(i, 7)
        x = X0 + col * (cw + 0.3)
        y = Y0 + row * rh
        R.forme(s, MSO_SHAPE.RECTANGLE, x, y + rh / 2 - 0.09, 0.18, 0.18, BLANC, NAVY)
        tb(s, x + 0.3, y, cw - 0.3, [t], size=9, h=rh, ancre="m", lsp=1.05)
        pointille(s, x, y + rh, x + cw, y + rh)
    bandeau(s, Y0 + 7 * rh + 0.15, "Pas de transfert silencieux : toute dérogation à un critère bloquant est acceptée formellement par le responsable habilité, avec mesure compensatoire et date de résorption.", accent=True, size=9.5)


def det_raci(ctx):
    s = ctx.nouvelle("Un RACI nomme un seul décideur par activité, sans remplacer la chaîne de commandement en incident")
    tag(s, X0, Y0 - 0.02, "MINI-RACI HYPOTHÉTIQUE, À ADAPTER PAR SCÉNARIO ET PAR SERVICE")
    roles = ["Service Owner", "BRAVE", "MIRA / BUILD", "Métier, demandeur"]
    M = [("Exigences et SLO du service", [("A/R", ""), ("C", ""), ("C", ""), ("C", "")]),
         ("Supervision et opération standard déléguée", [("A", ""), ("R", ""), ("C", ""), ("I", "")]),
         ("Pilotage d'un incident majeur", [("A", ""), ("R", "RUN délégué"), ("R", "expertise L3"), ("I/C", "")]),
         ("Correction experte du code ou du pipeline", [("A", ""), ("C", ""), ("R", ""), ("I", "")]),
         ("Priorisation d'une évolution fonctionnelle", [("R", ""), ("C", ""), ("R", ""), ("A", "")]),
         ("Préparation opérationnelle d'une release", [("A", ""), ("C", "vérifie la préparation"), ("R", ""), ("I", "")]),
         ("Réception en exploitation", [("A", ""), ("R", "accepte selon délégation"), ("R", "fournit les preuves"), ("I", "")]),
         ("Réduction de la dette de fiabilité", [("A", ""), ("R", "automatisations RUN"), ("R", "architecture, code"), ("C", "")]),
         ("Performance des fournisseurs", [("A", ""), ("R", "engagements d'exécution"), ("C", ""), ("I", "")])]
    c0 = 2.85
    cw = (W - c0) / 4
    hh = 0.32
    R.forme(s, MSO_SHAPE.ROUND_2_SAME_RECTANGLE, X0, Y0 + 0.3, W, hh, NAVY, None, adj=[0.3, 0])
    tb(s, X0 + 0.1, Y0 + 0.3, c0, ["Activité"], size=9, gras=True, couleur=BLANC, h=hh, ancre="m")
    for k, r in enumerate(roles):
        tb(s, X0 + c0 + k * cw + 0.1, Y0 + 0.3, cw - 0.1, [r], size=9, gras=True, couleur=BLANC, h=hh, ancre="m")
    rh = (Y1 - Y0 - 0.3 - hh - 0.38) / 9
    for i, (a, cells) in enumerate(M):
        y = Y0 + 0.3 + hh + i * rh
        tb(s, X0 + 0.1, y, c0 - 0.1, [a], size=8.5, gras=True, h=rh, ancre="m", lsp=1.0)
        for k, (l, note) in enumerate(cells):
            x = X0 + c0 + k * cw + 0.1
            acc = l.startswith("A")
            R.forme(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y + rh / 2 - 0.12, 0.38, 0.24, NAVY if acc else (BLANC if l.startswith("R") else None), NAVY if l[0] in "AR" else None, adj=[0.3])
            tb(s, x, y + rh / 2 - 0.12, 0.38, [l], size=8, gras=True, couleur=BLANC if acc else NAVY, align="c", h=0.24, ancre="m", lsp=1.0)
            if note:
                tb(s, x + 0.45, y, cw - 0.6, [note], size=8, couleur=MUTED, h=rh, ancre="m", lsp=1.0)
        if i < 8:
            pointille(s, X0, y + rh, X1, y + rh)
    tb(s, X0, Y1 - 0.3, W, [{"runs": [("A ", {"gras": True}), ("décideur, responsable du résultat (accountable) ; ", {}), ("R ", {"gras": True}), ("réalise ; ", {}), ("C ", {"gras": True}), ("consulté ; ", {}), ("I ", {"gras": True}),
                                         ("informé. Service Owner : proposition de rôle (responsable de service de bout en bout), pas un poste supplémentaire.", {})]}], size=8, couleur=MUTED, h=0.3)


def det_capacite(ctx):
    s = ctx.nouvelle("La capacité BUILD soutenable est un solde : quatre vues sont à réconcilier avant toute décision d'effectifs")
    V = [("Capacité théorique", "ETP (équivalents temps plein), jours ouvrés, temps partiels, contrats fournisseurs, périmètres France et Belgique"),
         ("Capacité nette", "Réellement mobilisable après absences, formations, rituels et charges structurelles"),
         ("Charge constatée", "RUN, BUILD et transverse : tickets, changements, astreintes, support non tracé, reprises"),
         ("Demande future", "Backlog, dette, programme Kraken, mises en production, nouveaux services, niveau de support")]
    gap = 0.12
    cw = (W - 3 * gap) / 4
    for i, (t, d) in enumerate(V):
        cx = X0 + i * (cw + gap)
        carte(s, cx, Y0, cw, 1.75, fill=CYAN if i == 1 else BLANC, ligne=None if i == 1 else NAVY, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.12
        s.shapes[-1].adjustments[1] = 0
        goutte(s, cx + 0.12, Y0 + 0.12, 0.32, str(i + 1), size=9, fill=NAVY)
        tb(s, cx + 0.52, Y0 + 0.1, cw - 0.62, [t], size=9.5, gras=True, h=0.36, ancre="m", lsp=1.0)
        tb(s, cx + 0.14, Y0 + 0.62, cw - 0.28, [d], size=9.5, h=1.1)
    y = Y0 + 1.85
    tb(s, X0, y, W, [{"t": "Formule de départ", "gras": True, "size": 10.5}], h=0.25)
    F = [("Capacité nette", ["capacité théorique disponible", "− absences et indisponibilités", "− charges transverses non imputables aux services"]),
         ("Capacité BUILD soutenable", ["capacité nette", "− demande RUN récurrente", "− réserve justifiée pour imprévus RUN", "− contributions RUN aux projets déjà engagées"])]
    fw = (W - 0.2) / 2
    for i, (n, ls) in enumerate(F):
        cx = X0 + i * (fw + 0.2)
        carte(s, cx, y + 0.3, fw, 1.3, fill=NAVY if i == 1 else BLANC, ligne=None if i == 1 else NAVY, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.1
        s.shapes[-1].adjustments[1] = 0
        coul = BLANC if i == 1 else NAVY
        tb(s, cx + 0.2, y + 0.32, fw - 0.4, [{"t": n + " =", "gras": True, "size": 10.5, "couleur": coul, "apres": 4}] + [{"t": l, "couleur": coul} for l in ls], size=10, apres=2, h=1.3, ancre="m")
    tb(s, X0, y + 1.7, W, [{"runs": [("Réserve pour imprévus : ", {"gras": True}), ("estimée sur les variations historiques et le niveau de service, jamais fixée à un pourcentage standard ; si les données sont incomplètes, fournir un intervalle et ses hypothèses.", {})]}], size=8.5, couleur=MUTED, h=0.4)


def det_simulation(ctx):
    s = ctx.nouvelle("Un exemple illustratif montre comment un RUN mal mesuré crée une surcharge théorique de 15 unités")
    tag(s, X0, Y0 - 0.02, "STRICTEMENT ILLUSTRATIF : AUCUN LIEN ÉTABLI AVEC RPG")
    tb(s, X0, Y0 + 0.32, W, [{"t": "Un collectif de 100 unités de capacité nette sur une période", "gras": True, "size": 10.5}], h=0.25)
    sc = W / 100
    seg = [("RUN récurrent constaté", 35, NAVY, BLANC), ("Imprévus RUN", 15, GRIS3, NAVY), ("Transverse et fiabilisation", 10, NAVY, BLANC), ("Disponible pour le BUILD", 40, CYAN, NAVY)]
    x = X0
    yb = Y0 + 0.8
    for i, (n, v, f, c) in enumerate(seg):
        R.forme(s, MSO_SHAPE.RECTANGLE, x, yb, v * sc - 0.03, 0.6, f, None)
        tb(s, x, yb, v * sc - 0.03, [str(v)], size=14, gras=True, couleur=c, align="c", h=0.6, ancre="m")
        tb(s, x, yb + 0.66, v * sc - 0.05, [n], size=8.5, align="c", h=0.6, lsp=1.0)
        x += v * sc
    y2 = yb + 1.5
    tb(s, X0, y2, W, [{"t": "Si 55 unités de BUILD sont planifiées", "gras": True, "size": 10.5}], h=0.25)
    R.forme(s, MSO_SHAPE.RECTANGLE, X0, y2 + 0.4, 40 * sc - 0.03, 0.6, GRIS2, None)
    tb(s, X0, y2 + 0.4, 40 * sc, ["40 disponibles"], size=11, gras=True, align="c", h=0.6, ancre="m")
    R.forme(s, MSO_SHAPE.RECTANGLE, X0 + 40 * sc, y2 + 0.4, 15 * sc - 0.03, 0.6, BLANC, NAVY, dash=R.MSO_LINE.DASH)
    tb(s, X0 + 40 * sc, y2 + 0.4, 15 * sc, ["15 en trop"], size=11, gras=True, align="c", h=0.6, ancre="m")
    tb(s, X0 + 55 * sc + 0.2, y2 + 0.4, W - 55 * sc - 0.2, [{"t": "Surcharge théorique de 15 unités, à discuter au regard des priorités.", "size": 9.5}], h=0.6, ancre="m")
    tb(s, X0, y2 + 1.25, W, [{"runs": [("Restitution attendue : ", {"gras": True}), ("baseline RUN avec intervalles de confiance, capacité protégée, capacité exposée (rôles sollicités à la fois par le RUN et Kraken), vulnérabilités, simulations (hausse d'incidents, jalon Kraken, transfert progressif).", {})]}], size=9, h=0.5)


def det_scorecard(ctx):
    s = ctx.nouvelle("Une scorecard mesure la fiabilité et la capacité, pas seulement le volume d'activité")
    F = [("Fiabilité", ["Disponibilité du service Data", "Respect des SLO de fraîcheur", "Complétude et qualité des données"]),
         ("Incidents", ["MTTR : délai moyen de restauration", "Incidents récurrents"]),
         ("Capacités", ["Charge RUN non planifiée", "Écart charge et capacité RUN", "Compétences : référent unique, sans back-up"]),
         ("Transformation", ["Transferts sans réserve bloquante", "Incidents après mise en production", "Levée des points bloquants"]),
         ("Qualité d'exploitation", ["Couverture de supervision et de runbooks sur les services critiques"]),
         ("Gouvernance", ["RACI et ownership explicites sur les services critiques"]),
         ("Économie", ["Coût opérationnel par service ou par famille"])]
    gap = 0.12
    cw = (W - 3 * gap) / 4
    ch = 1.58
    for i, (n, ind) in enumerate(F + [(None, None)]):
        cx = X0 + (i % 4) * (cw + gap)
        cy = Y0 + (i // 4) * (ch + gap)
        if ind is None:
            carte(s, cx, cy, cw, ch, fill=CYAN, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
            s.shapes[-1].adjustments[0] = 0.1
            s.shapes[-1].adjustments[1] = 0
            tb(s, cx + 0.14, cy + 0.1, cw - 0.28, [{"t": "Cibles après baseline", "gras": True, "size": 10, "apres": 3}, {"t": "D'abord la qualité de mesure, puis des cibles réalistes ; aucune valeur cible acquise avant baseline.", "size": 9.5}], h=ch - 0.15)
            continue
        carte(s, cx, cy, cw, ch, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.1
        s.shapes[-1].adjustments[1] = 0
        tb(s, cx + 0.14, cy + 0.1, cw - 0.28, [{"t": n, "gras": True, "size": 10.5, "apres": 4}] + [{"t": t, "puce": True} for t in ind], size=9.5, apres=3, h=ch - 0.15)
    y = Y0 + 2 * ch + gap + 0.1
    bandeau(s, y, "Précautions : les SLO se négocient avec les métiers ; un MTTR qui baisse pendant que les récurrences augmentent ne prouve rien ; un transfert « terminé » n'est pas une réussite s'il réintroduit une dépendance cachée à l'équipe d'origine.", size=9)


def det_risques(ctx):
    s = ctx.nouvelle("Douze risques pressentis sont à instruire, dont quatre en priorité très haute")
    tag(s, X0, Y0 - 0.02, "REGISTRE PRESSENTI D'APRÈS LE CAHIER DES CHARGES : PRIORITÉS D'INVESTIGATION, PAS UN CONSTAT")
    rows = [["Rupture sur un service Data critique", "Criticité, propriétaire, runbook, couverture"],
            ["Surcharge RUN/BUILD sous Kraken", "Baseline de capacité et règles de protection du RUN"],
            ["Délégation prématurée à BRAVE", "Évaluation de transférabilité et hypercare"],
            ["Confidentialité des données d'audit", "Minimisation, accès limités, anonymisation, suppression"],
            ["Responsabilités France/Belgique floues", "RACI par service et gouvernance commune"],
            ["Concentration des savoirs", "Suppléance, binômage, transfert de connaissances"],
            ["Dépendance à un fournisseur", "Revue contractuelle et ownership interne"],
            ["Dette et obsolescence non financées", "Backlog de fiabilité, priorisation par le risque"],
            ["Qualité Data non mesurée", "Observabilité de bout en bout et SLO Data"],
            ["Capacités et budgets incomparables", "Dictionnaire commun et règles de réconciliation"],
            ["Régression à la mise en production", "Contrôle d'entrée BUILD-to-RUN et critères de sortie"],
            ["Charge excessive de l'audit", "Échantillonnage, collecte documentaire, créneaux protégés"]]
    b = tableau(s, X0, Y0 + 0.3, [3.7, 4.83], ["Risque pressenti", "Mesure proposée"], rows, size=8.5, mini=0.22, sections={0: ("Priorité d'investigation très haute", True), 4: ("Priorité haute", False)}, h_max=3.55, pad_v=0.02)
    tb(s, X0, b + 0.06, W, [{"runs": [("Pour chaque risque : ", {"gras": True}), ("probabilité, impact, contrôles existants, risque résiduel, responsable, mesure, échéance ; validation contradictoire avant recommandation.", {})]}], size=8.5, couleur=MUTED, h=0.35)


def det_trajectoire(ctx):
    s = ctx.nouvelle("La trajectoire s'organise en trois horizons, chacun conditionné par une preuve de réalisation")
    H = [("Immédiat", "Nommer les owners des services critiques, identifier les back-ups, isoler les backlogs, clarifier l'escalade", "Décision du sponsor, inventaire priorisé, responsabilités acceptées"),
         ("Consolidation", "Aligner catalogue, RACI, capacité, reporting France/Belgique, préparation du RUN, contrat BRAVE", "Données stabilisées, ateliers de décision, revue des fournisseurs"),
         ("Structurant", "Industrialiser supervision et qualité Data, automatiser le travail répétitif, réduire la dette, piloter par SLO", "Roadmap financée, priorisation, ressources, gestion des changements")]
    gap = 0.1
    cw = (W - 2 * gap) / 3
    for i, (n, a, d) in enumerate(H):
        cx = X0 + i * (cw + gap)
        R.forme(s, MSO_SHAPE.PENTAGON, cx, Y0, cw, 0.55, CYAN if i == 0 else NAVY, None, adj=[0.3])
        tb(s, cx + 0.2, Y0, cw - 0.6, [n], size=11, gras=True, couleur=NAVY if i == 0 else BLANC, h=0.55, ancre="m")
        carte(s, cx, Y0 + 0.65, cw - 0.1, 1.85, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
        s.shapes[-1].adjustments[0] = 0.1
        s.shapes[-1].adjustments[1] = 0
        tb(s, cx + 0.15, Y0 + 0.73, cw - 0.4, [{"t": "Actions types", "gras": True, "apres": 2}, {"t": a, "apres": 8}, {"t": "Dépendances et preuve", "gras": True, "apres": 2}, d], size=8.5, h=1.7)
    y = Y0 + 2.65
    bandeau(s, y, "À exiger dans le livrable final, pour chaque action : un responsable, un coût ou effort indicatif, une échéance, un risque, des dépendances et un indicateur de succès.", size=9.5, accent=True)
    y2 = y + 0.72
    tb(s, X0, y2, W, [{"t": "Accompagner sans big bang", "gras": True, "size": 10, "apres": 3},
                      {"t": "Expliquer pourquoi ; faire participer ; publier critères et compromis ; créer des points d'appui (owners, experts, binômes) ; tester sur quelques services ; désigner les responsables de l'après-audit. Restitutions agrégées, sans évaluation individuelle.", "size": 8.5}], h=0.7)


def det_questions(ctx):
    s = ctx.nouvelle("Sept questions à trancher avec RPG conditionnent le prix, le planning et la pertinence des scénarios")
    Q = [("Recevabilité et calendrier", "La date limite du 28 novembre 2026 est-elle maintenue, ou un dépôt complémentaire et une soutenance restent-ils possibles ?"),
         ("Périmètre exact", "Quelles sont les trois équipes annoncées ? Les SRE relèvent-ils d'un diagnostic complet ou d'une analyse d'interfaces ?"),
         ("MIRA", "Que désigne précisément MIRA : mission, équipes, responsabilités, calendrier ?"),
         ("BRAVE", "Quel est le mandat actuel et cible de BRAVE : opérations déléguables, niveaux de support, horaires, contrats, compétences ?"),
         ("Volumétrie", "Combien de services, plateformes, traitements et applications, et quelle part analysée en profondeur ?"),
         ("Données", "Quels historiques d'incidents, de temps, de coûts et de contrats sont exploitables, sur quelle période ?"),
         ("Critères de choix", "Où figurent les critères d'évaluation annoncés au sommaire, et quels sont leurs poids ?")]
    lw = 5.9
    rows = [(a, b) for a, b in Q]
    rh = (Y1 - Y0) / 7
    for i, (a, b) in enumerate(rows):
        y = Y0 + i * rh
        goutte(s, X0, y + (rh - 0.4) / 2, 0.4, str(i + 1), fill=CYAN if i == 0 else NAVY, couleur=NAVY if i == 0 else BLANC, size=10)
        tb(s, X0 + 0.55, y, lw - 0.55, [{"t": a, "gras": True, "size": 9.5, "apres": 1}, {"t": b, "size": 8.5, "couleur": MUTED}], h=rh, ancre="m", lsp=1.05)
        if i < 6:
            pointille(s, X0 + 0.55, y + rh, X0 + lw, y + rh)
    rx = X0 + lw + 0.25
    rw = W - lw - 0.25
    carte(s, rx, Y0, rw, 1.95, fill=NAVY, ligne=None, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.12
    s.shapes[-1].adjustments[1] = 0
    tb(s, rx + 0.18, Y0, rw - 0.36, [{"t": "En cas de non-réponse", "gras": True, "size": 10.5, "couleur": BLANC, "apres": 3}, {"t": "Ne pas inventer : poser une hypothèse de chiffrage, proposer une méthode de validation au cadrage, demander une clarification contractuelle si le forfait n'est plus crédible.", "size": 8.5, "couleur": BLANC}], h=1.95, ancre="m")
    carte(s, rx, Y0 + 2.15, rw, 1.85, kind=MSO_SHAPE.ROUND_2_DIAG_RECTANGLE)
    s.shapes[-1].adjustments[0] = 0.12
    s.shapes[-1].adjustments[1] = 0
    tb(s, rx + 0.18, Y0 + 2.15, rw - 0.36, [{"t": "À compléter par OCTO avant tout dépôt", "gras": True, "size": 10, "apres": 3},
                                            {"t": "références vérifiables et anonymisées", "puce": True}, {"t": "intervenants et disponibilités", "puce": True}, {"t": "prix ferme détaillé par phase et par livrable", "puce": True}], size=8.5, apres=2, h=1.85, ancre="m")


# ---------------------------------------------------------------- assemblage ----------------------------------------------------------------------
def construire(prs):
    core = deck_base.core()
    R.WARN.clear()
    ctx = Ctx(prs)
    cov, ch_a, ch_b = list(prs.slides)

    def copie(modele):
        n = core.copier_slide(prs, modele)
        _renommer(n)
        return n

    ctx.copy = copie
    couverture(ctx, cov)
    sommaire(ctx)
    intercalaire(ctx, ch_a, CHAPITRES[0], "01", copie=False)
    for f in (ctx_demande, ctx_decisions, ctx_frontieres, ctx_tensions, ctx_clarifier):
        f(ctx)
    intercalaire(ctx, ch_b, CHAPITRES[1], "02", copie=False)
    for f in (conv_positionnement, conv_args_a, conv_args_b, conv_orga, conv_tech, conv_scenarios, conv_grille, conv_produit, conv_ia):
        f(ctx)
    intercalaire(ctx, ch_a, CHAPITRES[2], "03")
    for f in (glob_phases, glob_livrables, glob_calendrier, glob_gouvernance, glob_offre, glob_volumes, glob_enveloppe):
        f(ctx)
    intercalaire(ctx, ch_b, CHAPITRES[3], "04")
    for i in range(5):
        det_phase(ctx, i)
    for f in (det_preuves, det_arbre, det_delegation, det_transferabilite, det_dor, det_raci, det_capacite, det_simulation, det_scorecard, det_risques, det_trajectoire, det_questions):
        f(ctx)
    # ordre final : le plan de slides suit ctx.ordre
    lst = prs.slides._sldIdLst
    par_part = {id(e): e for e in lst}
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


ETAPES = [{"declarer": [ID_COUV, ID_CH_A, ID_CH_B], "f": construire, "nouvelles_max": 80, "nom": "construire le deck RPG"}]
