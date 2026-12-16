# Analyse stratégique de la consultation RPG France & Belgique

## Audit organisationnel des équipes Data — Synthèse de la demande, arguments de conviction et hypothèses de réponse

**Version :** 1.0 — 2 décembre 2026  
**Document analysé :** *Cahier des charges — Audit organisationnel des équipes Data, RPG France et Belgique*, consultation d'octobre 2026, 13 pages.  
**Usage :** préparation d'une proposition commerciale, d'une soutenance et d'un cadrage de mission.  
**Statut :** analyse de consultation ; les hypothèses proposées ne constituent ni un diagnostic de l'existant ni des engagements de résultat.

> **Message stratégique :** RPG ne cherche pas uniquement à auditer des équipes Data : l'entreprise veut **sécuriser la production**, **rendre explicites les responsabilités entre RUN et BUILD**, **préparer une délégation de l'exploitation vers BRAVE** et **préserver la capacité de transformation au moment où le programme Kraken augmente la pression sur les ressources**. La réponse la plus convaincante doit combiner preuves factuelles, scénarios organisationnels arbitrables et transition sécurisée.

---

# 1. Synthèse exécutive

## 1.1. La demande en une phrase

**Comment mettre sous contrôle le RUN Data France/Belgique tout en créant une organisation et un modèle de responsabilités suffisamment clairs pour soutenir le BUILD, la cible MIRA/BRAVE et le programme Kraken, sans dégrader la continuité de service ni perdre la maîtrise des coûts ?**

## 1.2. Les cinq décisions que l'audit doit éclairer

1. **Quels services Data doivent être protégés en priorité ?** Clarifier la criticité métier, les niveaux de service attendus et les risques de rupture.
2. **Qui est responsable de quoi, de bout en bout ?** Distinguer propriété du service, exploitation quotidienne, résolution experte, évolutions, sécurité, architecture et gouvernance.
3. **Quelle capacité est réellement disponible pour le RUN et le BUILD ?** Dépasser les seules imputations déclaratives pour mesurer la charge récurrente, les interruptions, la capacité non planifiée et les points de saturation.
4. **Quelles activités peuvent être transférées à BRAVE, sous quelles conditions ?** Définir les frontières de responsabilité, les critères d'éligibilité, les prérequis, les engagements et les mécanismes de retour arrière.
5. **Quel modèle cible retenir et comment y parvenir ?** Comparer 2 à 3 scénarios concrets, décider d'une trajectoire, de son coût, de ses risques et de ses premiers jalons.

## 1.3. Les résultats opérationnels attendus

| Dimension | Situation à objectiver | Résultat souhaité |
|---|---|---|
| Fiabilité | RUN exposé aux arbitrages projets ; visibilité imparfaite sur incidents et continuité | Services critiques identifiés, couverture et responsabilités sécurisées |
| Responsabilités | RUN, BUILD et transverse cohabitent ; interfaces croisées | Périmètres explicites, RACI exploitable et règles de décision pour les cas ambigus |
| Capacité | Charge réellement consacrée au RUN difficile à mesurer | Capacité nette et charge RUN/BUILD/transverse consolidées par équipe et pays |
| Transfert | Frontière BUILD-to-RUN et future délégation à BRAVE à préciser | Contrat de service et critères d'acceptation avant transfert |
| Organisation | France/Belgique, interne/externe, onshore/nearshore | Options de target operating model comparées et recommandation motivée |
| Transformation | Kraken mobilise des ressources rares | Roadmap progressive avec protection du RUN et dépendances explicites |
| Pilotage | Risque de pilotage au volume plutôt qu'à la fiabilité | Indicateurs de qualité de service, capacité, fiabilité et exposition aux risques |

**Important :** les éléments de « situation à objectiver » sont issus des enjeux exposés dans la consultation (p. 3-9) ; ils ne prouvent pas que chaque difficulté soit présente avec le même niveau de gravité dans chaque équipe.

## 1.4. Proposition de valeur recommandée

> **« En huit à neuf semaines calendaires environ, avec une mobilisation adaptée aux congés et à la disponibilité des données, nous transformons un paysage RUN/BUILD aujourd'hui difficile à lire en un ensemble de décisions démontrables : services critiques et risques priorisés, capacité objectivée, responsabilités de bout en bout, 2 à 3 modèles MIRA/BRAVE évalués, puis trajectoire de bascule sécurisée et chiffrable. »**

Cette formulation est une **promesse d'approche**, pas une garantie de durée ou d'amélioration opérationnelle : le calendrier exact, les moyens, les données et le périmètre restent à confirmer.

---

# 2. Décryptage de la demande explicite

## 2.1. Nature de la consultation

RPG sollicite un **audit organisationnel et opérationnel** couvrant les dimensions **humaines, organisationnelles, opérationnelles, capacitaires, financières, contractuelles et technologiques** (p. 3). La mission n'est donc ni un simple benchmark de structures, ni une revue purement technique, ni un exercice isolé de gestion des effectifs.

Le mandat comprend :

- Diagnostic factuel de l'organisation actuelle et de l'exploitation Data.
- Classification commune des activités RUN, BUILD et transverses, notamment dans les zones grises.
- Identification des risques et dépendances humaines, techniques, fournisseurs et géographiques.
- Analyse des capacités réelles et des dépenses par équipes, pays, catégories et périodes.
- Élaboration de **2 à 3 scénarios** de modèle opérationnel cible, avec comparaison multicritère et recommandation.
- Définition d'une feuille de route immédiate, de consolidation et structurante.

## 2.2. Périmètre organisationnel et géographique

La consultation vise RPG France, RPG Belgique, leurs activités mutualisées ainsi que les contributions de fournisseurs et centres de services. La couverture évoque notamment :

- Data Analysts Sales & Care ;
- Data Engineering / Big Data & Data Science ;
- SRE BO/FO & Data, cité en page de garde et dans les interfaces à examiner ;
- les acteurs métiers, sécurité, architecture, projets et fournisseurs concernés par le fonctionnement des services.

**Réserve de périmètre :** le texte annonce « trois équipes » en p. 3, mais la liste détaillée en p. 4 n'explicite que deux équipes (*DATA* et *DATA Big Data*). La place exacte des SRE doit donc être **confirmée avant chiffrage ferme**, ainsi que le niveau de profondeur de l'audit sur les équipes contributrices.

## 2.3. Les frontières RUN/BUILD que RPG veut rendre décidables

Le cahier des charges insiste à juste titre sur les cas ambigus (p. 5-6) :

| Cas frontière | Question de décision à formaliser | Règle de départ à tester |
|---|---|---|
| Anomalie ou évolution | Corrige-t-on un écart au service convenu ou change-t-on la promesse ? | Correctif de service existant = RUN/correctif ; nouvelle capacité métier = BUILD, sauf règles de petits changements |
| Maintenance évolutive ou projet | L'activité modifie-t-elle significativement le périmètre, le risque ou la valeur ? | Seuils de coût, complexité, dépendances et impacts définis collectivement |
| Automatisation du RUN | Qui finance et réalise une amélioration réduisant le travail récurrent ? | Backlog de fiabilité dédié, capacité réservée et arbitrage selon valeur/risque |
| Réduction de dette technique | Maintenance ou investissement ? | Classer selon objectif, criticité, caractère récurrent et impact ; ne pas masquer la dette dans le RUN courant |
| Hypercare | Quand le projet cesse-t-il d'être responsable ? | Durée, critères de sortie et responsabilités de crise formalisés |
| Mise en production | Qui donne l'accord d'acceptation opérationnelle ? | Checklist et décision d'acceptation tracée, avec possibilité de refus motivé |
| Contribution RUN à un projet | Comment éviter de sacrifier la production ? | Capacité dédiée, réservation anticipée et droit d'escalade en cas d'incident critique |
| Demandes métiers hors projet | S'agit-il de service standard, petite évolution ou nouvelle demande produit ? | Catalogue, typologie, seuils et file de priorisation partagés |

**Argument clé :** la séparation des responsabilités doit être **opérationnelle et contractuelle**, pas seulement comptable ou organigrammique.

## 2.4. Exigences de méthode

RPG attend une démarche combinant documentation, entretiens, ateliers transfrontaliers, observation du RUN, analyse d'échantillons d'incidents et changements, données de capacité/budget, benchmark et co-construction. Le prestataire doit **distinguer explicitement** faits établis, perceptions, risques, recommandations et hypothèses non démontrées (p. 11).

C'est un point différenciant : une proposition fondée principalement sur des entretiens et des opinions serait insuffisante. Il faut une **triangulation des preuves** : mesures, documents, cas observés et validation collective.

## 2.5. Livrables contractuels : onze objets attendus

| N° | Livrable prévu | Finalité de décision |
|---|---|---|
| 1 | Document de cadrage | Valider le périmètre, le plan de mission et les critères d'analyse |
| 2 | Cartographie de l'existant | Montrer qui fait quoi, sur quels services et à quelles interfaces |
| 3 | Matrice RUN/BUILD/transverse | Doter les équipes d'un langage et de règles d'arbitrage partagés |
| 4 | Analyse capacitaire | Mettre en évidence charge, disponibilité, fragilité et coût |
| 5 | RACI actuelle et cible | Désigner les responsables et clarifier les points de décision |
| 6 | Diagnostic de maturité | Évaluer les pratiques d'exploitation et de gouvernance |
| 7 | Cartographie des risques | Prioriser ce qui menace la continuité ou la transformation |
| 8 | Scénarios d'organisation cible | Comparer des options différentes et réalistes |
| 9 | Recommandation finale | Permettre un arbitrage sur le modèle, le dimensionnement et la gouvernance |
| 10 | Feuille de route de transformation | Organiser les actions, responsables, échéances et prérequis |
| 11 | Restitution exécutive | Obtenir les décisions nécessaires à l'exécution |

**Implication commerciale :** l'offre forfaitaire doit couvrir **les phases 1 à 5 et les 11 livrables**. L'accompagnement au déploiement est une **option distincte**, et ne doit pas être présenté comme inclus dans le diagnostic (p. 13).

---

# 3. Lecture des besoins implicites et tensions sous-jacentes

Les besoins ci-dessous constituent une **interprétation stratégique**, à confirmer en entretien de qualification.

## 3.1. Tension n° 1 : la production est exposée à la concurrence des projets

**Indices documentaires :** mêmes ressources mobilisées sur RUN et BUILD ; arbitrages entre incidents, maintenance, dette et projets ; difficulté à mesurer la capacité RUN ; lancement de Kraken en septembre 2026 (p. 3).

