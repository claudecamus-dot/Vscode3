---
updated: 2026-09-01
confidence: confirmed
agents: [onboarder]
---

# BMAD IAP Cadrage — Index Wiki

## Nature du dépôt

Dépôt Claude Code sans application exécutable : scaffolding de projet (hooks, réglages de permissions) + documentation de cadrage pour le module de transformation consulting BMAD IAP (Infra as a Product).
— `CONFIRMÉ` · onboarder · 2026-07-07 · `CLAUDE.md`, `docs/bmad-iap-cadrage.md`

## Contenu critique

Le seul artefact substantiel du dépôt est `docs/bmad-iap-cadrage.md` (v2.1) — mirroir local d'un wiki de cadrage claude.ai, revu et corrigé le 2026-07-07 (compteurs de templates/checklists, redaction des noms clients, dépendances externes versionnées, gate de maturité DevOps tranché, schéma module.yaml résolu).
— `CONFIRMÉ` · onboarder · 2026-07-07 · `docs/bmad-iap-cadrage.md:5`

Enrichi le 2026-07-15 en deux passes : (v2.0) un export markdown de recommandation d'implémentation — agentic ou documentation, selon le contexte client — en complément des 4 profils PPT déjà cadrés, et un cas nominal illustratif (intake → amélioration de la recommandation) ; puis (v2.1) un brainstorm KPIs relancé — pourquoi, quoi, mise en place, exemple chiffré sur le même cas nominal. Le stack de skills PPT du kit portable (`ppt-toolkit.md`) a aussi été greffé dans ce dépôt : `pptx-framed-image`, `slide-text-polish`, l'agent `ppt-designer` ; le PPT de synthèse est passé de 12 à 22 slides (chapitres, exemples générés, schéma bout-en-bout, KPIs) et ne référence plus explicitement VSCode1. Passe design supplémentaire le même jour : intercalaires de chapitre sur le vrai layout « 50 - Chapitre » avec image encadrée (reprend le design du REX "⛱️ L'Été de l'IA" v3, VSCode1), nouvelle slide « vision » (claim + puces + visuel encadré), texte de tout le deck relu au linter `slide-text-polish` — deck porté à 23 slides.
— `CONFIRMÉ` · 2026-07-15 · `docs/bmad-iap-cadrage.md` §Trajectoire, §KPIs, `.claude/skills/`, `.claude/agents/ppt-designer.md`

Suite de passes le même jour (2026-07-15) : images encadrées passées de formes générées à de vraies photos libres de droit (Openverse CC0, `stock_images.py`, chaque photo vérifiée par rendu réel) ; ajout de `test_generate_deck.py` (première suite de tests fonctionnels du générateur — structure, alignement exact des images sur leur cadre, régressions, rendu réel LibreOffice) ; ajout de la rubrique « TODO — reprise de session » (portée aussi vers VSCode1 et VSCode2) ; puis 5 nouvelles slides — 3 « agents IA à créer » (why/what/gain, chapitre Cadrage), 1 « prudence IA » (chapitre Méthode), 1 « architecture SI » selon le niveau d'ambition A/B/C (chapitre Trajectoire) — deck porté à 28 slides.
— `CONFIRMÉ` · 2026-07-15 · `docs/cadrage-ppt/generate_deck.py`, `test_generate_deck.py`

Retour utilisateur le même jour (2026-07-15) : (1) le schéma de fonctionnement du §Trajectoire (COLLECTE→DIAGNOSTIC→CONCEPTION→RESTITUTION, bandeau Gate IA transversal, bandeau iap-risk-reviewer, boucle de réévaluation ⟲) n'avait jamais sa propre slide — ajout de `slide_schema_fonctionnement` en tête du chapitre Trajectoire, deck porté à 29 slides. (2) La slide « vision » (slide 3), centrée sur le seul point de doctrine IA, a été recadrée sur le pourquoi du projet, les enjeux, une difficulté de mise en œuvre et ce même risque IA (devenu une puce parmi d'autres). En vérifiant le rendu réel : la variante **grasse** du glyphe « ⟲ » manque dans la police du template (case vide sous LibreOffice) — bug pré-existant sur 3 slides plus anciennes, corrigé au passage (`bold=False` ciblé sur ce caractère).
— `CONFIRMÉ` · 2026-07-15 · `docs/cadrage-ppt/generate_deck.py`

## God nodes — concepts les plus connectés

| Concept | Pages liées | Criticité |
|---------|-------------|-----------|
| Gate IA & confidentialité | [technical/architecture.md](technical/architecture.md), [business/index.md](business/index.md) | Critique |
| BMAD IAP (11 agents / 11 workflows / 14 templates / 9 checklists) | [technical/architecture.md](technical/architecture.md), [business/index.md](business/index.md) | Haute |
| Export markdown agentic-ou-documentation (nouveau, v2.0) | [business/index.md](business/index.md) | Haute |

