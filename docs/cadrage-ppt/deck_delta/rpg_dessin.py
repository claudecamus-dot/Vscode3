"""Helpers de dessin pour delta_RPG_data.py (charte OCTO : navy encre, cyan en aplat seulement, traits 0,75 pt, pas d'ombre, Outfit).

Mesure du texte avec la vraie police Outfit (PIL) : chaque zone de texte est dimensionnee sur son contenu et un depassement est LISTE dans WARN
(jamais tu). Les zones de texte libres sont en SHAPE_TO_FIT_TEXT ; le texte dans une forme (pastille, goutte) est centre et mesure aussi.
Unites : pouces. Ce module ne connait ni versions ni gardes : il dessine.
"""
import os
from functools import lru_cache

from lxml import etree
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

NAVY = RGBColor(0x0E, 0x23, 0x56)
BLANC = RGBColor(0xFF, 0xFF, 0xFF)
CYAN = RGBColor(0x00, 0xD2, 0xDD)       # aplat seulement, jamais en texte
GRIS1 = RGBColor(0xE7, 0xE9, 0xEE)      # rampe du theme
GRIS2 = RGBColor(0xCF, 0xD3, 0xDD)
GRIS3 = RGBColor(0xB7, 0xBD, 0xCC)
MUTED = RGBColor(0x3E, 0x4F, 0x78)      # dk2 du theme : texte secondaire (contraste > 9:1 sur blanc)
X0, X1, Y0, Y1 = 0.62, 9.15, 1.3, 5.3
W = X1 - X0
WARN = []

_FONT = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "Windows", "Fonts", "Outfit-Variable.ttf")


@lru_cache(maxsize=None)
def _police(taille10, gras):
    from PIL import ImageFont
    f = ImageFont.truetype(_FONT, taille10)
    f.set_variation_by_axes([700 if gras else 400])
    return f


def larg(texte, taille, gras=False):
    """Largeur en pouces (marge de securite 4 %)."""
    try:
        return _police(int(round(taille * 10)), bool(gras)).getlength(texte) / 10 / 72 * 1.04
    except Exception:  # police absente : moyenne grossiere
        return len(texte) * taille * 0.53 / 72


def lignes(texte, taille, gras, w):
    out = []
    for bloc in texte.split("\n"):
        cur = ""
        for mot in bloc.split(" "):
            essai = (cur + " " + mot).strip()
            if cur and larg(essai, taille, gras) > w:
                out.append(cur)
                cur = mot
            else:
                cur = essai
        out.append(cur)
    return out


def typo(t):
    """Typographie francaise : espace insecable avant : ; ? ! et % et dans les guillemets, apostrophe typographique."""
    for a in (' :', ' ;', ' ?', ' !', ' %'):
        t = t.replace(a, ' ' + a[1])
    return t.replace('« ', '« ').replace(' »', ' »').replace("'", '’')


def E(v):
    return Emu(int(round(v * 914400)))


def forme(s, kind, x, y, w, h, fill=None, ligne=NAVY, lw=0.75, adj=None, dash=None, rot=0):
    sh = s.shapes.add_shape(kind, E(x), E(y), E(w), E(h))
    if adj:
        for i, a in enumerate(adj):
            sh.adjustments[i] = a
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    if ligne is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = ligne
        sh.line.width = Pt(lw)
        if dash:
            sh.line.dash_style = dash
    sh.shadow.inherit = False
    if rot:
        sh.rotation = rot
    return sh


def _para_xml(p, bullet, indent):
    pPr = p._p.get_or_add_pPr()
    if bullet:
        pPr.set("marL", str(int(indent * 914400)))
        pPr.set("indent", str(-int(indent * 914400)))
        bf = etree.SubElement(pPr, qn("a:buFont"))
        bf.set("typeface", "Arial")
        bc = etree.SubElement(pPr, qn("a:buChar"))
        bc.set("char", "•")
    else:
        pPr.set("marL", "0")
        pPr.set("indent", "0")
        etree.SubElement(pPr, qn("a:buNone"))