**Hypothèse :** les équipes exécutent une partie du RUN par interruptions successives plutôt que sur une capacité maîtrisée et planifiée. Les projets peuvent provoquer du travail de production non anticipé et les incidents interrompre le BUILD.

**Risque métier :** baisse de prévisibilité, pression sur les personnes clés, retards de projets et fragilisation du service.

**Réponse à privilégier :** établir la charge RUN incompressible et la variabilité réelle, puis définir des règles de protection et d'arbitrage fondées sur la criticité des services.

## 3.2. Tension n° 2 : la cible d'organisation est orientée, mais pas encore opérable

**Indice :** le document fixe une évolution vers des équipes MIRA et la délégation des activités de production vers BRAVE (p. 6 et p. 9), tout en exigeant plusieurs scénarios.

**Hypothèse :** la direction a défini une intention de transformation, sans avoir stabilisé toutes les responsabilités, capacités, frontières de sourcing, mécanismes de gouvernance et critères de transfert.

**Risque :** confondre délégation de tâches et transfert de responsabilité ; déplacer des incidents sans supprimer les causes ; recréer des escalades permanentes vers les experts historiques.

**Réponse :** définir d'abord les services, les responsabilités et l'aptitude à exploiter ; comparer ensuite des variantes compatibles avec MIRA/BRAVE.

## 3.3. Tension n° 3 : la transversalité France/Belgique crée des coûts cachés

**Indices :** responsabilités partagées ou croisées ; activités mutualisées ; divergences de pratiques, imputations et fournisseurs (p. 3, 7-8).

**Hypothèse :** certaines décisions sont prises selon le pays ou les individus plutôt que selon un cadre commun de service, de priorité ou de responsabilité.

**Réponse :** distinguer ce qui doit être harmonisé (catalogue, incidents, règles BUILD-to-RUN, indicateurs, gouvernance) de ce qui peut rester local (contraintes légales, métier, horaires, contrats et capacité).

## 3.4. Tension n° 4 : la capacité annoncée n'est pas nécessairement la capacité utile

**Indices :** extraction temps/imputations, données individuelles, internes/externes, onshore/nearshore, charge non planifiée et backlogs exigés (p. 7-8 et p. 12).

**Hypothèse :** l'organisation dispose de données partielles ou hétérogènes, potentiellement trop fragiles pour décider directement d'une réduction ou d'une réaffectation d'effectifs.

**Réponse :** construire une base de capacité *reconciliée* : disponibilité théorique, capacité nette, charge observée, interruptions, activités hors ticket, dépendances et écart à la demande.

## 3.5. Tension n° 5 : la dépendance aux personnes et aux fournisseurs menace le transfert

**Indices :** savoir concentré, back-ups, documentation, dépendances individuelles et contractuelles (p. 5 et 8).

**Hypothèse :** certains services ne sont pas transférables en sécurité sans reconstitution des connaissances, accès, procédures et responsabilités d'escalade.

**Réponse :** utiliser une évaluation de **transférabilité par service**, et non un programme de délégation « tout ou rien ».

## 3.6. Tension n° 6 : la qualité Data ne se réduit pas à la disponibilité d'une plateforme

**Indices :** flux, transformations, Data Science, restitution d'indicateurs et utilisation métier (p. 3-4).

**Hypothèse :** les indicateurs actuels peuvent être trop centrés sur les tickets ou sur les composants techniques et insuffisamment liés à la disponibilité réelle des données, leur fraîcheur, leur complétude ou leur pertinence métier.

**Réponse :** associer au pilotage RUN les métriques **Data Reliability** : fraîcheur, complétude, exactitude sur contrôles représentatifs, taux de réussite des pipelines et délai de restauration de la consommation métier.

---

# 4. Points sensibles, incohérences et questions précontractuelles

| Priorité | Sujet à clarifier | Pourquoi cela compte | Position recommandée |
|---|---|---|---|
| **Critique** | Le texte annonce trois équipes, mais n'en détaille que deux ; SRE cité en couverture | Périmètre et charge d'audit non stabilisés | Obtenir la liste nominative des équipes et leurs interfaces ; préciser le degré d'analyse des SRE |
| **Critique** | MIRA et BRAVE non définis dans le document | Impossible de concevoir un modèle de délégation sans connaître mandats et limites | Demander mandats, catalogue BRAVE, droits de décision, modèle de facturation et SLA existants |
| **Critique** | Date de remise : 28 novembre 2026, déjà passée au 2 décembre 2026 | Risque administratif de non-recevabilité | Vérifier immédiatement la recevabilité d'une réponse et le calendrier de soutenance |
| **Critique** | Section « critères d'évaluation des offres » annoncée au sommaire mais absente du corps | Incertitude sur pondération prix/méthode/équipe | Solliciter grille et modalités d'évaluation officielles |
| **Élevée** | Volume de services, pipelines, plateformes, pays, fournisseurs et interlocuteurs inconnu | Risque majeur sur le forfait ferme | Proposer des hypothèses de volumétrie et un échantillonnage explicite |
| **Élevée** | Disponibilité effective des données « sous réserve » | Analyse capacitaire et financière possiblement incomplète | Prévoir un protocole de qualité de données et des méthodes de triangulation |
| **Élevée** | Niveau d'engagement des managers France/Belgique et BRAVE non précisé | La validation des scénarios peut être bloquée | Instaurer sponsor, instances de décision et jalons de validation |
| **Élevée** | Articulation avec les jalons Kraken | Risque de solliciter les personnes au pire moment | Obtenir la roadmap Kraken et convenir de créneaux protégés |
| **Moyenne** | Entité juridiquement contractante, langue des travaux et modalités de déplacement | Incidence sur coûts et planning | Définir un cadre unique de gouvernance et les modalités d'intervention |
| **Moyenne** | Profondeur souhaitée de la revue technique des plateformes | Dérive vers un audit architecture ou cybersécurité exhaustif | Borner l'analyse technique aux risques opérationnels et aux interfaces indispensables |
| **Moyenne** | Conditions de partage et de suppression des données personnelles et budgétaires | Risque de confidentialité et de non-conformité | Préférer des extractions minimisées, anonymisation et contrôle d'accès |

**Point de vigilance majeur :** la consultation demande simultanément un diagnostic étendu, onze livrables, une analyse financière fine et 2 à 3 scénarios dans une fenêtre couvrant les congés de fin d'année. Un forfait crédible doit **énoncer les volumes de référence, le mode d'échantillonnage et les points de validation**, sans réduire silencieusement le périmètre contractuel.

---

# 5. Positionnement et proposition de valeur à défendre

## 5.1. Positionnement recommandé

**« Audit décisionnel et design d'un operating model Data fiable »**, plutôt que simple « audit organisationnel ».

Ce positionnement reste conforme au cahier des charges, mais met en avant une différence : l'audit ne vaut que par les décisions qu'il permet de prendre et la transition qu'il sécurise.

Trois piliers structurent la proposition :

1. **Objectiver** : mesurer le fonctionnement réel des services, la capacité, les coûts et les dépendances.
2. **Concevoir** : co-construire plusieurs operating models compatibles MIRA/BRAVE, comparés selon des critères explicites.
3. **Sécuriser** : préparer une trajectoire progressive avec des critères de transférabilité, des décisions, des responsables et des indicateurs de résultat.

## 5.2. Les sept arguments de conviction

### Argument 1 — « Nous partons des services critiques, pas de l'organigramme »

- **Conviction :** réorganiser des équipes sans identifier les services à protéger déplace les risques au lieu de les réduire.
- **Preuve à proposer :** cartographie services → criticité → propriétaire → chaîne technique → couverture de support → risques → dépendances.
- **Bénéfice client :** arbitrages justifiés par les impacts métier et la continuité d'activité.

### Argument 2 — « Nous rendons enfin la capacité RUN visible et défendable »

- **Conviction :** une répartition déclarative des personnes entre RUN et BUILD ne suffit pas à protéger la production.
- **Preuve :** rapprochement des temps, incidents, astreintes, activités récurrentes, changements et observations d'échantillons.
- **Bénéfice :** dialogue factuel sur capacité incompressible, marge d'imprévu et disponibilité pour Kraken.

### Argument 3 — « Nous clarifions la responsabilité de bout en bout, même lorsque l'exécution est déléguée »

- **Conviction :** déléguer une activité à BRAVE n'efface ni la responsabilité de service ni le besoin de compétence de niveau expert.
- **Preuve :** RACI par activité et scénario, modèle d'escalade, définition du responsable de service, engagements fournisseurs.
- **Bénéfice :** suppression des « trous dans la raquette » et des renvois de responsabilité.

### Argument 4 — « Nous sécurisons le BUILD-to-RUN avant d'accélérer le BUILD »

- **Conviction :** l'industrialisation commence avant la mise en production, pas après le lancement d'un incident.
- **Preuve :** dossier d'exploitabilité, critères d'acceptation, hypercare et exit criteria.
- **Bénéfice :** moins de dette d'exploitation transférée et meilleure prévisibilité des projets.

### Argument 5 — « Nous proposons de vrais choix, pas un scénario décidé à l'avance »

- **Conviction :** MIRA/BRAVE définit une direction, mais plusieurs modèles de gouvernance et d'exploitation sont possibles.
- **Preuve :** trois scénarios distincts, grille multicritère pondérée, coûts et risques, recommandation motivée.
- **Bénéfice :** la direction peut arbitrer sur des compromis visibles plutôt que valider un organigramme théorique.

### Argument 6 — « Notre trajectoire protège Kraken et les équipes »

- **Conviction :** une transformation d'exploitation doit réduire les sollicitations inutiles et ne pas entrer en concurrence aveugle avec le programme majeur.
- **Preuve :** feuille de route avec quick wins, dépendances Kraken, charge de transformation et séquences de bascule par service.
- **Bénéfice :** éviter la double surcharge, préserver les compétences clés et limiter le risque de régression.

### Argument 7 — « Nous produisons des mécanismes qui vivent après l'audit »

- **Conviction :** onze livrables statiques ne suffisent pas si personne ne peut les mettre à jour ni piloter les décisions.
- **Preuve :** matrices réutilisables, registre de décisions, scorecards de fiabilité et de capacité, backlog d'actions priorisées.
- **Bénéfice :** appropriation interne, pilotage régulier et moindre dépendance au cabinet.

