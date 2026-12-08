#!/usr/bin/env python3
"""Add 60 targeted QCM questions (10 per CM from CM1 to CM6) based on the 2026-2027
PY00301T course texts and slides (H. Norimatsu, C. Sorsana, V. Tartas).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_PATH = os.path.join(ROOT, "301", "data", "questions_database.json")

DOC_CM1 = "CM1 (2026-2027) – Introduction, Épistémologie & Méthodologie"
DOC_CM2 = "CM2 (2026-2027) – De l'embryon au nouveau-né"
DOC_CM3 = "CM3 (2026-2027) – 0-3 ans : Interactions précoces, Attachement & Perception"
DOC_CM4 = "CM4 (2026-2027) – 0-3 ans : Motricité, Piaget, Wallon, Sémiotique & Langage"
DOC_CM5 = "CM5 (2026-2027) – 3-6 ans : Pensée préopératoire, Langage égocentrique & Personnalisme"
DOC_CM6 = "CM6 (2026-2027) – 3-6 ans : Conscience de soi, Théorie de l'esprit & Dessin"

ALL_CM_DOCS = {DOC_CM1, DOC_CM2, DOC_CM3, DOC_CM4, DOC_CM5, DOC_CM6}

CM_QUESTIONS = [
    # =========================================================================
    # CM 1 (10 QCM) — Introduction, Épistémologie & Méthodologie
    # =========================================================================
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "1",
        "theme": "Ch. 1 (1.1) [CM1] Démarches scientifiques et savoir culturellement situé (Matalon, Parot)",
        "question": "En préambule du CM1, plusieurs postures épistémologiques sont distinguées quant à la manière d'étudier scientifiquement l'être humain (Matalon, 1999 ; Parot & Richelle, 1992). Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Pour les chercheurs qui défendent l'unité du mode de connaissance scientifique sur le modèle des sciences de la nature, le « cœur de la méthodologie scientifique » repose sur l'expérimentation, la mathématisation et la mesure.",
                "explanation": "Exact : Matalon (1999, p. 751) rappelle que cette première position cherche à aligner la psychologie sur les sciences de la nature via l'expérimentation, la mathématisation, la mesure et le rattachement aux soubassements biologiques."
            },
            {
                "letter": "B",
                "text": "Une position intermédiaire souligne la très grande complexité d'individus historiquement et culturellement situés, estimant que les connaissances actuelles demeurent « partielles, locales, approximatives ».",
                "explanation": "Exact : tout en visant l'idéal scientifique, ces chercheurs reconnaissent la multiplicité des interactions humaines qui rend les conclusions générales difficiles et les savoirs actuels partiels et locaux."
            },
            {
                "letter": "C",
                "text": "Une position plus radicale soutient que l'être humain agit intentionnellement et suit des règles en fonction de la logique de la situation, de sorte que le mode de pensée strictement causal ne rend compte que de ce qu'il a de moins spécifiquement humain.",
                "explanation": "Exact : selon cette posture citée par Matalon (1999, p. 753), l'être humain donne sens à ses actes et les régularités observées traduisent le suivi de règles plutôt qu'un déterminisme mécanique."
            },
            {
                "letter": "D",
                "text": "Le CM1 affirme que les connaissances transmises en psychologie du développement constituent un savoir absolu et universel, totalement indépendant de notre époque et de notre société occidentale.",
                "explanation": "Faux : le préambule insiste au contraire sur le fait qu'il ne s'agit en aucun cas d'un savoir universel, mais d'un savoir culturellement et historiquement situé (début du XXIe siècle, société occidentale industrialisée)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (pp. 1-2)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (Préambule, pp. 1-2)",
        "explanation": "Le préambule du CM1 (C. Sorsana & H. Norimatsu) expose les trois postures décrites par Matalon (1999) — naturaliste/expérimentale, complexité locale, et intentionnelle/compréhensive — tout en rappelant avec Parot & Richelle (1992) que tout savoir psychologique demeure culturellement et historiquement situé."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "2",
        "theme": "Ch. 1 (1.1) [CM1] Échelles d'évolution et psychologie comparative (Lehalle & Mellier, 2013)",
        "question": "Concernant l'objet de la psychologie du développement et les échelles temporelles d'évolution présentées dans le CM1 (Lehalle & Mellier, 2013 ; Gottlieb, 1991, 2002), cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Le développement ne se révélant jamais directement à l'observateur, ses modifications ne peuvent être attestées qu'à partir de comparaisons : la psychologie du développement est essentiellement une psychologie comparative.",
                "explanation": "Exact : on ne « voit » pas directement le développement en lui-même ; il faut interroger le réel par des comparaisons dans le temps ou entre groupes."
            },
            {
                "letter": "B",
                "text": "Aujourd'hui, l'âge adulte est considéré comme un état stable, achevé et définitif, suivi d'une simple involution linéaire vers la vieillesse.",
                "explanation": "Faux : cette conception ancienne est aujourd'hui dépassée ; de la fécondation à la mort, l'être humain est en perpétuel état de transformations psychologiques et l'adulte n'est plus conçu comme un point d'aboutissement achevé."
            },
            {
                "letter": "C",
                "text": "La phylogenèse désigne l'évolution des espèces vivantes, l'ontogenèse l'évolution d'un organisme de l'œuf fécondé à la mort, et la sociogenèse l'évolution des sociétés et des cultures (humaines mais aussi de certaines sociétés animales).",
                "explanation": "Exact : ces trois échelles temporelles (notes 1, 2 et 3 du CM1, p. 3) constituent trois niveaux d'analyse complémentaires et interdépendants."
            },
            {
                "letter": "D",
                "text": "Ces trois échelles interagissent : l'ontogenèse est influencée par l'histoire de l'espèce et de la culture, mais en retour les processus ontogénétiques canalisent les potentialités de l'espèce (Gottlieb) et participent à la reproduction comme aux transformations sociales.",
                "explanation": "Exact : Lehalle & Mellier (2013, p. 5) et Gottlieb soulignent cette causalité bidirectionnelle entre phylogenèse, ontogenèse et sociogenèse."
            }
        ],
        "correct": ["A", "C", "D"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (pp. 2-3)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1, pp. 2-3)",
        "explanation": "Le CM1 définit la psychologie du développement comme une démarche fondamentalement comparative portant sur toute la vie (l'adulte n'étant pas un état achevé) et articulant trois échelles interdépendantes : phylogenèse, ontogenèse et sociogenèse."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "3",
        "theme": "Ch. 1 (1.1) [CM1] Deux ensembles définitionnels du développement (Bloch vs Bronckart, 1991)",
        "question": "L'analyse des définitions issues des dictionnaires de psychologie (Bloch, 1991 ; Bronckart, 1991) conduit dans le CM1 à distinguer deux grands ensembles définitionnels du développement psychologique. Quelles propositions sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "La définition d'Henriette Bloch (1991) met l'accent sur des processus endogènes successifs conduisant dans un ordre déterminé un organisme à sa maturité, le milieu ne produisant pas les propriétés constitutives de l'organisme mais en contrôlant les actualisations.",
                "explanation": "Exact : dans la définition de Bloch (Grand dictionnaire de la psychologie), les synonymes sont maturation, croissance ou psychogenèse, et le milieu écarte, renforce ou combine des potentialités génétiques sans les créer."
            },
            {
                "letter": "B",
                "text": "Pour classer les modèles du développement, Bloch (1991) retient trois critères : la nature des changements (quantitatifs ou qualitatifs), leur caractère continu ou discontinu, et leur échelle temporelle.",
                "explanation": "Exact : ces trois critères permettent de synthétiser la diversité des modèles théoriques du développement."
            },
            {
                "letter": "C",
                "text": "La définition de Jean-Paul Bronckart (1991) élargit le développement hors de la seule sphère biologique en englobant les transformations des organismes vivants comme des institutions humaines, ouvrant sur le rôle de l'appropriation et de l'intériorisation d'instruments de pensée culturels.",
                "explanation": "Exact : le second ensemble définitionnel (Figure 1 du CM1, p. 5) porte sur des transformations internes issues de l'appropriation puis de l'intériorisation d'instruments produits par autrui au sein d'un groupe culturel."
            },
            {
                "letter": "D",
                "text": "Dans la définition de Bloch (1991), le milieu social crée intégralement les propriétés biologiques constitutives de l'organisme indépendamment de tout patrimoine génétique.",
                "explanation": "Faux : Bloch écrit explicitement l'inverse : « Si le milieu se révèle incapable de produire les propriétés constitutives de l'organisme, du moins en contrôle-t-il les actualisations »."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (pp. 4-5)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1.1.2, pp. 4-5)",
        "explanation": "La Figure 1 du CM1 oppose deux ensembles définitionnels : 1) celui centré sur l'organisme vivant et les processus internes/endogènes liés à la maturation du SNC (Bloch, 1991), et 2) celui incluant les institutions humaines et les transformations internes issues de l'appropriation puis de l'intériorisation d'instruments culturels (Bronckart, 1991)."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "4",
        "theme": "Ch. 1 (1.2) [CM1] Typologie des théories de la connaissance (Besnier, 1996)",
        "question": "Selon la typologie des théories de la connaissance proposée par Besnier (1996, p. 25) dans le CM1 (« mise en relation d'un sujet et d'un objet par le truchement d'une structure opératoire »), quelle proposition associe correctement l'appartenance des structures à la conception correspondante ?",
        "options": [
            {
                "letter": "A",
                "text": "Lorsque les structures appartiennent à l'objet seul, on parle de conception idéaliste donnant naissance au nativisme.",
                "explanation": "Faux : lorsque les structures appartiennent à l'objet (l'environnement imprimant ses sensations sur un esprit initialement vide, John Locke), il s'agit de la conception empiriste (associationnisme, béhaviorisme)."
            },
            {
                "letter": "B",
                "text": "Lorsque les structures appartiennent au sujet seul, on parle de conception empiriste donnant naissance au béhaviorisme.",
                "explanation": "Faux : lorsque les structures appartiennent au sujet, il s'agit de la conception idéaliste, qui donne naissance aux théorisations nativistes ou innéistes."
            },
            {
                "letter": "C",
                "text": "Lorsque les structures appartiennent à la fois au sujet et à l'objet, cela définit la conception constructiviste ; lorsqu'elles appartiennent exclusivement à leur relation, cela renvoie à la conception structuraliste.",
                "explanation": "Exact : Besnier (1996) distingue précisément l'appartenance conjointe au sujet et à l'objet (constructivisme) et l'appartenance exclusive à leur relation (structuralisme), avant l'élargissement au modèle ternaire sujet-objet-autrui (socioconstructivisme et approche historico-culturelle)."
            },
            {
                "letter": "D",
                "text": "Le passage du modèle ternaire « sujet-objet-autrui » au modèle binaire « sujet-objet » est à l'origine des théories historico-culturelles.",
                "explanation": "Faux : c'est exactement l'inverse : c'est l'abandon du modèle binaire « sujet-objet » au profit du modèle ternaire « sujet-objet-autrui » (inscrit dans l'histoire et la culture) qui rend compte du socioconstructivisme et de la perspective historico-culturelle."
            }
        ],
        "correct": ["C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (pp. 5-6)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1.2.1 & Figure 2, pp. 5-6)",
        "explanation": "D'après Besnier (1996, repris p. 5-6 du CM1), l'origine des structures reliant le sujet et l'objet permet de distinguer : 1) structures appartenant au sujet → idéalisme / nativisme ; 2) à l'objet → empirisme (Locke) / associationnisme & béhaviorisme ; 3) à la fois au sujet et à l'objet → constructivisme ; 4) exclusivement à leur relation → structuralisme ; 5) relation ternaire sujet-objet-autrui → socioconstructivisme et perspective historico-culturelle."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "5",
        "theme": "Ch. 1 (1.2) [CM1] Lecture binaire vs lecture ternaire des variables sociales (Moscovici, Gilly)",
        "question": "D'après la grille de lecture des recherches exposée par Gilly (1993) et Moscovici (1984) dans le CM1, comment le statut des variables sociales change-t-il entre une analyse psychologique et une analyse psychosociale ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans une analyse psychologique classique, la lecture est binaire (« sujet individuel – objet ») et les variables sociales reçoivent un statut de facteurs extrinsèques aux processus cognitifs expliqués.",
                "explanation": "Exact : l'analyse psychologique s'appuie sur une relation à deux termes (sujet-objet) où le social n'intervient que de l'extérieur."
            },
            {
                "letter": "B",
                "text": "Dans une analyse psychosociale, la lecture devient ternaire (« sujet individuel – sujet social – objet ») et les variables sociales sont supposées jouer un rôle intrinsèque dans les processus mêmes du développement.",
                "explanation": "Exact : Moscovici (1984) et Gilly (1993) montrent que le regard psychosocial intègre autrui (le sujet social) au cœur même des mécanismes formateurs de la connaissance."
            },
            {
                "letter": "C",
                "text": "Pour évaluer la portée et les limites d'une étude, Gilly (1993) recommande à la fois de repérer les emprunts théoriques à la psychologie cognitive et sociale, et d'identifier le niveau d'analyse de Doise retenu par les auteurs.",
                "explanation": "Exact : ce double repérage (emprunts théoriques + niveau d'analyse de Doise) constitue la grille de lecture méthodologique enseignée dans le CM1."
            },
            {
                "letter": "D",
                "text": "Une même situation concrète de résolution de problème par un enfant ne peut jamais être étudiée à plus d'un seul niveau d'analyse de Doise.",
                "explanation": "Faux : le CM1 souligne explicitement (p. 6) qu'« une même situation peut être analysée à des niveaux différents selon les objectifs des chercheurs »."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (p. 6)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1.2.2, p. 6)",
        "explanation": "Gilly (1993), s'appuyant sur Moscovici (1984), oppose l'analyse psychologique à lecture binaire (où le social reste un facteur extrinsèque) à l'analyse psychosociale à lecture ternaire « sujet individuel – sujet social – objet » (où le social participe aux processus mêmes du développement), complétée par les quatre niveaux d'analyse de Doise."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "6",
        "theme": "Ch. 1 (1.2) [CM1] Les quatre niveaux d'analyse de Willem Doise (1982, 1993)",
        "question": "Dans la classification de Willem Doise (1982, 1993, 1999) détaillée dans le CM1, quel niveau d'analyse considère les partenaires comme « interchangeables » en trouvant ses principes explicatifs dans les systèmes d'interaction et de coordination de points de vue tels qu'ils se déroulent dans une situation donnée ?",
        "options": [
            {
                "letter": "A",
                "text": "Le niveau 1 ou intra-individuel",
                "explanation": "Faux : le niveau 1 étudie l'individu isolé traitant l'information à partir de ses propriétés internes (schèmes, mémoire, motivation) sans aborder l'interaction sociale."
            },
            {
                "letter": "B",
                "text": "Le niveau 2 ou inter-individuel (et situationnel)",
                "explanation": "Exact : Doise (1993, p. 22) précise qu'au niveau 2, « les individus y sont considérés comme interchangeables et ce sont leurs systèmes d'interaction qui fournissent les principes explicatifs typiques de ce niveau »."
            },
            {
                "letter": "C",
                "text": "Le niveau 3 ou positionnel",
                "explanation": "Faux : au niveau 3, les partenaires ne sont justement plus interchangeables puisque le chercheur introduit leurs différences de positions sociales ou de statuts scolaires préalables à l'interaction."
            },
            {
                "letter": "D",
                "text": "Le niveau 4 ou idéologique",
                "explanation": "Faux : le niveau 4 renvoie aux systèmes généraux de croyances, de représentations sociales, d'évaluations et de normes culturelles (comme le principe d'équité)."
            }
        ],
        "correct": ["B"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (p. 7)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1.2.2, p. 7)",
        "explanation": "Dans la grille de Doise (1993, p. 22, citée p. 7 du CM1), le niveau 2 (inter-individuel) analyse les coordinations interindividuelles et confrontations de points de vue dans l'ici-et-maintenant d'une situation en traitant les sujets comme socialement interchangeables, contrairement au niveau 3 (positionnel) qui intègre leurs statuts sociaux préexistants."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "7",
        "theme": "Ch. 1 (1.2) [CM1] Repères terminologiques : mécanismes, processus, déterminants et facteurs",
        "question": "Dans la section 1.2.3 du CM1 consacrée aux repères terminologiques (Lehalle & Mellier, 2013 ; Mengal, 1991 ; Richelle, 1991), comment se distinguent les notions de « mécanisme », « processus », « déterminant » et « facteur » du développement ?",
        "options": [
            {
                "letter": "A",
                "text": "Le terme « mécanisme » renvoie à la métaphore de la machine et à l'essentiel de la détermination biologique du développement, supposant le phénomène réductible à des constituants élémentaires.",
                "explanation": "Exact : Mengal (1991) et Lehalle & Mellier (2013, p. 39) rattachent « mécanisme » à la métaphore mécanique et à la détermination biologique."
            },
            {
                "letter": "B",
                "text": "Sous l'influence de la psychologie cognitive (verbe anglais « to process » : traiter en transformant), le terme « processus » renvoie à des enchaînements d'opérations mentales internes en évoquant le sujet comme agent actif du traitement.",
                "explanation": "Exact : Richelle (1991, p. 567) souligne que « processus » ajoute à « mécanisme » la dimension essentielle du sujet agent du traitement."
            },
            {
                "letter": "C",
                "text": "Parler de « facteurs » de développement consiste à rechercher les sources de variation de l'ontogenèse, tandis qu'il existe aussi des « déterminants » qui stimulent ou déclenchent le développement sans nécessairement le différencier.",
                "explanation": "Exact : Lehalle & Mellier (2013, p. 39) précisent cette nuance subtile entre les facteurs (sources de variation interindividuelle) et certains déterminants qui stimulent le développement sans le différencier."
            },
            {
                "letter": "D",
                "text": "En psychologie du développement, les quatre termes « mécanisme », « processus », « déterminant » et « facteur » sont strictement synonymes et interchangeables.",
                "explanation": "Faux : le CM1 consacre précisément une sous-section entière à distinguer leur portée épistémologique respective."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (pp. 7-8)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1.2.3, pp. 7-8)",
        "explanation": "Le CM1 distingue rigoureusement : les mécanismes (détermination biologique, métaphore de la machine), les processus (enchaînements d'opérations internes impliquant le sujet agent, Richelle 1991), les déterminants (ce qui déclenche ou stimule l'évolution, parfois sans la différencier) et les facteurs (sources de variation de l'ontogenèse)."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "8",
        "theme": "Ch. 1 (1.3) [CM1] Les quatre critères de scientificité (Vauclair, 2004) et les démarches de recherche",
        "question": "Pour contrôler les biais d'observation et d'expérimentation liés aux attentes du chercheur, Vauclair (2004, cité dans le CM1) énonce quatre critères fondamentaux que toute méthode scientifique doit garantir. Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "L'objectivité garantit que les résultats recueillis sont indépendants de la personne du chercheur qui les recueille.",
                "explanation": "Exact : l'objectivité implique que les faits observés ne dépendent pas de la subjectivité de l'observateur."
            },
            {
                "letter": "B",
                "text": "La fiabilité implique à la fois l'homogénéité de la mesure et l'accord inter-observateurs (deux observateurs indépendants doivent s'accorder sur le comportement évalué).",
                "explanation": "Exact : le CM1 (p. 8) définit la fiabilité par ce double critère d'homogénéité de l'évaluation et de concordance entre deux observateurs indépendants."
            },
            {
                "letter": "C",
                "text": "La validité concerne la précision du critère choisi, qui doit permettre de distinguer sans ambiguïté le comportement étudié d'un autre, tandis que la réplicabilité exige qu'une même procédure utilisée par différents chercheurs aboutisse aux mêmes résultats.",
                "explanation": "Exact : validité (mesurer effectivement et sans ambiguïté ce que l'on prétend mesurer) et réplicabilité (reproductibilité inter-chercheurs) complètent les quatre critères de Vauclair (2004)."
            },
            {
                "letter": "D",
                "text": "La démarche déductive consiste à partir de faits particuliers observés sur le terrain pour en induire des lois générales, tandis que la démarche inductive part de théories pour formuler des prédictions.",
                "explanation": "Faux : cette proposition inverse les deux définitions ! C'est la démarche inductive qui part des faits observés pour induire des lois, et la démarche déductive qui part de lois ou théories pour déduire des prédictions (CM1, p. 8)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (p. 8)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1.3, p. 8)",
        "explanation": "Selon Vauclair (2004, CM1 p. 8), la rigueur scientifique repose sur quatre critères — objectivité, fiabilité (homogénéité + accord inter-juges), validité et réplicabilité — appliqués à un échantillon représentatif, au sein d'une démarche soit inductive (des faits vers les lois), soit déductive (des théories vers les prédictions)."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "9",
        "theme": "Ch. 1 (1.3) [CM1] Méthodes développementales et « analyse hiérarchique » (Longeot, Gréco)",
        "question": "Pour pallier les inconvénients pratiques de la méthode longitudinale (« fonte de l'échantillon », effet « test-retest », longue durée), le CM1 présente une technique statistique appelée « analyse hiérarchique » (Longeot, 1966 ; Gréco, 1985 ; Lehalle & Mellier, 2013). En quoi consiste-t-elle ?",
        "options": [
            {
                "letter": "A",
                "text": "Elle permet, à partir d'un ou plusieurs groupes d'âge transversaux, de vérifier si les patterns individuels de réussite respectent l'ordre séquentiel d'apparition prédit par une théorie (par exemple réussir uniquement A, ou A+B, ou A+B+C, ou A+B+C+D).",
                "explanation": "Exact : si la théorie prédit l'ordre invariant A → B → C → D, l'analyse hiérarchique évalue l'écart entre l'échelle parfaite attendue et les patterns individuels observés sans devoir attendre plusieurs années."
            },
            {
                "letter": "B",
                "text": "Dans une telle analyse hiérarchique, observer de nombreux enfants qui réussissent les épreuves A et C tout en échouant à l'épreuve B viendrait infirmer la prédiction théorique d'un ordre séquentiel A → B → C → D.",
                "explanation": "Exact : comme l'indiquent Lehalle & Mellier (2013, pp. 8-9, cités p. 10 du CM1), un pattern du type « réussir A et C, mais pas B » contredit l'ordre hiérarchique prédit."
            },
            {
                "letter": "C",
                "text": "Il s'agit d'un entretien collectif (« focus groupe ») réunissant parents et enseignants pour hiérarchiser leurs priorités éducatives.",
                "explanation": "Faux : le focus groupe est une technique d'entretien collectif de recherche mentionnée p. 9, sans aucun rapport avec l'analyse statistique hiérarchique de Longeot et Gréco."
            },
            {
                "letter": "D",
                "text": "Elle consiste à suivre un seul enfant de la naissance à l'âge adulte en éliminant toute comparaison interindividuelle.",
                "explanation": "Faux : suivre un seul enfant sur une longue durée relève d'une monographie longitudinale, alors que l'analyse hiérarchique s'applique à des échantillons transversaux."
            }
        ],
        "correct": ["A", "B"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (pp. 9-10)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1.3, Tableau 1, pp. 9-10)",
        "explanation": "L'analyse hiérarchique (Longeot, 1966 ; Gréco, 1985 ; Lehalle & Mellier, 2013) permet de tester l'ordre séquentiel d'acquisitions (A puis B puis C puis D) sur des groupes transversaux en comparant les patterns individuels observés à l'échelle théorique parfaite, évitant ainsi la durée, la fonte de l'échantillon et l'effet test-retest du suivi longitudinal."
    },
    {
        "document": DOC_CM1,
        "source": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf",
        "q_num": "10",
        "theme": "Ch. 1 (1.5) [CM1] Champs d'application et déontologie scientifique du psychologue du développement",
        "question": "Concernant les champs d'études et d'applications professionnelles de la psychologie du développement présentés à la fin du CM1 (Lehalle & Mellier, 2013 ; Mellier & Tremblay-Leveau, 1999), cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Son champ s'est étendu à la vie entière (« life span developmental psychology »), amenant le psychologue du développement à intervenir aussi bien auprès des bébés, enfants et adolescents que des adultes et des personnes âgées (ex. maisons de retraite).",
                "explanation": "Exact : la psychologie du développement couvre désormais l'ensemble du cycle de vie (life span), de la néonatalité jusqu'au vieillissement."
            },
            {
                "letter": "B",
                "text": "En tant que discipline scientifique, la psychologie du développement est normative et a pour mission première de prescrire des règles éducatives universelles aux parents.",
                "explanation": "Faux : le CM1 (p. 11) cite explicitement Lehalle & Mellier (2013, p. 13) : « la psychologie du développement ne doit pas être normative, et il ne faut pas attendre du psychologue qu'il prescrive des règles éducatives »."
            },
            {
                "letter": "C",
                "text": "Le psychologue du développement exerce dans les champs de l'éducation/socialisation (crèche, ASE, école, prison, maison de retraite), de la santé (néonatalité, pédopsychiatrie, PMI, CMPP) ainsi qu'en libéral (bilans psychométriques, troubles DYS, HPI, phobies scolaires, guidance parentale).",
                "explanation": "Exact : l'ensemble de ces terrains institutionnels et libéraux, ainsi que la participation à des programmes de recherche, sont détaillés à la page 11 du CM1."
            },
            {
                "letter": "D",
                "text": "Lorsqu'il conseille ou propose des remédiations, le psychologue du développement fonde ses interventions sur l'état actuel des connaissances scientifiques, avec prudence, modestie et pragmatisme.",
                "explanation": "Exact : plutôt que de suivre des modes ou des idées préconçues, sa pratique repose sur des connaissances scientifiquement étayées (Mellier & Tremblay-Leveau, 1999)."
            }
        ],
        "correct": ["A", "C", "D"],
        "correction_source_type": "syllabus",
        "correction_source": "CM1 Texte (pp. 10-11)",
        "correction_source_detail": "PY00301T_2026-2027_CM1_Introduction_Texte.pdf (§ 1.5, pp. 10-11)",
        "explanation": "La conclusion du CM1 insiste sur l'extension du champ à la vie entière (life-span), sur la diversité des lieux d'exercice (éducation, social, santé, cabinet libéral, recherche) et sur l'exigence scientifique de non-normativité (conseiller et accompagner à partir de l'état des connaissances, sans prescrire de dogmes éducatifs)."
    },

    # =========================================================================
    # CM 2 (10 QCM) — De l'embryon au nouveau-né
    # =========================================================================
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "1",
        "theme": "Ch. 2 (2.1) [CM2] Phases du développement prénatal, viabilité fœtale et structures de soutien",
        "question": "Concernant les grandes étapes du développement prénatal et les repères médicaux et légaux présentés dans le CM2, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Le diaporama du CM2 distingue la phase pré-embryonnaire (de la fécondation au 20e jour), la phase embryonnaire (du 20e au 80e jour environ, où les organes sont ébauchés mais pas encore fonctionnels) et la phase fœtale (du 80e au 280e jour, consacrée à la croissance et au perfectionnement des organes).",
                "explanation": "Exact : la distinction entre l'embryon et le fœtus s'opère vers 80 jours lorsque les caractéristiques morphologiques de l'espèce humaine deviennent clairement reconnaissables (Mélen, 1999)."
            },
            {
                "letter": "B",
                "text": "Selon l'Organisation Mondiale de la Santé (OMS), la norme de viabilité fœtale est fixée à 22 semaines d'aménorrhée, tandis qu'en France la limite légale de l'IVG a été portée en 2022 à 14 semaines après la conception (soit 16 semaines d'aménorrhée).",
                "explanation": "Exact : ces deux repères précis (viabilité OMS à 22 SA et délai légal de l'IVG à 14 semaines de grossesse / 16 SA depuis 2022) figurent dans le texte (p. 1) et la diapo 5 du CM2."
            },
            {
                "letter": "C",
                "text": "Le placenta, totalement développé après quatre semaines de gestation, fait office de foie, de poumon et de rein pour l'embryon puis le fœtus, tout en assurant un rôle de filtre pour les échanges nutritifs et l'évacuation des déchets.",
                "explanation": "Exact : aux côtés de l'amnios (membrane contenant le liquide amniotique), le placenta assure ces fonctions vitales d'échange et de filtration."
            },
            {
                "letter": "D",
                "text": "Au bout de 8 semaines de grossesse, l'embryon pèse déjà près de 1,5 kg et tous ses organes sont pleinement matures et autonomes.",
                "explanation": "Faux : à 8 semaines, l'embryon ne mesure qu'environ 3 cm de long et ne pèse qu'environ 1 gramme, avec des organes ébauchés non encore tout à fait fonctionnels."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (p. 1) & Diaporama (diapos 4-5)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.1) & PY00301T_diaporama_CM2_2026-27.pdf",
        "explanation": "Le CM2 découpe la gestation (38 à 42 semaines) en phase pré-embryonnaire (0-20 j), embryonnaire (20-80 j ; 3 cm et 1 g à 8 semaines) et fœtale (80-280 j ; 3,2 kg et 50 cm à terme), soutenues par l'amnios et le placenta, avec un seuil de viabilité OMS à 22 SA et un délai légal d'IVG en France de 14 semaines post-conception (16 SA)."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "2",
        "theme": "Ch. 2 (2.1) [CM2] Croissance staturo-pondérale et maturation neuronale du fœtus",
        "question": "Quelles propositions décrivent exactement la chronologie de la maturation nerveuse et de la croissance corporelle au cours de la période fœtale d'après le CM2 ?",
        "options": [
            {
                "letter": "A",
                "text": "Les neurones commencent à se former au cours de la 12e semaine et sont pratiquement tous en place dès la 28e semaine, bien que les axones soient encore courts et le développement dendritique peu avancé.",
                "explanation": "Exact : l'accroissement des axones et la ramification dendritique se poursuivent durant les deux derniers mois de grossesse et les premières années de vie (CM2 Texte, p. 2)."
            },
            {
                "letter": "B",
                "text": "Le fœtus atteint la moitié de sa longueur de naissance vers 20 semaines environ, mais n'atteint la moitié de son poids de naissance que beaucoup plus tard, vers la 32e semaine.",
                "explanation": "Exact : la prise de poids est tardive au cours de la vie fœtale ; à terme, le nouveau-né mesure en moyenne 50 cm et pèse 3,2 kg."
            },
            {
                "letter": "C",
                "text": "À partir de 28 semaines de grossesse, les systèmes nerveux, circulatoire et respiratoire sont suffisamment développés pour assurer la survie en cas de naissance prématurée, bien que le bébé soit encore très petit.",
                "explanation": "Exact : alors qu'à 22 semaines la survie est rare avec un très grand risque de séquelles, le cap des 28 semaines marque une maturation suffisante des systèmes vitaux (Tableau 3 du CM2)."
            },
            {
                "letter": "D",
                "text": "Le sexe du fœtus ne peut être déterminé anatomiquement qu'à partir de la 36e semaine de grossesse.",
                "explanation": "Faux : selon le Tableau 3 du CM2, la détermination du sexe est déjà possible dès 10 à 12 semaines de grossesse (moment où muscles, paupières, lèvres, doigts et orteils sont formés)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (p. 2, Tableau 3) & Diaporama (diapo 6)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.1, p. 2)",
        "explanation": "Au cours de la période fœtale, la neurogenèse s'étend principalement de la 12e à la 28e semaine (suivie de la croissance axonale et dendritique), la moitié de la taille est atteinte vers 20 semaines contre 32 semaines pour la moitié du poids, et l'autonomie fonctionnelle vitale s'affirme à partir de 28 semaines."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "3",
        "theme": "Ch. 2 (2.1) [CM2] « Naissance prématurée biologique » (Portmann) et bipédie (Berge ; Picq & Brenot)",
        "question": "À propos de la « naissance prématurée biologique » de l'être humain (Portmann, 1951 ; Berge, 1993 ; Picq & Brenot, 2009) étudiée dans le CM2, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Adolf Portmann (1951) qualifie le nouveau-né humain de « fœtus hors utérus » car il poursuit son développement cérébral extra utero jusqu'à environ 18 mois pour atteindre ~75 % du volume cérébral adulte, proportion déjà atteinte dès la naissance chez les grands singes.",
                "explanation": "Exact : à la naissance, le cerveau humain (400 cm³) est plus volumineux en valeur absolue que celui des grands singes nouveau-nés (300 cm³), mais ne représente que 25 % de sa future taille adulte contre 75 % chez ces derniers (Picq & Brenot, 2009)."
            },
            {
                "letter": "B",
                "text": "Depuis les travaux des années 1990 (Berge, 1993 ; Berge & Gasc, 2001), on considère que c'est la spécialisation anatomique du bassin liée à la bipédie (apparue vers 3 millions d'années avec Lucy, avant le grossissement cérébral vers 2 millions d'années) qui est à l'origine première des difficultés de l'accouchement humain.",
                "explanation": "Exact : la diapo 8 du CM2 précise que chez les australopithèques, l'accouchement était déjà de type humain en raison de la bipédie alors que le crâne néonatal avait encore la taille de celui d'un chimpanzé."
            },
            {
                "letter": "C",
                "text": "Si l'on appliquait à l'espèce humaine la corrélation observée chez les primates entre durée de gestation et taille du cerveau adulte, la grossesse humaine devrait durer plus de vingt mois.",
                "explanation": "Exact : Picq & Brenot (2009, p. 167, cités p. 2 du CM2) calculent qu'il faudrait plus de 20 mois de gestation pour donner naissance à un bébé doté d'un cerveau de 1 000 cm³."
            },
            {
                "letter": "D",
                "text": "À la naissance, le cerveau du petit humain est plus petit en valeur absolue (en cm³) que celui d'un nouveau-né chimpanzé ou gorille.",
                "explanation": "Faux : la note 2 du CM2 (p. 2) insiste sur ce point : avec environ 400 cm³, le cerveau du nouveau-né humain est plus gros dans l'absolu que celui d'un jeune grand singe (~300 cm³) ; son immaturité est relative à la taille finale du cerveau adulte humain."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (p. 2) & Diaporama (diapos 7-9)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.1, p. 2 & note 2)",
        "explanation": "La « prématurité biologique » humaine (Portmann, 1951) découle de la contrainte biomécanique imposée au bassin par la bipédie (Berge, 1993) combinée à l'encéphalisation : le bébé naît avec un cerveau représentant seulement 25 % du volume adulte (400 cm³), imposant une dépendance vitale prolongée et le couplage précoce individu-autrui-environnement."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "4",
        "theme": "Ch. 2 (2.1) [CM2] Thèse de la néoténie (Bolk, Gould) et maturation cérébrale (Vincent & Lledo, 2012)",
        "question": "Comment se définissent la « thèse de la néoténie » (Bolk, 1926 ; Gould, 1970) et les remaniements cérébraux tardifs décrits par Vincent et Lledo (2012) dans le CM2 ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "La thèse de la néoténie désigne à la fois la conservation chez l'humain de caractères juvéniles des primates jusqu'à l'âge adulte et le ralentissement exceptionnel de son développement.",
                "explanation": "Exact : la diapo 11 du CM2 définit la néoténie par ces deux dimensions complémentaires (conservation des traits juvéniles et lenteur inégalée de la maturation chez les mammifères)."
            },
            {
                "letter": "B",
                "text": "Après une première vague durant l'enfance, une seconde vague de formation des synapses et d'élagage synaptique culmine à l'adolescence (entre 12 et 20 ans), tandis que la myélinisation se poursuit jusqu'entre 20 et 30 ans.",
                "explanation": "Exact : Vincent & Lledo (2012, p. 115, note 3 du CM2) détaillent cette seconde vague adolescente de remodelage synaptique et la poursuite de la myélinisation chez le jeune adulte."
            },
            {
                "letter": "C",
                "text": "Parmi les structures particulièrement concernées par ces remaniements secondaires figure le cortex préfrontal, qui assure les fonctions exécutives (anticipation, planification, inhibition) et la prise de conscience des émotions.",
                "explanation": "Exact : la note 3 du CM2 (p. 3) mentionne spécifiquement le striatum, la région épiphysaire (mélatonine) et le cortex préfrontal."
            },
            {
                "letter": "D",
                "text": "Cette lenteur néoténique constitue uniquement un handicap biologique qui ferme rapidement toute possibilité d'apprentissage culturel après l'âge de 3 ans.",
                "explanation": "Faux : au contraire, Vincent & Lledo (2012) montrent que ce cerveau néoténique rend l'humain durablement réceptif à l'inscription de l'expérience et de la socialisation dans ses circuits neuronaux pendant plusieurs décennies."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (p. 3, note 3) & Diaporama (diapos 10-11)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.1, p. 3)",
        "explanation": "La néoténie humaine (Bolk, 1926 ; Gould, 1970 ; Vincent & Lledo, 2012) conjugue conservation de caractères juvéniles et maturation cérébrale très étalée (90 % du volume adulte vers 9-10 ans, seconde vague synaptique à l'adolescence notamment dans le cortex préfrontal, plasticité tout au long de la vie), rendant indispensables la protection adulte, l'apprentissage prolongé et la socialisation."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "5",
        "theme": "Ch. 2 (2.2) [CM2] Ordre chronologique et caractéristiques des perceptions fœtales et néonatales",
        "question": "D'après le Tableau 4 et le diaporama du CM2 consacrés aux perceptions fœtales et néonatales, quelles propositions sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "Les systèmes sensoriels entrent en fonction in utero selon l'ordre chronologique suivant : sensibilité cutanée → sensibilité vestibulaire → goût → odorat → audition → vision.",
                "explanation": "Exact : cet ordre séquentiel exact des six modalités figure à la page 3 du texte et à la diapo 12 du CM2."
            },
            {
                "letter": "B",
                "text": "La sensibilité cutanée se met en place entre la 7e et la 20e semaine depuis le pourtour de la bouche vers le bas du corps (loi céphalo-caudale), et la sensibilité vestibulaire (équilibre, oreille interne) entre 7 et 14 semaines.",
                "explanation": "Exact : le toucher et le système vestibulaire (impliqué dans le développement postural, Wiener-Vacher 2013) sont les deux premières modalités fonctionnelles."
            },
            {
                "letter": "C",
                "text": "Le système visuel achève intégralement sa maturation avant la naissance, de sorte que le nouveau-né possède dès le premier jour une acuité visuelle identique à celle de l'adulte.",
                "explanation": "Faux : la vision est la modalité la plus tardive (ouverture des paupières vers 20 semaines, maturation dès 25 semaines) ; à la naissance la vision nette est limitée à 20-30 cm et l'acuité visuelle ne devient totalement comparable à celle de l'adulte que vers 4 à 5 ans."
            },
            {
                "letter": "D",
                "text": "Contrairement à ce que l'on a longtemps pensé, le nouveau-né ressent la douleur, réagit négativement au froid et est sensible aux caresses et à la chaleur.",
                "explanation": "Exact : le Tableau 4 du CM2 rappelle explicitement la sensibilité néonatale à la douleur et aux variations thermiques et tactiles."
            }
        ],
        "correct": ["A", "B", "D"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (pp. 3-5, Tableau 4) & Diaporama (diapos 12-19)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.2, pp. 3-5)",
        "explanation": "Tous les systèmes sensoriels débutent leur fonctionnement in utero selon la séquence : cutané (7-20 sem.) → vestibulaire (7-14 sem.) → goût (dès 3 mois) → odorat (24-28 sem.) → audition (~6 mois) → vision (maturation poursuivie bien après la naissance, vision à 20-30 cm au départ et acuité adulte vers 4-5 ans)."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "6",
        "theme": "Ch. 2 (2.2) [CM2] Gustation, olfaction fœtale et expérience de l'anis (Soussignan & Schaal, 2001)",
        "question": "Que démontrent les travaux sur la gustation et l'olfaction du fœtus et du nouveau-né présentés dans le CM2 (Chiva, 1985 ; Schaal, 1997 ; Soussignan & Schaal, 2001) ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "À la naissance, le « réflexe gusto-facial » correspond à des mimiques réflexes involontaires différenciées selon les quatre saveurs de base (salé, sucré, amer, acide), auxquelles s'ajoute l'umami (glutamate), avec une variabilité interindividuelle de sensibilité (Chiva, 1985).",
                "explanation": "Exact : le texte (p. 4, note 6) et la diapo 16 précisent l'existence de ce réflexe gusto-facial aux saveurs de base (et à l'umami) ainsi que des différences de seuil entre bébés."
            },
            {
                "letter": "B",
                "text": "Dans l'expérience de Soussignan et Schaal (2001), les nouveau-nés dont la mère a consommé des produits anisés durant les dix derniers jours de grossesse s'orientent préférentiellement vers l'odeur d'anis à 3 heures et à 4 jours de vie, alors que les nouveau-nés non exposés expriment davantage de mimiques de dégoût.",
                "explanation": "Exact : cette étude (note 7, p. 4 du CM2) prouve la continuité chimiosensorielle transnatale entre l'exposition aromatique fœtale et les préférences olfactives postnatales."
            },
            {
                "letter": "C",
                "text": "Dès l'âge de 6 jours, le nouveau-né reconnaît l'odeur de sa mère sur un tampon de gaze (ses mouvements de tête et de bras s'apaisent et sont moins étendus), et dès le 3e jour après l'accouchement, les mères reconnaissent l'odeur du maillot porté par leur bébé.",
                "explanation": "Exact : cette reconnaissance olfactive mutuelle précoce (notes 8 et 9, p. 4 du CM2) soutient les premières adaptations et l'attachement."
            },
            {
                "letter": "D",
                "text": "Les mimiques du réflexe gusto-facial néonatal sont dès le premier jour de vie des actes intentionnels délibérément simulés par le nouveau-né pour manipuler ses parents.",
                "explanation": "Faux : à la naissance, le réflexe gusto-facial est strictement involontaire ; c'est l'entourage qui l'interprète (« il aime / il n'aime pas »), et ce n'est que vers le milieu de la deuxième année que l'enfant accentue volontairement ses mimiques à des fins communicatives (CM2 Texte, pp. 8-9)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (pp. 4, 8-9) & Diaporama (diapos 16-17, 20)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.2 & 2.5.2)",
        "explanation": "Le CM2 illustre le « pont » sensoriel entre vie intra-utérine et postnatale par le goût (système fonctionnel dès 3 mois, réflexe gusto-facial involontaire interprété par l'adulte) et l'odorat (fonctionnel dès 24-28 semaines, préférence pour l'anis exposé in utero chez Soussignan & Schaal 2001, reconnaissance mutuelle mère-bébé dans la première semaine)."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "7",
        "theme": "Ch. 2 (2.2 & 2.3) [CM2] Audition intra-utérine et apprentissage prénatal de la parole (DeCasper & Spence, 1986)",
        "question": "Concernant la transmission des sons in utero et les expériences de succion non nutritive sur la mémoire auditive prénatale (DeCasper & Fifer, 1980 ; DeCasper & Carstens, 1981 ; DeCasper & Spence, 1986) détaillées dans le CM2, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Seuls les sons graves de fréquence inférieure à 1 000 Hz traversent intégralement tous les obstacles fœto-maternels, tandis que la voix maternelle bénéficie d'une double transmission (aérienne et osseuse) préservant bien ses caractéristiques rythmiques et mélodiques.",
                "explanation": "Exact : le Tableau 4 du CM2 (p. 5) précise ce filtrage fréquentiel (< 1 000 Hz) et l'avantage acoustique de la double conduction aérienne et interne/osseuse de la voix de la mère."
            },
            {
                "letter": "B",
                "text": "Avec moins de douze heures de contact ex utero, des nouveau-nés de 1 à 3 jours règlent déjà leur rythme de succion non nutritive (pauses longues vs pauses brèves) pour entendre la voix de leur mère plutôt que celle d'une autre femme (DeCasper & Fifer, 1980).",
                "explanation": "Exact : ce résultat atteste que la préférence pour la voix maternelle s'appuie sur l'expérience prénatale."
            },
            {
                "letter": "C",
                "text": "Dans l'étude de DeCasper et Spence (1986), les nouveau-nés ne préfèrent le passage de prose récité pendant les six dernières semaines de grossesse que s'il est lu par leur propre mère lors du test ; la préférence disparaît si le texte est lu par une autre femme.",
                "explanation": "Faux : le CM2 (p. 6 et diapo 21) souligne précisément le contraire ! Les nouveau-nés continuent de préférer le passage récité in utero MÊME lorsqu'il est lu au moment du test par une autre femme, prouvant que le fœtus a mémorisé des propriétés acoustiques générales du passage et pas uniquement le timbre vocal de sa mère."
            },
            {
                "letter": "D",
                "text": "Lorsque l'on présente de manière répétée le même stimulus sonore au fœtus, son rythme cardiaque, après s'être modifié, revient progressivement à son niveau initial, attestant d'un processus d'habituation prénatale.",
                "explanation": "Exact : le retour au rythme cardiaque de base lors de la répétition d'un son démontre l'intervention dès la vie fœtale de processus d'attention, de mémorisation et d'habituation."
            }
        ],
        "correct": ["A", "B", "D"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (pp. 5-6) & Diaporama (diapos 18, 20-21)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.2 & 2.3, pp. 5-6)",
        "explanation": "Les travaux de DeCasper & Fifer (1980), DeCasper & Carstens (1981) et DeCasper & Spence (1986) montrent le modelage prénatal des préférences auditives néonatales : le fœtus s'habitue aux sons répétés et mémorise non seulement la voix maternelle (transmise par voies aérienne et osseuse), mais aussi les régularités prosodiques générales d'une histoire ou d'une berceuse, reconnues même lorsqu'une autre locutrice les prononce."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "8",
        "theme": "Ch. 2 (2.4) [CM2] Évolution de la motricité fœtale au fil des trois trimestres",
        "question": "Comment s'organise et évolue la motricité fœtale au cours de la grossesse d'après le CM2 (Mélen, 1999) ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Les premiers mouvements de l'embryon sont observables à l'échographie dès la 7e semaine de grossesse, mais ne sont ressentis par la mère que vers le 4e mois.",
                "explanation": "Exact : il existe un décalage important entre l'apparition échographique précoce des mouvements (7e semaine) et leur perception maternelle (4e mois)."
            },
            {
                "letter": "B",
                "text": "En moyenne, la mère ne perçoit qu'environ 40 % des mouvements fœtaux observables à l'échographie, avec d'importantes variations interindividuelles.",
                "explanation": "Exact : ce chiffre moyen de 40 % (CM2 Texte, p. 7) illustre qu'une large part de l'activité motrice intra-utérine échappe au ressenti conscient maternel."
            },
            {
                "letter": "C",
                "text": "L'évolution suit trois étapes correspondant aux trois trimestres : activité quasi constante au 1er trimestre ; diminution de la quantité de mouvements mais gain en précision et coordination au 2e trimestre ; organisation cyclique au 3e trimestre (prépondérante vers minuit et plus faible le matin).",
                "explanation": "Exact : cette structuration progressive en trois trimestres est décrite à l'identique dans le texte (p. 7) et la diapo 23 du CM2."
            },
            {
                "letter": "D",
                "text": "Le fœtus demeure totalement immobile durant les deux premiers trimestres et ne commence à bouger qu'à partir de la 32e semaine.",
                "explanation": "Faux : Mélen (1999) répertorie déjà quinze types de mouvements différents entre la 7e et la 23e semaine (sursauts à 8 sem., ouverture de la bouche à 10 sem., mouvements oculaires à 16 sem.)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (p. 7) & Diaporama (diapo 23)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.4, p. 7)",
        "explanation": "Observables dès la 7e semaine à l'échographie (et perçus à hauteur d'environ 40 % par la mère à partir du 4e mois), les mouvements fœtaux passent d'une activité quasi continue au 1er trimestre à des mouvements moins fréquents mais mieux coordonnés au 2e trimestre, puis à une rythmicité cyclique maximale vers minuit au dernier trimestre."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "9",
        "theme": "Ch. 2 (2.5) [CM2] Tonus postural à la naissance et classification des réflexes néonataux",
        "question": "À propos de l'état postural et moteur du nouveau-né à terme décrit dans la section 2.5.1 du CM2, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Le nouveau-né à terme présente une hypertonie des membres en flexion (bras et jambes repliés, faiblement extensibles) associée à une hypotonie dorsale (dos recourbé, peu tonique).",
                "explanation": "Exact : ce contraste tonique (hypertonie périphérique en flexion / hypotonie axiale dorsale) caractérise la posture néonatale à terme."
            },
            {
                "letter": "B",
                "text": "Le cours distingue les « réflexes d'adaptation » qui aident à la survie (points cardinaux, succion, agrippement) et les réflexes reflétant un état inachevé de maturation cérébrale (Moro, Babinski, redressement et marche automatique).",
                "explanation": "Exact : cette classification bipartite figure explicitement dans le texte (pp. 7-8) et les diapos 26-27 du CM2."
            },
            {
                "letter": "C",
                "text": "La persistance des réflexes archaïques (tels que Moro, Babinski ou la marche automatique) au-delà de 6 mois peut constituer un indice de problèmes neurologiques.",
                "explanation": "Exact : appelés « archaïques » parce qu'ils sont voués à disparaître au cours du premier semestre, leur maintien au-delà de 6 mois est un signe d'alerte neurologique."
            },
            {
                "letter": "D",
                "text": "Le réflexe rotulien et le réflexe palpébral (clignement des yeux face à un souffle d'air) disparaissent définitivement dès l'âge de 3 mois.",
                "explanation": "Faux : le CM2 souligne au contraire (p. 7-8 et diapo 26) que certains réflexes comme le réflexe rotulien et le réflexe palpébral persistent tout au long de la vie."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (pp. 7-8) & Diaporama (diapos 25-27)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.5.1, pp. 7-8)",
        "explanation": "À la naissance, la motricité repose sur une posture asymétrique en tonus (hypertonie des membres en flexion, hypotonie dorsale) et sur des réflexes involontaires évalués par le pédiatre : réflexes d'adaptation (points cardinaux, succion, agrippement) et réflexes liés à l'immaturité cérébrale (Moro, Babinski, marche automatique, devant disparaître avant 6 mois), à ne pas confondre avec les réflexes permanents (rotulien, palpébral)."
    },
    {
        "document": DOC_CM2,
        "source": "PY00301T_2026-27_CM2_Texte.pdf (+ diaporama_CM2_2026-27.pdf)",
        "q_num": "10",
        "theme": "Ch. 2 (2.5) [CM2] Les trois explications de la disparition des réflexes (contrôle cortical, Zelazo, Thelen & Fisher)",
        "question": "Le CM2 présente trois explications théoriques concurrentes pour rendre compte de la disparition du réflexe de marche automatique au cours des premiers mois de vie. Quelles propositions les restituent correctement ?",
        "options": [
            {
                "letter": "A",
                "text": "Selon l'explication neuro-maturationniste la plus ancienne, les réflexes gérés par les structures sous-corticales ne s'effacent pas vraiment mais sont inhibés par la maturation du contrôle cortical (ce qui explique leur réapparition possible en cas de lésion ou dégénérescence du SNC).",
                "explanation": "Exact : c'est la première explication présentée p. 8 du CM2 (inhibition sous-corticale par le cortex en développement)."
            },
            {
                "letter": "B",
                "text": "Selon Zelazo (1983), les réflexes disparaîtraient faute de sollicitations par l'environnement : un entraînement quotidien du réflexe de marche permettrait d'intégrer ces mouvements élémentaires au contrôle cortical et d'avancer l'âge de la marche volontaire.",
                "explanation": "Exact : pour Zelazo (1983), les réflexes constituent des briques de base qui s'intègrent aux conduites volontaires lorsqu'ils sont exercés."
            },
            {
                "letter": "C",
                "text": "Selon Thelen et Fisher (1982), la disparition de la marche automatique s'explique par des contraintes périphériques biomécaniques : l'augmentation rapide de la masse graisseuse des cuisses entre 2 et 4 mois dépasse la force musculaire du bébé face à la gravité.",
                "explanation": "Exact : Thelen et al. (1982) l'ont prouvé par deux expériences ingénieuses : immergés dans l'eau, des bébés qui ne « marchaient plus » retrouvent le réflexe, tandis que des bébés « marcheurs » lestés de petits poids aux jambes le perdent."
            },
            {
                "letter": "D",
                "text": "Thelen et Fisher (1982) ont démontré qu'un bébé de 3 mois plongé jusqu'à la taille dans l'eau reste incapable d'effectuer le moindre mouvement de marche en raison d'une destruction irréversible de ses neurones moteurs.",
                "explanation": "Faux : c'est exactement l'inverse : la poussée d'Archimède dans l'eau allège le poids des jambes et fait immédiatement réapparaître le mouvement de marche automatique !"
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM2 Texte (p. 8) & Diaporama (diapo 28)",
        "correction_source_detail": "PY00301T_2026-27_CM2_Texte.pdf (§ 2.5.1, p. 8)",
        "explanation": "Le CM2 met en perspective trois modèles explicatifs de la disparition des réflexes archaïques : 1) l'inhibition centrale par maturation corticale, 2) le défaut d'exercice/sollicitation empêchant leur intégration corticale (Zelazo, 1983), et 3) les contraintes biomécaniques périphériques liées au rapport masse graisseuse / force musculaire face à la gravité (Thelen & Fisher, 1982)."
    },

    # =========================================================================
    # CM 3 (10 QCM) — 0-3 ans : Interactions précoces, Attachement & Perception
    # =========================================================================
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "1",
        "theme": "Ch. 3 (3.1) [CM3] Évolution des représentations du bébé et « spirale interactionnelle »",
        "question": "Comment les représentations scientifiques du nourrisson et de son rôle dans les échanges sociaux ont-elles évolué selon l'introduction du CM3 (Brazelton & Cramer, 1990 ; Stern, 1989 ; Wallon ; Bowlby) ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Après la vision ancienne d'un bébé passif (« tabula rasa »), les années 1970 ont mis en lumière ses « compétences précoces », puis les années 1990 ses « interactions précoces » en le reconnaissant comme un véritable partenaire actif.",
                "explanation": "Exact : la diapo 5 du CM3 retrace cette évolution historique en trois temps (tabula rasa → compétences précoces des années 1970 → interactions précoces des années 1990)."
            },
            {
                "letter": "B",
                "text": "Les recherches contemporaines soulignent que les bébés sont le plus souvent les initiateurs des interactions avec l'adulte, instaurant des processus bidirectionnels qualifiés de « spirale interactionnelle ».",
                "explanation": "Exact : le nourrisson n'est pas seulement réactif, il initie fréquemment l'échange, créant une spirale interactionnelle réciproque (bébé  entourage social)."
            },
            {
                "letter": "C",
                "text": "Ces découvertes font écho à deux perspectives théoriques plus anciennes rappelées dans le cours : le bébé « génétiquement social » d'Henri Wallon (1946) et le « besoin primaire d'autrui » de John Bowlby (1968).",
                "explanation": "Exact : la diapo 6 du CM3 relie explicitement les travaux sur les interactions précoces à Wallon (1946) et Bowlby (1968)."
            },
            {
                "letter": "D",
                "text": "Les études actuelles confirment que l'interaction précoce est strictement unidirectionnelle, l'adulte étant toujours le seul initiateur jusqu'à l'âge de 18 mois.",
                "explanation": "Faux : le CM3 insiste au contraire sur la bidirectionnalité précoce et sur le rôle fréquent d'initiateur joué par le bébé dès les premières semaines."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 4-6) & CM3-CM4 Texte (§ 3.1.1)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 4-6)",
        "explanation": "Le CM3 montre comment la psychologie du développement est passée du bébé « table rase » au bébé compétent (années 1970), puis au bébé partenaire et souvent initiateur d'une « spirale interactionnelle » bidirectionnelle (années 1990, Brazelton, Stern), prolongeant les intuitions de Wallon (être génétiquement social) et de Bowlby (besoin primaire d'autrui)."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "2",
        "theme": "Ch. 3 (3.1) [CM3] Imitation néonatale (Meltzoff & Moore, 1977) et attrait visuel (Fantz, Lécuyer)",
        "question": "Parmi les « dispositifs » orientant précocement le nourrisson vers autrui, que montrent les travaux de Meltzoff et Moore (1977) ainsi que la réinterprétation par Lécuyer (2010) des travaux de Fantz (1961) présentés dans le CM3 ?",
        "options": [
            {
                "letter": "A",
                "text": "Meltzoff et Moore (1977) ont mis en évidence une capacité d'imitation néonatale d'expressions faciales chez des nouveau-nés âgés de seulement 19 heures, ainsi qu'entre 12 et 20 jours (protrusion de la langue, ouverture de la bouche, protrusion des lèvres).",
                "explanation": "Exact : ces observations célèbres (diapos 8 à 11 du CM3) contredisent l'idée piagétienne selon laquelle l'imitation faciale n'apparaîtrait que vers 8-12 mois."
            },
            {
                "letter": "B",
                "text": "Robert Fantz (1961) a constaté que les bébés fixent plus longtemps un stimulus ressemblant à un visage humain que d'autres cibles visuelles.",
                "explanation": "Exact : l'expérience princeps de Fantz (1961) montre une durée de regard supérieure pour les configurations de type visage."
            },
            {
                "letter": "C",
                "text": "En résumant les déterminants généraux de l'attention visuelle du nourrisson, Roger Lécuyer (2010) souligne que le bébé regarde davantage ce qui est structuré (plutôt que non structuré), ce qui est nouveau et ce qui est étrange.",
                "explanation": "Exact : la diapo 13 du CM3 synthétise ainsi la lecture de Lécuyer (2010) sur les facteurs perceptifs et cognitifs guidant l'exploration visuelle du bébé."
            },
            {
                "letter": "D",
                "text": "Meltzoff et Moore (1977) ont conclu qu'aucun bébé humain ne peut imiter la protrusion de la langue avant d'avoir appris à se reconnaître dans un miroir vers 18-24 mois.",
                "explanation": "Faux : l'imitation néonatale observée dès 19 heures de vie repose sur un couplage intermodal proprioceptif-visuel précoce, bien avant toute reconnaissance spéculaire."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 7-13)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 7-13)",
        "explanation": "Le nourrisson dispose dès la naissance de dispositifs favorisant la rencontre sociale : imitation néonatale précoce (Meltzoff & Moore, 1977, dès 19 h et à 2-3 semaines), préférence pour la voix et l'odeur maternelles, et attrait visuel pour les configurations structurées, nouvelles ou étranges incluant les visages (Fantz, 1961 ; Lécuyer, 2010)."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "3",
        "theme": "Ch. 3 (3.1) [CM3] Les six états de vigilance (Brazelton, 1983), tempérament et rythmes (Marcelli, 1992)",
        "question": "Concernant la régulation des six états de vigilance du nouveau-né (Brazelton, 1983), le tempérament (Thomas & Chess) et l'acquisition des rythmes (Marcelli, 1992) exposés dans le CM3, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Dans la gradation des 6 états de Brazelton (1983), les états 1 et 2 correspondent au sommeil (repli sur soi), l'état 3 à la somnolence (lieu de passage variable), et les états 4, 5 et 6 à l'éveil (4 : attention pour l'extérieur ; 5 : excitation/tension ; 6 : détresse), où se manifeste la recherche d'interaction.",
                "explanation": "Exact : les diapos 14 et 15 du CM3 détaillent exactement cette correspondance entre les 6 états de vigilance, le vécu affectif et la disposition à l'interaction."
            },
            {
                "letter": "B",
                "text": "Dès la naissance existe une forte variabilité interindividuelle dans le style de réaction à l'environnement et le rythme biologique, ce qui renvoie à la notion interactionniste de « tempérament » (Thomas & Chess).",
                "explanation": "Exact : « Le nouveau-né est une personne » (Brazelton, 1983) dotée dès le départ d'un tempérament singulier interagissant avec son milieu."
            },
            {
                "letter": "C",
                "text": "Marcelli (1992) distingue les « macrorythmes » (cycles du sommeil, de l'alimentation et de l'éveil) et les « microrythmes » (attentes réciproques de comportements contingents entre le bébé et l'adulte au cours de l'échange, reliées aux « formats d'interaction » de Bruner).",
                "explanation": "Exact : la diapo 17 du CM3 oppose clairement macrorythmes biologiques quotidiens et microrythmes interactionnels fins."
            },
            {
                "letter": "D",
                "text": "Selon Brazelton (1983), c'est uniquement pendant les états 1 et 2 de sommeil profond que le nouveau-né recherche activement l'interaction sociale avec sa mère.",
                "explanation": "Faux : les états 1 et 2 correspondent au repli protecteur du sommeil ; la disposition à rechercher l'interaction (ou l'apaisement auprès d'autrui) relève des états d'éveil 4, 5 et 6."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 14-17) & CM3-CM4 Texte (§ 3.1.1-3.1.2)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 14-17)",
        "explanation": "Pour Brazelton (1983), le contrôle des 6 états de vigilance (1-2 sommeil, 3 somnolence, 4 attention calme, 5 excitation, 6 détresse) constitue une première communication archaïque marquée par le tempérament propre de chaque bébé (Thomas & Chess) et par la co-construction de macrorythmes et de microrythmes interactifs (Marcelli, 1992 ; Bruner, 1984)."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "4",
        "theme": "Ch. 3 (3.1) [CM3] Intersubjectivité précoce : paradigmes du « Still-Face » (Tronick) et de la « Double vidéo » (Murray & Trevarthen)",
        "question": "Qu'ont mis en évidence le paradigme du « Still-Face » (visage impassible, Tronick et al., 1978) et celui de la « Double vidéo » (Murray & Trevarthen, 1985) présentés dans le CM3 à propos de l'intersubjectivité primaire (Trevarthen, 1979) ?",
        "options": [
            {
                "letter": "A",
                "text": "Dès 2 mois, lors d'un échange en face-à-face, le nourrisson s'attend à une réciprocité expressive et synchronisée de la part de son partenaire (« intersubjectivité primaire »).",
                "explanation": "Exact : Trevarthen (1979) nomme intersubjectivité primaire cette capacité précoce de partage émotionnel dyadique direct avant l'intégration d'objets tiers (intersubjectivité secondaire vers 9 mois)."
            },
            {
                "letter": "B",
                "text": "Lorsque la mère fige soudainement son visage (Still-Face) ou lorsque l'on diffuse au bébé un enregistrement vidéo différé et donc désynchronisé de sa mère (Double vidéo), le nourrisson détecte la rupture de contingence, tente de rétablir le contact puis manifeste désorganisation, évitement du regard et détresse.",
                "explanation": "Exact : le fait que le bébé sourie devant sa mère en direct mais se trouble devant la même séquence joyeuse rediffusée en différé prouve qu'il réagit à la contingence temporelle fine de l'échange."
            },
            {
                "letter": "C",
                "text": "Dans le CM3, le dispositif du visage impassible de Tronick (1978) est également mobilisé pour réfléchir aux effets potentiels du port du masque sanitaire (crise COVID-19) sur la lecture des expressions faciales et la synchronie communicative.",
                "explanation": "Exact : la diapo 32 du CM3 relie explicitement ces interrogations contemporaines au paradigme du Still-Face de Tronick et aux synthèses récentes (Gentaz, 2023)."
            },
            {
                "letter": "D",
                "text": "Ces deux paradigmes ont prouvé que le bébé de moins de 6 mois est totalement indifférent au caractère synchrone ou différé des réponses maternelles tant qu'il entend une voix familière.",
                "explanation": "Faux : dans la Double vidéo de Murray & Trevarthen (1985), la voix et le visage maternels sont pourtant tout aussi chaleureux en différé qu'en direct, mais l'absence de synchronie contingente suffit à perturber le bébé."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 18-20, 32)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 18-20 & 32)",
        "explanation": "Les paradigmes du Still-Face (Tronick, 1978) et de la Double vidéo (Murray & Trevarthen, 1985) démontrent l'existence dès 2 mois d'une intersubjectivité primaire (Trevarthen, 1979) : le nourrisson est finement sensible aux expressions faciales et à la synchronie contingente des réponses de son partenaire."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "5",
        "theme": "Ch. 3 (3.5) [CM3] Genèse, composantes et phases de l'attachement selon John Bowlby (1969)",
        "question": "Concernant les origines et l'architecture de la théorie de l'attachement de John Bowlby (1969) exposées dans le CM3 (Lorenz, Harlow, Spitz), cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Inspiré par l'éthologie — l'empreinte chez Konrad Lorenz (1935) et les expériences d'Harry Harlow (1958) montrant que le jeune singe rhésus préfère le substitut en fourrure douce au substitut en fil de fer porteur du biberon — ainsi que par les observations de René Spitz sur l'hospitalisme, Bowlby rompt avec la thèse psychanalytique de l'étayage alimentaire.",
                "explanation": "Exact : pour Bowlby, l'attachement est un besoin primaire biologique de contact physique et de proximité, et non un besoin secondaire dérivé du nourrissage."
            },
            {
                "letter": "B",
                "text": "Bowlby distingue la source de l'attachement, l'attachement proprement dit et cinq comportements d'attachement favorisant la proximité : la succion, l'agrippement, les cris, le sourire et la poursuite de l'objet.",
                "explanation": "Exact : ces cinq comportements d'attachement précis sont listés à la diapo 26 du CM3."
            },
            {
                "letter": "C",
                "text": "La construction du lien traverse trois phases : 1) réceptivité aux stimulations de tout partenaire humain, 2) réactions plus rapides envers les figures privilégiées, puis 3) vers 6-7 mois, constitution de l'objet d'attachement où les personnes ne sont plus interchangeables.",
                "explanation": "Exact : la diapo 25 du CM3 situe vers 6/7 mois l'étape décisive où la figure d'attachement n'est plus interchangeable."
            },
            {
                "letter": "D",
                "text": "L'attachement remplit une double fonction de protection et de socialisation, et s'intériorise sous la forme de Modèles Internes Opérants (Internal Working Models).",
                "explanation": "Exact : la diapo 27 du CM3 met en avant ces deux fonctions majeures (protection et socialisation) et le concept de Modèle Interne Opérant (MIO)."
            }
        ],
        "correct": ["A", "B", "C", "D"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 21-27) & CM3-CM4 Texte (§ 3.3.5)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 21-27)",
        "explanation": "Articulant éthologie (Lorenz, Harlow) et clinique des carences précoces (Spitz), Bowlby (1969) définit l'attachement comme un besoin primaire de contact assurant protection et socialisation. Il distingue les cinq comportements d'attachement (succion, agrippement, cris, sourire, poursuite), décrit sa construction en trois phases jusqu'à la non-interchangeabilité vers 6-7 mois, et montre son intériorisation en Modèles Internes Opérants."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "6",
        "theme": "Ch. 3 (3.5) [CM3] La « Situation Étrange » (Ainsworth, 1978) et l'éthique de la recherche (règle des 3R / 4R)",
        "question": "À propos du protocole de la « Situation Étrange » (Ainsworth et al., 1978) et des réflexions éthiques développées dans le CM3 (Schneider et al., 2000 ; Deiss et al., 2025), cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "La Situation Étrange valide empiriquement le modèle de Bowlby à travers une séquence d'épisodes de séparations et de retrouvailles impliquant l'enfant, sa figure d'attachement et une personne étrangère.",
                "explanation": "Exact : la diapo 30 du CM3 détaille l'enchaînement des épisodes (entrées de l'étranger, départs et retours de la figure d'attachement, épisode où l'enfant reste seul)."
            },
            {
                "letter": "B",
                "text": "Ainsworth identifie trois grands patterns d'attachement — Type A (anxieux-évitant), Type B (sécure) et Type C (anxieux-résistant ou ambivalent) — auxquels Mary Main a ajouté un quatrième type : le Type D (désorganisé-déorienté).",
                "explanation": "Exact : cette typologie complète (A, B, C chez Ainsworth + D ajouté par Main) figure à la diapo 31 du CM3."
            },
            {
                "letter": "C",
                "text": "Sur le plan éthique, le CM3 interroge d'une part l'induction expérimentale de détresse chez le jeune enfant dans la Situation Étrange, et d'autre part la souffrance animale dans les expériences d'isolement de Harlow, à l'origine d'un encadrement strict (règle des 3R complétée par un « 4e R » : Réhabilitation / Retraite, Deiss et al., 2025).",
                "explanation": "Exact : les diapos 32 et 33 du CM3 mettent en regard ces deux enjeux éthiques majeurs et l'évolution réglementaire européenne et française (CNEA 1987, directive 2010, 3R et 4e R)."
            },
            {
                "letter": "D",
                "text": "Dans la typologie d'Ainsworth, le Type A correspond à l'attachement sécure et le Type B à l'attachement désorganisé.",
                "explanation": "Faux : le Type B désigne l'attachement sécure, le Type A l'attachement anxieux-évitant, le Type C l'anxieux-résistant/ambivalent et le Type D le désorganisé-déorienté."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 28-33)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 28-33)",
        "explanation": "Le CM3 présente la Situation Étrange de Mary Ainsworth (1978) et ses patterns A (évitant), B (sécure), C (ambivalent/résistant) + D (désorganisé, Main), tout en sensibilisant au questionnement éthique contemporain sur la détresse induite chez l'enfant et sur la protection des animaux utilisés à des fins scientifiques (3R et 4e R)."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "7",
        "theme": "Ch. 3 (3.2) [CM3] Paradigmes expérimentaux d'étude du nourrisson (temps de fixation relatif vs non relatif)",
        "question": "Depuis les années 1970, quelles distinctions méthodologiques le CM3 établit-il entre les principaux paradigmes d'étude des compétences du nourrisson (Vauclair, 2004) ?",
        "options": [
            {
                "letter": "A",
                "text": "La technique dite de « préférence visuelle » correspond à une mesure du temps de fixation relatif entre deux stimuli présentés simultanément.",
                "explanation": "Exact : on compare la part relative du temps passé à regarder chacune des deux cibles côte à côte."
            },
            {
                "letter": "B",
                "text": "Attention : si un bébé de 4 mois regarde aussi longtemps une peluche familière qu'une peluche nouvelle dans un test de préférence visuelle, on ne peut pas conclure qu'il est incapable de les distinguer (il peut les discriminer sans préférer l'une à l'autre).",
                "explanation": "Exact : l'absence de préférence significative est méthodologiquement ambiguë et ne prouve jamais une incapacité de discrimination."
            },
            {
                "letter": "C",
                "text": "La technique du temps de fixation non relatif, historiquement appelée « réaction à la nouveauté », mesure en réalité surtout une réaction à la surprise face à des éléments inattendus (paradigme de transgression des attentes).",
                "explanation": "Exact : la diapo 35 du CM3 souligne explicitement cette précision : « réaction à la nouveauté -> il s'agit plutôt d'une réaction à la surprise ! (aux éléments inattendus) »."
            },
            {
                "letter": "D",
                "text": "Dans le paradigme d'habituation/déshabituation, une baisse progressive du temps de regard lors de la répétition d'un stimulus indique que le bébé a oublié le stimulus à chaque essai.",
                "explanation": "Faux : au contraire, le déclin du temps de fixation (habituation) prouve que le bébé a mémorisé le stimulus familier, et le rebond d'attention face à un nouveau stimulus (déshabituation) atteste qu'il discrimine les deux."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapo 35) & CM3-CM4 Texte (§ 3.2)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapo 35) & CM3_CM4_Texte.pdf (pp. 3-5)",
        "explanation": "Le CM3 distingue la préférence visuelle (temps de fixation relatif entre deux cibles, dont un score 50/50 ne permet pas de conclure à une non-discrimination), le temps de fixation non relatif (réaction à la surprise / événement inattendu), l'habituation/déshabituation et le conditionnement opérant (ex. succion non nutritive)."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "8",
        "theme": "Ch. 3 (3.3) [CM3] Théories de la perception (empirisme vs Gibson) et développement de l'acuité visuelle",
        "question": "Concernant les conceptions théoriques de la perception (Locke, James vs J.J. & E. Gibson) et le développement de la vision du nourrisson présentés dans le CM3, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Dans la lignée des philosophes empiristes (Locke, Hume, Berkeley), William James (1890) supposait que le nouveau-né percevait le monde comme « un grand mélange confus et coloré », alors que J.J. et E. Gibson soutiennent que les capacités perceptives essentielles à la survie sont biologiquement préparées et étroitement couplées à l'action dès le début de la vie.",
                "explanation": "Exact : les diapos 37 et 38 du CM3 montrent que les données empiriques actuelles donnent raison à la conception écologique des Gibson (connexion précoce perception-action)."
            },
            {
                "letter": "B",
                "text": "Mesurée à une distance de référence de 5 mètres, l'acuité visuelle du nourrisson passe d'environ 5/150 à la naissance à 5/100 à 2 mois, 5/50 à 4 mois et 5/20 à 8 mois (soit un peu plus de 2/10e).",
                "explanation": "Exact : ces valeurs précises (5/150 → 5/100 → 5/50 → 5/20 à 8 mois) figurent à la diapo 39 du CM3."
            },
            {
                "letter": "C",
                "text": "Pour dépister précocement une déficience visuelle chez le bébé, la technique des cartes d'acuité (Dobson, 1983 ; Teller et al., 1986) exploite la préférence spontanée du nourrisson pour une alternance de rayures noires et blanches par rapport à une surface grise uniforme.",
                "explanation": "Exact : en réduisant progressivement l'espacement inter-rayures jusqu'à disparition de la préférence, on détermine le seuil d'acuité et on permet une prise en charge précoce."
            },
            {
                "letter": "D",
                "text": "Selon Pascalis et al. (1995), il faut attendre l'âge de 4 mois révolus pour qu'un nourrisson puisse différencier visuellement le visage de sa mère de celui d'une femme étrangère.",
                "explanation": "Faux : Pascalis et al. (1995, diapo 40 du CM3) ont démontré à l'aide d'un test de préférence visuelle que des nouveau-nés âgés de 78 heures seulement (environ 3 jours) différencient déjà le visage de leur mère de celui d'une étrangère !"
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 37-40) & CM3-CM4 Texte (§ 3.3.1.1-3.3.1.2)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 37-40)",
        "explanation": "Les travaux contemporains confirment l'approche écologique des Gibson contre l'empirisme de James : bien que l'acuité visuelle progresse graduellement (de 5/150 à la naissance à 5/20 à 8 mois, évaluable via les cartes à rayures de Teller), le nouveau-né est attiré dès les premiers jours par le mouvement et reconnaît le visage maternel dès 78 heures (Pascalis et al., 1995)."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "9",
        "theme": "Ch. 3 (3.3) [CM3] Perception de la profondeur et expérience locomotrice : la « falaise visuelle » (Gibson & Walk ; Campos)",
        "question": "Dans les études sur la perception de la profondeur utilisant le dispositif de la « falaise visuelle » (Visual Cliff de Gibson & Walk, 1960 ; Campos et al., 1992) présentées dans le CM3, qu'observe-t-on chez les bébés de 7 mois ?",
        "options": [
            {
                "letter": "A",
                "text": "Les bébés de 7 mois qui ont déjà l'expérience de ramper refusent de franchir la plaque de verre surplombant le vide apparent malgré l'appel de leur mère, et leur rythme cardiaque s'accélère (signe de peur) lorsqu'on les place au-dessus du côté profond.",
                "explanation": "Exact : chez les bébés locomoteurs, l'accélération cardiaque et l'évitement attestent de la peur du vide."
            },
            {
                "letter": "B",
                "text": "À l'inverse, des bébés du même âge (7 mois) qui ne savent pas encore ramper ne manifestent pas ces signes cardiaques de peur face au côté profond (Campos et al., 1992).",
                "explanation": "Exact : cette comparaison à âge constant démontre que ce n'est pas la seule maturation chronologique qui déclenche la peur de la hauteur."
            },
            {
                "letter": "C",
                "text": "Ces résultats démontrent l'importance déterminante de l'expérience de locomotion auto-induite (se déplacer par soi-même) dans le couplage entre perception spatiale et régulation émotionnelle/motrice.",
                "explanation": "Exact : la diapo 41 du CM3 généralise même ce principe à l'adulte (on mémorise mieux un itinéraire lorsqu'on conduit soi-même que lorsqu'on est passager)."
            },
            {
                "letter": "D",
                "text": "Ces études prouvent que la peur du vide est un réflexe purement inné présent à l'identique chez 100 % des nouveau-nés dès la première heure de vie, indépendamment de toute expérience motrice.",
                "explanation": "Faux : l'étude de Campos et al. (1992) prouve précisément que la peur du vide sur la falaise visuelle dépend de l'expérience locomotrice acquise en rampant."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 41-42) & CM3-CM4 Texte (§ 3.3.1.2)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 41-42)",
        "explanation": "En comparant sur la falaise visuelle (Gibson & Walk, 1960) des bébés de même âge sachant ou non ramper, Campos et al. (1992) ont démontré que la peur du vide (accélération du rythme cardiaque et refus d'avancer) émerge grâce à l'expérience de la locomotion induite par soi-même, illustrant l'unité fonctionnelle perception-action."
    },
    {
        "document": DOC_CM3,
        "source": "PY00301T_diaporama_CM3_2026_27_b.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "10",
        "theme": "Ch. 3 (3.3) [CM3] Spécialisation phonologique (Eimas ; Werker & Desjardins) et transferts intermodaux",
        "question": "Concernant la perception auditive de la parole et la perception inter-sensorielle (transferts intermodaux) étudiées à la fin du CM3, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "À l'âge de 2 mois, les nourrissons discriminent des sons phonétiques très proches tels que [ba] et [pa], [ma] et [na], ou [s] et [z] (Eimas et al., 1971).",
                "explanation": "Exact : la diapo 43 du CM3 cite ces trois paires de contrastes phonémiques discriminés dès 2 mois."
            },
            {
                "letter": "B",
                "text": "Ces prédispositions universelles ne persistent pas : le début de la perte de la capacité à discriminer les contrastes absents de la langue maternelle coïncide avec le moment où l'enfant produit ses premiers sons langagiers spécifiques vers 10 mois (Werker & Desjardins, 1999).",
                "explanation": "Exact : l' accordage perceptif sur la langue maternelle s'opère vers 10 mois en lien avec l'entrée dans la production langagière."
            },
            {
                "letter": "C",
                "text": "Les recherches récentes confirment l'hypothèse formulée par Piaget (1936) selon laquelle la vision, l'audition et le toucher se développent d'abord de façon totalement cloisonnée et indépendante sans aucune coordination avant l'âge de 12 mois.",
                "explanation": "Faux : la diapo 45 du CM3 qualifie la thèse piagétienne de 1936 d'« hypothèse ancienne » infirmée par les travaux récents, lesquels démontrent que la vision et l'audition sont intégrées dès la naissance et qu'existent très tôt des transferts intermodaux entre vision et toucher."
            },
            {
                "letter": "D",
                "text": "Sur le plan gustatif, outre les quatre saveurs classiques (sucré, salé, acide, amer — avec préférence innée pour le sucré), le CM3 mentionne une 5e saveur, l'« umami », liée au glutamate issu des protéines végétales et animales.",
                "explanation": "Exact : la diapo 44 du CM3 rappelle cette 5e saveur fondamentale (« umami » / glutamate)."
            }
        ],
        "correct": ["A", "B", "D"],
        "correction_source_type": "syllabus",
        "correction_source": "CM3 Diaporama (diapos 43-45) & CM3-CM4 Texte (§ 3.3.1.3-3.3.1.5)",
        "correction_source_detail": "PY00301T_diaporama_CM3_2026_27_b.pdf (diapos 43-45)",
        "explanation": "La fin du CM3 met en lumière à la fois le rétrécissement perceptif phonologique vers 10 mois (passage d'une discrimination universelle à 2 mois chez Eimas et al., 1971 à une spécialisation sur la langue maternelle chez Werker & Desjardins, 1999) et l'existence précoce de coordinations inter-sensorielles (intégration vision-audition dès la naissance et transferts toucher-vision, à rebours de l'hypothèse de Piaget, 1936)."
    },

    # =========================================================================
    # CM 4 (10 QCM) — 0-3 ans : Motricité, Piaget, Wallon, Sémiotique & Langage
    # =========================================================================
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "1",
        "theme": "Ch. 3 (3.3) [CM4] Lois de maturation motrice (céphalo-caudale, proximo-distale) et dialogue tonique (Ajuriaguerra)",
        "question": "Concernant les lois générales du développement moteur et la fonction tonico-posturale décrites au début du CM4 (Gesell ; Ajuriaguerra ; Wallon), cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "La loi céphalo-caudale indique que le contrôle volontaire progresse de la tête vers les pieds (maintien de la tête vers 2-3 mois → station assise vers 6-8 mois → station debout et marche vers 12-15 mois).",
                "explanation": "Exact : la maturation neuromotrice descend le long de l'axe corporel, du pôle céphalique vers les membres inférieurs."
            },
            {
                "letter": "B",
                "text": "La loi proximo-distale signifie que la maîtrise motrice progresse de l'axe central du corps (épaules, bras) vers les extrémités périphériques (poignet, doigts et pince fine).",
                "explanation": "Exact : le bébé contrôle les mouvements globaux de l'épaule et du bras bien avant la motricité fine des doigts."
            },
            {
                "letter": "C",
                "text": "Julian de Ajuriaguerra désigne par « dialogue tonique » l'échange corporel précoce par lequel les variations de tension et de détente musculaires (hypertonie d'appel, hypotonie de satisfaction) constituent un langage affectif entre le bébé porté et l'adulte porteur.",
                "explanation": "Exact : inspiré de Wallon (fonction tonico-émotionnelle), le dialogue tonique d'Ajuriaguerra souligne que le tonus est d'emblée au service de la relation à autrui."
            },
            {
                "letter": "D",
                "text": "Selon la loi proximo-distale, le nourrisson maîtrise la pince fine pouce-index dès la naissance, bien avant de pouvoir bouger ses épaules ou son tronc.",
                "explanation": "Faux : c'est l'inverse : la maîtrise va du centre (tronc, épaules) vers la périphérie (main, doigts), la pince fine supérieure n'apparaissant que vers 9-12 mois."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 3-6) & CM3-CM4 Texte (§ 3.3.2)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 3-6) & CM3_CM4_Texte.pdf (§ 3.3.2)",
        "explanation": "Le développement postural et moteur entre 0 et 3 ans obéit à deux lois de maturation complémentaires — céphalo-caudale (tête → tronc → membres inférieurs) et proximo-distale (axe corporel → extrémités digitales) — tout en s'inscrivant dans le « dialogue tonique » affectif avec le porteur (Wallon ; Ajuriaguerra)."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "2",
        "theme": "Ch. 3 (3.3) [CM4] Étapes de la préhension volontaire et de la locomotion (0-2 ans)",
        "question": "Comment s'organisent les grandes étapes du développement de la préhension et de la locomotion au cours des deux premières années selon le CM4 ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Après une pré-atteinte précoce balistique, la préhension volontaire vers 4-5 mois est d'abord cubito-palmaire, puis radio-palmaire vers 7-8 mois, avant d'aboutir vers 9-12 mois à la pince digitale fine (pouce-index) et au relâchement volontaire précis.",
                "explanation": "Exact : le cours décrit cette progression proximo-distale et radio-cubitale en trois temps jusqu'à l'opposition pouce-index et au lâcher volontaire maîtrisé."
            },
            {
                "letter": "B",
                "text": "Le développement locomoteur enchaîne typiquement quatre grandes étapes : reptation (ramper sur le ventre), quadrupédie (marche à quatre pattes), redressement en station debout avec appui, puis marche bipède autonome en moyenne entre 12 et 15 mois.",
                "explanation": "Exact : le CM4 rappelle toutefois l'existence d'une forte variabilité interindividuelle et interculturelle normale (certains enfants passent directement à la marche sans faire de quatre pattes)."
            },
            {
                "letter": "C",
                "text": "L'accès à la marche bipède libère définitivement les mains de leur fonction de soutien locomoteur, démultipliant les possibilités d'exploration, de transport d'objets et d'ostension (« montrer/donner » à autrui).",
                "explanation": "Exact : marcher transforme radicalement le rapport à l'espace physique et aux échanges triadiques avec l'entourage."
            },
            {
                "letter": "D",
                "text": "Tout enfant qui ne marche pas encore seul à l'âge exact de 11 mois présente nécessairement un retard pathologique grave du système nerveux central.",
                "explanation": "Faux : la fenêtre normale d'acquisition de la marche autonome s'étend largement (environ de 9-10 mois jusqu'à 16-18 mois selon les rythmes individuels et les pratiques culturelles de maternage)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 6-9) & CM3-CM4 Texte (§ 3.3.2.2-3.3.2.3)",
        "correction_source_detail": "PY00301T_2026-27_CM3_CM4_Texte.pdf (§ 3.3.2.2 & 3.3.2.3)",
        "explanation": "Le CM4 retrace l'affinage progressif de la préhension (cubito-palmaire → radio-palmaire → pince inférieure puis supérieure pouce-index avec relâchement contrôlé) et les jalons de la locomotion jusqu'à la marche autonome vers 12-15 mois, tout en insistant sur l'ampleur des variations individuelles normales."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "3",
        "theme": "Ch. 3 (3.4) [CM4] Constructivisme piagétien : schème, assimilation, accommodation et équilibration",
        "question": "Dans la théorie constructiviste de Jean Piaget exposée dans le CM4, comment s'articulent les concepts de schème, d'assimilation, d'accommodation et d'équilibration ?",
        "options": [
            {
                "letter": "A",
                "text": "Un « schème » désigne la structure ou l'organisation commune des actions qui se conservent, se répètent dans des situations semblables et se généralisent à de nouveaux objets (ex. schème de succion, de préhension, de secouement).",
                "explanation": "Exact : le schème est l'unité fonctionnelle de base de l'intelligence sensori-motrice chez Piaget."
            },
            {
                "letter": "B",
                "text": "L'« assimilation » consiste à incorporer un objet ou une situation nouvelle aux schèmes d'action déjà disponibles chez le sujet sans modifier leur structure, tandis que l'« accommodation » consiste à modifier et différencier ses schèmes pour les ajuster aux propriétés particulières d'un objet résistant.",
                "explanation": "Exact : assimilation et accommodation sont les deux pôles indissociables de toute adaptation biologique et cognitive."
            },
            {
                "letter": "C",
                "text": "Pour Piaget, l'adaptation intelligente résulte d'une « équilibration majorante » entre assimilation et accommodation, permettant au sujet de construire activement des structures cognitives de plus en plus stables et réversibles.",
                "explanation": "Exact : face à une perturbation (déséquilibre), l'équilibration majorante dépasse l'état antérieur vers un palier supérieur d'organisation."
            },
            {
                "letter": "D",
                "text": "Chez Piaget, l'intelligence sensori-motrice (0-2 ans) s'appuie dès l'âge de 3 mois sur le langage articulé et la manipulation mentale de concepts abstraits.",
                "explanation": "Faux : par définition, l'intelligence sensori-motrice est une intelligence pratique (« en actes »), antérieure au langage et à la fonction sémiotique qui n'émerge qu'au 6e sous-stade (18-24 mois)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 10-13) & CM3-CM4 Texte (§ 3.3.3.1)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 10-13) & CM3_CM4_Texte.pdf (§ 3.3.3.1)",
        "explanation": "Le constructivisme piagétien repose sur des invariants fonctionnels (adaptation par équilibration entre assimilation et accommodation, et organisation) qui transforment progressivement les réflexes initiaux en schèmes d'action sensori-moteurs coordonnés, bien avant l'apparition de la représentation symbolique."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "4",
        "theme": "Ch. 3 (3.4) [CM4] Les six sous-stades de la période sensori-motrice et les réactions circulaires (Piaget, 1936)",
        "question": "Concernant la succession des six sous-stades de l'intelligence sensori-motrice décrite par Piaget (1936) dans le CM4, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Les réactions circulaires primaires (sous-stade II, 1-4 mois) portent sur le corps propre du bébé (ex. sucer son pouce retrouvé par hasard), tandis que les réactions circulaires secondaires (sous-stade III, 4-8 mois) visent à reproduire un spectacle intéressant produit par hasard sur les objets extérieurs (ex. secouer un hochet).",
                "explanation": "Exact : le passage du primaire au secondaire marque l'ouverture de la répétition active du corps propre vers les effets produits dans le milieu extérieur."
            },
            {
                "letter": "B",
                "text": "C'est au sous-stade IV (8-12 mois) qu'apparaît la véritable intentionnalité pratique : l'enfant coordonne des schèmes secondaires connus en distinguant clairement le moyen et le but (ex. écarter un coussin-obstacle pour saisir un jouet).",
                "explanation": "Exact : pour Piaget, le but est désormais posé avant le moyen, ce qui atteste d'une conduite véritablement intentionnelle."
            },
            {
                "letter": "C",
                "text": "Au sous-stade V (12-18 mois), les réactions circulaires tertiaires correspondent à une « expérimentation active » où l'enfant fait varier volontairement ses actions « pour voir » ce qui en résulte (découverte de moyens nouveaux comme les conduites du support, de la ficelle ou du bâton).",
                "explanation": "Exact : l'enfant ne se contente plus de répéter l'effet obtenu, il introduit des variations graduées (lâcher un objet de différentes hauteurs)."
            },
            {
                "letter": "D",
                "text": "Au sous-stade VI (18-24 mois), l'enfant accède à l'invention de moyens nouveaux par « combinaison mentale » soudaine (insight) sans tâtonnement matériel préalable, marquant la transition vers la représentation intériorisée et la fonction sémiotique.",
                "explanation": "Exact : l'exemple classique de Lucienne ouvrant la bouche pour figurer l'ouverture d'une boîte d'allumettes illustre ce passage de l'acte matériel à la représentation mentale."
            }
        ],
        "correct": ["A", "B", "C", "D"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 14-18) & CM3-CM4 Texte (§ 3.3.3.2)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 14-18) & CM3_CM4_Texte.pdf (§ 3.3.3.2)",
        "explanation": "Les 6 sous-stades sensori-moteurs de Piaget (1936) mènent de l'exercice des réflexes (I : 0-1 m) aux habitudes et RC primaires sur le corps propre (II : 1-4 m), aux RC secondaires sur les objets (III : 4-8 m), à la coordination intentionnelle moyens-fins (IV : 8-12 m), aux RC tertiaires d'expérimentation active (V : 12-18 m) et enfin à la combinaison mentale intériorisée (VI : 18-24 m)."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "5",
        "theme": "Ch. 3 (3.4) [CM4] Permanence de l'objet : erreur A-non-B (Piaget) vs remise en cause néo-innéiste (Kellman & Spelke, Baillargeon)",
        "question": "Que montrent la construction piagétienne de la permanence de l'objet et ses remises en cause expérimentales ultérieures (Kellman & Spelke, 1983 ; Baillargeon, Spelke & Wasserman, 1985) présentées dans le CM4 ?",
        "options": [
            {
                "letter": "A",
                "text": "Chez Piaget, l'enfant de 8-12 mois (sous-stade IV) recherche activement un objet totalement caché mais commet encore l'« erreur A-non-B » : après avoir retrouvé plusieurs fois l'objet sous l'écran A, il continue de le chercher en A même lorsqu'il vient de le voir disparaître sous l'écran B.",
                "explanation": "Exact : au sous-stade IV, l'objet reste encore lié à l'action réussie antérieurement en A ; les déplacements visibles successifs sont maîtrisés au sous-stade V et les déplacements invisibles au sous-stade VI."
            },
            {
                "letter": "B",
                "text": "À l'aide d'un paradigme d'habituation visuelle, Kellman et Spelke (1983) ont montré que dès 4 mois, les bébés perçoivent l'unité d'une baguette partiellement occultée par un bloc central dès lors que ses deux extrémités visibles se déplacent d'un même mouvement commun.",
                "explanation": "Exact : après habituation à la baguette mobile derrière le cache, les bébés de 4 mois regardent plus longtemps deux fragments séparés qu'une baguette entière continue."
            },
            {
                "letter": "C",
                "text": "Avec le paradigme de l'écran rotatif (« pont-levis », transgression des attentes), Baillargeon et al. (1985) ont observé que des bébés de 4-5 mois fixent plus longtemps l'événement physiquement impossible où l'écran semble traverser un bloc occulté, suggérant une représentation précoce de la permanence que la recherche manuelle exigée par Piaget sous-estimait.",
                "explanation": "Exact : l'échec avant 8 mois dans la tâche piagétienne tient donc en partie aux exigences exécutives et motrices (planifier la préhension d'un cache, inhiber la réponse A), et non à une absence totale de permanence cognitive."
            },
            {
                "letter": "D",
                "text": "Baillargeon (1985) a pleinement confirmé la thèse de Piaget en montrant qu'aucun bébé de moins de 18 mois ne manifeste la moindre surprise visuelle lorsqu'un objet solide disparaît magiquement derrière un écran.",
                "explanation": "Faux : Baillargeon (1985) a précisément mis en évidence la surprise visuelle (allongement du temps de fixation) dès 4,5-5 mois (et même 3,5 mois dans des variantes ultérieures) face à l'événement impossible."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 19-23) & CM3-CM4 Texte (§ 3.3.3.3)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 19-23)",
        "explanation": "Si la recherche manuelle d'un objet disparu suit bien chez Piaget une progression lente (erreur A-non-B à 8-12 mois, maîtrise des déplacements invisibles à 18-24 mois), les paradigmes visuels sans exigence motrice (mouvement commun de Kellman & Spelke, 1983 ; écran rotatif de Baillargeon et al., 1985) révèlent dès 4-5 mois une représentation précoce de l'unité et de la permanence physique de l'objet."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "6",
        "theme": "Ch. 3 (3.5) [CM4] Henri Wallon (0-3 ans) : primat social de l'émotion et succession dialectique des stades",
        "question": "Concernant la psychogenèse de la personne entre 0 et 3 ans selon Henri Wallon exposée dans le CM4, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Pour Wallon, l'enfant est « génétiquement social » : ses décharges tonico-motrices initiales (stade d'impulsivité motrice, 0-3 mois) prennent sens grâce aux réponses de l'entourage et deviennent, au stade émotionnel (3-12 mois), un premier langage symbiotique avec autrui.",
                "explanation": "Exact : l'émotion, modelée dans le tonus postural, constitue chez Wallon le trait d'union originel entre l'organique et le social."
            },
            {
                "letter": "B",
                "text": "La succession des stades walloniens obéit à une loi d'alternance fonctionnelle entre des stades à prépondérance affective/centripète (tournés vers la construction du sujet, comme le stade émotionnel) et des stades à prépondérance cognitive/centrifuge (tournés vers la connaissance du monde extérieur, comme le stade sensori-moteur et projectif de 1 à 3 ans).",
                "explanation": "Exact : cette dynamique dialectique (discontinuités, crises et alternance centripète/centrifuge) oppose nettement Wallon à la continuité linéaire cognitiviste."
            },
            {
                "letter": "C",
                "text": "Au stade sensori-moteur et projectif (1-3 ans), l'accès à la marche et à la parole permet l'investigation de l'espace proche, tandis que l'acte moteur « projette » encore la pensée naissante au dehors à travers le simulacre et l'imitation.",
                "explanation": "Exact : Wallon parle d'activité « projective » car chez le jeune enfant de 1-3 ans, « l'acte accompagne la pensée », le geste extérieur soutenant la représentation en train d'émerger."
            },
            {
                "letter": "D",
                "text": "Selon Wallon, l'émotion n'est qu'une perturbation désorganisatrice purement négative qui empêche toute socialisation du nourrisson durant la première année.",
                "explanation": "Faux : bien que Wallon reconnaisse une tension dialectique entre émotion et activité intellectuelle, il fait de l'émotion l'instrument positif et fondateur de la symbiose affective et de la vie sociale du bébé."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 24-28) & CM3-CM4 Texte (§ 3.3.4)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 24-28) & CM3_CM4_Texte.pdf (§ 3.3.4)",
        "explanation": "Entre 0 et 3 ans, Wallon décrit le passage du stade d'impulsivité motrice (0-3 mois) au stade émotionnel (3-12 mois, centripète, symbiose affective via la fonction tonico-posturale), puis au stade sensori-moteur et projectif (1-3 ans, centrifuge, exploration de l'espace, intelligence des situations et pensée projetée dans le geste et le simulacre)."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "7",
        "theme": "Ch. 3 (3.5) [CM4] Interactions entre pairs (Nadel & Baudonnière, 1980) et médiation de l'adulte (formats de Bruner, 1984)",
        "question": "Que mettent en lumière les travaux de Jacqueline Nadel et Pierre-Marie Baudonnière (1980) sur la communication entre pairs vers 2-3 ans ainsi que ceux de Jerome Bruner (1984) sur le rôle médiateur de l'adulte présentés dans le CM4 ?",
        "options": [
            {
                "letter": "A",
                "text": "Avant la maîtrise fluide du langage verbal (particulièrement entre 18 et 30-36 mois), Nadel et Baudonnière (1980) montrent que l'« imitation immédiate synchrone » entre jeunes enfants utilisant des objets identiques remplit une véritable fonction de communication préverbale (alternance des rôles d'imitateur et de modèle).",
                "explanation": "Exact : mise en présence d'objets en double ou en triple exemplaire, la dyade/triade d'enfants de 2 ans communique intensément par imitation immédiate réciproque, phénomène relié au « dédoublement » wallonien."
            },
            {
                "letter": "B",
                "text": "Vers 3 ans, à mesure que le langage verbal devient l'outil privilégié de coordination sociale, ce mode de communication par imitation immédiate synchrone décline au profit des échanges langagiers.",
                "explanation": "Exact : l'imitation immédiate constitue un système transitoire mais hautement fonctionnel de communication entre pairs."
            },
            {
                "letter": "C",
                "text": "Pour Jerome Bruner (1983, 1984), l'acquisition de la communication repose sur l'étayage (scaffolding) de l'adulte au sein de « formats d'interaction » routiniers et contingents (ex. jeu du coucou « peek-a-boo », lecture conjointe d'imagiers) et sur l'« attention conjointe » triadique (enfant – adulte – objet, dès 9 mois).",
                "explanation": "Exact : ces scénarios ritualisés et prévisibles permettent à l'enfant de comprendre les intentions communicatives, la réversibilité des rôles et la référence commune avant même de parler."
            },
            {
                "letter": "D",
                "text": "Nadel et Baudonnière (1980) ont démontré qu'avant l'âge de 4 ans, deux enfants mis ensemble dans une pièce sans adulte s'ignorent totalement et sont incapables de la moindre interaction coordonnée.",
                "explanation": "Faux : en fournissant des objets identiques en plusieurs exemplaires (pour éviter la seule compétition), Nadel et Baudonnière ont au contraire révélé la richesse des échanges synchrones entre pairs de 2 ans !"
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 29-34) & CM3-CM4 Texte (§ 3.3.4 & 3.3.6)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 29-34)",
        "explanation": "Le CM4 articule deux formes complémentaires de médiation sociale dans le développement précoce : la communication horizontale entre pairs par imitation immédiate synchrone autour d'objets dupliqués (Nadel & Baudonnière, 1980) et la médiation verticale asymétrique de l'adulte à travers l'attention conjointe et les formats d'interaction contingents (Bruner, 1984 ; Tomasello)."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "8",
        "theme": "Ch. 3 (3.6) [CM4] Fondements sémiotiques : les 4 composantes du signe (Klinkenberg, 1998) et la tripartition de Morris",
        "question": "Dans l'introduction sémiotique à l'acquisition du langage du CM4 (Saussure ; Morris, 1938 ; Klinkenberg, 1998), quelles distinctions conceptuelles sont établies ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Jean-Marie Klinkenberg (1998) décompose le fonctionnement sémiotique en quatre pôles : le « stimulus » (support physique matériel concret perçu), le « signifiant » (modèle formel abstrait du stimulus), le « signifié » (représentation mentale ou concept associé) et le « référent » (l'entité du monde réel ou imaginaire désignée).",
                "explanation": "Exact : Klinkenberg affine le modèle binaire saussurien (signifiant/signifié) en distinguant d'une part le stimulus matériel du signifiant, et d'autre part le signifié conceptuel du référent."
            },
            {
                "letter": "B",
                "text": "Klinkenberg (1998) distingue quatre grandes familles de signes selon le rapport au référent (motivation vs arbitraire) et le degré de décomposabilité, en opposant notamment les « symboles » globalement indécomposables en unités plus petites dépourvues de sens aux « signes » proprement dits (comme les mots des langues naturelles), arbitraires et doublement articulés / décomposables.",
                "explanation": "Exact : le langage humain se caractérise par des signes arbitraires et décomposables (double articulation en morphèmes et phonèmes), ce qui lui confère une productivité infinie."
            },
            {
                "letter": "C",
                "text": "Charles Morris (1938) distingue trois dimensions d'étude d'un système de signes : la « syntaxe » (relations formelles des signes entre eux), la « sémantique » (relations des signes à ce qu'ils signifient/réfèrent) et la « pragmatique » (utilisation des signes par les locuteurs en contexte d'interlocution).",
                "explanation": "Exact : cette tripartition classique (syntaxe, sémantique, pragmatique) structure toute l'analyse du développement langagier dans les CM4 et CM6."
            },
            {
                "letter": "D",
                "text": "En linguistique générale, la « pragmatique » étudie exclusivement l'anatomie musculaire des cordes vocales indépendamment de tout contexte social de communication.",
                "explanation": "Faux : l'étude articulatoire des sons relève de la phonétique ; la pragmatique étudie l'usage social et contextuel du langage pour agir sur autrui (actes de langage, adaptation à l'interlocuteur)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 35-39) & CM3-CM4 Texte (§ 3.3.7.1)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 35-39) & CM3_CM4_Texte.pdf (§ 3.3.7.1)",
        "explanation": "Avant d'aborder l'ontogenèse du langage, le CM4 pose les repères sémiotiques essentiels : le modèle tétradique de Klinkenberg (1998 : stimulus, signifiant, signifié, référent), l'opposition entre symboles indécomposables et signes linguistiques arbitraires décomposables, ainsi que les trois volets de Morris (syntaxe, sémantique, pragmatique)."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "9",
        "theme": "Ch. 3 (3.6) [CM4] Phase prélinguistique (0-12 mois) : vocalisations, babillage canonique et pointage proto-impératif vs proto-déclaratif",
        "question": "Quelles étapes caractérisent la phase dite « prélinguistique » au cours de la première année de vie selon le CM4 (Oller ; Bates, Camaioni & Volterra, 1975) ?",
        "options": [
            {
                "letter": "A",
                "text": "Sur le plan vocal, l'enfant passe des cris réflexes et sons végétatifs (0-2 mois) aux vocalisations/roucoulements (« cooing », 2-4 mois), aux jeux vocaux (4-6 mois), puis vers 6-8 mois au « babillage canonique » (répétition rythmée de syllabes bien formées comme « bababa » ou « mamama »), suivi d'un babillage varié influencé par la prosodie de la langue maternelle.",
                "explanation": "Exact : même si « prélinguistique » signifie « avant les premiers mots conventionnels », cette période prépare activement l'organisation syllabique et prosodique de la parole."
            },
            {
                "letter": "B",
                "text": "Vers 9-12 mois émerge la communication gestuelle intentionnelle, notamment le pointage de l'index (« pointing »), étroitement lié à l'attention conjointe et prédictif du développement lexical ultérieur.",
                "explanation": "Exact : le pointage est un jalon pragmatique majeur de la communication référentielle triadique."
            },
            {
                "letter": "C",
                "text": "Bates et al. (1975) distinguent le pointage « proto-impératif » (pointer un objet pour utiliser l'adulte comme moyen d'obtenir cet objet) et le pointage « proto-déclaratif » (pointer un objet ou un événement uniquement pour partager l'attention et l'intérêt de l'adulte à son sujet).",
                "explanation": "Exact : le pointage proto-déclaratif est crucial car il vise à agir sur l'état mental attentionnel d'autrui (précurseur de la théorie de l'esprit)."
            },
            {
                "letter": "D",
                "text": "Durant toute la première année, la compréhension réceptive est systématiquement en retard sur la production : un bébé de 10-12 mois ne comprend aucun mot tant qu'il ne sait pas le prononcer parfaitement.",
                "explanation": "Faux : c'est une règle constante de l'acquisition du langage soulignée dans le CM4 : le lexique passif (compréhension, déjà plusieurs dizaines de mots vers 10-12 mois) précède et dépasse largement le lexique actif (production)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 40-42) & CM3-CM4 Texte (§ 3.3.7.2)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 40-42) & CM3_CM4_Texte.pdf (§ 3.3.7.2)",
        "explanation": "La première année (« phase prélinguistique ») voit s'élaborer en parallèle l'instrument vocal (roucoulements → jeux vocaux → babillage canonique vers 6-8 mois → babillage varié accordé à la langue ambiante), la compréhension lexicale précoce et les gestes communicatifs intentionnels, dont le pointage proto-impératif et proto-déclaratif vers 9-12 mois (Bates et al., 1975)."
    },
    {
        "document": DOC_CM4,
        "source": "PY00301T_diaporama_CM4_2026_27.pdf (+ CM3_CM4_Texte.pdf)",
        "q_num": "10",
        "theme": "Ch. 3 (3.6) [CM4] Entrée dans le langage (12-36 mois) : holophrase, explosion lexicale, sous-/sur-extensions et langage télégraphique",
        "question": "Concernant le développement lexical et morphosyntaxique entre 12 et 36 mois exposé à la fin du CM4, cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Vers 11-14 mois apparaissent les premiers mots conventionnels fonctionnant souvent comme des « holophrases » (un mot isolé tel que « dodo » ou « encore » exprime à lui seul la valeur communicative d'un énoncé entier selon l'intonation et le contexte).",
                "explanation": "Exact : l'holophrase condense en une seule unité lexicale une intention communicative complète."
            },
            {
                "letter": "B",
                "text": "Après une acquisition initiale lente jusqu'au seuil d'environ 50 mots produits, survient fréquemment vers 18-20 mois une « explosion lexicale » (accélération rapide du vocabulaire), accompagnée de phénomènes transitoires de « sous-extension » (n'appeler « chien » que le chien familial) et de « sur-extension » (appeler « chien » tous les quadrupèdes).",
                "explanation": "Exact : sous-extensions et sur-extensions témoignent du travail actif de catégorisation sémantique par lequel l'enfant ajuste ses signifiés aux conventions adultes."
            },
            {
                "letter": "C",
                "text": "Entre 18 et 24 mois émergent les premières combinaisons de deux mots (« papa parti », « gâteau bébé »), qualifiées de « style télégraphique » car elles juxtaposent les mots pleins porteurs de sens en omettant initialement les mots fonctionnels (articles, prépositions, auxiliaires), lesquels se mettent en place entre 2 et 3 ans avec l'apparition du « je ».",
                "explanation": "Exact : le passage des énoncés à deux mots (style télégraphique) à l'explosion syntaxique de la 3e année (flexions grammaticales, pronoms personnels dont « je ») clôt la période 0-3 ans."
            },
            {
                "letter": "D",
                "text": "On appelle « sous-extension » le fait pour un enfant de 18 mois d'utiliser le mot « pomme » pour désigner non seulement les pommes, mais aussi les ballons, les tomates et les oranges.",
                "explanation": "Faux : étendre un mot à une classe trop large d'objets partageant un trait perceptif (ici la forme ronde) définit la « sur-extension » (ou surgénéralisation), et non la sous-extension."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM4 Diaporama (diapos 43-45) & CM3-CM4 Texte (§ 3.3.7.3)",
        "correction_source_detail": "PY00301T_diaporama_CM4_2026_27.pdf (diapos 43-45) & CM3_CM4_Texte.pdf (§ 3.3.7.3)",
        "explanation": "Entre 1 et 3 ans, l'enfant franchit successivement l'étape des premiers mots-holophrases (12 mois), l'explosion lexicale autour de 18-20 mois (avec ajustements sémantiques par sous- et sur-extensions), les combinaisons de deux mots en langage télégraphique (18-24 mois), puis la grammaticalisation rapide et l'usage du pronom « je » au cours de la troisième année."
    },

    # =========================================================================
    # CM 5 (10 QCM) — 3-6 ans : Pensée préopératoire, Langage égocentrique & Personnalisme
    # =========================================================================
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "1",
        "theme": "Ch. 4 (4.1) [CM5] Croissance staturo-pondérale, dominance latérale et repères psychomoteurs de 3 à 6 ans",
        "question": "Quelles transformations physiques, motrices et sociales caractérisent la période de 3 à 6 ans (« seconde enfance » ou âge préscolaire) au début du CM5 ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Par rapport au rythme spectaculaire de la première année (+25 à 30 cm et poids de naissance triplé ; moitié de la taille adulte déjà atteinte vers 2 ans), la croissance ralentit et se régularise entre 3 et 6 ans à environ +5 à 8 cm et +2 à 3 kg par an, tandis que les proportions corporelles s'affinent.",
                "explanation": "Exact : le CM5 Texte (§ 4.1, p. 1) met explicitement en regard ces repères chiffrés pour illustrer le ralentissement staturo-pondéral après 2-3 ans."
            },
            {
                "letter": "B",
                "text": "Sur le plan moteur, la coordination globale et fine progresse nettement (monter un escalier en alternant les pieds vers 3-4 ans, sauter à cloche-pied, boutonner, découper, tenir un crayon) et la dominance latérale (droiterie ou gaucherie) s'affirme et se stabilise.",
                "explanation": "Exact : l'affirmation de la latéralité manuelle, pédestre et oculaire s'accompagne d'une meilleure conscience du schéma corporel."
            },
            {
                "letter": "C",
                "text": "En France, l'entrée à l'école maternelle vers 3 ans élargit considérablement l'univers relationnel de l'enfant au-delà du cercle familial (nouvelles règles collectives, adultes enseignants, groupe de pairs d'âge similaire).",
                "explanation": "Exact : le CM5 souligne l'importance écologique majeure de cette transition institutionnelle et sociale à 3 ans."
            },
            {
                "letter": "D",
                "text": "Entre 3 et 6 ans, l'enfant grandit plus vite qu'au cours de sa première année de vie, prenant en moyenne 30 cm et triplant son poids chaque année.",
                "explanation": "Faux : +25-30 cm et un poids triplé correspondent à la première année de vie (0-12 mois) ; entre 3 et 6 ans, le gain annuel n'est que de 5 à 8 cm et de 2 à 3 kg."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.1, p. 1) & Diaporama (diapos 2-4)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.1, p. 1)",
        "explanation": "Le début du Chapitre 4 (CM5) situe l'enfant de 3 à 6 ans dans son contexte bio-psycho-social : ralentissement de la croissance staturo-pondérale (+5-8 cm et +2-3 kg/an après avoir atteint la moitié de sa taille adulte vers 2 ans), affinement psychomoteur, stabilisation de la dominance latérale et socialisation élargie à l'école maternelle."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "2",
        "theme": "Ch. 4 (4.2) [CM5] La fonction sémiotique chez Piaget : indice vs symbole vs signe et les 5 conduites représentatives",
        "question": "Comment Jean Piaget définit-il la « fonction sémiotique » (ou symbolique) qui inaugure la période préopératoire vers 18-24 mois et se déploie entre 2 et 6 ans (CM5) ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "La fonction sémiotique consiste à pouvoir représenter quelque chose (un « signifié » quelconque : objet, événement, schème conceptuel absent) au moyen d'un « signifiant » différencié ne servant qu'à cette évocation.",
                "explanation": "Exact : contrairement à l'« indice » sensori-moteur qui n'est qu'une partie ou un aspect physique indissociable de l'objet présent (ex. voir le bout d'un jouet sous une couverture), la fonction sémiotique détache le signifiant du signifié absent."
            },
            {
                "letter": "B",
                "text": "Piaget distingue les « symboles » — signifiants motivés présentant une ressemblance figurée avec leur signifié et pouvant être forgés individuellement par l'enfant dans le jeu symbolique — et les « signes » — signifiants arbitraires et nécessairement collectifs/conventionnels transmis par la société (comme les mots de la langue).",
                "explanation": "Exact : cette opposition piagétienne (symbole motivé individuel vs signe arbitraire collectif) est fondamentale dans le CM5."
            },
            {
                "letter": "C",
                "text": "Piaget recense cinq conduites solidaires d'apparition quasi simultanée attestant l'émergence de la fonction sémiotique (par ordre de complexité croissante) : 1) l'imitation différée (en l'absence du modèle), 2) le jeu symbolique (jeu de « faire semblant »), 3) le dessin (image graphique), 4) l'image mentale (imitation intériorisée) et 5) le langage permettant l'évocation verbale.",
                "explanation": "Exact : ces cinq conduites emblématiques (imitation différée, jeu symbolique, dessin, image mentale, langage) figurent explicitement dans le texte (§ 4.2.1) et le diaporama du CM5."
            },
            {
                "letter": "D",
                "text": "Pour Piaget, c'est l'acquisition préalable du langage parlé qui crée de toutes pièces la pensée symbolique, l'imitation différée et le jeu de fiction étant impossibles chez un enfant sourd sans langage oral.",
                "explanation": "Faux : pour Piaget, c'est l'inverse : le langage n'est que l'une des cinq manifestations d'une fonction sémiotique plus générale issue de l'intériorisation de l'imitation sensori-motrice (la pensée précède et englobe le langage)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.2.1, pp. 1-2) & Diaporama (diapos 5-7)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.2.1, pp. 1-2)",
        "explanation": "Au seuil de la période préopératoire, la fonction sémiotique permet d'évoquer un signifié absent par un signifiant différencié — symbole motivé ou signe conventionnel arbitraire (par opposition au simple indice sensori-moteur) — et se manifeste à travers cinq conduites : imitation différée, jeu symbolique, dessin, image mentale et évocation langagière."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "3",
        "theme": "Ch. 4 (4.2) [CM5] Pensée préconceptuelle (2-4 ans, transduction) et pensée intuitive (4/5-6/7 ans, centration)",
        "question": "Quelles sont les caractéristiques respectives des deux sous-périodes de la pensée préopératoire piagétienne — la pensée symbolique et préconceptuelle (2-4 ans) puis la pensée intuitive (4/5-6/7 ans) — décrites dans le CM5 ?",
        "options": [
            {
                "letter": "A",
                "text": "Entre 2 et 4 ans, l'enfant raisonne à l'aide de « préconcepts » (à mi-chemin entre l'exemplaire singulier et la classe générale véritable, l'enfant hésitant par exemple à décider s'il croise « la » même limace qui réapparaît ou « des » limaces distinctes d'une même espèce).",
                "explanation": "Exact : faute d'inclusion stable des éléments dans une classe générale (« tous » / « quelques »), le préconcept oscille entre l'individuel et le générique."
            },
            {
                "letter": "B",
                "text": "Le raisonnement typique de 2-4 ans est le raisonnement « transductif » (qui procède du particulier au particulier par analogie immédiate, sans déduction ni induction logique, comme le fameux « Je n'ai pas fait ma sieste, donc ce n'est pas l'après-midi » de Jacqueline).",
                "explanation": "Exact : la transduction relie directement deux événements singuliers sans loi générale réversible."
            },
            {
                "letter": "C",
                "text": "Entre 4/5 et 6/7 ans, la « pensée intuitive » marque un progrès de décentration partielle mais demeure soumise aux configurations perceptives immédiates : l'enfant se focalise sur une seule dimension saillante (« centration », ex. la longueur d'une rangée de jetons ou la hauteur du liquide) au détriment de la coordination des transformations et de la réversibilité.",
                "explanation": "Exact : la pensée intuitive supplée à l'absence d'opérations réversibles par des régulations perceptives figuratives qui restent trompeuses dès qu'une transformation modifie l'apparence spatiale."
            },
            {
                "letter": "D",
                "text": "Dès l'âge de 4 ans, la pensée intuitive maîtrise parfaitement la réversibilité opératoire par inversion et par réciprocité dans toutes les épreuves de conservation du poids et du volume.",
                "explanation": "Faux : l'irréversibilité est précisément la limite définitoire de la pensée préopératoire/intuitive ; la conservation de la substance n'apparaît que vers 7-8 ans, celle du poids vers 9-10 ans et celle du volume vers 11-12 ans."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.2.2, pp. 2-3) & Diaporama (diapos 8-10)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.2.2, pp. 2-3)",
        "explanation": "Piaget subdivise l'intelligence préopératoire en une phase préconceptuelle (2-4 ans, marquée par les préconcepts et le raisonnement transductif du singulier au singulier) et une phase intuitive (4/5-6/7 ans, dominée par la centration perceptive sur les états figuratifs et par l'irréversibilité mentale)."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "4",
        "theme": "Ch. 4 (4.2) [CM5] Épreuve piagétienne de conservation de la substance (pâte à modeler) et méthode clinique-critique",
        "question": "Dans le CM5, l'épreuve piagétienne de conservation de la quantité de matière (deux boules identiques de pâte à modeler dont l'une est roulée en boudin allongé ou aplatie en galette) illustre le passage de la pensée préopératoire aux opérations concrètes. Quelles propositions sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "Au niveau 1 (non-conservation franche, vers 4-5 ans), l'enfant affirme qu'il y a « plus de pâte » dans le boudin « parce qu'il est plus long » (ou moins « parce qu'il est tout mince »), illustrant la centration sur une seule dimension perceptive et la prédominance des états sur les transformations.",
                "explanation": "Exact : l'enfant préopératoire juge la quantité d'après l'aspect figuratif final sans relier l'allongement à l'amincissement."
            },
            {
                "letter": "B",
                "text": "Au niveau 2 (conduites intermédiaires, vers 5,5-6,5 ans), l'enfant oscille : il admet parfois l'égalité pour de petites déformations mais cède dès que l'allongement s'accentue ou face à une « contre-suggestion » de l'expérimentateur.",
                "explanation": "Exact : dans la méthode clinique-critique de Piaget, la résistance aux contre-suggestions (ex. « Un autre enfant de ton âge m'a dit qu'il y avait plus à manger dans la saucisse... ») permet de vérifier si le jugement repose sur une nécessité logique ou sur une simple intuition fragile."
            },
            {
                "letter": "C",
                "text": "Au niveau 3 (conservation opératoire acquise vers 7-8 ans), l'enfant affirme l'invariance comme une nécessité logique et la justifie par l'un des trois arguments opératoires : l'identité (« on n'a rien enlevé ni ajouté »), l'inversion/annulation (« si on la remet en boule ce sera pareil ») ou la compensation/réciprocité (« c'est plus long mais c'est plus mince »).",
                "explanation": "Exact : ces trois arguments (identité, réversibilité par inversion, réversibilité par compensation des relations) signent l'accès à l'opération concrète."
            },
            {
                "letter": "D",
                "text": "Dans la méthode clinique-critique de Piaget, il est strictement interdit de demander à l'enfant de justifier sa réponse ou de lui soumettre une contre-suggestion, seul un score binaire oui/non étant enregistré.",
                "explanation": "Faux : à l'opposé des tests psychométriques standardisés qui ne relèvent que la performance brute, l'entretien clinique-critique piagétien explore systématiquement les justifications et la résistance aux contre-suggestions pour saisir la structure du raisonnement."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.2.2, pp. 3-4) & Diaporama (diapos 10-11)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.2.2, pp. 3-4)",
        "explanation": "L'épreuve des boules de pâte à modeler met en lumière les trois niveaux décrits dans le CM5 : 1) non-conservation par centration perceptive unidimensionnelle (4-5 ans), 2) niveau intermédiaire fluctuant et sensible aux contre-suggestions de l'entretien clinique-critique (5,5-6,5 ans), puis 3) conservation opératoire nécessaire vers 7-8 ans justifiée par identité, inversion ou compensation."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "5",
        "theme": "Ch. 4 (4.2) [CM5] L'égocentrisme intellectuel chez Piaget et ses manifestations (dialogue des frères, 3 montagnes)",
        "question": "Quel sens précis Jean Piaget donne-t-il au concept d'« égocentrisme » enfantin entre 3 et 6 ans dans le CM5, et comment celui-ci s'illustre-t-il ?",
        "options": [
            {
                "letter": "A",
                "text": "Chez Piaget, l'égocentrisme est une notion épistémique et cognitive (et nullement morale, il ne s'agit ni d'égoïsme ni de vanité) : c'est une indifférenciation initiale entre son propre point de vue et celui des autres, l'enfant centrant spontanément le réel sur sa perspective propre sans avoir conscience qu'il s'agit d'un point de vue particulier parmi d'autres.",
                "explanation": "Exact : l'enfant égocentrique s'ignore justement comme sujet particulier faute de décentration et de coordination des perspectives."
            },
            {
                "letter": "B",
                "text": "Sur le plan relationnel logique, le dialogue célèbre cité dans le CM5 — « Martin, as-tu un frère ? – Oui, Jacques. – Et Jacques a-t-il un frère ? – Non ! » — illustre l'incapacité égocentrique à traiter « être frère de » comme une relation réciproque en se plaçant du point de vue de Jacques.",
                "explanation": "Exact : pour Martin, « avoir un frère » est perçu comme une propriété absolue vue depuis lui-même et non comme une relation symétrique réciproque."
            },
            {
                "letter": "C",
                "text": "Sur le plan spatial, dans l'épreuve des trois montagnes (Piaget & Inhelder, 1948), l'enfant préopératoire invité à choisir la photographie correspondant à ce que voit une poupée assise d'un autre côté de la maquette sélectionne souvent sa propre vue, témoignant d'une difficulté de décentration perceptive.",
                "explanation": "Exact : à noter toutefois que des tâches ultérieures plus familières et épurées (Borke, 1975 ; Flavell) montreront des capacités de prise de perspective plus précoces lorsque la charge cognitive est allégée."
            },
            {
                "letter": "D",
                "text": "Pour Piaget, qualifier un enfant de 4 ans d'« égocentrique » signifie qu'il refuse volontairement et par pure méchanceté morale de prêter ses jouets alors qu'il comprend parfaitement le point de vue d'autrui.",
                "explanation": "Faux : le CM5 insiste expressément pour éviter ce contresens courant avec le langage ordinaire : l'égocentrisme piagétien est une centration cognitive involontaire et inconsciente, et non de l'égoïsme moral."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.2.2, p. 3) & Diaporama (diapos 9, 12)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.2.2, p. 3)",
        "explanation": "L'égocentrisme intellectuel piagétien désigne l'indifférenciation cognitive entre le point de vue propre et les autres points de vue possibles (absence de décentration et de réciprocité), illustrée tant dans la logique des relations (« Jacques a-t-il un frère ? – Non ») que dans la coordination des perspectives spatiales (épreuve des trois montagnes)."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "6",
        "theme": "Ch. 4 (4.2) [CM5] Représentation du monde chez l'enfant (Piaget, 1926) : réalisme, animisme, artificialisme et finalisme",
        "question": "Dans *La représentation du monde chez l'enfant* (1926), Piaget rattache à l'égocentrisme préopératoire (indifférenciation entre le psychique et le physique) quatre tendances caractéristiques rappelées dans le CM5. Quelles associations définition-exemple sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "L'« animisme » consiste à prêter la vie, une conscience et une intentionnalité aux objets ou phénomènes naturels inanimés (ex. « le soleil avance pour nous suivre et nous chauffer », « le nuage sait qu'il avance », « la table a mal quand on la cogne »).",
                "explanation": "Exact : l'enfant projette la vie et l'intentionnalité psychique sur les corps physiques (en les restreignant progressivement aux corps mobiles, puis à ceux dotés d'un mouvement propre, avant de les réserver au vivant)."
            },
            {
                "letter": "B",
                "text": "L'« artificialisme » consiste à concevoir les éléments naturels (montagnes, lacs, astres) comme ayant été fabriqués par l'être humain ou sur le modèle de l'activité artisanale humaine (ex. « ce sont des messieurs qui ont creusé la mer et construit les montagnes »).",
                "explanation": "Exact : la nature entière est expliquée comme le produit d'une fabrication intentionnelle."
            },
            {
                "letter": "C",
                "text": "Le « finalisme » consiste à expliquer tout phénomène par un but utilitaire centré sur l'humain (« pourquoi y a-t-il une grande et une petite montagne Salève ? – Une grande pour les grandes promenades des adultes et une petite pour les enfants », « la nuit existe pour qu'on puisse dormir »), tandis que le « réalisme » attribue une existence matérielle objective aux réalités psychiques (rêves situés dans la chambre, noms collés aux choses).",
                "explanation": "Exact : finalisme (« pour quoi » au lieu de « par quelle cause ») et réalisme intellectuel/nominal complètent l'animisme et l'artificialisme."
            },
            {
                "letter": "D",
                "text": "On appelle « artificialisme » le fait pour un enfant de 5 ans de croire que son rêve est un petit tableau matériel posé au pied de son lit, et « animisme » le fait de croire que les lacs ont été creusés à la pelle par des ouvriers.",
                "explanation": "Faux : croire que le rêve est matériellement présent dans la chambre relève du « réalisme » enfantin, et croire que des ouvriers ont creusé les lacs relève de l'« artificialisme » (et non de l'animisme)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.2.2, p. 4) & Diaporama (diapo 12)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.2.2, p. 4)",
        "explanation": "L'indifférenciation préopératoire entre monde subjectif et monde physique engendre chez l'enfant de 3-6 ans quatre croyances typiques décrites par Piaget (1926) : le réalisme (matérialisation des pensées, rêves et mots), l'animisme (vie et intentions prêtées aux objets inanimés), l'artificialisme (fabrication humaine des éléments naturels) et le finalisme (toute chose existe en vue d'une utilité anthropocentrée)."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "7",
        "theme": "Ch. 4 (4.2) [CM5] La controverse Piaget (1923) vs Vygotski (1934) sur le langage égocentrique",
        "question": "Le CM5 consacre un développement central à la célèbre controverse entre Jean Piaget (*Le langage et la pensée chez l'enfant*, 1923) et Lev Vygotski (*Pensée et langage*, 1934) au sujet du « langage égocentrique » entre 3 et 7 ans. Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Piaget (1923) regroupe sous le terme de langage égocentrique trois catégories d'énoncés sans visée communicative adaptée à un interlocuteur : 1) l'écholalie (répétition de mots pour le plaisir vocal), 2) le monologue (l'enfant se parle tout haut à lui-même en agissant) et 3) le monologue collectif (chacun parle tout haut devant les autres sans écouter ni chercher à être compris).",
                "explanation": "Exact : ces trois formes (écholalie, monologue, monologue collectif) représentent près de la moitié des productions spontanées vers 3-5 ans avant de décliner vers 7 ans."
            },
            {
                "letter": "B",
                "text": "Pour Piaget, le développement va de l'individuel au social : le langage égocentrique n'est qu'un symptôme de l'immaturité et de la non-socialisation initiale de la pensée enfantine, voué à disparaître purement et simplement vers 7 ans lorsque l'enfant accède au langage socialisé communicatif.",
                "explanation": "Exact : chez Piaget, le déclin du coefficient de langage égocentrique traduit son extinction au profit du discours socialisé."
            },
            {
                "letter": "C",
                "text": "Pour Vygotski (1934), la direction du développement est inverse (du social à l'individuel) : le langage est d'abord originellement social et communicatif, puis se différencie en langage communicatif pour autrui et en langage égocentrique pour soi, lequel remplit une fonction cognitive essentielle d'autorégulation et de planification de l'action (sa fréquence double d'ailleurs lorsqu'un obstacle surgit dans la tâche !).",
                "explanation": "Exact : Vygotski démontre expérimentalement ce rôle régulateur (hausse face à une difficulté, baisse si l'enfant se croit isolé ou non compris) et conclut qu'à 7 ans le langage égocentrique ne s'éteint pas mais s'intériorise pour devenir le « langage intérieur » constitutif de la pensée verbale."
            },
            {
                "letter": "D",
                "text": "Vygotski soutient que le langage intérieur précède tout contact social dès la naissance, puis s'extériorise vers 7 ans pour disparaître définitivement à l'âge adulte.",
                "explanation": "Faux : cette trajectoire inverse (interne → social) est à l'opposé absolu de la loi génétique générale de Vygotski (social interpsychique → égocentrique transitoire → langage intérieur intrapsychique)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.2.3, pp. 4-5) & Diaporama (diapos 13-15)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.2.3, pp. 4-5)",
        "explanation": "Sur un même fait empirique — la présence de l'écholalie, du monologue et du monologue collectif entre 3 et 6 ans puis leur disparition audible vers 7 ans — Piaget et Vygotski proposent deux lectures opposées : pour Piaget (individuel → social), c'est un résidu d'indifférenciation cognitive sans utilité qui s'éteint au profit du langage socialisé ; pour Vygotski (social → égocentrique → langage intérieur), c'est un instrument précieux de planification de l'action qui s'intériorise en pensée verbale."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "8",
        "theme": "Ch. 4 (4.3) [CM5] Henri Wallon (3-6 ans) : le stade du personnalisme et ses trois périodes successives",
        "question": "Comment Henri Wallon caractérise-t-il le « stade du personnalisme » entre 3 et 6 ans dans le CM5 ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Dans la loi d'alternance fonctionnelle de Wallon, le stade du personnalisme (3-6 ans) est un stade à prépondérance affective et « centripète » : après l'exploration centrifuge du monde extérieur (1-3 ans), l'énergie psychique est orientée vers l'affirmation, la différenciation et l'enrichissement du Moi face à autrui.",
                "explanation": "Exact : le personnalisme est le moment décisif de la prise de conscience et de la consolidation de la personne propre."
            },
            {
                "letter": "B",
                "text": "La 1re période (vers 3 ans) est la « crise d'opposition et d'inhibition » : l'enfant affirme son autonomie en s'opposant systématiquement (« Non ! », « Moi tout seul ! »), utilise couramment le « je / moi / mien » (après la disparition de l'écholalie et du transitivisme), défend ses possessions et devient capable de ruse ou de feinte.",
                "explanation": "Exact : pour Wallon, s'opposer à autrui est d'abord le moyen nécessaire de se poser soi-même comme sujet distinct de la symbiose antérieure."
            },
            {
                "letter": "C",
                "text": "La 2e période (vers 4 ans) est l'« âge de grâce » (besoin d'être admiré, séduction narcissique, prestance et timidité face au regard d'autrui), suivie vers 5-6 ans d'une 3e période d'« imitation des rôles et des personnages » où l'enfant cherche à incorporer les qualités d'un modèle admiré tout en rivalisant parfois avec lui.",
                "explanation": "Exact : ces trois temps dialectiques du personnalisme (opposition à 3 ans → âge de grâce narcissique à 4 ans → imitation/identification aux modèles sociaux à 5-6 ans) préparent l'ouverture cognitive du stade catégoriel à 6 ans."
            },
            {
                "letter": "D",
                "text": "Pour Wallon, le stade du personnalisme (3-6 ans) est un stade purement « centrifuge » dépourvu d'enjeux affectifs, au cours duquel l'enfant perd l'usage du pronom « je » pour revenir à une confusion totale avec autrui.",
                "explanation": "Faux : le personnalisme est au contraire le stade « centripète » et affectif par excellence, marqué dès 3 ans par la conquête du « je » et le dépassement du syncrétisme indifférencié."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.3.1, pp. 5-6) & Diaporama (diapos 16-18)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.3.1, pp. 5-6)",
        "explanation": "Chez Wallon, le stade du personnalisme (3-6 ans, centripète et affectif) assure la construction autonome de la personnalité à travers trois phases successives : 1) la crise d'opposition (« Non », usage du « Je », vers 3 ans), 2) l'âge de grâce narcissique (séduction et sensibilité au regard d'autrui, vers 4 ans), et 3) l'imitation identificatoire des modèles et rôles sociaux (vers 5-6 ans)."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "9",
        "theme": "Ch. 4 (4.3) [CM5] Wallon (*De l'acte à la pensée*, 1942) : « imitation vraie » et rupture entre intelligence des situations et intelligence discursive",
        "question": "Dans *De l'acte à la pensée* (1942), comment Henri Wallon analyse-t-il l'émergence de la représentation et le rapport entre action et pensée vers 2-5 ans, par contraste avec la thèse continuiste de Jean Piaget (CM5) ?",
        "options": [
            {
                "letter": "A",
                "text": "Wallon distingue le simple mimétisme sensori-moteur immédiat de l'« imitation vraie » (différée, en l'absence du modèle), qui n'apparaît que vers la fin de la 2e et au cours de la 3e année et implique un dédoublement entre l'impression posturale intériorisée et son exécution figurative.",
                "explanation": "Exact : l'imitation vraie porte en elle une ambivalence affective envers le modèle (vouloir l'assimiler et s'y substituer) et sert de creuset moteur-postural au passage vers la représentation."
            },
            {
                "letter": "B",
                "text": "Contrairement à Piaget qui conçoit une filiation directe et continue entre les schèmes d'action sensori-moteurs et la représentation conceptuelle, Wallon affirme une « rupture » qualitative radicale entre deux formes d'intelligence : l'« intelligence des situations » (pratique, spatiale, intuitive, partagée en partie avec les grands singes) et l'« intelligence discursive » (verbale, symbolique, conceptuelle).",
                "explanation": "Exact : cette thèse de la discontinuité entre intelligence pratique des situations et intelligence discursive est un marqueur distinctif majeur de Wallon dans le CM5."
            },
            {
                "letter": "C",
                "text": "Pour Wallon, le passage de l'intelligence des situations à l'intelligence discursive ne résulte pas d'une simple intériorisation solitaire de l'action motrice individuelle, mais exige l'accès au milieu culturel des signes, des mythes, des rites et de la langue transmis par la société.",
                "explanation": "Exact : c'est l'outillage symbolique et langagier collectif qui rend possible le plan représentatif discursif, où l'enfant peut penser l'espace symbolique et temporel abstrait."
            },
            {
                "letter": "D",
                "text": "Dans *De l'acte à la pensée* (1942), Wallon affirme que le langage et la culture ne jouent aucun rôle dans l'apparition de la représentation, laquelle découle automatiquement et sans aucune rupture des réflexes archaïques néonataux.",
                "explanation": "Faux : Wallon s'oppose précisément à tout réductionnisme continuiste en insistant sur les crises, la discontinuité fonctionnelle et le rôle décisif du langage et de la culture dans l'intelligence discursive."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.3.2, pp. 6-7) & Diaporama (diapos 18-19)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.3.2, pp. 6-7)",
        "explanation": "Face à la continuité fonctionnelle piagétienne (action → schème → opération intériorisée), Wallon (*De l'acte à la pensée*, 1942) théorise une rupture dialectique entre l'intelligence pratique des situations et l'intelligence discursive : préparée par les tensions posturales de l'« imitation vraie » différée, la représentation conceptuelle requiert l'insertion de l'enfant dans le système social et culturel du langage."
    },
    {
        "document": DOC_CM5,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "10",
        "theme": "Ch. 4 (4.2 & 4.3) [CM5] Synthèse comparative entre 3 et 6 ans : Piaget, Vygotski et Wallon",
        "question": "En synthèse du CM5 sur le développement de l'enfant de 3 à 6 ans, quelles propositions comparent fidèlement les positions théoriques de Jean Piaget, Lev Vygotski et Henri Wallon ?",
        "options": [
            {
                "letter": "A",
                "text": "Sur le rapport pensée/langage, Piaget subordonne le langage à l'exercice préalable d'une fonction sémiotique issue de l'action sensori-motrice individuelle, tandis que Vygotski et Wallon accordent au langage socialisé un rôle transformateur majeur qui réorganise qualitativement la pensée (langage intérieur autorégulateur chez Vygotski, intelligence discursive chez Wallon).",
                "explanation": "Exact : c'est la ligne de partage épistémologique majeure entre le constructivisme épistémique piagétien et les approches historico-culturelle (Vygotski) et psychobiologique/sociale (Wallon)."
            },
            {
                "letter": "B",
                "text": "Sur la dynamique du développement entre 3 et 6 ans, Piaget décrit surtout la période préopératoire en creux par rapport aux futures opérations logiques de 7 ans (irréversibilité, centration, non-conservation), alors que Wallon valorise positivement cette même période comme le chantier affectif central de construction de l'identité personnelle (stade du personnalisme).",
                "explanation": "Exact : là où Piaget voit une pensée « pré-logique » encore entravée par l'égocentrisme, Wallon voit une étape centripète féconde et indispensable de différenciation du Moi."
            },
            {
                "letter": "C",
                "text": "Lorsque l'enfant de 4 ans se parle à voix haute en cherchant à assembler un puzzle difficile, Piaget y voit un monologue égocentrique sans fonction cognitive utile, tandis que Vygotski y reconnaît une pensée verbale externalisée aidant l'enfant à planifier et orienter sa résolution de problème.",
                "explanation": "Exact : cet exemple concret résume parfaitement l'opposition d'interprétation clinique et expérimentale entre Piaget (1923) et Vygotski (1934)."
            },
            {
                "letter": "D",
                "text": "Piaget, Vygotski et Wallon défendent tous les trois une thèse innéiste stricte selon laquelle toutes les structures logiques, langagières et personnelles sont intégralement préprogrammées dans le génome dès la fécondation sans intervention du milieu.",
                "explanation": "Faux : aucun de ces trois grands auteurs n'est innéiste ; tous trois sont constructivistes / interactionnistes (constructivisme épistémique chez Piaget, socioconstructivisme historico-culturel chez Vygotski, matérialisme dialectique bio-social chez Wallon)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.2 & 4.3, pp. 1-7) & Diaporama (diapos 5-19)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (Synthèse CM5, pp. 1-7)",
        "explanation": "La confrontation Piaget / Vygotski / Wallon au programme du CM5 permet d'articuler les trois regards complémentaires sur l'enfant de 3-6 ans : construction des représentations préopératoires encore centrées et irréversibles (Piaget), intériorisation progressive des médiations langagières sociales en pensée autorégulatrice (Vygotski), et affirmation dialectique du Moi au stade du personnalisme couplée à l'essor de l'intelligence discursive (Wallon)."
    },

    # =========================================================================
    # CM 6 (10 QCM) — 3-6 ans : Conscience de soi, Théorie de l'esprit & Dessin
    # =========================================================================
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "1",
        "theme": "Ch. 4 (4.3) [CM6] Conscience de soi et co-conscience selon Philippe Rochat (2014)",
        "question": "Comment Philippe Rochat (2014) retrace-t-il la genèse précoce de la conscience de soi jusqu'à la « co-conscience » dans le CM6 ? Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "Bien avant la reconnaissance dans le miroir, le nourrisson manifeste dès la naissance et au cours des 6 premiers mois un « soi écologique » différencié, fondé sur l'expérience proprioceptive et intermodale de son corps agissant dans l'environnement.",
                "explanation": "Exact : Rochat (2014) montre par exemple que dès les premiers jours, le nouveau-né distingue un toucher auto-produit sur sa joue (double toucher) d'un toucher exercé par le doigt d'autrui."
            },
            {
                "letter": "B",
                "text": "Cette conscience corporelle s'articule très tôt à l'expérience interpersonnelle : protoconversations dyadiques souriantes dès 2 mois, réaction de circonspection ou d'angoisse face à l'étranger vers 8 mois, puis émergence de l'attention partagée triadique vers 9 mois.",
                "explanation": "Exact : ces jalons relationnels scandent l'intégration progressive du regard d'autrui dans l'expérience de soi."
            },
            {
                "letter": "C",
                "text": "Vers 18 mois (réussite à l'épreuve de la tache rouge au miroir) et au-delà (2-5 ans), l'enfant n'accède pas à une simple conscience de soi solipsiste mais à une « co-conscience » : il prend conscience de lui-même à travers le regard évaluateur d'autrui, comme l'attestent l'apparition des émotions sociales secondaires telles que la gêne, la honte, la culpabilité ou la fierté.",
                "explanation": "Exact : Rochat insiste sur le fait que se reconnaître dans le miroir, c'est découvrir l'image extérieure de soi telle que les autres la voient (« co-conscience »)."
            },
            {
                "letter": "D",
                "text": "Selon Rochat (2014), le bébé vit dans une indifférenciation corporelle absolue jusqu'à l'âge de 4 ans et ne perçoit aucune différence entre sa propre main touchant sa joue et la main d'un adulte.",
                "explanation": "Faux : Rochat démontre exactement l'inverse grâce au réflexe d'orientation buccale (rooting), bien plus fréquent lors d'une stimulation externe que lors d'un auto-contact dès 24 heures de vie (existence précoce du soi écologique)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.3.3, pp. 7-8) & Diaporama (diapos 20-21)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.3.3, pp. 7-8)",
        "explanation": "Rochat (2014) renouvelle l'étude de la conscience de soi en montrant la continuité entre le « soi écologique » perceptivo-moteur présent dès la naissance (0-6 mois), les jalons intersubjectifs de la première année (protoconversations à 2 mois, peur de l'étranger à 8 mois, attention partagée à 9 mois) et l'émergence vers 18 mois d'une « co-conscience » réflexive indissociable du regard d'autrui (gêne, fierté, souci de réputation entre 3 et 5 ans)."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "2",
        "theme": "Ch. 4 (4.3) [CM6] Précurseurs de la théorie de l'esprit avant 4 ans (Flavell ; Carpenter, Nagell & Tomasello ; Meltzoff)",
        "question": "Quels « précurseurs » de la compréhension des états mentaux d'autrui s'observent bien avant l'âge de 4 ans selon les travaux présentés dans le CM6 (Flavell, 1992 ; Carpenter, Nagell & Tomasello, 1998 ; Meltzoff, 1995 ; Cartron & Winnykamen) ?",
        "options": [
            {
                "letter": "A",
                "text": "Dès la première année, le nourrisson traite les êtres humains non comme des objets inertes mais comme des « agents animés autonomes et accommodants » (Flavell, 1992), puis traverse entre 9 et 15 mois trois étapes régulières d'engagement conjoint (Carpenter, Nagell & Tomasello, 1998) : 1) partager l'attention, 2) suivre l'attention/le regard ou le pointage d'autrui, et 3) diriger activement l'attention d'autrui.",
                "explanation": "Exact : cette séquence développementale invariante en trois temps (partager → suivre → diriger l'attention) figure explicitement dans le texte et le diaporama du CM6."
            },
            {
                "letter": "B",
                "text": "À 18 mois, l'expérience d'Andrew Meltzoff (1995) démontre que les enfants comprennent l'intention sous-jacente à un acte inachevé : lorsqu'un adulte tente sans succès de détacher l'embout d'un haltère (sa main dérape), l'enfant n'imite pas l'échec observé mais accomplit directement l'action réussie visée par l'adulte (alors qu'il ne le fait pas si la même séquence mécanique échoue sur un automate inanimé).",
                "explanation": "Exact : à 18 mois, l'enfant lit déjà le but intentionnel non réalisé d'un agent humain au-delà des seuls mouvements physiques visibles."
            },
            {
                "letter": "C",
                "text": "Entre 2 et 3 ans, l'enfant comprend déjà les états mentaux de désir, d'émotion et de perception visuelle simple (ex. comprendre que quelqu'un désire du brocoli plutôt que des biscuits dans l'étude de Repacholi & Gopnik, 1997, et adapter son discours ou ses demandes selon que son interlocuteur est familier, plus jeune ou n'a pas assisté à une scène, Cartron & Winnykamen).",
                "explanation": "Exact : la psychologie des désirs et des perceptions précède d'environ un à deux ans la psychologie représentationnelle des fausses croyances."
            },
            {
                "letter": "D",
                "text": "Meltzoff (1995) a montré qu'un enfant de 18 mois imite exactement de la même manière une pince mécanique défaillante et un être humain qui échoue, prouvant qu'il ne fait aucune distinction entre objets physiques et agents intentionnels.",
                "explanation": "Faux : le groupe contrôle avec le dispositif mécanique inanimé est précisément ce qui a permis à Meltzoff (1995) de prouver que les bébés de 18 mois réservent l'attribution d'intentions aux agents humains !"
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.3.4.1, p. 8) & Diaporama (diapos 22-23)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.3.4.1, p. 8)",
        "explanation": "La théorie de l'esprit ne surgit pas ex nihilo à 4 ans : elle s'enracine dans la distinction précoce des agents accommodants (Flavell, 1992), la trilogie de l'attention conjointe entre 9 et 15 mois (partager, suivre, diriger — Carpenter, Nagell & Tomasello, 1998), la lecture de l'intentionnalité d'un acte humain raté à 18 mois (Meltzoff, 1995) et la compréhension des désirs, émotions et perceptions entre 2 et 3 ans."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "3",
        "theme": "Ch. 4 (4.3) [CM6] Définition et origine de la « Théorie de l'esprit » (Premack & Woodruff, 1978) vs métacognition (Flavell & Miller, 1998)",
        "question": "D'où provient l'expression « Théorie de l'esprit » (Theory of Mind, ToM) et comment le CM6 la définit-il en la distinguant de la métacognition (Premack & Woodruff, 1978 ; Flavell & Miller, 1998 ; Thommen, 2001 ; Wellman & Hickling) ?",
        "options": [
            {
                "letter": "A",
                "text": "L'expression « Theory of Mind » a été forgée en primatologie par David Premack et Guy Woodruff (1978) pour se demander si la femelle chimpanzé Sarah attribuait des états mentaux (intentions, buts, connaissances) à un acteur humain confronté à un problème en vidéo ; on parle de « théorie » parce que les états mentaux ne sont pas directement observables et servent à prédire et expliquer les comportements.",
                "explanation": "Exact : Premack et Woodruff (1978) justifient ainsi le mot « théorie » : un système d'inférences portant sur des entités internes inobservables permettant de prédire les conduites."
            },
            {
                "letter": "B",
                "text": "Flavell et Miller (1998) distinguent la « théorie de l'esprit » (attribution et compréhension des états mentaux — désirs, perceptions, croyances, intentions — chez soi-même et chez autrui pour interpréter les actions humaines) de la « métacognition » au sens strict (connaissance et régulation exécutive par le sujet de ses propres processus cognitifs de mémorisation, d'attention ou d'apprentissage face à une tâche).",
                "explanation": "Exact : bien que historiquement liées dans les travaux de Flavell, théorie de l'esprit (compréhension psychologique du monde mental social) et métacognition (pilotage réflexif de son propre fonctionnement cognitif) sont conceptuellement démarquées dans le CM6."
            },
            {
                "letter": "C",
                "text": "Évelyne Thommen (2001) préfère parler de « théorisation » progressive plutôt que d'une théorie figée acquise en tout-ou-rien : après les fausses croyances du 1er ordre vers 4-5 ans (« Maxi pense que le chocolat est dans le placard bleu »), l'enfant accède vers 6-7 ans aux croyances du 2nd ordre (« Marie pense que Jean croit que... ») et à une conception interprétative/active de l'esprit (Wellman & Hickling).",
                "explanation": "Exact : le développement de la ToM se poursuit tout au long de l'enfance (faux pas, ironie, mensonge blanc, double bluff)."
            },
            {
                "letter": "D",
                "text": "L'expression « Théorie de l'esprit » a été inventée par Jean Piaget en 1923 pour désigner exclusivement le réflexe de marche automatique chez le nouveau-né humain.",
                "explanation": "Faux : le terme provient de l'article fondateur des primatologues Premack et Woodruff (*Does the chimpanzee have a theory of mind?*, 1978), repris ensuite en psychologie du développement par Wimmer et Perner (1983)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.3.4.2, pp. 8-9) & Diaporama (diapos 24-25)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.3.4.2, pp. 8-9)",
        "explanation": "Issue de Premack et Woodruff (1978) chez le chimpanzé, la « Théorie de l'esprit » désigne la capacité d'inférer des états mentaux inobservables (intentions, désirs, croyances vraies ou fausses) pour expliquer et prédire les conduites. Démarquée de la métacognition centrée sur la gestion des tâches cognitives (Flavell & Miller, 1998), elle relève d'une « théorisation » évolutive (Thommen, 2001) qui s'étend bien au-delà de 4-5 ans jusqu'à une conception pleinement représentationnelle et interprétative de l'esprit vers 7 ans (Wellman & Hickling)."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "4",
        "theme": "Ch. 4 (4.3) [CM6] Les paradigmes classiques de fausse croyance (Maxi / Wimmer & Perner ; Sally & Anne ; Smarties / Gopnik & Astington)",
        "question": "Pourquoi les tâches de « fausse croyance » constituent-elles le test décisif d'une théorie représentationnelle de l'esprit dans le CM6, et qu'observent les paradigmes classiques du transfert inattendu (Wimmer & Perner, 1983 ; Baron-Cohen, Leslie & Frith, 1985) et du contenu inattendu (Gopnik & Astington, 1988) ?",
        "options": [
            {
                "letter": "A",
                "text": "Tant qu'une croyance est vraie, on ne peut pas savoir si l'enfant prédit l'action du protagoniste d'après l'état mental de celui-ci ou simplement d'après l'état réel du monde ; seule une « fausse croyance » oblige à dissocier la représentation mentale subjective (erronée) de la réalité objective connue par l'enfant.",
                "explanation": "Exact : c'est la justification méthodologique formulée par les philosophes (Dennett, 1978) à la suite de l'article de Premack & Woodruff, qui a conduit Wimmer et Perner (1983) à concevoir l'épreuve de Maxi et du chocolat."
            },
            {
                "letter": "B",
                "text": "Dans la tâche de transfert inattendu (Maxi et le chocolat déplacé par sa mère en son absence chez Wimmer & Perner, 1983, ou la bille de Sally déplacée par Anne de son panier vers la boîte chez Baron-Cohen et al., 1985), la majorité des enfants de 3 ans échouent en affirmant que Maxi/Sally cherchera l'objet là où il se trouve réellement, tandis que la réussite devient majoritaire vers 4-5 ans (et échoue fréquemment chez les enfants autistes dans l'étude de Baron-Cohen et al., 1985).",
                "explanation": "Exact : à 3 ans prévaut un « biais de réalité » ; vers 4,5 ans, l'enfant comprend que l'action de Sally découle de sa représentation mentale (elle n'a pas vu le déplacement) et non de l'emplacement réel."
            },
            {
                "letter": "C",
                "text": "Dans la tâche du contenu inattendu (boîte de Smarties ou de chocolats contenant en réalité un crayon ou des ciseaux, Gopnik & Astington, 1988), l'enfant de 3 ans qui vient de découvrir le vrai contenu prédit non seulement qu'un ami (ou sa maman) n'ayant pas ouvert la boîte pensera « qu'il y a un crayon/des ciseaux », mais affirme aussi lui-même avoir toujours cru dès le départ qu'elle contenait un crayon/des ciseaux !",
                "explanation": "Exact : cet échec double de l'enfant de 3 ans prouve que la difficulté de représentation d'une fausse croyance s'applique autant à son propre état mental passé qu'à l'état mental actuel d'autrui."
            },
            {
                "letter": "D",
                "text": "Dès l'âge de 2 ans révolus, 95 % des enfants réussissent verbalement toutes les questions explicites des épreuves de Maxi, de Sally et Anne et de la boîte de Smarties.",
                "explanation": "Faux : dans les protocoles verbaux explicites occidentaux classiques, les enfants de 2-3 ans échouent massivement et le tournant de réussite se situe autour de 4-5 ans."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.3.4.2, pp. 9-10) & Diaporama (diapos 25-27)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.3.4.2, pp. 9-10)",
        "explanation": "Les deux grands paradigmes explicites de fausse croyance — transfert inattendu (Maxi chez Wimmer & Perner, 1983 ; Sally & Anne chez Baron-Cohen et al., 1985) et boîte au contenu inattendu (Smarties chez Gopnik & Astington, 1988) — convergent pour montrer qu'avant 4-4,5 ans, l'enfant peine à inhiber la réalité actuelle qu'il connaît pour attribuer une représentation erronée à autrui comme à son propre moi antérieur."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "5",
        "theme": "Ch. 4 (4.3) [CM6] Variations intra- et interculturelles de la Théorie de l'esprit (fratrie, pygmées Baka, décalage japonais & étude « Popi » de Norimatsu et al., 2014)",
        "question": "Que révèlent les recherches différentielles intra- et interculturelles sur la réussite aux épreuves de fausse croyance présentées dans le CM6 (Jenkins & Astington, 1996 ; Avis & Harris, 1991 ; Naito & Koyama, 2006 ; Norimatsu et al., 2014) ?",
        "options": [
            {
                "letter": "A",
                "text": "Au sein d'une même culture, les interactions familiales modulent le rythme d'acquisition : les enfants issus de familles nombreuses ayant des frères et sœurs (Jenkins & Astington, 1996 ; Perner, Ruffman & Leekam, 1994) ou exposés à des conversations familiales riches en verbes d'états mentaux réussissent plus précocement les tâches de fausse croyance.",
                "explanation": "Exact : la confrontation quotidienne aux désirs, ruses, disputes et points de vue divergents au sein de la fratrie stimule la compréhension des états mentaux."
            },
            {
                "letter": "B",
                "text": "Sur le plan interculturel, Avis et Harris (1991) ont observé chez les enfants pygmées Baka du Cameroun (société traditionnelle de chasseurs-cueilleurs sans scolarisation formelle) une transition de réussite entre 3 et 5 ans très proche des normes occidentales, alors que Naito et Koyama (2006) ont mis en évidence chez les enfants japonais un décalage surprenant d'environ deux ans (réussite majoritaire vers 6-7 ans seulement aux tests classiques) lié à des normes culturelles d'explication des conduites par les rôles sociaux et situations interpersonnelles plutôt que par des états mentaux individuels internes.",
                "explanation": "Exact : ce contraste remarquable (universalité précoce chez les Baka vs décalage jusqu'à 6-7 ans au Japon malgré un haut niveau de scolarisation) contredit tout modèle purement maturationniste uniforme et souligne le poids des pratiques discursives culturelles."
            },
            {
                "letter": "C",
                "text": "Dans une étude comparative franco-japonaise utilisant un protocole dialogique écologique (jeu avec deux peluches nommées « Popi » où l'enfant s'adresse directement au partenaire ou participe à une situation interactive contextualisée), Norimatsu et al. (2014) ont montré que l'écart dépend fortement du format pragmatique et conversationnel de l'épreuve.",
                "explanation": "Exact : l'étude de Hiroko Norimatsu et ses collaborateurs (2014) démontre l'importance de la mise en situation pragmatique et communicative dans l'évaluation interculturelle de la ToM."
            },
            {
                "letter": "D",
                "text": "Les études interculturelles ont prouvé que 100 % des enfants de toutes les cultures du monde réussissent exactement au même âge de 4 ans et 0 mois, sans la moindre influence de la fratrie, de la langue ou du contexte conversationnel.",
                "explanation": "Faux : tant l'effet fratrie (Jenkins & Astington) que le décalage japonais de 2 ans (Naito & Koyama) et la sensibilité au dispositif dialogique (Norimatsu et al., 2014) réfutent une horloge biologique insensible au milieu socio-culturel."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.3.4.3, p. 10) & Diaporama (diapos 27-28)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.3.4.3, p. 10)",
        "explanation": "Le CM6 nuance toute lecture purement maturationniste de la ToM en croisant les variations intraculturelles (effet facilitateur de la taille de la fratrie chez Jenkins & Astington et des échanges familiaux sur les états mentaux) et interculturelles : convergence vers 4-5 ans chez les pygmées Baka du Cameroun (Avis & Harris, 1991), mais décalage vers 6-7 ans au Japon dans les tests standardisés (Naito & Koyama, 2006) éclairé par les normes socio-relationnelles et le dispositif dialogique « Popi » de Norimatsu et al. (2014)."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "6",
        "theme": "Ch. 4 (4.3) [CM6] La distinction apparence / réalité entre 3 et 5 ans (Flavell, Green & Flavell, 1986 / 1995)",
        "question": "Qu'ont démontré John Flavell, Frances Green et Eleanor Flavell (1986, 1995) à l'aide des épreuves de distinction entre « apparence » et « réalité » (ex. l'éponge peinte imitant un caillou en granit, ou la petite voiture rouge placée derrière un filtre vert qui la fait paraître noire) présentées dans le CM6 ?",
        "options": [
            {
                "letter": "A",
                "text": "Après avoir manipulé l'objet ou vu retirer puis replacer le filtre, on pose deux questions distinctes à l'enfant : une question sur l'apparence perceptive actuelle (« À quoi cela ressemble-t-il pour tes yeux maintenant ? ») et une question sur l'identité ou propriété réelle (« Qu'est-ce que c'est / de quelle couleur est-elle vraiment, en réalité ? »).",
                "explanation": "Exact : la réussite exige de maintenir simultanément deux représentations divergentes d'une même entité (ce qu'elle est réellement vs ce dont elle a l'air)."
            },
            {
                "letter": "B",
                "text": "Les enfants de 3 ans échouent massivement en donnant la même réponse aux deux questions : erreur « phénoméniste » pour les propriétés de couleur sous filtre (dire que la voiture sous filtre vert a l'air noire ET est vraiment noire) ou erreur « réaliste / intellectualiste » pour l'identité d'objets trompeurs (dire après avoir pressé l'éponge-caillou que c'est vraiment une éponge ET que ça ressemble à une éponge).",
                "explanation": "Exact : incapable de double codage représentationnel simultané d'un même référent, l'enfant de 3 ans réduit l'apparence à la réalité ou la réalité à l'apparence."
            },
            {
                "letter": "C",
                "text": "Cet échec à 3 ans est remarquablement robuste (il résiste aux simplifications verbales, aux entraînements explicites et se retrouve dans différentes cultures comme la Chine ou les États-Unis), tandis que la réussite s'installe vers 4-5 ans de façon fortement corrélée à la réussite aux épreuves de fausse croyance.",
                "explanation": "Exact : fausse croyance et distinction apparence/réalité reposent sur une même conquête métareprésentationnelle vers 4-5 ans : comprendre qu'une même réalité unique peut donner lieu à des représentations multiples."
            },
            {
                "letter": "D",
                "text": "Flavell et al. (1995) ont constaté qu'un simple entraînement de cinq minutes suffit à permettre à 100 % des enfants de 3 ans de réussir parfaitement la distinction apparence/réalité.",
                "explanation": "Faux : le CM6 insiste précisément sur le fait que les tentatives d'entraînement explicite ou de simplification linguistique menées par l'équipe de Flavell chez les enfants de 3 ans ont échoué à lever cette limite représentationnelle."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.3.5, pp. 10-11) & Diaporama (diapo 29)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.3.5, pp. 10-11)",
        "explanation": "Les expériences de Flavell, Green et Flavell (voiture rouge paraissant noire sous un filtre vert, éponge imitant une pierre) montrent qu'à 3 ans — malgré entraînements et simplifications — l'enfant commet soit une erreur phénoméniste, soit une erreur réaliste en alignant ses deux réponses, avant d'accéder vers 4-5 ans au double codage apparence/réalité en parallèle avec les fausses croyances."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "7",
        "theme": "Ch. 4 (4.4) [CM6] Développement du langage de 3 à 6 ans : consonnes constrictives, surgénéralisations morphologiques et constructions syntaxiques tardives",
        "question": "Quelles acquisitions et quelles limites caractérisent encore le développement phonologique, morphosyntaxique et pragmatique du langage oral entre 3 et 6 ans selon la section 4.4 du CM6 ?",
        "options": [
            {
                "letter": "A",
                "text": "Sur le plan phonologique, si la plupart des voyelles et des consonnes occlusives ([p], [b], [t], [d], [k], [g]) et nasales sont maîtrisées tôt, certaines consonnes constrictives/fricatives plus délicates sur le plan articulatoire (comme [z], [ʃ] « ch », [ʒ] « j ») ainsi que les groupes consonantiques complexes ne se stabilisent pleinement que vers 5-6 ans.",
                "explanation": "Exact : le CM6 mentionne explicitement cette maîtrise plus tardive (vers 5-6 ans) des consonnes constrictives chuintantes/sifflantes."
            },
            {
                "letter": "B",
                "text": "Entre 3 et 5 ans apparaissent des régularisations morphologiques analogiques telles que « il a prendu », « vous faisez » ou « viendre » : loin d'être une régression, ces erreurs intelligentes prouvent que l'enfant a extrait une règle productive de conjugaison régulière et l'applique aux verbes irréguliers.",
                "explanation": "Exact : ces surgénéralisations morphologiques démontrent une appropriation active de la grammaire interne de la langue (et non une simple répétition par cœur de formes entendues, puisque aucun adulte ne dit « viendre »)."
            },
            {
                "letter": "C",
                "text": "Bien que la syntaxe de base semble fluide vers 4-5 ans, plusieurs structures complexes restent en cours d'acquisition au-delà de 5-6 ans : la compréhension des phrases passives renversables (« Le garçon est poussé par la fille », souvent interprétées à 4-5 ans selon l'ordre canonique agent-action-patient et maîtrisées seulement vers 6-7 ans), certaines propositions subordonnées relatives, les tournures conditionnelles et l'organisation temporelle fine du récit.",
                "explanation": "Exact : le CM6 souligne que l'acquisition syntaxique et discursive est loin d'être achevée à l'entrée au CP."
            },
            {
                "letter": "D",
                "text": "Lorsqu'un enfant de 4 ans dit « il va viendre » alors qu'il disait « venir » à 2 ans et demi, cela signale une perte pathologique de la mémoire auditive due à l'oubli total du français.",
                "explanation": "Faux : c'est une courbe développementale classique « en U » témoignant au contraire d'un progrès grammatical (passage de formes mémorisées globalement à l'application productive d'une règle morphologique avant l'intégration des exceptions)."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.4, pp. 11-12) & Diaporama (diapo 30)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.4, pp. 11-12)",
        "explanation": "Entre 3 et 6 ans, le lexique s'enrichit rapidement et la morphosyntaxe se structure (comme en témoignent les surgénéralisations analogiques du type « viendre »), tandis que s'achève vers 5-6 ans l'articulation des consonnes constrictives ([z], [ʃ], [ʒ]) ; en revanche, les passives renversables (6-7 ans), les relatives complexes et les conditionnelles demeurent encore des acquisitions tardives."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "8",
        "theme": "Ch. 4 (4.5) [CM6] Statut du dessin enfantin, jalons historiques/culturels et déconstruction de quatre idées reçues (Picard & Baldy, 2011)",
        "question": "Comment la section 4.5 du CM6 caractérise-t-elle l'activité graphique de l'enfant et quelles « idées reçues » Delphine Picard et René Baldy (2011) déconstruisent-ils à son sujet ?",
        "options": [
            {
                "letter": "A",
                "text": "Contrairement au langage parlé qui persiste toute la vie, le dessin spontané est chez la majorité des individus une activité « transitoire » qui connaît son âge d'or entre 3 et 10 ans avant de décliner fortement vers 11-12 ans (autocritique accrue face aux exigences du réalisme visuel et primat scolaire de l'écrit).",
                "explanation": "Exact : le CM6 qualifie le dessin enfantin d'activité sémiotique transitoire qui s'estompe chez la plupart des préadolescents vers 11-12 ans."
            },
            {
                "letter": "B",
                "text": "L'abondance des dessins d'enfants dépend étroitement des conditions matérielles et socio-historiques (démocratisation industrielle du papier et du crayon à la fin du XIXe siècle ; auparavant rare et réservée à des milieux privilégiés, comme en témoigne le journal du médecin Héroard notant dès 1606 les premiers dessins du futur Louis XIII enfant).",
                "explanation": "Exact : cet exemple historique précis du jeune Louis XIII en 1606 et du rôle des supports matériels figure dans le texte du CM6 (§ 4.5, p. 12)."
            },
            {
                "letter": "C",
                "text": "Picard et Baldy (2011) réfutent quatre idées reçues tenaces : 1) « tous les enfants adorent naturellement dessiner », 2) « le dessin est un reflet transparent et direct de l'inconscient ou d'un traumatisme sans précaution méthodologique », 3) « l'enfant dessine exactement ce qu'il voit tel un appareil photo », et 4) « le développement du dessin est strictement universel et imperméable aux modèles graphiques culturels environnants (bandes dessinées, mangas, icônes scolaires) ».",
                "explanation": "Exact : le dessin mobilise en réalité des contraintes motrices, exécutives, planificatrices et des conventions figuratives culturellement transmises."
            },
            {
                "letter": "D",
                "text": "Picard et Baldy (2011) démontrent qu'un seul dessin libre suffit toujours, sans aucun entretien ni contexte, à poser un diagnostic psychiatrique infaillible sur la vie inconsciente d'un enfant.",
                "explanation": "Faux : c'est précisément l'une des idées reçues majeures combattues par les chercheurs en psychologie du développement : un dessin isolé est soumis à des contraintes graphomotrices, cognitives et culturelles et ne doit jamais faire l'objet d'une surinterprétation projective sauvage."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.5, p. 12) & Diaporama (diapos 31-32)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.5, p. 12)",
        "explanation": "Le CM6 replace le dessin enfantin dans son cadre développemental (activité transitoire culminant avant 11-12 ans) et socio-historique (disponibilité du papier/crayon au XIXe siècle, témoignage exceptionnel d'Héroard sur Louis XIII en 1606), tout en rappelant avec Picard et Baldy (2011) la nécessité d'écarter les mythes naïfs (plaisir universel automatique, lecture projective directe, copie photographique pure ou indépendance culturelle)."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "9",
        "theme": "Ch. 4 (4.5) [CM6] Repères graphomoteurs (échelle de Brunet-Lézine, 12 mois à 6 ans) et Test du bonhomme (Goodenough, 1926)",
        "question": "Quels repères développementaux jalonnent l'évolution du graphisme géométrique (échelle de Brunet-Lézine) et du dessin de la figure humaine (Test du bonhomme de Florence Goodenough, 1926 ; Royer) entre 12 mois et 6 ans dans le CM6 ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans les échelles psychomotrices (type Brunet-Lézine), après les premiers gribouillages moteurs vers 12-18 mois, l'enfant imite un trait vertical puis horizontal vers 2 ans, copie un cercle fermé vers 3 ans, une croix vers 4 ans, un carré vers 4,5-5 ans et un losange vers 6 ans.",
                "explanation": "Exact : cette hiérarchie régulière des figures géométriques (gribouillage → traits → cercle à 3 ans → croix à 4 ans → carré vers 5 ans → losange à 6 ans) traduit la maturation conjointe du contrôle oculo-manuel et de la structuration spatiale."
            },
            {
                "letter": "B",
                "text": "Concernant la figure humaine, vers 3-3,5 ans apparaît le célèbre « bonhomme têtard » (un contour circulaire unique figurant la tête-tronc dotée d'yeux/bouche, d'où partent directement des traits représentant les jambes et parfois les bras), avant la différenciation progressive d'un tronc distinct vers 4-5 ans puis l'enrichissement des détails vestimentaires, du cou, des doigts et des proportions.",
                "explanation": "Exact : le bonhomme têtard vers 3 ans puis la différenciation tête/tronc vers 4-5 ans sont des repères universellement observés."
            },
            {
                "letter": "C",
                "text": "En 1926, Florence Goodenough a conçu le « Test du bonhomme » (Draw-a-Man Test, repris et étalonné par Harris puis Jacqueline Royer en France) comme une épreuve non verbale évaluant la maturité conceptuelle et intellectuelle de l'enfant (entre 3 et 12-13 ans) à partir du nombre et de la coordination des éléments corporels représentés, indépendamment du talent artistique esthétique.",
                "explanation": "Exact : pour Goodenough (1926), la richesse analytique et l'organisation spatiale du bonhomme reflètent l'élaboration conceptuelle du schéma corporel."
            },
            {
                "letter": "D",
                "text": "Dans les échelles de développement graphomoteur, un enfant maîtrise systématiquement la copie parfaite du losange dès 18 mois, bien avant de réussir à tracer un cercle vers 6 ans.",
                "explanation": "Faux : c'est exactement l'ordre inverse ! Le cercle est copié dès 3 ans, tandis que le losange (qui exige des obliques symétriques avec inversions directionnelles) n'est réussi que vers 6-7 ans."
            }
        ],
        "correct": ["A", "B", "C"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.5.1, pp. 12-13) & Diaporama (diapo 32)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.5.1, pp. 12-13)",
        "explanation": "Entre 1 et 6 ans, la maîtrise graphomotrice suit un ordre hiérarchique précis (gribouillage à 12-18 m → traits à 2 ans → cercle à 3 ans → croix à 4 ans → carré à 4,5-5 ans → losange à 6 ans) parallèle à l'évolution du dessin du bonhomme (bonhomme têtard vers 3 ans → tronc différencié vers 4-5 ans), systématisée dès 1926 par Florence Goodenough comme indice non verbal de maturité conceptuelle."
    },
    {
        "document": DOC_CM6,
        "source": "PY00301T_2026-27_CM5_CM6_Texte.pdf (+ diaporama_CM5_CM6_2026-27.pdf)",
        "q_num": "10",
        "theme": "Ch. 4 (4.5) [CM6] Les quatre stades du réalisme graphique enfantin selon Georges-Henri Luquet (*Le dessin enfantin*, 1927)",
        "question": "Pour Georges-Henri Luquet (*Le dessin enfantin*, 1927), le dessin de l'enfant est fondamentalement « réaliste » d'intention et traverse quatre stades successifs étudiés à la fin du CM6. Cochez toutes les propositions correctes :",
        "options": [
            {
                "letter": "A",
                "text": "1) Le « réalisme fortuit » (vers 2-3 ans) : l'enfant trace d'abord des gribouillages pour le simple plaisir moteur sans intention figurative préalable, puis remarque après coup une ressemblance fortuite entre son tracé et un objet connu qu'il nomme a posteriori (avant d'annoncer progressivement son intention).",
                "explanation": "Exact : l'interprétation figurative survient d'abord après le tracé (« réalisme fortuit ») avant de devenir intentionnelle."
            },
            {
                "letter": "B",
                "text": "2) Le « réalisme manqué » (vers 3-5 ans) : l'enfant veut désormais être réaliste dès le départ, mais son intention se heurte à des obstacles moteurs et surtout à l'« incapacité synthétique » (défaut de coordination des proportions et des relations spatiales entre les éléments : bouche placée au-dessus des yeux, bras détachés du corps, chapeau flottant au-dessus de la tête).",
                "explanation": "Exact : l'« incapacité synthétique » est le concept clé de Luquet pour caractériser la juxtaposition mal coordonnée des détails au stade du réalisme manqué."
            },
            {
                "letter": "C",
                "text": "3) Le « réalisme intellectuel » (vers 5-8 ans) : l'enfant dessine de l'objet non pas ce qu'il en voit d'un point de vue unique, mais « tout ce qu'il sait qui s'y trouve », recourant à trois procédés typiques : la « transparence » (montrer les habitants à travers les murs d'une maison, le bébé dans le ventre, les deux jambes du cavalier à travers le cheval), le « rabattement » (roues rabattues à plat autour d'une voiture, arbres couchés de part et d'autre d'une route) et la « multiplication / mélange des points de vue » (visage de profil avec deux yeux de face).",
                "explanation": "Exact : ces trois procédés (transparence, rabattement, mélange des points de vue) constituent la signature classique du réalisme intellectuel de Luquet, très fréquemment interrogée aux examens d'UE 301."
            },
            {
                "letter": "D",
                "text": "4) Le « réalisme visuel » (à partir de 8-9 ans) : l'enfant soumet enfin son dessin aux lois optiques d'un point de vue unique (suppression des parties cachées et des transparences, respect des proportions apparentes et apparition progressive de la perspective).",
                "explanation": "Exact : le passage du réalisme intellectuel (« dessiner ce que l'on sait ») au réalisme visuel (« dessiner ce que l'on voit depuis un point d'observation donné ») vers 8-9 ans achève la séquence des quatre stades de Luquet (1927)."
            }
        ],
        "correct": ["A", "B", "C", "D"],
        "correction_source_type": "syllabus",
        "correction_source": "CM5-CM6 Texte (§ 4.5.2, p. 13) & Diaporama (diapos 33-34)",
        "correction_source_detail": "PY00301T_2026-27_CM5_CM6_Texte.pdf (§ 4.5.2, p. 13)",
        "explanation": "La théorie classique de Georges-Henri Luquet (1927) structure l'ontogenèse du dessin figuratif en quatre stades : 1) réalisme fortuit (2-3 ans, dénomination a posteriori d'un gribouillage), 2) réalisme manqué (3-5 ans, intention figurative entravée par l'incapacité synthétique), 3) réalisme intellectuel (5-8 ans, dessiner tout ce que l'on sait de l'objet via la transparence, le rabattement et le mélange des points de vue), et 4) réalisme visuel (dès 8-9 ans, adoption d'un point de vue optique unique avec perspective et masquage des parties occultées)."
    },
]


def main():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        db = json.load(f)

    # Remove any previous version of these 6 CM documents for idempotency
    existing = [q for q in db if q.get("document") not in ALL_CM_DOCS]
    max_id = max((int(q.get("id", 0)) for q in existing), default=0)

    counts = {}
    for idx, item in enumerate(CM_QUESTIONS, start=1):
        doc = item["document"]
        counts[doc] = counts.get(doc, 0) + 1
        q_entry = {
            "id": max_id + idx,
            "type": "qcm",
            **item,
        }
        existing.append(q_entry)

    assert len(CM_QUESTIONS) == 60, f"Expected 60 questions, got {len(CM_QUESTIONS)}"
    for doc in [DOC_CM1, DOC_CM2, DOC_CM3, DOC_CM4, DOC_CM5, DOC_CM6]:
        assert counts.get(doc) == 10, f"Expected 10 questions for {doc}, got {counts.get(doc)}"

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Updated {DATA_PATH}: {len(existing)} total QCMs (+{len(CM_QUESTIONS)} across CM1-CM6).")
    for doc in [DOC_CM1, DOC_CM2, DOC_CM3, DOC_CM4, DOC_CM5, DOC_CM6]:
        print(f"  - {doc}: {counts[doc]} QCM")


if __name__ == "__main__":
    main()