def tb(s, x, y, w, paras, size=10, gras=False, couleur=NAVY, align="l", h=None, lsp=1.15, apres=3, ancre="t", puce=False, fit=True):
    """Zone de texte. `paras` : liste de str | dict(t=str | runs=[(texte, {gras,couleur,taille})], size, gras, couleur, puce, apres, align).
    Renvoie (forme, hauteur_mesuree). Si `h` est donne et trop petit : alerte dans WARN."""
    if isinstance(paras, str):
        paras = [paras]
    box = s.shapes.add_textbox(E(x), E(y), E(w), E(h or 0.3))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[ancre]
    total = 0.0
    for i, pa in enumerate(paras):
        d = {"t": pa} if isinstance(pa, str) else dict(pa)
        sz = d.get("size", size)
        g = d.get("gras", gras)
        coul = d.get("couleur", couleur)
        pu = d.get("puce", puce)
        ind = 0.14 if pu else 0
        runs = d.get("runs") or [(d["t"], {})]
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[d.get("align", align)]
        p.line_spacing = lsp
        ap = d.get("apres", apres)
        p.space_after = Pt(ap if i < len(paras) - 1 else 0)
        _para_xml(p, pu, ind)
        txt = ""
        gras_para = False
        for t, o in runs:
            r = p.add_run()
            t = typo(t)
            r.text = t
            r.font.size = Pt(o.get("taille", sz))
            r.font.bold = o.get("gras", g)
            r.font.italic = False
            r.font.color.rgb = o.get("couleur", coul)
            r.font.name = "Outfit"
            txt += t
            gras_para = gras_para or bool(o.get("gras", g))
        n = len(lignes(txt, sz, gras_para, w - ind))
        total += n * sz * 1.2 * lsp / 72 + (ap / 72 if i < len(paras) - 1 else 0)
    if fit:
        tf.auto_size = MSO_AUTO_SIZE.SHAPE_TO_FIT_TEXT if ancre == "t" else MSO_AUTO_SIZE.NONE
    if ancre == "t":
        box.height = E(total)  # zone auto-ajustee : hauteur = contenu mesure (police Outfit reelle)
    if h is not None and total > h + 0.03:
        WARN.append(f"depassement {total:.2f}>{h:.2f} : {str(paras[0])[:50]}")
    return box, total


def carte(s, x, y, w, h, fill=BLANC, ligne=NAVY, kind=MSO_SHAPE.ROUNDED_RECTANGLE, r=0.12):
    adj = [min(0.5, r / min(w, h))] if kind == MSO_SHAPE.ROUNDED_RECTANGLE else None
    return forme(s, kind, x, y, w, h, fill, ligne, adj=adj)


def onglet(s, x, y, w, h, texte, fill=NAVY, couleur=BLANC, size=10, r=0.12):
    """Bandeau d'en-tete a coins hauts arrondis (round2Same), texte centre verticalement."""
    sh = forme(s, MSO_SHAPE.ROUND_2_SAME_RECTANGLE, x, y, w, h, fill, NAVY if fill != NAVY else None, adj=[min(0.5, r / min(w, h)), 0])
    tb(s, x + 0.1, y, w - 0.2, [texte], size=size, gras=True, couleur=couleur, h=h, ancre="m", lsp=1.0)
    return sh


def pilule(s, x, y, w, h, texte, fill=None, couleur=NAVY, size=8.5, gras=True, ligne=NAVY, align="c"):
    sh = forme(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h, fill, ligne, adj=[0.5])
    tb(s, x + 0.06, y, w - 0.12, [texte], size=size, gras=gras, couleur=couleur, h=h, ancre="m", align=align, lsp=1.0)
    return sh


def goutte(s, x, y, d, texte, fill=NAVY, couleur=BLANC, size=11):
    sh = forme(s, MSO_SHAPE.TEAR, x, y, d, d, fill, NAVY if fill != NAVY else None)
    tb(s, x, y, d, [texte], size=size, gras=True, couleur=couleur, h=d, ancre="m", align="c", lsp=1.0)
    return sh


def disque(s, x, y, d, texte="", fill=NAVY, couleur=BLANC, size=10, ligne=None):
    sh = forme(s, MSO_SHAPE.OVAL, x, y, d, d, fill, ligne)
    if texte:
        tb(s, x, y, d, [texte], size=size, gras=True, couleur=couleur, h=d, ancre="m", align="c", lsp=1.0)
    return sh