## 5.3. Formulations courtes pour la soutenance

> « La séparation RUN/BUILD n'est pas notre point de départ : c'est une conséquence d'une responsabilité de service enfin clarifiée. »

> « Le RUN ne se sanctuarise pas par une ligne d'organigramme, mais par une capacité mesurée, des règles d'arbitrage et des engagements explicites. »

> « Un transfert réussi vers BRAVE est un transfert d'activités exploitables, pas un transfert de dette, d'incidents et de connaissances tacites. »

> « Kraken rend cette mission urgente : chaque ressource critique mobilisée simultanément par le RUN et le projet représente un risque à objectiver avant l'arbitrage. »

> « Notre valeur n'est pas de recommander un modèle standard ; elle est de rendre possibles et sûres les décisions du commanditaire. »

---

# 6. Hypothèses de modèle opérationnel cible

Les trois scénarios ci-dessous sont des **hypothèses de travail**, proposées pour alimenter les ateliers. Ils présupposent que MIRA et BRAVE seront définis avec précision au cadrage. Ils doivent tous respecter le principe non négociable du cahier des charges : **séparation explicite des activités RUN, BUILD et transverses**, sans nécessairement imposer des silos humains rigides.

## 6.1. Principes invariants, quel que soit le scénario

- Un **propriétaire de service** responsable de la performance et des décisions est désigné pour chaque service critique.
- Les activités RUN, BUILD, amélioration de fiabilité et transverse sont typées, mesurables et arbitrées selon des règles connues.
- La charge opérationnelle incompressible et la réserve pour imprévus sont protégées.
- La responsabilité métier, la responsabilité de service et l'exécution fournisseur ne sont pas confondues.
- Les compétences critiques disposent d'une couverture et d'un plan de transfert.
- Le passage BUILD-to-RUN repose sur des critères formalisés et opposables.
- Le modèle retenu reste compatible avec Kraken, les contrats en vigueur et les contraintes France/Belgique.

## 6.2. Scénario A — RUN centralisé et industrialisé autour de BRAVE

**Principe :** BRAVE prend en charge l'essentiel des tâches de production standardisables. Les équipes MIRA se concentrent sur la conception, les évolutions, l'expertise, la remédiation complexe et l'amélioration de l'exploitabilité. La gouvernance centrale conserve la responsabilité des services et des arbitrages.

**Répartition indicative :**

- **BRAVE :** supervision, opérations récurrentes, support standard, incidents selon périmètre contractuel, exécution de procédures, reporting opérationnel.
- **MIRA :** développement et évolutions, support expert d'escalade, analyse des causes racines complexes, automatisation et préparation du handover.
- **Responsables de services internes :** qualité de service, risque, priorités, validation des engagements et fournisseurs.
- **SRE / transverse :** standards de fiabilité, observabilité, sécurité d'exploitation et amélioration continue selon responsabilités existantes.

**Avantages :** clarté d'exécution, mutualisation, standardisation, spécialisation du RUN, meilleure lisibilité des coûts.

**Limites / risques :** interfaces et escalades plus nombreuses ; dépendance contractuelle ; perte potentielle de connaissance opérationnelle côté BUILD ; difficulté de transférer des services instables.

**Conditions de réussite :** catalogue de services, procédures, astreintes, accords d'exploitation, transfert de connaissances, niveaux d'escalade, contrat BRAVE et disponibilité de L3.

**À privilégier si :** une part élevée du RUN est standardisable et si BRAVE possède des capacités éprouvées sur les technologies Data concernées.

## 6.3. Scénario B — Responsabilité produit/service de bout en bout avec exécution BRAVE déléguée

**Principe :** des équipes orientées produits ou services Data (éventuellement MIRA) restent **accountable** sur leurs services de bout en bout. BRAVE exécute un périmètre d'exploitation défini ; le BUILD porte dès la conception la qualité d'exploitation et assure l'expertise avancée.

**Répartition indicative :**

- **Équipe produit/service Data :** roadmap, fiabilité fonctionnelle, qualité des données, dette, capacité de support expert, acceptation des décisions de risque.
- **BRAVE :** opérations récurrentes, réponse initiale, automatisation et remédiation standard, escalades documentées.
- **SRE / plateforme :** standards d'observabilité, fiabilité transversale, outillage et pratiques communes.
- **Gouvernance :** arbitrage produit/service, capacité et coûts par chaîne de valeur.

**Avantages :** responsabilité de bout en bout, lien entre création de valeur et exploitation, réduction du risque de « jeter par-dessus le mur », incitation à l'automatisation.

**Limites / risques :** forte sollicitation des équipes produit ; exigence de maturité des owners ; disparités d'exécution entre domaines ; possibilité d'une séparation RUN/BUILD trop peu lisible si les processus ne sont pas typés.

**Conditions de réussite :** ownership formalisé, SLO par service, capacité RUN dédiée ou réservée, règles d'escalade, gouvernance des priorités, visibilité sur le coût complet.

**À privilégier si :** les services Data ont des propriétaires clairement identifiables et si la continuité d'expertise BUILD est un facteur majeur de fiabilité.

## 6.4. Scénario C — Modèle fédéré selon la criticité et la transférabilité des services

**Principe :** un modèle hybride, différencié selon la criticité, la maturité d'exploitation et les exigences métiers des services. BRAVE assure la production industrialisable ; des capacités RUN spécialisées restent proches des services critiques ou non transférables ; MIRA conserve le BUILD et une expertise de dernier niveau.

**Répartition indicative :**

- **Classe 1 — services critiques/instables :** exploitation renforcée avec responsabilité de service interne, expertise Data au plus près et transfert progressif conditionné.
- **Classe 2 — services standardisés :** RUN largement exécuté par BRAVE selon contrat, observabilité et critères d'acceptation.
- **Classe 3 — services en transformation :** MIRA et BRAVE fonctionnent temporairement en binôme sur hypercare, montée en compétences et automatisation.
- **Socle transversal :** gouvernance commune, catalogue, pilotage capacitaire, fiabilité et contrôles.

**Avantages :** réduction du risque de rupture ; transition pragmatique ; capacité à tenir compte des différences de maturité ; apprentissage progressif.

**Limites / risques :** modèle plus complexe à gouverner ; coût possible d'une période de double fonctionnement ; risque de prolonger indéfiniment les exceptions.

**Conditions de réussite :** classification vérifiable des services, dates et critères de sortie des régimes dérogatoires, gouvernance ferme, pilotage de la dette, trajectoire de rationalisation.

**À privilégier si :** la maturité des services et des compétences est hétérogène et si le calendrier de Kraken réduit la tolérance au risque d'une bascule rapide.

## 6.5. Comparaison illustrative des scénarios

La matrice suivante sert de **support d'atelier**, et non de résultat d'audit. Les poids sont proposés à titre indicatif et devront être validés avec les décideurs.

| Critère | Pondération initiale à discuter | A — RUN centralisé | B — Responsabilité produit | C — Modèle fédéré |
|---|---:|---|---|---|
| Protection immédiate des services critiques | 25 % | Dépend de la maturité BRAVE | Bonne si équipes produit disponibles | Favorable pour transition progressive |
| Clarté des responsabilités | 20 % | Forte si contrats et RACI solides | Forte si ownership explicite | Forte si segmentation correctement gouvernée |
| Compatibilité Kraken et charge de transition | 20 % | Risque de bascule concentrée | Charge répartie chez les équipes produit | Déploiement échelonné possible |
| Maîtrise des coûts et capacités | 15 % | Mutualisation potentielle | Transparence par service/product | Coût de coexistence temporaire |
| Transférabilité vers BRAVE | 10 % | Dépend de la standardisation | Transfert partiel sous responsabilité produit | Transfert par vagues selon readiness |
| Robustesse France/Belgique | 10 % | Standard commun, adaptation locale à préciser | Risque de dispersion à piloter | Adaptabilité forte avec gouvernance commune |

**Recommandation provisoire :** instruire le **scénario C comme hypothèse de transition**, comparer sérieusement A et B comme modèles de référence ou d'aboutissement, sans présélectionner le gagnant. Cette préférence *conditionnelle* tient à la combinaison d'une échéance courte, du programme Kraken et des risques de transfert identifiés dans le cahier des charges ; elle devra être confirmée ou infirmée par les faits.

## 6.6. Éviter la fausse opposition « produit » versus « RUN protégé »

Le modèle produit ne signifie pas que chaque équipe doit exécuter elle-même toutes les opérations. Il suppose plutôt :

1. Un responsable de service clairement nommé.
2. Des engagements de service et de qualité Data compris par les métiers.
3. Un **contrat d'interface** entre la production opérée et l'évolution du service.
4. Une capacité explicite pour incidents, fiabilité et dette.
5. Un droit d'arbitrage aligné sur la criticité du service et non seulement sur le calendrier des projets.

**Conviction pour RPG :** il est possible de **déléguer l'exécution du RUN à BRAVE tout en maintenant un ownership produit/service de bout en bout**. Il faut surtout éviter que « séparer RUN et BUILD » devienne « rompre la boucle d'apprentissage entre production et conception ».

---

# 7. Modèle de responsabilité et transfert BUILD-to-RUN

## 7.1. Rôles à définir dès le cadrage

- **Responsable métier du service** : exigences, criticité, valeur, priorités métier, acceptation des compromis de service.
- **Service Owner IT/Data** : propriétaire de la fiabilité et de la performance du service de bout en bout, décisions de risque et arbitrages.
- **MIRA / équipe BUILD** : évolution, qualité de livraison, correction experte selon périmètre, documentation et readiness opérationnelle.
- **BRAVE / opérateur RUN** : exécution des services de production confiés, réaction aux alertes, procédures et escalade.
- **SRE / fonctions transverses** : pratiques d'observabilité, ingénierie de fiabilité, outillage, standards, continuité et appui expert selon périmètre retenu.
- **Sécurité, architecture, sourcing** : contrôles, décisions techniques, exigences de conformité et gestion contractuelle.

Le terme « Service Owner » désigne ici une **proposition de rôle**, pas nécessairement un poste supplémentaire. Il peut être porté par un responsable déjà en place, à condition d'éviter les doubles comptes de responsabilité.

## 7.2. Mini-RACI hypothétique à adapter

**Convention :** A = décideur comptable du résultat (*accountable*), R = réalise, C = consulté, I = informé ; une activité doit avoir un A clairement identifié. Les rôles SRE/sécurité peuvent être ajoutés selon les cas.