## Carte des domaines métier

- [Transformation Infra as a Product](business/index.md) — module de cadrage consulting pour transformer une organisation infra en plateforme produit tout en traitant structurellement le gaspillage

## Points critiques actifs 🔴

- Le module `bmad-iap/` lui-même (agents/, workflows/, templates/, knowledge/) n'existe pas encore physiquement dans ce dépôt — seul le cadrage est rédigé à ce stade
  — `CONFIRMÉ` · onboarder · 2026-07-07 · absence de dossier `bmad-iap/`
- Le `module.yaml` du futur module dépend d'un outillage externe (`bmb`, bmad-builder) non encore invoqué localement — scaffolding prévu en MVP1
  — `CONFIRMÉ` · onboarder · 2026-07-07 · `docs/bmad-iap-cadrage.md` §Structure, "Résolution module.yaml"

## Zones d'ombre

- Pas de CI/CD (`.github/workflows/` absent) — mais **100 tests automatisés** passent en local
  (`py -m pytest tests/ .claude/skills/pdf-quality/tests/`, mesuré le 2026-09-01) ; la page
  [technical/tests.md](technical/tests.md) décrit encore le dépôt comme documentaire, à reprendre
- Le socle du dispositif est **importé du hub de supervision** et référence des actifs qui n'ont
  jamais été propagés ici (`.claude/veille/veille.json`, `.claude/audits/`,
  `docs/wiki/technical/criteres-pratiques.md`, les 12 salles de table ronde,
  `.claude/dispositif/sync_dispositif.py`) — constaté par la revue du 2026-09-01, arbitrage en cours
- Process de redaction du REX source formalisé en principe seulement (voir `docs/bmad-iap-cadrage.md` §Points ouverts) — pas encore une étape de workflow reproductible

## TODO — reprise de session

État au 2026-11-05 (rubrique tenue à la main, hors bloc généré ci-dessous) :

- [ ] **Valider la slide 16** « Notre conviction sur les équipes avec l'IA » (nouvelle, deck 35 → 36 slides, matière : étude Vscode9 §5.2/§14) — non validée par l'utilisateur ; `docs/cadrage-ppt/generate_deck.py` et `test_generate_deck.py` modifiés, **non commités**.
- [ ] **`revue-increment`** avant commit (non jouée) ; `slide-text-polish` non passée sur la slide 16.
- [ ] **Rejouer `test_generate_deck.py` hors `WinError 6`** : son étape de rendu LibreOffice plante (soffice muet), donc **non vérifié** ; le rendu a été relu via PowerPoint COM (slides 13, 15, 16).
- [ ] **Reliquat non commité du dispositif** : `.claude/orchestration/gravite/*.jsonl`, `.claude/supervision/*` — committer ou nommer avant toute nouvelle demande.
- [ ] **58 commits depuis le dernier run journalisé** : vérifier qu'aucune demande ne s'y est perdue sans run ni arbitrage.

<!-- TODO-AGENTS:START — section générée par .claude/supervision/scan_transcripts.py, ne pas éditer à la main -->
## TODO agents 🤖

Constats automatiques du superviseur d'agents (usage mesuré dans les transcripts de session) :

⚠️ **Mesure incomplète** — 181 transcript(s) sur 181 absent(s) du disque. Un `n=0` ne veut plus dire « jamais invoquée » mais « on ne le voit plus » : les listes ci-dessous sous-estiment l'usage réel. Ne rien désinstaller sur cette base.

- **Désinstaller les shims BMAD dépréciés** (17) : `bmad-checkpoint-preview`, `bmad-create-architecture`, `bmad-create-prd`, `bmad-create-story`, `bmad-dev-story`, `bmad-document-project`, `bmad-edit-prd`, `bmad-editorial-review`, `bmad-editorial-review-prose`, `bmad-editorial-review-structure`, `bmad-generate-project-context`, `bmad-review-adversarial-general`, `bmad-review-edge-case-hunter`, `bmad-review-verification-gap`, `bmad-sprint-status`, `bmad-technical-research`, `bmad-validate-prd` — dépréciés par BMAD dans leur propre `description`, chacun avec son remplaçant ; le seul élagage qui ne repose pas sur notre mesure d'usage.
- **Skills projet sans usage** : `agent-securite`, `veille-agentic` — vérifier pertinence et déclencheurs.
- **Skills en sommeil (>30 j sans usage)** : `audit-technique`, `bmad-advanced-elicitation`, `bmad-agent-pm`, `bmad-agent-ux-designer`, `bmad-brainstorming`, `bmad-code-review`, `bmad-party-mode`, `bmad-review`, `bmad-revue`, `deck-design-library`, `deck-design-review`, `pptx-verify`.

Tableau de bord complet : [technical/agents-supervision.md](technical/agents-supervision.md) — régénéré à chaque session.
<!-- TODO-AGENTS:END -->