def trait(s, x1, y1, x2, y2, couleur=NAVY, lw=0.75, dash=None, fleche=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(x1), E(y1), E(x2), E(y2))
    c.line.color.rgb = couleur
    c.line.width = Pt(lw)
    if dash:
        c.line.dash_style = dash
    etree.SubElement(c._element.spPr, qn("a:effectLst"))  # pas d'ombre heritee du style de connecteur
    if fleche:
        ln = c.line._get_or_add_ln()
        te = etree.SubElement(ln, qn("a:tailEnd"))
        te.set("type", "triangle")
        te.set("w", "med")
        te.set("len", "med")
    return c


def pointille(s, x1, y1, x2, y2):
    return trait(s, x1, y1, x2, y2, couleur=GRIS3, dash=MSO_LINE.ROUND_DOT)


def bandeau(s, y, texte, h=None, accent=False, x=X0, w=W, size=10, gras_debut=None):
    """Bandeau de conclusion a coins arrondis ; accent = aplat cyan (texte navy)."""
    n = len(lignes(texte, size, False, w - 0.5))
    hh = h or (n * size * 1.2 * 1.15 / 72 + 0.22)
    carte(s, x, y, w, hh, fill=CYAN if accent else BLANC, ligne=NAVY if not accent else None, r=0.1)
    runs = [(texte, {})]
    if gras_debut and texte.startswith(gras_debut):
        runs = [(gras_debut, {"gras": True}), (texte[len(gras_debut):], {})]
    tb(s, x + 0.25, y, w - 0.5, [{"runs": runs}], size=size, h=hh, ancre="m")
    return y + hh


def tag(s, x, y, texte, w=None):
    w = w or larg(texte, 8, True) + 0.3
    pilule(s, x, y, w, 0.22, texte, fill=BLANC, size=8)
    return w


def tableau(s, x, y, colw, entetes, lignes_, size=9, pad=0.06, mini=0.28, gras_col0=True, accent=None, entete_size=9, sections=None, h_max=None, pad_v=None):
    """Tableau dessine : en-tete navy a coins hauts arrondis, lignes separees par un pointille. Hauteurs de ligne = contenu mesure.
    `lignes_` : liste de listes de str (ou dict pour tb) ; `accent` : indice de ligne en aplat cyan ; `sections` : {indice_ligne: titre} insere un bandeau avant la ligne.
    Renvoie le bas du tableau."""
    wt = sum(colw)
    hh = 0.3
    forme(s, MSO_SHAPE.ROUND_2_SAME_RECTANGLE, x, y, wt, hh, NAVY, None, adj=[0.3, 0])
    cx = x
    for c, wc in zip(entetes, colw):
        tb(s, cx + pad + 0.04, y, wc - 2 * pad - 0.04, [c], size=entete_size, gras=True, couleur=BLANC, h=hh, ancre="m", lsp=1.0)
        cx += wc
    cy = y + hh
    for ri, row in enumerate(lignes_):
        if sections and ri in sections:
            sh_ = 0.26
            forme(s, MSO_SHAPE.RECTANGLE, x, cy, wt, sh_, CYAN if sections[ri][1] else GRIS1, None)
            tb(s, x + pad + 0.04, cy, wt - 0.2, [sections[ri][0]], size=size, gras=True, h=sh_, ancre="m", lsp=1.0)
            cy += sh_
        need = mini
        for ci, cell in enumerate(row):
            txt = cell if isinstance(cell, str) else (cell.get("t") or "".join(t for t, _ in cell["runs"]))
            g = gras_col0 and ci == 0
            n = len(lignes(txt, size, g, colw[ci] - 2 * pad - 0.04))
            need = max(need, n * size * 1.2 * 1.15 / 72 + 2 * (pad_v if pad_v is not None else pad) + 0.02)
        if accent == ri:
            forme(s, MSO_SHAPE.RECTANGLE, x, cy, wt, need, CYAN, None)
        cx = x
        for ci, cell in enumerate(row):
            d = {"t": cell} if isinstance(cell, str) else dict(cell)
            d.setdefault("gras", gras_col0 and ci == 0)
            tb(s, cx + pad + 0.04, cy, colw[ci] - 2 * pad - 0.04, [d], size=size, h=need, ancre="m")
            cx += colw[ci]
        cy += need
        if ri < len(lignes_) - 1:
            pointille(s, x, cy, x + wt, cy)
    trait(s, x, cy, x + wt, cy, lw=0.75)
    if h_max and cy > y + h_max:
        WARN.append(f"tableau trop haut : {cy - y:.2f} > {h_max:.2f}")
    return cy