| Activité | Service Owner | BRAVE | MIRA/BUILD | Métier / demandeur |
|---|---|---|---|---|
| Définition des exigences et SLO du service | A/R | C | C | C |
| Supervision et opération standard déléguée | A | R | C | I |
| Pilotage de la résolution d'incident majeur | A | R sur le RUN délégué | R sur expertise L3 si requise | I/C |
| Correction experte du code/pipeline | A | C | R | I |
| Priorisation d'évolution fonctionnelle | R | C | R | A |
| Préparation opérationnelle d'une release | A | C / vérifie la readiness | R | I |
| Réception en exploitation | A | R / accepte selon délégation | R / fournit les preuves | I |
| Plan de réduction de dette de fiabilité | A | R sur automatisations RUN | R sur évolutions d'architecture/code | C |
| Gestion de performance fournisseur | A | R sur les engagements d'exécution | C | I |

**Précaution :** un RACI à lui seul ne suffit pas pour un incident. Il faut une **chaîne de commandement explicite**, des pouvoirs de décision, un circuit d'escalade et des règles d'arbitrage en cas de crise. De même, les activités partagées nécessitent une déclinaison par service et par niveau de support.

## 7.3. « Definition of Ready for RUN » : critères d'acceptation proposés

Chaque nouveau service ou changement majeur devrait disposer d'un **dossier d'exploitabilité** comprenant a minima :

- [ ] Identification du service, du propriétaire métier et du Service Owner.
- [ ] Criticité, plage de service, SLO/SLA et impacts métiers documentés.
- [ ] Architecture et dépendances amont/aval accessibles aux opérateurs autorisés.
- [ ] Supervision, alerting et observabilité démontrés en préproduction ou via tests définis.
- [ ] Procédures de reprise, restart, rejeu, correction, rollback ou contournement testées selon pertinence.
- [ ] Contrôles de qualité Data et points de détection de données absentes ou périmées identifiés.
- [ ] Inventaire des accès nécessaires et exigences de sécurité appliquées.
- [ ] Capacités, volumes, fenêtres batch et limites de performance documentés.
- [ ] Modèle de support L1/L2/L3 et astreinte, le cas échéant, validé.
- [ ] Consignes d'escalade et contacts de crise testés.
- [ ] Dépendances fournisseurs et obligations contractuelles vérifiées.
- [ ] Formation, transfert de connaissance et simulation de traitement effectués.
- [ ] Période d'hypercare, responsabilité du BUILD et critères de sortie définis.
- [ ] Décision d'acceptation tracée et réserves avec propriétaire et échéance consignées.

**Principe ferme :** pas de transfert silencieux. Une dérogation à un critère bloquant doit être **formellement acceptée par le responsable habilité**, avec mesure compensatoire et date de résorption.

## 7.4. Grille simple de transférabilité vers BRAVE

Évaluer pour chaque service, sur une échelle convenue de 0 à 3 :

1. **Stabilité** : récurrence des incidents, anomalies ouvertes, dette bloquante.
2. **Observabilité** : possibilité de détecter rapidement une défaillance opérationnelle ou Data.
3. **Exploitabilité** : documentation, procédures de reprise, automatisation.
4. **Transférabilité des savoirs** : couverture des compétences, binômage, accès.
5. **Clarté des responsabilités** : owner, niveaux de support, engagements, escalade.
6. **Prérequis de sécurité et continuité** : contrôles, habilitations, procédures, PCA/PRA selon criticité.
7. **Adéquation contractuelle** : périmètre BRAVE, horaires, SLA, gestion des changements et volumes.

**Sorties possibles :** « transférable », « transférable sous réserves et plan de sécurisation », « non transférable à ce stade ». Les seuils doivent être **validés au cadrage**, pas imposés sans connaissance du contexte.

## 7.5. Séquence type de délégation d'un service

```text
Inventaire et criticité
       |
       v
Évaluation de l'exploitabilité et des risques
       |
       v
Plan de comblement des écarts et documentation
       |
       v
Binômage MIRA / équipe en place / BRAVE
       |
       v
Simulation d'incident, transfert des accès, validation SLO
       |
       v
Acceptation formelle + hypercare + filet de sécurité
       |
       v
Runbook tenu à jour, KPIs suivis et sortie d'hypercare
```

La mission d'audit peut **définir et prioriser ce protocole**. La réalisation industrielle de toutes les bascules doit être chiffrée comme une phase d'exécution distincte, si elle n'entre pas dans le forfait demandé.

---

# 8. Démarche proposée : cinq phases, onze livrables

## 8.1. Fil conducteur : « preuves → arbitrages → trajectoire »

**Dispositif proposé :** un responsable de mission, un expert organisation/RUN-BUILD, une expertise DataOps/SRE, un appui capacitaire/financier, et une contribution ponctuelle de direction de mission. Les personnes peuvent cumuler certains rôles si leurs compétences le permettent.

### Phase 1 — Cadrer et sécuriser la preuve (semaine 1)

**Objectif :** éliminer les ambiguïtés de périmètre et aligner la gouvernance.

**Travaux :**

- Réunion sponsor France/Belgique et revue des attentes de BRAVE/MIRA.
- Validation des équipes, services, plateformes, pays, fournisseurs et échantillons.
- Cartographie des acteurs et calendrier des entretiens/ateliers.
- Inventaire des sources de données et protocole d'accès/confidentialité.
- Définition des critères de maturité, criticité, transférabilité et comparaison des scénarios.
- Validation d'un comité de décision et des jalons.

**Sortie :** livrable 1, dossier de cadrage validé ; registre initial d'hypothèses et de données manquantes.

### Phase 2 — Diagnostiquer le fonctionnement réel (semaines 2 à 4)

**Objectif :** révéler les écarts entre modèle formel et activités réellement exécutées.

**Travaux :**

- Entretiens ciblés : managers, responsables de services, métiers, SRE, équipes Data, BRAVE/fournisseurs et représentants Kraken.
- Revue de services de différentes criticités et maturités.
- Analyse d'un échantillon de tickets, problèmes, changements, mises en production et services Data.
- Observation de rituels d'exploitation et d'arbitrage.
- Réconciliation des données d'activité, de capacité, de coûts et de couverture de compétences.
- Cartographies des services, flux de responsabilité et processus de transfert.
- Diagnostic de maturité organisationnelle et DataOps.

**Sorties :** livrables 2, 3, 4, 5 (RACI actuel) et 6, avec explicitation des niveaux de confiance.

### Phase 3 — Prioriser les risques et les quick wins (semaines 4 à 5)

**Objectif :** distinguer les défauts structurels de ceux qui menacent immédiatement la production.

**Travaux :**

- Qualification des risques de continuité, compétences, sécurité, dette, sourcing, surcharges et transferts.
- Atelier de challenge France/Belgique sur probabilité, impacts et maîtrise existante.
- Définition d'un paquet de mesures immédiates : owners, back-ups, alertes critiques, séparation des backlogs, règles temporaires d'arbitrage.
- Validation des risques et mesures prioritaires avec le sponsor.

**Sortie :** livrable 7, cartographie des risques et plan de sécurisation court terme.

### Phase 4 — Co-construire et évaluer les modèles cibles (semaines 5 à 7)

**Objectif :** créer une véritable base d'arbitrage pour la cible MIRA/BRAVE.

**Travaux :**

- Ateliers de design du modèle opérationnel et des frontières RUN/BUILD/transverse.
- Élaboration de 2 à 3 scénarios différenciés (équipes, responsabilités, sourcing, gouvernance, interfaces).
- Évaluation de la capacité RUN et du besoin de transition par scénario.
- Simulation de situations critiques : incident majeur, passage en production, demande métier urgente, transfert BRAVE.
- Chiffrage comparatif par ordre de grandeur et analyse des impacts humains/contractuels.
- Critères de choix pondérés et recommandation motivée.

**Sorties :** livrables 5 (RACI cible), 8 et 9.

### Phase 5 — Construire la trajectoire et faire décider (semaines 7 à 9)

**Objectif :** transformer la cible en séquence de décisions et de chantiers exécutables.

**Travaux :**

- Construction de la roadmap : immédiat / consolidation / structurant.
- Définition des jalons de transfert, contrats d'interface et indicateurs.
- Identification des prérequis, dépendances Kraken, responsables, capacités et enveloppes de mise en œuvre.
- Revue contradictoire des options et validation avec le sponsor.
- Restitution exécutive incluant décisions attendues et arbitrages à trancher.

**Sorties :** livrables 10 et 11, avec validation du plan d'action et registre des décisions.

## 8.2. Calendrier prévisionnel à présenter sans ambiguïté

| Période indicative | Séquence | Jalon |
|---|---|---|
| Mi-décembre 2026 | Cadrage, données et plan de collecte | Go diagnostic |
| Fin décembre — début janvier | Collecte documentaire et analyses asynchrones compatibles avec les disponibilités | Qualité des données connue |
| Janvier 2027, première moitié | Entretiens, cas réels, capacité et maturité | Diagnostic factuel partagé |
| Janvier 2027, seconde moitié | Risques, quick wins, ateliers cibles | Scénarios comparables |
| Début février 2027 | Recommandation, dimensionnement et roadmap | Arbitrages préparés |
| Au plus tard mi-février 2027 | Restitution exécutive | Validation finale |

**Attention calendrier :** au 2 décembre 2026, la remise des offres annoncée au **28 novembre 2026** est passée et les soutenances sont prévues la première semaine de décembre. Le calendrier de réponse doit donc être **confirmé immédiatement avec RPG** ; la structure ci-dessus décrit la mission souhaitée, non un accord de participation à la consultation.

## 8.3. Facteurs d'efficacité pendant la mission

- Des **jalons courts** de validation plutôt qu'un diagnostic découvert à la restitution finale.
- Une collecte de données débutant dès le cadrage, avec un propriétaire par source.
- Des entretiens limités aux décisions et écarts non observables dans les données.
- Un **échantillonnage stratifié** des services : critiques/non critiques, FR/BE, historiques/nouveaux, BRAVE/non BRAVE, stables/instables.
- Des ateliers de conception avec acteurs opérationnels et décideurs : éviter les cibles impossibles à exploiter.
- Un registre continu « fait / perception / inférence / hypothèse / décision ».

---

# 9. Analyse capacitaire et financière : dispositif de preuve

## 9.1. Ce qu'il faut mesurer — et ne pas confondre

