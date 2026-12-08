#!/usr/bin/env python3
"""Add all 40 official QCMs from '2025-26_304_session 1.pdf' (EXAMEN 2025-2026 CC final et CT SED)
to UE 304 and register the document at the top of 304/config.json.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UE_304_DIR = os.path.join(ROOT, "304")
DATA_DIR = os.path.join(UE_304_DIR, "data")

DOC_NAME = "2025-2026 – Session 1"
DOC_SOURCE = "2025-26_304_session 1.pdf (CC final et CT SED – N. Séjourné, A. Rousseau, D. Vavassori)"
DOC_DETAIL = "PY00304T SI-26-27-IRIS.pdf & Supports CM L2 UT2J (Corrigé établi d'après le cours officiel)"

RAW_QUESTIONS = [
    {
        "q_num": "1",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Pour Missonnier (2013), la psychologie clinique se spécifie :",
        "options": [
            {"letter": "A", "text": "par l'analyse de la réalité psychique consciente/inconsciente, subjective/intersubjective,", "explanation": "Citation exacte de Missonnier (2013) reprise dans le CM 1 (slide 18) : analyse de la réalité psychique consciente/inconsciente, subjective/intersubjective du sujet en situation."},
            {"letter": "B", "text": "la prise en compte de situation uniquement individuelle,", "explanation": "Missonnier précise au contraire qu'elle étudie le sujet en situation « sous ses formes individuelle/groupale »."},
            {"letter": "C", "text": "la prise en charge des personnes présentant seulement des pathologies", "explanation": "Elle s'intéresse aux formes « normales » comme « pathologiques » de la réalité psychique."}
        ],
        "correct": ["A"],
        "explanation": "Selon Missonnier (2013, cité en CM 1), la psychologie clinique d'orientation psychanalytique se spécifie par l'analyse de la réalité psychique consciente/inconsciente, subjective/intersubjective du sujet en situation, sous ses formes individuelle ou groupale, normales ou pathologiques."
    },
    {
        "q_num": "2",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : point de vue topique (1re topique)",
        "question": "La première topique oppose l'inconscient au système :",
        "options": [
            {"letter": "A", "text": "Subconscient-moi", "explanation": "Freud récuse l'usage du terme « subconscient » et le Moi en tant qu'instance relève de la seconde topique."},
            {"letter": "B", "text": "Préconscient-conscient", "explanation": "Dans la première topique (1900), l'Inconscient est séparé du système Préconscient-Conscient par la censure."},
            {"letter": "C", "text": "Ca-Surmoi", "explanation": "Le Ça et le Surmoi appartiennent à la seconde topique (1920-1923)."},
            {"letter": "D", "text": "Moi-préconscient", "explanation": "Association mêlant une instance de la 2e topique et un système de la 1re topique."},
            {"letter": "E", "text": "Surmoi-Moi", "explanation": "Ces deux instances relèvent de la seconde topique."}
        ],
        "correct": ["B"],
        "explanation": "La première topique freudienne oppose le système Inconscient (Ics) au système Préconscient-Conscient (Pcs-Cs), séparés par la censure refoulante."
    },
    {
        "q_num": "3",
        "theme": "P1 – Ch.3 (3.4.2) Névrose obsessionnelle",
        "question": "La névrose obsessionnelle se caractérise par :",
        "options": [
            {"letter": "A", "text": "Des compulsions", "explanation": "Les compulsions sont des actes répétitifs contraignants (lavage, vérification) émis pour réduire l'angoisse née des obsessions."},
            {"letter": "B", "text": "Des rituels", "explanation": "Les rituels obsessionnels ont un caractère conjuratoire et magique visant à prévenir d'éventuelles catastrophes."},
            {"letter": "C", "text": "Des hallucinations", "explanation": "La névrose se caractérise par l'absence de délire et d'hallucinations (lesquels relèvent de la psychose)."}
        ],
        "correct": ["A", "B"],
        "explanation": "La clinique de la névrose obsessionnelle associe des obsessions (phobiques, idéatives, impulsives), des compulsions et des rituels conjuratoires critiqués par le sujet, sans perte de contact avec la réalité ni hallucinations."
    },
    {
        "q_num": "4",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Le fonctionnement psychotique :",
        "options": [
            {"letter": "A", "text": "Traduit un échec du processus d'individuation", "explanation": "La relation d'objet demeure fusionnelle avec indifférenciation Moi / non-Moi."},
            {"letter": "B", "text": "Correspond à une régression à un stade pré-oedipien", "explanation": "Les fixations-régressions psychotiques sont prégénitales (notamment orales et anales précoces), en deçà de la triangulation œdipienne."},
            {"letter": "C", "text": "Traduit un trouble identitaire", "explanation": "Le développement fragmentaire du Moi entraîne une perturbation majeure du sentiment d'identité et une angoisse de morcellement."},
            {"letter": "D", "text": "Marque un manque de confiance en soi", "explanation": "Un simple manque de confiance en soi ne définit nullement la structure ni le fonctionnement psychotique."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Le fonctionnement psychotique se caractérise par une fixation/régression pré-œdipienne, un échec de l'individuation (confusion Moi/non-Moi) et des perturbations graves du sentiment d'identité sous-tendues par l'angoisse de morcellement."
    },
    {
        "q_num": "5",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "La clinique psychanalytique du symptôme se caractérise par :",
        "options": [
            {"letter": "A", "text": "L'inertie du symptôme", "explanation": "Le symptôme oppose une résistance au traitement (complaisance du Moi et compulsion de répétition)."},
            {"letter": "B", "text": "L'absence totale de satisfaction dans le symptôme", "explanation": "Freud découvre au contraire qu'une satisfaction paradoxale cachée est à l'œuvre au sein même du symptôme."},
            {"letter": "C", "text": "La valeur de satisfaction pulsionnelle", "explanation": "Le symptôme constitue une satisfaction substitutive venant suppléer une satisfaction pulsionnelle refoulée."},
            {"letter": "D", "text": "Une cause exclusivement biologique", "explanation": "La psychanalyse met en évidence la causalité psychique inconsciente et le sens subjectif du symptôme."}
        ],
        "correct": ["A", "C"],
        "explanation": "Dans le Chapitre 2.1 du cours, le symptôme psychanalytique est défini par trois caractéristiques : son inertie (résistance à la disparition), son sens (formation de l'inconscient) et sa valeur de satisfaction pulsionnelle substitutive."
    },
    {
        "q_num": "6",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : point de vue dynamique",
        "question": "A quel point de vue renvoie l'idée que les phénomènes psychiques résultent de l'opposition de forces plus ou moins antagonistes :",
        "options": [
            {"letter": "A", "text": "Économique", "explanation": "Le point de vue économique concerne la quantification et la circulation de l'énergie psychique (principe de constance)."},
            {"letter": "B", "text": "Topique", "explanation": "Le point de vue topique concerne la différenciation de l'appareil psychique en systèmes ou instances."},
            {"letter": "C", "text": "Dynamique", "explanation": "Le point de vue dynamique envisage les phénomènes psychiques sous l'angle du conflit de forces psychiques antagonistes (pulsions vs défenses)."},
            {"letter": "D", "text": "Secondaire", "explanation": "Qualifie un mode de fonctionnement (processus secondaire) et non un point de vue métapsychologique."},
            {"letter": "E", "text": "Primaire", "explanation": "Qualifie le processus primaire inconscient et non un point de vue métapsychologique."}
        ],
        "correct": ["C"],
        "explanation": "En métapsychologie freudienne, le point de vue dynamique rapporte les faits psychiques au conflit entre des forces pulsionnelles inconscientes cherchant à se manifester et des forces défensives qui s'y opposent."
    },
    {
        "q_num": "7",
        "theme": "P1 – Ch.1 (1.2) Apports de la psychanalyse à la psychologie clinique",
        "question": "L'un des apports de la psychanalyse à la psychologie clinique est :",
        "options": [
            {"letter": "A", "text": "La particularité ou le cas particulier au dépend de l'idéal ou de la généralisation", "explanation": "Position éthique fondamentale rappelée dans le CM 1 (slide 17) : primat de la singularité subjective sur la norme générale."},
            {"letter": "B", "text": "L'approche expérimentale", "explanation": "L'approche expérimentale relève de la psychologie naturaliste de laboratoire."},
            {"letter": "C", "text": "Une lecture discontinuiste du symptôme", "explanation": "La psychanalyse soutient au contraire une conception continuiste entre le normal et le pathologique."}
        ],
        "correct": ["A"],
        "explanation": "La psychanalyse lègue à la psychologie clinique l'attention portée au cas particulier et à l'histoire singulière du sujet, la causalité psychique inconsciente, la valeur de solution du symptôme et une perspective continuiste."
    },
    {
        "q_num": "8",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "La névrose est une organisation fantasmatique caractérisée par :",
        "options": [
            {"letter": "A", "text": "L'intégration de la problématique œdipienne.", "explanation": "La structuration névrotique repose sur l'accès à la triangulation œdipienne et à la différence des sexes et des générations."},
            {"letter": "B", "text": "Un fonctionnement sous le primat du plaisir.", "explanation": "Le fonctionnement névrotique est centré autour du principe de réalité et de la prévalence des processus secondaires (le primat immédiat du plaisir caractérise la psychose)."},
            {"letter": "C", "text": "La présence d'une angoisse de castration.", "explanation": "L'angoisse de castration (et de culpabilité surmoïque) est l'angoisse élective de l'organisation névrotique."},
            {"letter": "D", "text": "La présence d'une angoisse de morcellement.", "explanation": "L'angoisse de morcellement et d'anéantissement caractérise la lignée psychotique."},
            {"letter": "E", "text": "L'existence de conflits internes entre défenses et réalité.", "explanation": "Proposition validée dans le corrigé officiel des annales UT2J (2018-2019 Q2) traduisant la tension intrapsychique du Moi médiateur."}
        ],
        "correct": ["A", "C", "E"],
        "explanation": "Conformément au corrigé officiel certifié des annales UT2J (2018-2019 Q2), la névrose se caractérise par l'intégration de la problématique œdipienne, l'angoisse de castration et l'existence de conflits internes articulant désirs, défenses et principe de réalité."
    },
    {
        "q_num": "9",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Pour S. Freud, le délire était :",
        "options": [
            {"letter": "A", "text": "Un signe avant-coureur de la psychose", "explanation": "Le délire survient secondairement à la rupture initiale avec la réalité."},
            {"letter": "B", "text": "Une défense contre la psychose", "explanation": "Il ne prévient pas la psychose mais tente de reconstruire un monde après l'effondrement du rapport à la réalité."},
            {"letter": "C", "text": "Une tentative de guérison de la psychose", "explanation": "Dans son étude du cas du Président Schreber (1911), Freud montre que « ce que nous prenons pour la production morbide, la formation du délire, est en réalité la tentative de guérison, la reconstruction »."},
            {"letter": "D", "text": "Un échec du processus psychotique", "explanation": "Au contraire, c'est une néo-réalité active permettant au sujet de réinvestir un monde habitable."}
        ],
        "correct": ["C"],
        "explanation": "À propos du Président Schreber (1911), Freud formule sa thèse célèbre : le délire n'est pas la maladie elle-même (qui est le retrait catastrophique des investissements de la réalité), mais une tentative de guérison et de reconstruction d'une néo-réalité."
    },
    {
        "q_num": "10",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "Quels sont les mécanismes du délire :",
        "options": [
            {"letter": "A", "text": "L'hallucination", "explanation": "Perception sans objet à percevoir (psycho-sensorielle ou psychique), mécanisme délirant classique."},
            {"letter": "B", "text": "La désorganisation", "explanation": "La désorganisation décrit l'allure d'un tableau clinique et non un mécanisme générateur du délire."},
            {"letter": "C", "text": "L'intellectualisation", "explanation": "L'intellectualisation est un mécanisme de défense névrotique/adolescent et non un mécanisme délirant."},
            {"letter": "D", "text": "L'interprétation", "explanation": "Attribution d'une signification erronée personnelle inébranlable à un fait réel (mécanisme princeps de la paranoïa)."}
        ],
        "correct": ["A", "D"],
        "explanation": "Les mécanismes classiques de formation du délire sont l'hallucination, l'interprétation, l'imagination et l'intuition (ainsi que l'illusion délirante)."
    },
    {
        "q_num": "11",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "Les délires paranoïaques systématisés regroupent un ensemble de pathologies qui auraient en commun :",
        "options": [
            {"letter": "A", "text": "Des idées délirantes organisées en systèmes", "explanation": "Définition exacte du CM 5 (page 12) : idées délirantes permanentes organisées en systèmes ordonnés, cohérents et clairs (« pathologie de la croyance »)."},
            {"letter": "B", "text": "Des hallucinations", "explanation": "Les délires paranoïaques reposent essentiellement sur un mécanisme interprétatif sans hallucinations au premier plan."},
            {"letter": "C", "text": "Des dissociations", "explanation": "La dissociation caractérise la schizophrénie et fait défaut dans la paranoïa."},
            {"letter": "D", "text": "Des clivages", "explanation": "Ce n'est pas le trait sémiologique fédérateur définissant les délires paranoïaques systématisés."}
        ],
        "correct": ["A"],
        "explanation": "Les délires paranoïaques (interprétation, relation/référence, passionnels) ont en commun leur organisation systématisée, cohérente et interprétative, sans dissociation schizophrénique."
    },
    {
        "q_num": "12",
        "theme": "P1 – Ch.3 (3.5.2) La schizophrénie",
        "question": "La schizophrénie :",
        "options": [
            {"letter": "A", "text": "Est une pathologie psychotique", "explanation": "Elle constitue la forme majeure des psychoses chroniques."},
            {"letter": "B", "text": "Est un dédoublement grave de la personnalité", "explanation": "Le CM 5 (page 7) réfute explicitement cette idée reçue : il s'agit d'une perte de contact avec la réalité et non d'une « double personnalité »."},
            {"letter": "C", "text": "Signifie étymologiquement « l'esprit ralenti »", "explanation": "Étymologiquement, schizo-phrénie signifie « fractionnement / coupure de l'esprit »."},
            {"letter": "D", "text": "Est une pathologie chronique", "explanation": "Elle est classée dans le CM 5 parmi les psychoses chroniques (par opposition aux bouffées délirantes aiguës)."}
        ],
        "correct": ["A", "D"],
        "explanation": "La schizophrénie est une psychose chronique associant dissociation, délire paranoïde et repli autistique."
    },
    {
        "q_num": "13",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Le principal symptôme de la maladie névrotique va être :",
        "options": [
            {"letter": "A", "text": "La méfiance vis à vis de son entourage", "explanation": "La méfiance soupçonneuse relève du caractère paranoïaque."},
            {"letter": "B", "text": "La perte du contrôle par le patient de l'angoisse", "explanation": "Phrase textuelle du CM 3-4 (page 13) : « La principale cause et le principal symptôme de la maladie névrotique va être la perte du contrôle par le sujet du symptôme angoisse »."},
            {"letter": "C", "text": "La présence d'un délire chronique", "explanation": "Il n'y a pas de délire dans la névrose."}
        ],
        "correct": ["B"],
        "explanation": "Lors de la décompensation névrotique, l'exacerbation et la perte de contrôle du symptôme angoisse conduisent le patient vers des dérives symptomatiques (repli ou activisme pathologique) visant à contenir cette angoisse."
    },
    {
        "q_num": "14",
        "theme": "P1 – Ch.1 (1.4) Aspect psychogénétique : stades et Œdipe",
        "question": "La façon dont le sujet traverse le complexe d'Œdipe influence :",
        "options": [
            {"letter": "A", "text": "Son développement cognitif", "explanation": "Le complexe d'Œdipe concerne la structuration psychoaffective et libidinale."},
            {"letter": "B", "text": "Son organisation psychique", "explanation": "Citation exacte du polycopié P1 (p. 17) : « La façon dont le sujet traverse le complexe d'Œdipe influence son organisation psychique ultérieure »."},
            {"letter": "C", "text": "Sa capacité d'adaptation", "explanation": "Formulation générique non retenue par le texte freudien du cours."}
        ],
        "correct": ["B"],
        "explanation": "Le complexe d'Œdipe (3-5 ans) joue un rôle d'organisateur central dans la structuration de la personnalité : sa traversée détermine l'organisation psychique ultérieure du sujet."
    },
    {
        "q_num": "15",
        "theme": "P1 – Ch.1 (1.4) Aspect psychogénétique : stades et Œdipe",
        "question": "Dans le développement psychogénétique le stade oral correspond :",
        "options": [
            {"letter": "A", "text": "A une indifférenciation Moi/non-Moi", "explanation": "Au stade oral (0-1 an), l'enfant n'est pas encore différencié du monde extérieur (indifférenciation Moi/non-Moi, CM 1 slide 23)."},
            {"letter": "B", "text": "Une satisfaction libidinale étayée sur le besoin physiologique d'être nourri", "explanation": "Le plaisir buccal autoérotique s'étaye initialement sur la fonction vitale de l'alimentation."},
            {"letter": "C", "text": "A une phase expulsive", "explanation": "La phase expulsive (et rétentive, selon K. Abraham) appartient au stade sadique-anal (1-4 ans)."}
        ],
        "correct": ["A", "B"],
        "explanation": "Le stade oral (0-1 an) s'organise autour de la zone érogène bucco-labiale par étayage sur l'alimentation, dans une relation symbiotique marquée par l'indifférenciation Moi/non-Moi."
    },
    {
        "q_num": "16",
        "theme": "P1 – Ch.3 (3.5.2) La schizophrénie",
        "question": "La dissociation (ou discordance) dans la schizophrénie traduit :",
        "options": [
            {"letter": "A", "text": "Une scission de la conscience", "explanation": "Phrase textuelle du CM 5 (page 8) : « La dissociation (ou discordance) traduit une scission qui s'opère dans la conscience et la personnalité du sujet »."},
            {"letter": "B", "text": "Une fusion", "explanation": "La fusion qualifie la relation d'objet psychotique et non la dissociation."},
            {"letter": "C", "text": "Une confusion", "explanation": "La confusion mentale est un syndrome aigu distinct (observé par exemple dans la psychose puerpérale)."},
            {"letter": "D", "text": "Une transformation", "explanation": "La transformation corporelle est un thème délirant ou cénesthésique et non la définition de la dissociation."}
        ],
        "correct": ["A"],
        "explanation": "La dissociation schizophrénique (Spaltung) traduit une scission dans la conscience et la perte de l'unité interne de la personne (pensée, affectivité, sphère corporelle)."
    },
    {
        "q_num": "17",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : théorie des pulsions",
        "question": "La dynamique de la pulsion est caractérisée par quatre termes choisissez l'une des listes suivantes :",
        "options": [
            {"letter": "A", "text": "La poussée, l'origine, le but et l'objet.", "explanation": "Le terme freudien exact est « la source » (processus somatique localisé) et non « l'origine »."},
            {"letter": "B", "text": "La poussée, la source, le but et l'objet.", "explanation": "Les quatre composantes métapsychologiques exactes de la pulsion définies par Freud (CM 1, slide 21)."},
            {"letter": "C", "text": "La force, la source, le but et la personne.", "explanation": "Termes inexacts (« force » et « personne »)."},
            {"letter": "D", "text": "La poussée, la source, l'objet.", "explanation": "Liste incomplète (il manque le but)."}
        ],
        "correct": ["B"],
        "explanation": "Freud caractérise toute pulsion (Trieb) par quatre éléments : sa source (excitation corporelle localisée), sa poussée (quantité d'exigence de travail), son but (apaisement de la tension) et son objet (moyen variable permettant d'atteindre le but)."
    },
    {
        "q_num": "18",
        "theme": "P1 – Ch.1 (1.4) Aspect psychogénétique : stades et Œdipe",
        "question": "La notion de stade repose sur l'idée d'une succession :",
        "options": [
            {"letter": "A", "text": "De différentes zones érogènes", "explanation": "Succession des zones érogènes prévalentes : orale, anale, phallique puis génitale."},
            {"letter": "B", "text": "D'une modification des relations objectales", "explanation": "Évolution de l'auto-érotisme vers la relation d'objet partiel puis total génitalisé (polycopié P1, p. 15)."},
            {"letter": "C", "text": "De processus de subjectivation", "explanation": "Ne correspond pas à la définition freudienne des stades libidinaux dans le cours."},
            {"letter": "D", "text": "De processus primaire et secondaire", "explanation": "Les processus primaires et secondaires coexistent dialectiquement et ne constituent pas une succession de stades libidinaux."}
        ],
        "correct": ["A", "B"],
        "explanation": "Dans la théorie freudienne du développement psychosexuel (p. 15 du cours), la notion de stade repose à la fois sur la succession de différentes zones érogènes et sur la transformation progressive des relations objectales."
    },
    {
        "q_num": "19",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : 2e topique (Surmoi)",
        "question": "Le système du Surmoi est une instance psychique :",
        "options": [
            {"letter": "A", "text": "Dérivée du Ça", "explanation": "Le cours précise au contraire que le Surmoi est décrit comme une différenciation dérivée du Moi (p. 12)."},
            {"letter": "B", "text": "Formée par intériorisation des exigences et des interdits parentaux", "explanation": "Héritier du complexe d'Œdipe, le Surmoi se constitue par intériorisation des exigences et interdits parentaux (CM 1, slide 30)."},
            {"letter": "C", "text": "Dérivée des pulsions innées", "explanation": "C'est le Ça qui constitue le réservoir des pulsions innées."}
        ],
        "correct": ["B"],
        "explanation": "Instance morale censrice et juge de la seconde topique, le Surmoi dérive du Moi par intériorisation des exigences et des interdits parentaux lors du déclin du complexe d'Œdipe."
    },
    {
        "q_num": "20",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : point de vue économique (principe de constance)",
        "question": "Lorsque la psychologie clinique psychanalytique postule que le fonctionnement de l'appareil psychique est soumis au principe de constance, elle fait référence :",
        "options": [
            {"letter": "A", "text": "Au point de vue dynamique", "explanation": "Le point de vue dynamique traite du conflit entre forces psychiques opposées."},
            {"letter": "B", "text": "Au point de vue économique", "explanation": "Phrase exacte du CM 1 (slide 30) : le point de vue économique postule que l'appareil psychique tend à maintenir aussi basse que possible la quantité d'excitations qu'il contient (principe de constance)."},
            {"letter": "C", "text": "Au point de vue topique", "explanation": "Le point de vue topique décrit les lieux/systèmes psychiques."}
        ],
        "correct": ["B"],
        "explanation": "Le principe de constance (maintien de la quantité d'excitations à un niveau aussi bas ou constant que possible) est le fondement du point de vue économique de la métapsychologie."
    },
    # =========================================================================
    # PARTIE 2 (Q21 - Q40)
    # =========================================================================
    {
        "q_num": "21",
        "theme": "P2 – Approche multidimensionnelle : modèles en psychopathologie (§1-3)",
        "question": "L'approche multidimensionnelle est importante en psychopathologie car :",
        "options": [
            {"letter": "A", "text": "Elle permet de prendre en compte les aspects sociaux", "explanation": "Elle intègre la dimension intersubjective, sociale, familiale et culturelle du trouble."},
            {"letter": "B", "text": "Elle permet toujours de déterminer quel facteur est le plus déterminant dans la psychopathologie", "explanation": "C'est précisément la limite soulignée p. 10 du cours P2 : sa complexité multifactorielle ne permet pas d'isoler quelle cause précise est la plus déterminante chez un individu."},
            {"letter": "C", "text": "Elle permet de considérer les facteurs biologiques", "explanation": "Elle inclut pleinement la composante biologique (génétique, neurophysiologique, endocrinienne)."},
            {"letter": "D", "text": "Elle permet de considérer les facteurs de protection", "explanation": "Elle articule l'étude des facteurs de risque et des facteurs de protection (p. 9-10)."}
        ],
        "correct": ["A", "C", "D"],
        "explanation": "L'approche multidimensionnelle (biopsychosociale) examine l'interaction des déterminants biologiques, psychologiques et socioculturels ainsi que la balance entre facteurs de risque et facteurs de protection, sans prétendre isoler une cause unique prépondérante."
    },
    {
        "q_num": "22",
        "theme": "P2 – Approche multidimensionnelle : modèles en psychopathologie (§1-3)",
        "question": "Le modèle biologique de la psychopathologie prend en compte :",
        "options": [
            {"letter": "A", "text": "Les facteurs génétiques", "explanation": "La génétique fait partie des quatre facteurs biologiques listés p. 5 du polycopié P2."},
            {"letter": "B", "text": "Le fonctionnement du système nerveux", "explanation": "Inclut notamment les anomalies du fonctionnement des systèmes de neurotransmetteurs et les structures cérébrales."},
            {"letter": "C", "text": "Les facteurs psychosociaux", "explanation": "Dans le modèle strictement biologique/organiciste (p. 5), la cause réside dans un défaut biologique suffisant et les facteurs psychosociaux n'interviennent que de façon secondaire."},
            {"letter": "D", "text": "Les facteurs héréditaires", "explanation": "Explicitement cités p. 5 : « la génétique : hérédité de comportements, de données mentales ou de maladies »."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "Le modèle biologique (organiciste) explique les troubles à partir d'anomalies biologiques : génétique et hérédité, fonctionnement du système nerveux (neurotransmetteurs), structure cérébrale et système endocrinien."
    },
    {
        "q_num": "23",
        "theme": "P2 – Approche multidimensionnelle : modèles en psychopathologie (§1-3)",
        "question": "Quelle(s) affirmation(s) est(sont) vraie(s) :",
        "options": [
            {"letter": "A", "text": "Le modèle médical ne prend pas en compte l'hérédité", "explanation": "S'appuyant sur le modèle biologique, il intègre pleinement les facteurs génétiques et héréditaires."},
            {"letter": "B", "text": "Le modèle médical permet à lui seul de bien comprendre la psychopathologie", "explanation": "Aucune perspective unidimensionnelle ne suffit à rendre compte de la complexité multifactorielle des troubles psychiques (Engel, 1977 ; Barlow & Durand, 2007)."},
            {"letter": "C", "text": "Selon le modèle médical il est possible de classer les psychopathologies en fonction de l'étiologie ou de symptômes comme cela est fait pour les maladies physiques", "explanation": "Inspiré de la médecine somatique (Sydenham, Kahlbaum, Kraepelin), le modèle médical regroupe les troubles en entités nosographiques selon leurs tableaux symptomatiques ou leur étiologie."},
            {"letter": "D", "text": "Le modèle médical n'a pas eu d'influence particulière sur la psychopathologie telle qu'elle est étudiée aujourd'hui", "explanation": "Il a profondément influencé la psychopharmacologie, les neurosciences et les grandes classifications internationales (CIM, DSM)."}
        ],
        "correct": ["C"],
        "explanation": "Le modèle médical aborde les troubles mentaux par analogie avec les maladies physiques, en cherchant à les individualiser et à les classer selon leurs symptômes observables ou leurs causes étiologiques, bien qu'il demeure insuffisant à lui seul sans approche multidimensionnelle."
    },
    {
        "q_num": "24",
        "theme": "P2 – Approche multidimensionnelle : facteurs de risque et de protection (§4)",
        "question": "Quelle(s) affirmation(s) est(sont) vraie(s) :",
        "options": [
            {"letter": "A", "text": "L'approche multidimensionnelle permet de tenir compte des facteurs de risque.", "explanation": "Elle analyse l'interaction polyfactorielle des facteurs de risque personnels, biologiques, familiaux et socioculturels (p. 7, 9)."},
            {"letter": "B", "text": "L'approche multidimensionnelle considère que certains facteurs sont plus importants que d'autres", "explanation": "Dès Adolf Meyer (p. 7), elle postule au contraire les contributions conjointes et systémiques des différents déterminismes sans hiérarchie dogmatique."},
            {"letter": "C", "text": "L'approche multidimensionnelle considère que les facteurs biologiques sont les plus importants", "explanation": "Accorder la primauté exclusive au biologique reviendrait au réductionnisme biomédical critiqué par Engel."},
            {"letter": "D", "text": "Le psychologue ne peut se référer qu'aux modèles psychologiques", "explanation": "Le clinicien doit articuler les dimensions psychologique, biologique et socio-environnementale."}
        ],
        "correct": ["A"],
        "explanation": "L'approche multidimensionnelle refuse toute hiérarchie réductionniste entre facteurs biologiques, psychologiques et sociaux, et permet d'intégrer l'ensemble des facteurs de risque et de protection."
    },
    {
        "q_num": "25",
        "theme": "P2 – Les classifications (DSM)",
        "question": "Quelle(s) affirmation(s) est(sont) vraie(s) :",
        "options": [
            {"letter": "A", "text": "La nosographie correspond au classement des maladies", "explanation": "Définition exacte p. 12 du polycopié P2 : « Un classement des troubles ou des maladies porte le nom de nosographie »."},
            {"letter": "B", "text": "La classification des troubles mentaux a débuté avec le DSM", "explanation": "Elle remonte à l'Antiquité (Hippocrate), puis s'est développée au XVIIe-XIXe siècle (Sydenham, Boissier de Sauvages, Kraepelin) et avec le SMUII (1918) bien avant le DSM-I (1952)."},
            {"letter": "C", "text": "La CIM est publiée par l'Association de Psychiatrie Américaine", "explanation": "La CIM (Classification Internationale des Maladies) est publiée par l'Organisation Mondiale de la Santé (OMS)."},
            {"letter": "D", "text": "Le DSM est publié par l'Association de Psychiatrie Américaine", "explanation": "Le DSM est publié depuis 1952 par l'American Psychiatric Association (APA)."}
        ],
        "correct": ["A", "D"],
        "explanation": "La nosographie désigne le classement lui-même des troubles ou maladies. En psychiatrie, la CIM est publiée par l'OMS tandis que le DSM est publié par l'Association Américaine de Psychiatrie (APA)."
    },
    {
        "q_num": "26",
        "theme": "P2 – Les classifications (DSM)",
        "question": "Le DSM est une classification :",
        "options": [
            {"letter": "A", "text": "Etiologique", "explanation": "Les classifications médicales sont souvent étiologiques, mais le DSM se veut athéorique quant à l'étiologie (p. 17)."},
            {"letter": "B", "text": "Descriptive", "explanation": "Citation exacte p. 17 : « Le DSM est une classification descriptive » (fondée sur des symptômes observables)."},
            {"letter": "C", "text": "Nomothétique", "explanation": "Citation exacte p. 17 : « Le DSM-5 est une classification nomothétique, celle de Freud idiographique »."},
            {"letter": "D", "text": "Idiographique", "explanation": "L'approche idiographique décrit l'unicité singulière d'un cas (approche psychanalytique), à l'opposé de la visée générale nomothétique du DSM."}
        ],
        "correct": ["B", "C"],
        "explanation": "Dans la typologie des classements (p. 17 du cours P2), le DSM-5 est une classification descriptive (basée sur les signes observables), opérationnelle et nomothétique (lois et catégories générales)."
    },
    {
        "q_num": "27",
        "theme": "P2 – Les classifications (DSM)",
        "question": "Quelle(s) affirmation(s) est(sont) vraie(s) :",
        "options": [
            {"letter": "A", "text": "Les classifications standardisées permettent de remplacer l'évaluation clinique approfondie, basée sur l'entretien clinique et les tests", "explanation": "Les auteurs du DSM mettent explicitement en garde (p. 17) : il ne se substitue jamais à une évaluation clinique approfondie fondée sur l'entretien et les tests."},
            {"letter": "B", "text": "Les classifications standardisées facilitent la communication du diagnostic entre les professionnels de la santé", "explanation": "Affirmation textuelle p. 15 : elles offrent un langage commun facilitant la communication interprofessionnelle et la reconnaissance du handicap (MDPH)."},
            {"letter": "C", "text": "Les classifications standardisées fournissent une définition consensuelle des différentes psychopathologies", "explanation": "Affirmation textuelle p. 14 : « Le but d'une telle nomenclature est de fournir une définition consensuelle de telle ou telle psychopathologie »."},
            {"letter": "D", "text": "Les classifications standardisées sont révisées régulièrement", "explanation": "Affirmation textuelle p. 16 : elles sont régulièrement révisées pour intégrer les avancées scientifiques et cliniques."}
        ],
        "correct": ["B", "C", "D"],
        "explanation": "Évolutives et régulièrement révisées, les classifications standardisées fournissent des définitions consensuelles et facilitent la communication entre praticiens, chercheurs et institutions, sans jamais pouvoir remplacer l'évaluation clinique singulière."
    },
    {
        "q_num": "28",
        "theme": "P2 – Les classifications (DSM)",
        "question": "Le DSM-5",
        "options": [
            {"letter": "A", "text": "Est un outil d'évaluation des fonctions cognitives", "explanation": "Ce n'est pas un test neuropsychologique ni psychométrique mais un manuel nosographique."},
            {"letter": "B", "text": "Présente des informations sur la prévalence et les facteurs de risque des troubles", "explanation": "Comme indiqué p. 16 du polycopié P2, chaque fiche de trouble du DSM-5 détaille la prévalence, l'évolution, les facteurs de risque, le retentissement, le diagnostic différentiel et les comorbidités."},
            {"letter": "C", "text": "Définit des critères diagnostiques", "explanation": "Il fournit la liste opérationnelle des critères symptomatiques, temporels et d'exclusion requis pour chaque trouble."},
            {"letter": "D", "text": "S'appuie sur une approche phénoménologique", "explanation": "Il s'appuie sur une approche opérationnelle par critères (l'approche phénoménologique par cas-types caractérisant Freud ou Kraepelin, p. 17)."}
        ],
        "correct": ["B", "C"],
        "explanation": "Le DSM-5 est une classification opérationnelle qui définit pour chacun des 298 troubles ses critères diagnostiques ainsi que les données sur la prévalence, les facteurs de risque, le pronostic et les comorbidités."
    },
    {
        "q_num": "29",
        "theme": "P2 – Les méthodes : entretien clinique, évaluation",
        "question": "L'entretien anamnestique :",
        "options": [
            {"letter": "A", "text": "Aide à diriger et analyser l'évaluation clinique", "explanation": "Phrase textuelle p. 21 : « il l'aide à diriger et à analyser l'évaluation clinique »."},
            {"letter": "B", "text": "Permet de déterminer les éventuelles investigations complémentaires", "explanation": "Suite exacte de la phrase p. 21 : « et lui permet de déterminer les éventuelles investigations complémentaires qui permettront le diagnostic »."},
            {"letter": "C", "text": "Ne permet pas de tenir compte des aspects biologiques", "explanation": "Il recueille explicitement l'état de santé physique, les données somatiques, les antécédents médicaux et les prises médicamenteuses (p. 21-22)."},
            {"letter": "D", "text": "Permet de repérer des facteurs de risque et de protection", "explanation": "En retraçant l'histoire développementale, familiale, médicale et socio-économique, il identifie les vulnérabilités et les ressources du sujet."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "Préambule incontournable de l'évaluation clinique dans une optique biopsychosociale, l'entretien anamnestique guide l'analyse clinique, oriente le choix des examens complémentaires et met en lumière les facteurs de risque et de protection."
    },
    {
        "q_num": "30",
        "theme": "P2 – Les méthodes : entretien clinique, évaluation",
        "question": "Quelle(s) affirmation(s) est(sont) vraie(s) :",
        "options": [
            {"letter": "A", "text": "Les tests de personnalité évaluent les tâches cognitives comme l'attention, la perception, la mémoire, le raisonnement, la compréhension du langage", "explanation": "Cette définition (p. 24) correspond aux tests d'intelligence (et non aux tests de personnalité comme le MMPI)."},
            {"letter": "B", "text": "L'utilisation des tests peut permettre de repérer les points forts d'une personne", "explanation": "Phrase textuelle p. 24 : « Leur analyse conduit à émettre des hypothèses sur les faiblesses mais aussi sur les points forts d'un individu »."},
            {"letter": "C", "text": "La passation de tests exige un comportement éthique tout au long du processus, de la passation à la restitution des résultats", "explanation": "Phrase textuelle p. 24 : « exige une formation et un comportement éthique tant au moment de la passation que de l'interprétation et de la communication des résultats »."},
            {"letter": "D", "text": "Le Rorschach est un test d'intelligence", "explanation": "Le Rorschach est un test projectif de personnalité (p. 24)."}
        ],
        "correct": ["B", "C"],
        "explanation": "La pratique des tests psychologiques est un acte professionnel encadré par une exigence éthique rigoureuse (de la passation standardisée à la restitution) permettant d'éclairer aussi bien les fragilités que les ressources et points forts du sujet."
    },
    {
        "q_num": "31",
        "theme": "P2 – Les méthodes : entretien clinique, évaluation",
        "question": "Lors de l'évaluation clinique :",
        "options": [
            {"letter": "A", "text": "Il faut se concentrer principalement sur les symptômes", "explanation": "La page 20 précise au contraire que l'évaluation va au-delà des seuls signes sémiologiques et du diagnostic pour comprendre la personnalité et le fonctionnement global en contexte."},
            {"letter": "B", "text": "Il est nécessaire de prendre en compte des événements de vie", "explanation": "L'étude de cas resitue la problématique dans l'histoire de la personne en intégrant les événements de vie présents et passés (p. 20, 22)."},
            {"letter": "C", "text": "Les éléments sociaux sont secondaires", "explanation": "L'évaluation clinique évalue de façon systématique et conjointe les éléments psychologiques, biologiques et sociaux (p. 20)."},
            {"letter": "D", "text": "On peut compléter l'entretien clinique anamnestique par la passation de tests", "explanation": "Le clinicien combine méthodes qualitatives (entretiens, observation) et quantitatives (épreuves psychométriques, échelles) selon les besoins identifiés lors de l'anamnèse."}
        ],
        "correct": ["B", "D"],
        "explanation": "L'évaluation clinique dépasse le simple relevé symptomatique : elle intègre l'histoire et les événements de vie dans leur contexte bio-psycho-social et articule l'entretien anamnestique avec des outils complémentaires (tests, échelles, observation)."
    },
    {
        "q_num": "32",
        "theme": "P2 – Les méthodes : entretien clinique, évaluation",
        "question": "Parmi les objectifs principaux de l'entretien d'évaluation clinique Shea (2005) on retrouve :",
        "options": [
            {"letter": "A", "text": "Réunir une base de données valides", "explanation": "2e objectif de la liste de Shea (2005) figurant page 23 du polycopié P2."},
            {"letter": "B", "text": "Effectuer une évaluation d'où découle une hypothèse diagnostique", "explanation": "4e objectif de Shea (2005, p. 23)."},
            {"letter": "C", "text": "Développer un plan de traitement approprié", "explanation": "5e objectif de Shea (2005, p. 23)."},
            {"letter": "D", "text": "Réduire en partie l'anxiété du patient", "explanation": "6e objectif de Shea (2005, p. 23), aux côtés de l'alliance thérapeutique, de l'empathie et du soutien de l'espoir."}
        ],
        "correct": ["A", "B", "C", "D"],
        "explanation": "Shea (2005, cité p. 23) énonce 7 objectifs principaux de l'entretien d'évaluation clinique : 1) alliance thérapeutique, 2) base de données valides, 3) compréhension évolutive empathique, 4) hypothèse diagnostique, 5) plan de traitement approprié, 6) réduction partielle de l'anxiété, 7) donner espoir et assurer la venue au rendez-vous suivant."
    },
    {
        "q_num": "33",
        "theme": "P2 – Annonce diagnostique et psychoéducation",
        "question": "Selon la loi Kouchner du 4 mars 2002, toute personne a le droit :",
        "options": [
            {"letter": "A", "text": "D'être informée sur son état de santé", "explanation": "Principe fondamental cité p. 26 : « toute personne a le droit d'être informée sur son état de santé »."},
            {"letter": "B", "text": "D'avoir un entretien individuel pour recevoir cette information", "explanation": "Texte légal cité p. 26 : « Cette information est délivrée au cours d'un entretien individuel »."},
            {"letter": "C", "text": "Ne reçoit l'information sur son état de santé uniquement par écrit", "explanation": "La loi impose au contraire la délivrance orale lors d'un entretien individuel adapté."},
            {"letter": "D", "text": "De refuser toute information médicale si celle-ci n'implique pas une transmission à un tiers", "explanation": "Texte légal cité p. 26 : « La volonté d'une personne d'être tenue dans l'ignorance d'un diagnostic ou d'un pronostic doit être respectée, sauf lorsque les tiers sont exposés à un risque de transmission »."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "La loi du 4 mars 2002 relative aux droits des malades garantit à la fois le droit à l'information médicale délivrée au cours d'un entretien individuel et le droit de ne pas savoir, à la seule exception d'un risque de transmission exposant des tiers."
    },
    {
        "q_num": "34",
        "theme": "P2 – Annonce diagnostique et psychoéducation",
        "question": "Parmi les propositions suivantes, laquelle ou lesquelles ne constitue(nt) pas un facteur pertinent pour adapter la manière d'annoncer un diagnostic ?",
        "options": [
            {"letter": "A", "text": "Les croyances du patient concernant la maladie et les traitements", "explanation": "C'est un facteur pertinent : l'annonce et la psychoéducation doivent s'ajuster à l'état d'esprit et aux croyances du patient (p. 28, 30)."},
            {"letter": "B", "text": "Le niveau de compréhension du patient et ses éventuelles difficultés de langage", "explanation": "C'est un facteur pertinent : le praticien doit adapter son discours et prévoir des supports visuels compréhensibles (p. 27-28)."},
            {"letter": "C", "text": "Le niveau de confort personnel du clinicien avec l'annonce de diagnostics difficiles", "explanation": "À cocher : l'annonce ne doit jamais être biaisée par le confort personnel du soignant (par exemple rester évasif pour éviter son propre malaise, p. 28-29), mais doit être centrée sur les besoins du patient."},
            {"letter": "D", "text": "Les antécédents médicaux et psychologiques susceptibles d'influencer la manière dont le diagnostic sera reçu", "explanation": "C'est un facteur pertinent à préparer avant l'annonce (p. 28 : avoir en tête l'histoire de vie et les antécédents personnels et familiaux)."}
        ],
        "correct": ["C"],
        "explanation": "Attention à la formulation négative de la question : la préparation et l'adaptation de l'annonce diagnostique doivent s'appuyer sur les caractéristiques, croyances, capacités de compréhension et antécédents du patient, et non sur le confort émotionnel personnel du clinicien."
    },
    {
        "q_num": "35",
        "theme": "P2 – Annonce diagnostique et psychoéducation",
        "question": "L'objectif final du processus diagnostique est :",
        "options": [
            {"letter": "A", "text": "Confirmer la première hypothèse formulée", "explanation": "Chercher uniquement à confirmer sa première impression relève d'un biais précipité contraire aux 7 étapes de Maxmen & Ward (évaluation de l'incertitude et élimination différentielle, p. 26)."},
            {"letter": "B", "text": "Trouver une explication unique à tous les symptômes actuels", "explanation": "Le processus diagnostique doit au contraire tenir compte de l'éventualité de comorbidités et de la pluralité des facteurs (p. 26)."},
            {"letter": "C", "text": "Nommer le trouble de manière fiable à partir d'un raisonnement clinique étayé", "explanation": "Définition p. 26 : processus rigoureux en 7 étapes permettant de préciser le nom du trouble après recueil, examen clinique et diagnostic différentiel."},
            {"letter": "D", "text": "Fournir une base pour la planification de la prise en charge", "explanation": "Affirmation p. 26 : « Le diagnostic est aussi le point de départ du traitement. Une fois le diagnostic posé, il est possible d'orienter le traitement/l'intervention en tenant compte des besoins spécifiques de la personne »."}
        ],
        "correct": ["C", "D"],
        "explanation": "Le processus diagnostique vise à identifier de façon fiable le trouble dominant (tout en repérant les comorbidités) à l'issue d'un raisonnement différentiel rigoureux, afin d'éclairer le patient et de fonder une prise en charge thérapeutique adaptée."
    },
    {
        "q_num": "36",
        "theme": "P2 – Annonce diagnostique et psychoéducation",
        "question": "Selon la définition de Bonsack et al. 2015, ce qui distingue fondamentalement la psychoéducation d'une simple information est :",
        "options": [
            {"letter": "A", "text": "L'utilisation obligatoire de supports multimédias", "explanation": "Aucun support multimédia n'est rendu obligatoire par la définition de la psychoéducation."},
            {"letter": "B", "text": "L'intégration d'une dimension pédagogique et psychothérapeutique active", "explanation": "Citation exacte de Bonsack, Rexhaj & Favrod (2015, p. 29) : « une intervention didactique et psychothérapeutique systématique [...] Ce n'est pas seulement une transmission d'information, mais aussi une méthode pédagogique adaptée aux troubles ayant pour but une clarification de l'identité, une appropriation du pouvoir et une modification des attitudes et des comportements »."},
            {"letter": "C", "text": "Le fait qu'elle soit réservée aux patients avec des troubles sévères", "explanation": "Elle s'adresse aux patients comme à leurs proches dans une large variété de troubles psychiques et chroniques."},
            {"letter": "D", "text": "L'intervention d'un psychiatre à chaque séance", "explanation": "Elle est menée par différents professionnels formés (psychologues, infirmiers, médecins) dans une logique de partenariat."}
        ],
        "correct": ["B"],
        "explanation": "Pour Bonsack, Rexhaj et Favrod (2015), la psychoéducation dépasse la simple délivrance passive d'informations en articulant une démarche didactique/pédagogique et psychothérapeutique active visant l'empowerment et l'ajustement comportemental et émotionnel."
    },
    {
        "q_num": "37",
        "theme": "P2 – Psychopathologie développementale",
        "question": "La psychopathologie développementale s'intéresse",
        "options": [
            {"letter": "A", "text": "A la pathologie de l'enfant exclusivement", "explanation": "La page 32 distingue précisément la « psychopathologie de l'enfant » de la « psychopathologie développementale », qui couvre tous les âges de la vie."},
            {"letter": "B", "text": "Aux origines développementales de la pathologie de l'adulte", "explanation": "Phrase textuelle p. 32 : « De plus, elle s'intéresse aux origines développementales des comportements pathologiques qui apparaissent à l'âge adulte »."},
            {"letter": "C", "text": "Au développement normal", "explanation": "Phrase textuelle p. 32 & 34 (Cicchetti, 1984) : elle étudie les relations mutuelles entre le développement normal et les phénomènes pathologiques."},
            {"letter": "D", "text": "Aux trajectoires développementales", "explanation": "Sroufe & Rutter (1984, p. 32) la définissent comme l'étude des trajectoires individuelles de développement."}
        ],
        "correct": ["B", "C", "D"],
        "explanation": "La psychopathologie développementale (Sroufe & Rutter, 1984) est un paradigme vie entière qui étudie les trajectoires développementales, l'articulation entre développement normal et pathologique, ainsi que la genèse développementale des troubles de l'enfant, de l'adolescent et de l'adulte."
    },
    {
        "q_num": "38",
        "theme": "P2 – Psychopathologie développementale",
        "question": "Le concept de multifinalité",
        "options": [
            {"letter": "A", "text": "S'oppose à celui d'équifinalité", "explanation": "Texte p. 33 : « Le concept d'équifinalité désigne [...] À l'inverse, la multifinalité signifie... »."},
            {"letter": "B", "text": "Signifie qu'un même facteur peut générer des résultats différents", "explanation": "Définition exacte p. 33 : un même facteur commun de vulnérabilité ou de risque peut engendrer des issues développementales différentes."},
            {"letter": "C", "text": "Signifie que plusieurs trajectoires développementales peuvent mener au même trouble", "explanation": "Cette définition correspond au concept inverse d'équifinalité."},
            {"letter": "D", "text": "Repose sur l'interaction des facteurs de vulnérabilité et de protection", "explanation": "L'issue divergente à partir d'un même risque dépend de sa transaction avec les autres facteurs de vulnérabilité et de protection présents chez l'individu et dans son milieu (p. 33)."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "Opposée à l'équifinalité, la multifinalité désigne le fait qu'un même facteur initial de risque ou de vulnérabilité peut conduire à des issues adaptatives ou psychopathologiques variées selon l'interaction dynamique des facteurs de risque et de protection."
    },
    {
        "q_num": "39",
        "theme": "P2 – Psychopathologie développementale",
        "question": "En psychopathologie développementale, il est accepté que :",
        "options": [
            {"letter": "A", "text": "Les facteurs sociaux jouent un rôle secondaire dans l'apparition des troubles", "explanation": "L'approche est holistique, multidimensionnelle et transactionnelle : le contexte relationnel et social joue un rôle co-constructeur majeur."},
            {"letter": "B", "text": "Les facteurs biologiques sont les principaux facteurs de vulnérabilité", "explanation": "Aucune dimension (biologique, psychologique ou sociale) ne détient un monopole causal."},
            {"letter": "C", "text": "Les facteurs sociaux peuvent impacter les trajectoires développementales", "explanation": "Conformément au modèle transactionnel (Sameroff ; Wenar & Kerig, p. 33-34), l'environnement familial, les pairs et le contexte socioculturel infléchissent directement les trajectoires développementales."},
            {"letter": "D", "text": "Les facteurs psychologiques sont les principaux facteurs de protection", "explanation": "Les facteurs de protection sont tout autant environnementaux et relationnels (soutien familial, pairs, activités sociales/sportives) qu'individuels."}
        ],
        "correct": ["C"],
        "explanation": "S'inscrivant dans un cadre intégratif et transactionnel (Sameroff & MacKenzie, 2003), la psychopathologie développementale montre que les facteurs sociaux et environnementaux interagissent en permanence avec l'individu pour orienter ses trajectoires développementales."
    },
    {
        "q_num": "40",
        "theme": "P2 – Psychopathologie développementale",
        "question": "Léo et Tom sont des jumeaux monozygotes. Léo présente un diagnostic de Trouble du Spectre de l'Autisme et un Trouble Déficit de l'Attention avec Hyperactivité, Tom quant à lui présente un Trouble Déficit de l'Attention avec Hyperactivité associé à un trouble Oppositionnel avec Provocation. En psychopathologie développementale, ces deux cas illustrent :",
        "options": [
            {"letter": "A", "text": "Le concept de multifinalité", "explanation": "À partir d'un patrimoine génétique identique (jumeaux monozygotes), les trajectoires bifurquent vers des tableaux cliniques différents (TSA + TDAH chez Léo vs TDAH + TOP chez Tom)."},
            {"letter": "B", "text": "Le rôle de facteurs génétiques dans les troubles neurodéveloppementaux", "explanation": "La présence partagée d'un trouble neurodéveloppemental (le TDAH) chez les deux jumeaux monozygotes illustre la contribution de la vulnérabilité génétique commune (associée à une comorbidité élevée, ~50 % selon Price & Lento, 2001)."},
            {"letter": "C", "text": "Le concept d'idiopathie", "explanation": "L'idiopathie désigne en médecine une affection sans cause connue, et non un concept de psychopathologie développementale."},
            {"letter": "D", "text": "Le concept d'éclectisme", "explanation": "L'éclectisme désigne un emprunt juxtaposé à diverses théories et ne qualifie pas ces trajectoires gémellaires."}
        ],
        "correct": ["A", "B"],
        "explanation": "Cette vignette clinique de jumeaux monozygotes illustre conjointement l'implication des facteurs de vulnérabilité génétique dans les troubles neurodéveloppementaux (concordance pour le TDAH) et le principe de multifinalité (divergence des profils associés TSA vs TOP sous l'effet des transactions épigénétiques et environnementales)."
    }
]


def main():
    # 1. Update 304/config.json: insert 2025-2026 – Session 1 at index 0 of official_documents
    config_path = os.path.join(UE_304_DIR, "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    docs = cfg.get("official_documents", [])
    doc_ids = [d["id"] for d in docs]
    if "doc-2025-2026-s1" not in doc_ids:
        # Update 2024-2025 description so it no longer claims to be the latest
        for d in docs:
            if d["id"] == "doc-2024-2025-s1":
                d["description"] = "Annale officielle complète (40 QCMs couvrant les Parties 1 et 2 du semestre)."
        docs.insert(0, {
            "id": "doc-2025-2026-s1",
            "name": DOC_NAME,
            "filename": "2025-26_304_session 1.pdf",
            "format": "40 QCM",
            "year": "2025-2026",
            "session": "CC final et CT SED",
            "description": "Dernière annale officielle en date (40 QCMs complets : Q1-Q20 Partie 1 psychanalytique, Q21-Q40 Partie 2 approche multidimensionnelle)."
        })
        cfg["official_documents"] = docs
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
        print(f"✓ Registered '{DOC_NAME}' at top of 304/config.json (total: {len(docs)} docs)")

    # 2. Append the 40 official QCMs to 304/data/questions_database.json
    qcm_path = os.path.join(DATA_DIR, "questions_database.json")
    with open(qcm_path, "r", encoding="utf-8") as f:
        qcms = json.load(f)

    existing_doc_qnums = {(q.get("document"), str(q.get("q_num"))) for q in qcms}
    next_id = max((q["id"] for q in qcms if isinstance(q.get("id"), int)), default=0) + 1

    added = 0
    for item in RAW_QUESTIONS:
        key = (DOC_NAME, str(item["q_num"]))
        if key in existing_doc_qnums:
            continue
        qcms.append({
            "id": next_id,
            "document": DOC_NAME,
            "source": DOC_SOURCE,
            "q_num": str(item["q_num"]),
            "theme": item["theme"],
            "question": item["question"],
            "options": item["options"],
            "correct": item["correct"],
            "type": "qcm",
            "correction_source_type": "syllabus",
            "correction_source": "PDF du cours & CM",
            "correction_source_detail": DOC_DETAIL,
            "explanation": item["explanation"]
        })
        existing_doc_qnums.add(key)
        next_id += 1
        added += 1

    with open(qcm_path, "w", encoding="utf-8") as f:
        json.dump(qcms, f, indent=2, ensure_ascii=False)
    print(f"✓ Added {added} QCMs from '{DOC_NAME}' to 304/data/questions_database.json (total: {len(qcms)} QCMs)")


if __name__ == "__main__":
    main()