Une même personne peut apparaître « affectée BUILD » tout en absorbant quotidiennement des alertes, demandes, contrôles et interruptions. À l'inverse, toute activité de fiabilisation n'est pas nécessairement du RUN récurrent.

La méthode doit réconcilier **quatre vues complémentaires** :

1. **Capacité contractuelle et théorique :** ETP, jours ouvrés, temps partiels, contrats fournisseurs, périmètres FR/BE.
2. **Capacité nette :** capacité réellement mobilisable après absences, formations, rituels et charges structurelles.
3. **Charge constatée :** activités RUN, BUILD et transverse, tickets, changements, astreintes, support non tracé et reprises.
4. **Demande future :** backlog, dette, programme Kraken, mises en production, nouveaux services et variation du niveau de support.

**Formule de départ :**

```text
Capacité nette (jours) = capacité théorique disponible
                         - absences et indisponibilités
                         - charges transverses non imputables aux services

Capacité BUILD soutenable = capacité nette
                            - demande RUN récurrente
                            - réserve justifiée pour imprévus RUN
                            - contributions RUN aux projets déjà engagées
```

La réserve pour imprévus doit être **estimée à partir des variations historiques** et du niveau de service, non fixée arbitrairement à un pourcentage standard. En présence de données incomplètes, fournir un intervalle et les hypothèses correspondantes.

## 9.2. Dimensions d'analyse indispensables

| Axe | Découpe minimale recommandée | Lecture recherchée |
|---|---|---|
| Entité | France, Belgique, activités mutualisées | Effets de frontière et de gouvernance |
| Équipe | Data Analysts, Big Data/DS, SRE et autres contributeurs confirmés | Concentration des responsabilités et de la charge |
| Activité | RUN récurrent, correctif, technique, sécurité, évolution, projet, transverse, fiabilisation | Part réelle de chaque catégorie et ambiguïtés |
| Ressource | Interne/externe, rôle et compétences, sans évaluation individuelle publiée | Couverture, dépendances, substituabilité |
| Prestataire | BRAVE, autres fournisseurs/centres, selon réalité du sourcing | Coût, engagements, risque de dépendance |
| Période | Série temporelle suffisamment longue selon données disponibles | Saisonnalité, incidents et variabilité |
| Service | Criticité, volume de tickets, coûts, qualité et obsolescence | Coût/risque/valeur d'un service Data |

## 9.3. Méthodes de triangulation

- **Données déclaratives :** imputations, feuilles de temps, plannings, allocations RH.
- **Traces opérationnelles :** incidents, demandes, changements, événements, interventions planifiées, escalades.
- **Observation et entretiens :** échantillons de semaines types, activités invisibles dans les outils, interruptions, responsabilités de fait.
- **Données financières :** contrats, taux, abonnements, enveloppes projet/exploitation, coût des ressources et éventuelles dépenses de plateforme.

Il ne faut pas assimiler **nombre de tickets** à **charge réelle** : les tickets varient considérablement par gravité et les tâches critiques ne sont pas toutes tracées.

## 9.4. Restitution recommandée

- **Baseline RUN :** charge récurrente et charge variable par famille de services, avec intervalles de confiance.
- **Capacité protégée :** demande incompressible et couverture minimale en compétences, support et horaires.
- **Capacité exposée :** collaborateurs ou rôles sollicités simultanément pour le RUN et Kraken.
- **Vulnérabilités :** expert unique, transfert non documenté, connaissance concentrée chez un prestataire.
- **Simulations :** effet d'une hausse d'incidents, d'un jalon Kraken ou d'un transfert progressif vers BRAVE.

## 9.5. Exemple de simulation — strictement illustratif

Supposons un collectif disposant de **100 unités de capacité nette** sur une période :

- 35 unités de RUN récurrent constaté ;
- 15 unités d'imprévus RUN au percentile de dimensionnement retenu ;
- 10 unités de transverse et fiabilisation ;
- 40 unités restant disponibles pour le BUILD et les engagements projet.

Une planification de 55 unités de BUILD créerait alors une **surcharge théorique de 15 unités**, à discuter au regard des priorités. **Ces valeurs n'ont aucun lien établi avec RPG** ; elles illustrent le mécanisme de preuve attendu et les conséquences de la méconnaissance du RUN.

---

# 10. Mesure de la réussite : une scorecard Data Reliability + capacité

Le cahier des charges rappelle que les indicateurs doivent mesurer la **fiabilité et pas seulement le volume d'activité** (p. 11). Nous recommandons une scorecard équilibrée, à construire à partir des services réellement critiques.

| Famille | Indicateur | Définition et utilité | Fréquence indicative |
|---|---|---|---|
| Fiabilité | Disponibilité du service Data | Part du temps où le service répond à son engagement métier | Hebdomadaire / mensuelle |
| Fiabilité | Respect des SLO de fraîcheur | % de lots/jeux de données livrés dans la fenêtre attendue | Par traitement / hebdo |
| Fiabilité | Complétude/qualité des données | % de contrôles métiers ou techniques passés, selon périmètre défini | Quotidienne / hebdo |
| Incidents | MTTR / délai de restauration | Temps entre début de dégradation détectée et rétablissement du service | Par incident / mensuelle |
| Incidents | Incidents récurrents | Incidents répétés sur une cause connue ou un même service | Mensuelle |
| Capacités | Charge RUN non planifiée | Volume et poids des activités imprévues dans la capacité nette | Hebdomadaire |
| Capacités | Écart charge/capacité RUN | Demande constatée ou prévue vs capacité réellement mobilisable | Mensuelle |
| Capacités | Fragilité des compétences | % de services critiques avec un seul référent opérationnel ou sans back-up | Mensuelle |
| Transformation | Taux de transferts acceptés sans réserve bloquante | Services prêts à exploiter à la date convenue | Par transfert |
| Transformation | Incidents post-mise en production | Incidents imputables aux releases pendant l'hypercare | Par release / mensuelle |
| Transformation | Délai de résolution des points bloquants de handover | Temps de levée des réserves avant transfert | Hebdomadaire |
| Qualité d'exploitation | Couverture de supervision et runbooks | Part des services critiques disposant de moyens de détection et procédures testées | Mensuelle |
| Gouvernance | RACI/ownership explicite | % de services critiques avec propriétaire et escalade documentés | Mensuelle |
| Économie | Coût opérationnel par service/famille | Affectation explicable des coûts d'exploitation et de support | Trimestrielle |

### Précautions d'interprétation

- Les SLO doivent être **négociés avec les métiers** ; une valeur uniforme de disponibilité peut être absurde selon les services.
- Un MTTR qui baisse pendant que les récurrences augmentent ne prouve pas une amélioration durable.
- Un transfert « terminé » n'est pas une réussite s'il réintroduit une dépendance cachée à l'équipe d'origine.
- La trajectoire visera d'abord la **qualité de mesure**, puis la définition de cibles chiffrées réalistes. Aucune valeur cible RPG ne peut être présentée comme acquise avant baseline.

---

# 11. Cartographie initiale des risques à instruire

**Ce tableau est un registre de risques pressentis à partir du cahier des charges, pas un constat d'audit.** Les niveaux sont des *priorités d'investigation* et non des probabilités mesurées.

| Risque pressenti | Signal à rechercher | Impact potentiel | Mesure proposée | Priorité d'investigation |
|---|---|---|---|---|
| Rupture sur service Data critique | Service sans owner, monitoring ou procédure fiable | Indisponibilité ou données erronées pour les métiers | Cartographie criticité, propriétaire, runbook, couverture | Très haute |
| Surcharge RUN/BUILD sous Kraken | Surallocation de rôles rares, interruptions, retards et astreintes | Fatigue, projets retardés, incident non traité | Baseline capacité et règles de protection RUN | Très haute |
| Délégation prématurée à BRAVE | Absence de critères de readiness, documentation incomplète | Escalades, non-qualité, dépendances masquées | Évaluation de transférabilité et hypercare | Très haute |
| Responsabilités France/Belgique floues | Incidents réorientés, décisions sans arbitre | Temps de résolution accru, conflits de priorité | RACI par service et gouvernance commune | Haute |
| Concentration des savoirs | Expert unique, accès non partageables, faible back-up | Perte de continuité lors d'absence/départ | Plan de suppléance, binômage, transfert de connaissances | Haute |
| Dépendance fournisseur | Documentation détenue chez prestataire, SLA incomplets | Perte de maîtrise, coût, verrouillage | Revue contractuelle et ownership interne | Haute |
| Obsolescence et dette non financées | Incidents répétés, contournements, absence de backlog dédié | Dégradation progressive de la fiabilité | Backlog de fiabilité, priorisation fondée sur le risque | Haute |
| Qualité Data non mesurée | Plateforme « verte » mais données tardives ou fausses | Décisions métiers incorrectes | Observabilité bout en bout et SLO Data | Haute |
| Capacités/budgets incomparables | Codifications différentes entre pays et fournisseurs | Arbitrages de coûts biaisés | Dictionnaire commun et règles de réconciliation | Haute |
| Régression à la mise en production | Releases sans validation RUN ou hypercare non défini | Instabilité et retour au BUILD | Gate BUILD-to-RUN et critères de sortie | Haute |
| Confidentialité des données d'audit | Données RH, contrats et coûts nominativement exposés | Risque de confidentialité et de conformité | Minimisation, accès limités, anonymisation, suppression | Très haute |
| Charge excessive de l'audit | Managers et experts sollicités pendant Kraken | Impact sur les opérations et la transformation | Échantillonnage, collecte documentaire, créneaux protégés | Haute |

**Méthode attendue pour le livrable 7 :** probabilité, impact, contrôles existants, risque résiduel, responsable, mesure, échéance et dépendances. Les risques critiques doivent faire l'objet d'une **validation contradictoire** avant toute recommandation structurante.

---

# 12. Facteur humain et conduite du changement

## 12.1. Anticiper les résistances légitimes

Une réorganisation qui touche au RUN, au BUILD et à l'externalisation peut être perçue comme une remise en question de compétences ou de périmètres individuels. Or le cahier des charges demande explicitement des restitutions agrégées, sans évaluation individuelle (p. 12).

**Position à défendre :** l'objectif n'est pas d'attribuer des fautes, mais de rendre les services plus fiables et les rôles plus soutenables.

### Impacts à traiter

- Évolution des missions de certains experts, notamment de l'opération vers l'ingénierie, l'automatisation ou le support L3.
- Rôle du management dans les arbitrages RUN, BUILD et budget.
- Maintien d'un espace d'autonomie pour les équipes Data malgré la délégation des activités répétitives.
- Capitalisation des savoirs et sécurisation du transfert BRAVE.
- Harmonisation des règles entre les pays sans effacer les besoins spécifiques des équipes locales.

## 12.2. Accompagnement pragmatique

1. **Expliquer pourquoi :** partir des risques de service, des interruptions et de la pression Kraken.
2. **Faire participer :** ateliers avec managers, SRE, Data, BRAVE et représentants des consommateurs.
3. **Rendre les décisions transparentes :** critères de scénarios et compromis publiés.
4. **Créer des points d'appui :** owners, experts de référence et binômes de transfert.
5. **Éviter le « big bang » :** tester les nouveaux mécanismes sur un petit nombre de services représentatifs.
6. **Prévoir l'après-audit :** désigner des responsables de mise en œuvre et une gouvernance de suivi.

## 12.3. Gouvernance de mission proposée

| Instance | Participants à confirmer | Rythme indicatif | Décision attendue |
|---|---|---|---|
| Sponsor / comité de pilotage | Direction Data/IT France et Belgique, référents MIRA/BRAVE, sponsor Kraken si pertinent | Début, jalon intermédiaire, arbitrage cible, clôture | Priorités, validation, compromis |
| Comité opérationnel | Managers, Service Owners, Data, SRE, BRAVE | Hebdomadaire | Disponibilités, collecte, avancement, risques |
| Ateliers de conception | Représentants métiers et experts des services | Selon jalons | Scénarios, processus, critères de transfert |
| Groupe données et capacité | Finance/contrôle de gestion, RH/ressources, managers, fournisseurs autorisés | Collecte puis revue de cohérence | Qualité, hypothèses et limites des analyses |

---

# 13. Différenciation possible : approche « Infra/Data as a Product » et coachs augmentés par IA

Cette orientation est proposée comme **élément différenciant** cohérent avec une approche produit et IA, tout en restant proportionnée à une **mission d'audit**. Elle ne doit pas introduire artificiellement un chantier de déploiement d'IA non demandé.

## 13.1. Ce que l'approche produit apporte réellement

L'approche « Infra/Data as a Product » traite chaque service Data comme un engagement de valeur et de fiabilité envers des consommateurs identifiés :

- **Catalogue de services** compréhensible par les métiers.
- **Propriétaire de service** responsable du cycle de vie, de la qualité et du coût.
- **Engagements/SLO** conçus à partir de la consommation réelle des données.
- **Backlog de fiabilité et de dette** articulé avec la roadmap d'évolution.
- **Mesure de la valeur du RUN :** incidents évités, délais de rétablissement, qualité de service, temps opérationnel économisé.
- **Boucle BUILD → RUN → apprentissage → BUILD** pour industrialiser durablement.

**Message de conviction :** « Nous ne transformons pas une équipe RUN en centre de tickets ; nous renforçons sa capacité à délivrer des services Data fiables, lisibles et pilotables. »

## 13.2. Le rôle du « coach augmenté »

Le coach ou consultant garde la responsabilité de l'interprétation, de la facilitation et des recommandations. L'IA peut accélérer des tâches de préparation et de consolidation **si RPG l'autorise**, après vérification des contraintes de sécurité et de confidentialité :

- Assistance à la structuration d'une taxonomie RUN/BUILD à partir d'exemples anonymisés.
- Aide à la synthèse de verbatims **validés et expurgés de données sensibles**.
- Analyse préparatoire de dictionnaires de processus, rôles, services et interfaces.
- Mise en cohérence des matrices RACI et détection de trous ou de doubles responsabilités.
- Mise en forme de scénarios, fiches de risque, plans d'action et critères de transférabilité.
- Contrôles de cohérence entre chiffres, constats, hypothèses et recommandations.

**Ne pas promettre** que l'IA remplace la collecte, la validation humaine ou la compréhension de la culture France/Belgique.

## 13.3. Hypothèses d'agents IA — uniquement sous conditions

| Agent d'assistance envisageable | Utilité potentielle | Garde-fou indispensable |
|---|---|---|
| Agent « cartographie documentaire » | Repérer incohérences dans inventaires, runbooks, service catalog | Sources autorisées, accès minimum, traçabilité |
| Agent « classification d'activité » | Préclasser anonymement des activités RUN/BUILD à contrôler | Validation humaine des cas ambigus, pas de décision autonome |
| Agent « contrôle RACI » | Signaler les activités sans responsable ou avec doubles A | Revue obligatoire par les responsables concernés |
| Agent « synthèse de risques » | Structurer les preuves et proposer des questions de validation | Aucun risque considéré comme établi sans source |
| Agent « qualité de livrables » | Vérifier cohérence des termes, actions, livrables et décisions | Vérification manuelle finale, historique des versions |

### Conditions de mise en œuvre non négociables

- Accord préalable du client sur les outils, l'hébergement, la conservation et le périmètre des données.
- Respect des obligations contractuelles, des politiques internes, du RGPD lorsque applicable et des exigences de sécurité.
- Minimisation : aucun fichier individuel, contractuel ou confidentiel déversé dans un outil non approuvé.
- **Aucun agent ne doit disposer par défaut de pouvoir d'écriture sur des systèmes de production ou d'action autonome sur les services audités.**
- Vérification de l'exactitude et absence de décisions organisationnelles automatisées portant sur des individus.

**Positionnement commercial recommandé :** inclure, si autorisé, une **assistance méthodologique IA à faible risque** dans la production des livrables ; proposer en option un prototype strictement délimité, sur données synthétiques ou anonymisées. La valeur de l'offre doit rester démontrable **sans dépendance à l'IA**.

---

# 14. Architecture de réponse commerciale et hypothèses de chiffrage

## 14.1. Structure d'offre conforme au cahier des charges

**Forfait de base — ferme et non révisable, sous hypothèses contractuelles explicites :**

- Phases 1 à 5 dans leur intégralité.
- Livrables 1 à 11 inclus.
- Au moins 2 et au plus 3 scénarios cibles, en respectant le cahier des charges.
- Analyse capacitaire et financière dans le périmètre confirmé.
- Restitutions et ateliers inclus tels que précisés dans l'offre.
- Ventilation du prix HT par phase **et par livrable**, charges jours/homme par profil et TJM associés.
- Échéancier de facturation corrélé à la validation des livrables.
- Confidentialité, gouvernance, limites d'interprétation et responsabilité des validations documentées.

**Options indépendantes :** déploiement/pilote de transfert, PMO de transformation, accompagnement de managers/coachs, industrialisation de la scorecard, extension de périmètre, scénarios au-delà de ceux demandés et éventuel prototype d'assistance IA autorisé.

## 14.2. Hypothèses de volume à poser pour cadrer le forfait

Les volumes ci-dessous sont **des bornes de construction de devis**, pas des volumes RPG confirmés :

| Élément | Hypothèse de travail pour une offre initiale | Modalité de sécurisation |
|---|---|---|
| Équipes directement auditées | Les 2 équipes détaillées et le périmètre SRE à clarifier | Liste et mandats validés au cadrage |
| Pays | France et Belgique | Une gouvernance transfrontalière et ateliers mixtes |
| Entretiens | Environ 20 à 30 entretiens ciblés | Panel validé par le sponsor |
| Ateliers | Environ 4 à 6 ateliers collectifs | Participants et durée convenus au lancement |
| Services analysés en profondeur | Échantillon d'environ 10 à 15 services représentatifs | Criticité et sélection stratifiée approuvées |
| Historique opérationnel | Période convenue selon qualité et disponibilité | Préférence pour une période significative et comparable |
| Fournisseurs | BRAVE et autres acteurs réellement contributifs | Accès aux contrats et interlocuteurs désignés |
| Scénarios | 2 à 3 scénarios cibles différenciés | Grille de comparaison actée en phase 1 |
| Restitutions | Intermédiaire et finale, avec comités convenus | Calendrier et validation contractuels |

Ces hypothèses ne visent **pas à exclure des services de la cartographie globale** : elles distinguent **exhaustivité de l'inventaire** et **profondeur d'analyse des cas opérationnels**. Cette distinction doit être approuvée contractuellement.

## 14.3. Exemple indicatif de structure de charge, non contractuel

Une première enveloppe de travail pourrait être construite à titre interne sur **45 à 65 jours-homme** répartis comme suit, puis être recalculée après clarification du périmètre et des modalités de mobilisation :

| Profil | Fourchette indicative JH | Contribution principale |
|---|---:|---|
| Directeur de mission / expert senior | 4 à 6 | Sponsor, arbitrages, qualité et restitution |
| Responsable de mission / expert organisation | 20 à 26 | Entretiens, RACI, scénarios, gouvernance, roadmap |
| Expert SRE / DataOps / RUN-BUILD | 10 à 15 | Services, incidents, transférabilité, fiabilité |
| Analyste capacité / finance / sourcing | 8 à 12 | Réconciliation des charges, budgets, fournisseurs |
| Facilitation / conduite du changement | 3 à 6 | Ateliers, appropriation, trajectoire humaine |
| **Total** | **45 à 65** | **À confirmer, pas un devis** |

> **Réserve importante :** cette enveloppe n'est ni une réponse financière prête à soumettre ni une garantie de faisabilité. Elle dépend directement du nombre réel d'équipes/services, de l'accès aux données, du temps de mobilisation des acteurs, de la revue contractuelle et de la profondeur d'analyse requise. L'offre finale devra intégrer les frais éventuels, les TJM, les prix par livrable et la marge de risque du forfait.

## 14.4. Clé de ventilation financière indicative par phase

| Phase | Clé d'effort initiale à affiner | Livrables principalement associés |
|---|---:|---|
| 1 — Cadrage | 12 % | 1 |
| 2 — Diagnostic | 34 % | 2, 3, 4, 5 (actuel), 6 |
| 3 — Risques | 14 % | 7 |
| 4 — Scénarios et choix | 25 % | 5 (cible), 8, 9 |
| 5 — Roadmap et restitution | 15 % | 10, 11 |
| **Total** | **100 %** | **11 livrables** |

La répartition par **livrable** doit être détaillée séparément dans l'offre, car elle est explicitement demandée. Les pourcentages ci-dessus sont un exemple de ventilation d'effort, **pas** une proposition de prix ferme.

## 14.5. Options à forte pertinence pour RPG

| Option indépendante | Résultat concret | Point d'attention |
|---|---|---|
| **Pilote BUILD-to-RUN** | Transfert contrôlé d'un nombre défini de services représentatifs avec mesure avant/après | Définir les services, environnements, responsabilités et critères de réception |
| **PMO / coaching de transition** | Animation de la feuille de route, décisions et suivi des risques | Ne pas inclure la conduite opérationnelle du RUN sans mandat explicite |
| **Observabilité / scorecard Data** | Cadrage puis mise en service d'indicateurs techniques et métier | Dépendances aux outils et à l'accès aux données |
| **Capacité et sourcing** | Mise en place d'un reporting régulier des charges, coûts et fournisseurs | Définir le modèle de données et le responsable de mise à jour |
| **Accompagnement des owners et managers** | Coaching d'adoption du modèle, arbitrages, gouvernance produit/service | Limiter le nombre de personnes et la durée |
| **Assistant IA de contrôle documentaire** | Prototype encadré de cohérence RACI, runbooks ou risques | Accord sécurité et environnement autorisé requis |

### Proposition de différenciation commerciale

Inclure au forfait **un kit de mise en mouvement sans exécution technique** : fiches de rôle, checklist d'acceptation RUN, grille de transférabilité, tableau de suivi et priorisation des dix premières décisions. Cela renforce l'utilité des onze livrables sans vendre implicitement un déploiement complet.

---

# 15. Questions de qualification à poser à RPG

Ces questions doivent être adressées prioritairement au responsable de consultation, idéalement dans une session courte de clarification. **Les sept premières conditionnent directement le prix, le planning ou la pertinence des scénarios.**

## 15.1. Questions bloquantes avant remise/confirmation du forfait

1. **Recevabilité et calendrier :** la date limite du 28 novembre 2026 est-elle maintenue, ou un dépôt complémentaire et une soutenance restent-ils possibles ?
2. **Périmètre exact :** quelles sont les trois équipes annoncées ? Les SRE BO/FO & Data relèvent-ils d'un diagnostic complet ou d'une analyse d'interfaces ?
3. **MIRA :** que désigne précisément MIRA (mission, équipes, responsabilités et calendrier de transformation) ?
4. **BRAVE :** quel est le mandat actuel et cible de BRAVE (opérations déléguables, niveaux de support, horaires, plateformes, pays, contrats et compétences) ?
5. **Volumétrie :** combien de services, plateformes, traitements et applications sont concernés ; quelle part doit être analysée en profondeur ?
6. **Données :** quels historiques d'incidents, temps/imputations, coûts et contrats sont exploitables, avec quelle granularité et sur quelle période ?
7. **Critères de choix :** où figurent les critères d'évaluation annoncés au sommaire mais absents du document ; quels sont leurs poids respectifs ?

## 15.2. Questions de gouvernance et de cible

8. Quel sponsor peut arbitrer les conflits d'intérêt entre France, Belgique, MIRA, BRAVE et Kraken ?
9. L'objectif de délégation à BRAVE est-il une cible ferme sur tous les services, ou un principe soumis à leur exploitabilité ?
10. Qui détient aujourd'hui la responsabilité de bout en bout des services critiques ?
11. Quels événements ont motivé la consultation : incidents, dérives de coûts, difficultés de projet, audits antérieurs ou volonté préventive ?
12. Quelles obligations de service sont non négociables (horaires, disponibilité, sécurité, délais de rétablissement, contraintes de marché) ?
13. Quels jalons Kraken entre décembre 2026 et février 2027 limitent la disponibilité des équipes ?
14. Quels mécanismes d'arbitrage RUN/BUILD fonctionnent déjà et devraient être conservés ?
15. Existe-t-il un modèle commun de catalogue de services, CMDB, tickets, données et métriques France/Belgique ?
16. Quelle est la latitude de recommandation sur les contrats fournisseurs, sur les ressources et sur l'organisation managériale ?

## 15.3. Questions de mise en œuvre et de validation

17. Qui validera chaque livrable et sous quel délai, compte tenu des congés et des calendriers transfrontaliers ?
18. Faut-il prévoir une restitution dans les deux pays, en plusieurs langues ou pour plusieurs instances ?
19. Quels livrables comparables ou formats existants convient-il de réutiliser pour faciliter l'adoption ?
20. Comment RPG souhaite-t-il mesurer la réussite de la mission : qualité des décisions, transfert sécurisé, capacité libérée, réduction de risque ou appropriation ?
21. Quels sites et modalités d'accès au SI et aux équipes sont autorisés pour les intervenants externes ?
22. Une utilisation contrôlée d'outils d'assistance IA est-elle autorisée ? Si oui, sous quelle politique de données et de sécurité ?

### Règle de réponse en cas de non-réponse du client

Ne pas inventer les informations manquantes. Expliciter une **hypothèse de chiffrage**, proposer une **méthode de validation au cadrage** et, lorsque l'incertitude rend le forfait non crédible, demander une clarification contractuelle. Une absence de données peut être traitée par des estimations qualifiées, mais doit apparaître dans les limites du diagnostic.

---

# 16. Soutenance : narration recommandée et réponses aux objections

## 16.1. Trame de présentation en 12 slides

| Slide | Titre proposé | Message à faire retenir |
|---|---|---|
| 1 | RPG : sécuriser le RUN pour réussir la transformation Data | Nous avons compris l'enjeu métier et le moment |
| 2 | Les quatre tensions qui mettent le modèle sous pression | RUN/BUILD, capacité, France/Belgique, Kraken |
| 3 | Ce que l'audit doit permettre de décider | Services critiques, ownership, capacité, BRAVE, cible |
| 4 | Notre principe : service-first et preuves factuelles | Pas de réorganisation sur la base de perceptions seulement |
| 5 | Le diagnostic à 360° | Services, équipes, données, processus, contrats et compétences |
| 6 | Rendre le RUN visible et protéger la capacité | Approche capacitaire et gestion de l'imprévu |
| 7 | Construire le contrat BUILD-to-RUN | Critères de readiness, transfert et hypercare |
| 8 | Trois scénarios MIRA/BRAVE à arbitrer | Comparaison sans cible artificiellement prédécidée |
| 9 | Une transformation maîtrisée, compatible Kraken | Mesures immédiates, consolidation, actions structurantes |
| 10 | Une mission courte, cadencée par décisions | 5 phases, 11 livrables, jalons de validation |
| 11 | Équipe, preuves d'exécution et références | Compétences Data, RUN/BUILD, fournisseurs et finances |
| 12 | Ce que nous proposons de décider ensemble | Périmètre, données, sponsors, calendrier et critères de réussite |

**À compléter par le candidat :** références clients réellement vérifiables et anonymisées, noms et disponibilités des intervenants, prix ferme détaillé, démonstrations de livrables existants. Ne pas inventer de références ni de retours d'expérience.

## 16.2. Pitch oral de 90 secondes

> « Votre cahier des charges exprime un objectif clair : sécuriser durablement vos services Data sans freiner les transformations portées par Kraken. La difficulté n'est pas seulement de distinguer RUN et BUILD sur un tableau. Elle réside dans les interruptions de capacité, les responsabilités croisées France/Belgique, la concentration des connaissances et le futur partage des rôles entre MIRA et BRAVE.
>
> Notre approche commence donc par les services Data et leurs risques. Nous objectivons la capacité RUN et les dépendances à partir de données, de cas concrets et d'entretiens ; nous définissons ensuite une matrice d'activités et de responsabilités réellement utilisable. Enfin, nous comparons plusieurs organisations cibles selon leur fiabilité, leurs coûts, leur faisabilité et leur compatibilité avec Kraken.
>
> Le résultat n'est pas un audit de plus. C'est un ensemble de décisions étayées : ce qui doit être protégé immédiatement, ce qui peut être confié à BRAVE, ce qui doit rester maîtrisé par MIRA et les équipes internes, et dans quel ordre réaliser cette transformation. Notre priorité est d'éviter qu'une séparation organisationnelle crée une rupture opérationnelle. »

## 16.3. Objections prévisibles et argumentaires

### « Pourquoi ne pas simplement séparer les équipes RUN et BUILD ? »

**Réponse :** parce qu'une séparation hiérarchique ne garantit ni la bonne capacité, ni les compétences, ni la qualité des transferts. Il faut d'abord cartographier les services et mesurer les charges. Selon les services, une séparation de responsabilité peut être très explicite sans imposer des silos qui affaibliraient l'expertise.

### « La cible BRAVE n'est-elle pas déjà décidée ? »

**Réponse :** la direction du changement peut être décidée, sans que les modalités opérationnelles le soient. Notre travail consiste à déterminer quels services sont transférables, selon quelles conditions de qualité, quels coûts, quels contrôles et quelle responsabilité de bout en bout.

### « Pourquoi faut-il autant de données pour un audit d'organisation ? »

**Réponse :** sans mesure de charge, les choix d'organisation et de staffing risquent d'être fondés sur des impressions. La triangulation évite de confondre effectifs affectés, activités tracées et travail réellement absorbé par le RUN. L'effort de collecte doit rester proportionné grâce à l'échantillonnage.

### « Comment éviter de perturber Kraken ? »

**Réponse :** en planifiant la collecte très tôt, en réutilisant les preuves disponibles, en protégeant les créneaux des personnes clés et en séquençant les ateliers autour des décisions. La feuille de route présentera aussi les interdépendances et la capacité nécessaire pour exécuter les changements recommandés.

### « Comment prouver que vos recommandations seront applicables ? »

**Réponse :** chaque scénario sera testé sur des situations concrètes, dimensionné, évalué en risques et accompagné d'un RACI, de prérequis, de coûts estimatifs, de responsables, de jalons et d'indicateurs. Le livrable final précisera les décisions et les conditions de mise en œuvre.

### « Pourquoi un dispositif de coachs augmentés par IA ? »

**Réponse :** ce n'est pas un prérequis. Une assistance IA encadrée peut accélérer la cohérence documentaire et la structuration de certains éléments, **sans accès non autorisé aux données ni délégation des décisions humaines**. La valeur centrale de la mission reste l'expérience des consultants et la qualité des preuves.

### « Comment garantir le forfait malgré les incertitudes ? »

**Réponse :** par un périmètre et des hypothèses de volumétrie transparents, un plan de collecte contractuel, un échantillonnage validé et des jalons de décision. Le forfait couvrira tous les livrables demandés ; les prestations véritablement additionnelles seront isolées en options, sans réduire le socle.

---

# 17. Annexes opérationnelles réutilisables

## Annexe A — Matrice de qualification d'un service Data

| Champ | Information à renseigner |
|---|---|
| Identifiant / nom du service | Nom unique et description métier |
| Consommateurs métiers | Directions, applications ou utilisateurs qui dépendent du service |
| Propriétaire métier | Rôle / responsable identifié |
| Service Owner IT/Data | Responsable explicite de la qualité de service |
| Périmètre géographique | France / Belgique / mutualisé |
| Chaîne technique | Sources, pipelines, traitements, stockage, restitutions |
| Criticité | Échelle et justification métier validées |
| Exigences de service | Plages, fraîcheur, qualité, sécurité, continuité |
| Équipe RUN actuelle | Qui détecte, traite et rétablit |
| Équipe BUILD actuelle | Qui conçoit, développe et modifie |
| Niveaux de support | L1 / L2 / L3, horaires, astreinte, escalade |
| Fournisseurs impliqués | BRAVE et autres contributeurs réels |
| Principaux incidents / fragilités | Échantillons et preuves associés |
| Couverture documentaire | Runbooks, schémas, consignes, procédures |
| Transférabilité vers BRAVE | Statut, écarts, prérequis et décision |
| Coûts / capacité | Estimation, méthode et fiabilité des données |
| Risques et actions | Responsable, priorité, jalon, mesures compensatoires |

## Annexe B — Fiche de constat factuel

```text
Identifiant du constat :
Question traitée :
Fait observé :
Sources de preuve (tickets, données, entretiens, observation) :
Période et périmètre :
Niveau de fiabilité : fort / moyen / faible
Perceptions divergentes éventuelles :
Risque ou impact potentiel :
Hypothèse explicative :
Analyse contradictoire et personnes consultées :
Recommandation proposée :
Données encore nécessaires :
Statut : confirmé / contesté / non confirmé
```

Cette structure évite de transformer une perception en verdict organisationnel.

## Annexe C — Fiche de scénario d'organisation

```text
Nom et principe du scénario :
Périmètre MIRA / BRAVE / SRE / équipes internes :
Périmètre RUN, BUILD et transverse :
Propriétaires de services et RACI :
Modèle de gouvernance France / Belgique :
Règles de support, escalade et transfert :
Services éligibles et conditions de transfert :
Capacité nécessaire et hypothèses de chiffrage :
Coûts de fonctionnement et de transition estimatifs :
Impacts contractuels, humains et techniques :
Dépendances au programme Kraken :
Avantages, limites, risques et garde-fous :
Conditions de réussite :
Délai et difficulté de mise en œuvre :
Indicateurs de performance :
Niveau d'incertitude de l'évaluation :
```

## Annexe D — Mini-arbre d'arbitrage RUN/BUILD

```text
L'activité restaure-t-elle un engagement de service existant ?
  |-- Oui -> RUN / correction, selon responsabilités convenues.
  |-- Non -> Modifie-t-elle l'engagement, la fonction ou l'architecture ?
             |-- Oui -> BUILD / évolution, sauf règle de petite évolution.
             |-- Non -> Est-elle une amélioration de fiabilité / automatisation ?
                        |-- Oui -> Backlog de fiabilité, capacité et arbitrage dédiés.
                        |-- Non -> Activité transverse ou demande de service à qualifier.

Quel que soit le type : préciser responsable, financement, urgence,
risque, capacité et critères d'acceptation avant mise en production.
```

Ce diagramme est une **aide au dialogue** : les cas hybrides (sécurité, dette, réglementaire, incident nécessitant un changement majeur) nécessitent des règles d'escalade et une taxonomie détaillée validées par RPG.

## Annexe E — Niveaux de maturité pour le diagnostic

| Niveau | Description générique | Signes possibles |
|---|---|---|
| 1 — Réactif | Activités dépendantes d'individus, faible formalisation | Exploitation surtout manuelle, informations éparses |
| 2 — Organisé | Processus locaux identifiables, mesure partielle | Responsables connus localement, pratiques hétérogènes |
| 3 — Maîtrisé | Standards communs, gouvernance et KPIs exploitables | Owners, RACI, transferts et suivi des risques documentés |
| 4 — Fiable et industrialisé | Observabilité, automatisation et pilotage des services | SLO mesurés, escalades testées, dette pilotée |
| 5 — Amélioration continue | Pilotage économique et fiabilité intégrés au cycle produit | Mesures de valeur, apprentissage incidents, capacité adaptable |

Les niveaux ne sont **pas des notes RPG**. Une méthode de scoring, des exemples et la pondération par domaine devront être définis avant l'évaluation.

## Annexe F — Roadmap d'actions à trois horizons

| Horizon | Exemples d'actions | Dépendances / preuve de réalisation |
|---|---|---|
| **Immédiat** | Nommer les owners des services critiques, identifier les back-ups, isoler les backlogs, clarifier l'escalade | Décision sponsor, inventaire priorisé, responsabilités acceptées |
| **Consolidation** | Aligner catalogue, RACI, capacité, reporting FR/BE, readiness RUN, contrat BRAVE | Données stabilisées, ateliers de décision, revue fournisseurs |
| **Structurant** | Industrialiser la supervision et la qualité Data, automatiser le toil, réduire la dette, piloter le service par SLO | Roadmap financée, priorisation, ressources, gestion des changements |

**À exiger dans le livrable final :** pour chaque action, un responsable, un coût/effort indicatif, une échéance, un risque, des dépendances et un indicateur de succès.

---

# 18. Recommandations finales pour maximiser les chances de conviction

## 18.1. Ce qu'il faut absolument montrer

1. **Une compréhension explicite du double enjeu** : fiabilité du RUN **et** capacité de transformation sous Kraken.
2. **Une lecture mature de MIRA/BRAVE** : cible respectée, modalités non présumées, scénarios réellement différenciés.
3. **Une méthode démontrable** : données, cas réels, triangulation, niveau de preuve et validation contradictoire.
4. **Une maîtrise des sujets humains et fournisseurs** : ownership, back-up, transfert de connaissances et responsabilité interne conservée.
5. **Une approche Data-specific** : qualité et fraîcheur des données, pipelines, traitements batch/temps réel selon périmètre, restitution métier.
6. **Une trajectoire faisable** : early wins, étapes sécurisées, critères de bascule et dépendances aux capacités disponibles.
7. **Un forfait lisible et crédible** : onze livrables inclus, hypothèses de périmètre, prix ventilé, options séparées et gestion des validations.

## 18.2. Les erreurs à éviter

- Vendre une réorganisation standard RUN/BUILD avant d'avoir observé la réalité des services.
- Présenter la délégation à BRAVE comme acquise pour tous les services sans vérifier la transférabilité.
- Assimiler « sanctuariser le RUN » à retirer toute responsabilité de fiabilité aux équipes de BUILD.
- Fonder l'analyse de capacité uniquement sur des imputations ou un nombre de tickets.
- Proposer un modèle purement IT sans considérer la qualité perçue des données par les métiers.
- Promettre une économie de coûts, une réduction chiffrée des incidents ou un gain de capacité sans baseline.
- Étendre l'audit à un programme de transformation/IA sans distinguer le forfait des options.
- Éviter la clarification des anomalies du cahier des charges, notamment les équipes et les critères de choix.
- Faire des évaluations nominatives alors que le document privilégie des analyses agrégées.
- Oublier que le calendrier officiel de dépôt est déjà dépassé à la date de cette note.

## 18.3. Top 5 des messages à faire retenir par le décideur

**Message 1.** La sécurité du RUN est un prérequis à la réussite de Kraken, pas une activité concurrente de la transformation.

**Message 2.** La bonne frontière RUN/BUILD est celle qui rend les responsabilités, la capacité et les décisions incontestables, pas nécessairement celle qui sépare physiquement toutes les équipes.

**Message 3.** BRAVE doit recevoir des services **exploitables et maîtrisés** ; les responsabilités internes de service et d'architecture ne disparaissent pas avec la délégation.

**Message 4.** Les décisions d'organisation doivent être étayées par une mesure de la capacité, un diagnostic de risque et des scénarios comparables.

**Message 5.** L'audit doit laisser à RPG un **système de pilotage et une trajectoire d'action**, et pas seulement un état des lieux.

---

# 19. Traçabilité au cahier des charges

| Point analysé | Pages du cahier des charges |
|---|---|
| Objet, contexte, tensions RUN/BUILD et Kraken | p. 2-3 |
| Périmètre équipes, France/Belgique, activités RUN | p. 3-4 |
| Activités BUILD et transverses | p. 5 |
| Objectifs RUN, cas frontières, cible MIRA/BRAVE | p. 5-6 |
| Phases de cadrage et diagnostic | p. 6-8 |
| Risques, scénarios, transformation | p. 8-9 |
| Planning et livrables 1 à 7 | p. 10 |
| Livrables 8 à 11, méthodologie, principes directeurs | p. 11 |
| Données disponibles, confidentialité, compétences | p. 12 |
| Format de l'offre, forfait/options, résultats | p. 13 |
| Ambiguïté « trois équipes » / « deux équipes détaillées » | p. 3-4 et couverture p. 1 |
| Critères d'évaluation annoncés mais non développés | Sommaire p. 2 et corps p. 13 |

**Source unique analysée :** RPG France & Belgique, *Cahier des charges — Audit organisationnel des équipes Data*, document de consultation daté d'octobre 2026, 13 pages. Aucune information extérieure ou diagnostic complémentaire n'a été utilisé pour établir ces constats documentaires.

---

# Conclusion

**La meilleure réponse à RPG sera un audit orienté décision et sécurisation du changement.** Elle devra démontrer qu'il est possible de concilier :

- **un RUN Data protégé et mesurable** ;
- **une responsabilité de bout en bout intelligible** ;
- **une délégation progressive et contrôlée vers BRAVE** ;
- **des équipes MIRA capables de porter le BUILD et la fiabilité des services** ;
- **une trajectoire compatible avec Kraken et les contraintes France/Belgique**.

La différence commerciale ne viendra pas du nombre de livrables, déjà imposé, mais de la **qualité des preuves**, de la **justesse des compromis proposés** et de la **capacité à rendre la cible exécutable sans fragiliser les services Data**.

**Priorité immédiate :** clarifier les équipes couvertes, le mandat MIRA/BRAVE, les critères d'évaluation et la recevabilité du calendrier. Ces quatre éléments conditionnent l'offre finale et la solidité de l'engagement forfaitaire.
