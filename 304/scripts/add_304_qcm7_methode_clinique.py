#!/usr/bin/env python3
"""Add the 30 QCMs from 'QCM7 methode clinique pour évaluation psychologique'
(questions_tyepe_methode_clinique.rtf / Partie 2 CM3-TD3 : Les méthodes d'évaluation psychologique)
to UE 304 (304/config.json and 304/data/questions_database.json).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UE_304_DIR = os.path.join(ROOT, "304")
DATA_DIR = os.path.join(UE_304_DIR, "data")

DOC_NAME = "TD / CM – Questions types : Méthode clinique & évaluation (QCM 7)"
THEME_P2_METHODES = "P2 – Les méthodes : entretien clinique, évaluation"

DOC_CONFIG = {
    "id": "doc-td-qcm7-methode-clinique",
    "name": DOC_NAME,
    "filename": "questions_tyepe_methode_clinique.rtf",
    "format": "30 QCM",
    "year": "2025-2026",
    "session": "QCM 7 – Entraînement Partie 2 (CM3/TD3)",
    "description": "30 QCM d'entraînement sur les méthodes d'évaluation psychologique (évaluation en entonnoir, étude de cas, entretiens non structuré/semi-structuré/structuré et anamnestique, Shea, examen de l'état mental, tests projectifs/personnalité/QI/neuropsychologiques, échelles et observation)."
}

RAW_QUESTIONS = [
    {
        "q_num": "QCM7-01",
        "question": "Lors d'une première consultation, un psychologue recueille des informations sur la personnalité, le fonctionnement cognitif, les émotions, l'état physique et l'entourage d'un patient, avant même de vérifier s'il remplit les critères d'un trouble précis. Quelle démarche est illustrée ici ?",
        "options": [
            {"letter": "A", "text": "L'examen de l'état mental, qui repose exclusivement sur les tests psychométriques.", "explanation": "L'examen de l'état mental est une observation systématique du reflet non verbal de l'état mental durant l'entretien, et non une passation exclusive de tests psychométriques."},
            {"letter": "B", "text": "L'analyse sémiologique, qui se limite à l'inventaire des signes cliniques observables.", "explanation": "La démarche décrite dépasse largement le simple relevé des signes (sémiologie) puisqu'elle explore la personnalité, la cognition, les émotions, le somatique et l'environnement social."},
            {"letter": "C", "text": "Le diagnostic différentiel, qui consiste à éliminer les troubles somatiques avant l'entretien.", "explanation": "Le diagnostic différentiel intervient ultérieurement pour départager plusieurs hypothèses nosographiques proches, et non comme recueil global initial."},
            {"letter": "D", "text": "L'évaluation clinique, qui vise une compréhension globale dépassant le simple repérage de critères.", "explanation": "L'évaluation clinique consiste à évaluer systématiquement les dimensions psychologiques, biologiques et sociales du sujet ; elle va au-delà du diagnostic critériologique afin de comprendre la globalité du fonctionnement et d'orienter la prise en charge."}
        ],
        "correct": ["D"],
        "explanation": "L'évaluation clinique précède et dépasse le diagnostic : elle recueille de façon systématique les éléments psychologiques (personnalité, cognition, émotions), biologiques et sociaux pour comprendre globalement les difficultés du patient (polycopié P2, p. 20)."
    },
    {
        "q_num": "QCM7-02",
        "question": "Barlow et Durand comparent le processus d'évaluation clinique en psychopathologie à un entonnoir. Que signifie concrètement cette métaphore pour la pratique du clinicien ?",
        "options": [
            {"letter": "A", "text": "Il débute par un entretien structuré très fermé avant d'ouvrir la discussion sur l'histoire de vie.", "explanation": "C'est l'inverse : l'évaluation débute par une exploration large et ouverte avant de se focaliser sur des hypothèses précises."},
            {"letter": "B", "text": "Il filtre uniquement les symptômes physiques pour ne conserver que les éléments psychologiques.", "explanation": "Dans l'approche biopsychosociale et multidimensionnelle, les facteurs somatiques et sociaux sont intégrés et non éliminés."},
            {"letter": "C", "text": "Il commence par recueillir un spectre très large d'informations avant de resserrer progressivement son investigation vers la source du problème.", "explanation": "Selon Barlow et Durand (2007, citant Hawkins, 1979 et Peterson, 1968), le clinicien recueille d'abord de nombreuses informations sur une grande variété de fonctionnements avant d'affiner et de cibler progressivement la source du problème."},
            {"letter": "D", "text": "Il administre d'abord des tests projectifs afin de déterminer quel type d'entretien mener ensuite.", "explanation": "Les tests éventuels viennent compléter l'entretien clinique anamnestique initial, et non le précéder systématiquement."}
        ],
        "correct": ["C"],
        "explanation": "La métaphore de l'entonnoir (Barlow & Durand, 2007) illustre le passage progressif d'un recueil initial très large (multidimensionnel) vers une investigation de plus en plus ciblée permettant de cerner le problème central et de vérifier les hypothèses diagnostiques."
    },
    {
        "q_num": "QCM7-03",
        "question": "Quels éléments caractérisent une étude de cas en psychopathologie ?",
        "options": [
            {"letter": "A", "text": "L'intégration de différentes données recueillies sur le patient.", "explanation": "L'étude de cas se définit précisément comme l'intégration articulée des différentes données cliniques recueillies (Fischer & Tarquinio, 2006)."},
            {"letter": "B", "text": "L'observation de l'organisation de la personnalité du sujet.", "explanation": "Elle tient compte de différents niveaux d'observation et de compréhension, dont l'organisation de la personnalité du patient."},
            {"letter": "C", "text": "L'exclusion des aspects sémiologiques au profit d'une approche purement statistique.", "explanation": "L'étude de cas n'exclut nullement la sémiologie (elle ne s'y limite pas) et constitue une démarche clinique qualitative et intégrative plutôt que purement statistique."},
            {"letter": "D", "text": "La prise en compte du contexte de vie, incluant l'entourage et les événements passés et présents.", "explanation": "Elle resitue le problème de la personne dans son contexte de vie : relations avec l'environnement et l'entourage, événements présents et passés."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "D'après Fischer et Tarquinio (2006, polycopié p. 20), l'étude de cas intègre les diverses données recueillies au-delà des seuls signes sémiologiques pour resituer le trouble dans le contexte de vie du sujet (personnalité, entourage, événements passés et actuels)."
    },
    {
        "q_num": "QCM7-04",
        "question": "Un psychologue repère chez son patient une tristesse marquée et des troubles du sommeil, vérifie s'ils correspondent aux critères d'un épisode dépressif, puis cherche à comprendre comment son histoire familiale éclaire son mode de fonctionnement actuel. Quel est le troisième niveau de cette analyse psychopathologique ?",
        "options": [
            {"letter": "A", "text": "L'analyse anamnestique.", "explanation": "L'anamnèse est une méthode de recueil de l'histoire du sujet et de sa maladie ; les trois niveaux de l'élaboration clinique nommés dans le cours sont les analyses sémiologique, diagnostique et psychologique."},
            {"letter": "B", "text": "L'analyse comportementale.", "explanation": "L'évaluation comportementale cible les antécédents et conséquences d'un comportement dans un contexte donné, et non le 3e niveau général de l'analyse psychopathologique."},
            {"letter": "C", "text": "L'analyse psychologique.", "explanation": "Le polycopié (p. 20) distingue trois niveaux successifs dans l'analyse psychopathologique d'un cas : 1) l'analyse sémiologique (repérage des signes), 2) l'analyse diagnostique (critères d'un trouble), et 3) l'analyse psychologique (étude du mode de fonctionnement du sujet et de son histoire)."},
            {"letter": "D", "text": "L'analyse projective.", "explanation": "Les épreuves projectives sont une catégorie de tests et non l'intitulé du troisième niveau de l'analyse psychopathologique."}
        ],
        "correct": ["C"],
        "explanation": "L'analyse psychopathologique d'un cas s'articule en trois niveaux complémentaires : l'analyse sémiologique (tristesse, sommeil), l'analyse diagnostique (épisode dépressif) et l'analyse psychologique (compréhension du fonctionnement singulier et de l'histoire familiale)."
    },
    {
        "q_num": "QCM7-05",
        "question": "Pour mener son enquête clinique, le psychologue combine des méthodes qualitatives et quantitatives. Parmi les outils suivants, lesquels font partie des quatre grands piliers du recueil de données cliniques ?",
        "options": [
            {"letter": "A", "text": "Les tests et les échelles.", "explanation": "Les épreuves psychométriques, tests et échelles constituent le pilier quantitatif/standardisé majeur de l'évaluation psychologique."},
            {"letter": "B", "text": "L'examen de l'état mental.", "explanation": "L'examen de l'état mental (formel ou informel au cours de l'entretien) fait partie intégrante des quatre méthodes cliniques présentées dans le cours."},
            {"letter": "C", "text": "L'entretien clinique.", "explanation": "L'entretien clinique est l'outil qualitatif central au cœur de la pratique des psychologues et des psychiatres."},
            {"letter": "D", "text": "L'imagerie cérébrale fonctionnelle.", "explanation": "L'IRM fonctionnelle est un examen médical complémentaire et non l'un des quatre piliers méthodologiques du psychologue clinicien (qui sont : l'entretien clinique, l'examen de l'état mental, les tests/échelles et l'observation)."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Les quatre grands piliers méthodologiques de l'évaluation psychologique étudiés en CM3/TD3 sont : 1) l'entretien clinique, 2) l'examen de l'état mental, 3) les tests et échelles, et 4) l'observation directe du comportement."
    },
    {
        "q_num": "QCM7-06",
        "question": "Quelles fonctions essentielles remplit la prise de contact lors d'un entretien clinique à visée diagnostique ?",
        "options": [
            {"letter": "A", "text": "Établir une relation de confiance et l'alliance thérapeutique.", "explanation": "La prise de contact est le moment fondateur où se nouent la relation de confiance et l'alliance thérapeutique, déterminantes pour la qualité des informations recueillies et l'adhésion au soin."},
            {"letter": "B", "text": "Permettre au patient de verbaliser sa souffrance et sa demande.", "explanation": "Dans un premier temps narratif, l'entretien offre un espace d'écoute permettant au sujet d'exprimer sa plainte, sa souffrance et sa demande."},
            {"letter": "C", "text": "Recueillir et organiser les informations sur l'historique du problème pour dégager un sens.", "explanation": "L'entretien clinique permet de recueillir et d'organiser les informations sur les comportements, attitudes, émotions et l'historique du problème afin d'en dégager un sens (polycopié p. 21)."},
            {"letter": "D", "text": "Appliquer strictement une grille d'items fermés dès les premières secondes sans laisser place au récit.", "explanation": "Le cours souligne au contraire que l'entretien clinique à visée diagnostique est dans un premier temps narratif et ouvert à la parole du patient."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "D'emblée narrative, la prise de contact en entretien clinique vise à instaurer un climat de confiance et l'alliance thérapeutique, à accueillir la verbalisation de la souffrance/demande et à organiser les données sur l'histoire du problème pour leur donner sens."
    },
    {
        "q_num": "QCM7-07",
        "question": "Au cours d'un entretien, un clinicien ne s'intéresse pas seulement au contenu de la plainte du patient, mais aussi au fait que son récit est décousu et prononcé sur un ton monocorde. À quel aspect du repérage des signes pathologiques cela correspond-il ?",
        "options": [
            {"letter": "A", "text": "Aux facteurs déclenchants somatiques.", "explanation": "Les facteurs déclenchants somatiques concernent les événements physiques ou médicamenteux ayant précédé l'apparition du trouble."},
            {"letter": "B", "text": "À la forme et aux modalités du discours.", "explanation": "Outre les signes énoncés explicitement dans la plainte, de nombreux signes pathologiques sont repérés à travers la façon dont le discours est construit (récit décousu) et les éléments paraverbaux qui l'accompagnent (ton monocorde)."},
            {"letter": "C", "text": "À l'étalonnage psychométrique.", "explanation": "L'étalonnage concerne la cotation d'un test standardisé par rapport à un groupe de référence."},
            {"letter": "D", "text": "Aux antécédents sociodémographiques.", "explanation": "Les données sociodémographiques regroupent l'état civil, la situation familiale et la profession."}
        ],
        "correct": ["B"],
        "explanation": "Comme le précise la section sur l'examen mental (polycopié p. 23), le repérage sémiologique porte autant sur la forme et l'organisation du discours (continuité, prosodie, éléments accompagnant la parole) que sur son contenu manifeste."
    },
    {
        "q_num": "QCM7-08",
        "question": "À quel moment du processus d'évaluation un psychologue privilégie-t-il généralement un entretien non structuré (ouvert) ?",
        "options": [
            {"letter": "A", "text": "Uniquement lors de la passation d'échelles d'hétéro-évaluation auprès des enseignants.", "explanation": "Les échelles d'hétéro-évaluation (comme la CBCL) sont des questionnaires standardisés à items fermés, à l'opposé d'un entretien non structuré."},
            {"letter": "B", "text": "Lorsqu'il souhaite comparer les réponses du patient à des normes statistiques standardisées.", "explanation": "La comparaison à des normes statistiques relève des tests psychométriques étalonnés, non de l'entretien libre."},
            {"letter": "C", "text": "En toute fin d'évaluation, pour confirmer une hypothèse diagnostique très précise.", "explanation": "La vérification ciblée d'une hypothèse diagnostique précise relève de l'entretien structuré (fin de l'entonnoir)."},
            {"letter": "D", "text": "En tout début d'évaluation, pour laisser le patient aborder spontanément les thèmes qu'il souhaite.", "explanation": "Lorsqu'il débute le processus d'évaluation, le psychologue privilégie volontiers une plus grande ouverture afin de laisser la personne aborder librement les thèmes qui lui importent (polycopié p. 21)."}
        ],
        "correct": ["D"],
        "explanation": "Conformément à la logique en entonnoir, l'entretien non structuré (sans organisation préétablie) est privilégié au début du processus d'évaluation pour favoriser l'expression spontanée du patient."
    },
    {
        "q_num": "QCM7-09",
        "question": "Pourquoi de nombreux cliniciens expérimentés adoptent-ils l'entretien semi-structuré (semi-directif) ?",
        "options": [
            {"letter": "A", "text": "Il remplace à lui seul les tests d'intelligence et les examens neuropsychologiques.", "explanation": "Aucun entretien ne remplace la mesure psychométrique standardisée des fonctions cognitives ou exécutives lorsqu'un bilan est indiqué."},
            {"letter": "B", "text": "Il garantit d'explorer les thèmes essentiels d'un trouble grâce à une trame de questions tout en laissant au patient une liberté d'expression.", "explanation": "Avec l'expérience, beaucoup de cliniciens adoptent le style semi-structuré car sa standardisation partielle évite d'oublier des thèmes importants tout en préservant souplesse et liberté de parole (polycopié p. 21)."},
            {"letter": "C", "text": "Il permet au patient de diriger intégralement la séance sans aucune question prédéfinie.", "explanation": "L'absence totale de trame prédéfinie correspond à l'entretien non structuré (libre), et non à l'entretien semi-structuré."},
            {"letter": "D", "text": "Il élimine totalement le besoin de créer une alliance thérapeutique grâce à l'informatisation des questions.", "explanation": "L'entretien semi-structuré est conduit dans la relation clinique directe et requiert pleinement l'écoute empathique et l'alliance thérapeutique."}
        ],
        "correct": ["B"],
        "explanation": "L'entretien semi-structuré concilie rigueur et souplesse clinique : il s'appuie sur des questions formulées et testées couvrant les dimensions clés des troubles, tout en laissant au sujet la latitude de développer librement son vécu."
    },
    {
        "q_num": "QCM7-10",
        "question": "Un psychiatre souhaite vérifier avec certitude si un patient remplit les critères d'un trouble panique selon une nomenclature internationale. Quel type d'entretien est le plus adapté à cet objectif ?",
        "options": [
            {"letter": "A", "text": "Un entretien libre d'accueil non structuré.", "explanation": "Trop ouvert et non systématique, l'entretien non structuré risque d'omettre certains critères diagnostiques spécifiques d'une classification."},
            {"letter": "B", "text": "Un entretien structuré, tel que le SCID ou le MINI.", "explanation": "L'entretien structuré (ex. SCID pour le DSM, MINI) est spécifiquement conçu pour évaluer de façon systématique des critères précis et vérifier une hypothèse diagnostique (polycopié p. 21)."},
            {"letter": "C", "text": "Une observation informelle en milieu naturel.", "explanation": "Une observation informelle note globalement des comportements vus sans vérifier l'ensemble des critères diagnostiques d'une nomenclature."},
            {"letter": "D", "text": "Un test projectif comme le TAT.", "explanation": "Le TAT explore la dynamique psychique et les conflits inconscients, et non la présence critériologique d'un trouble panique au sens du DSM ou de la CIM."}
        ],
        "correct": ["B"],
        "explanation": "L'entretien structuré (tel que le MINI ou le SCID) suit un arbre décisionnel standardisé calqué sur les critères nosographiques internationaux, ce qui le rend optimal pour confirmer une hypothèse diagnostique précise."
    },
    {
        "q_num": "QCM7-11",
        "question": "Dans le cadre de l'entretien clinique anamnestique, en quoi consiste le « questionnement inductif » ?",
        "options": [
            {"letter": "A", "text": "Interpréter immédiatement les rêves du patient dès la phase d'accueil.", "explanation": "L'entretien anamnestique vise à retracer l'histoire du sujet et de sa pathologie, non à livrer des interprétations oniriques sauvages."},
            {"letter": "B", "text": "Laisser le patient deviner l'objectif du traitement sans lui poser aucune question.", "explanation": "L'anamnèse aborde au contraire des questions précises sur le motif de consultation, les antécédents et les habitudes de vie."},
            {"letter": "C", "text": "Suggérer au patient les symptômes qu'il devrait ressentir en fonction de l'hypothèse du clinicien.", "explanation": "Induire ou suggérer les réponses fausserait le recueil clinique ; le clinicien veille justement à ne jamais influencer les réponses du sujet."},
            {"letter": "D", "text": "Poser des questions précises pour aider le patient à s'exprimer sur son histoire sans pour autant influencer ses réponses.", "explanation": "Préambule de toute observation clinique, le questionnement inductif consiste à guider et soutenir la remémoration du patient par des questions précises tout en évitant d'induire ou de biaiser le contenu de ses réponses (polycopié p. 21-22)."}
        ],
        "correct": ["D"],
        "explanation": "Dans l'entretien anamnestique (polycopié p. 21-22), le questionnement inductif aide le patient à retracer précisément ses antécédents et l'historique de ses troubles (par ex. via des repères temporels neutres) sans jamais suggérer ni influencer ses réponses."
    },
    {
        "q_num": "QCM7-12",
        "question": "Lors de la deuxième étape du schéma-type de l'entretien anamnestique (description des problèmes actuels), quels éléments le clinicien recherche-t-il systématiquement pour retracer l'histoire de la pathologie ?",
        "options": [
            {"letter": "A", "text": "Les facteurs déclenchants éventuels (traumatisme, rupture, médicaments, difficultés professionnelles).", "explanation": "Le clinicien explore systématiquement les circonstances ou événements déclenchants (affectifs, physiques, médicamenteux, traumatiques, professionnels)."},
            {"letter": "B", "text": "Les résultats chiffrés obtenus à l'échelle de Wechsler durant l'enfance.", "explanation": "Un ancien score de QI ne fait pas partie des trois repères systématiques de l'histoire du symptôme actuel."},
            {"letter": "C", "text": "La date d'apparition précise ou des repères temporels marquants (fêtes, vacances, naissances).", "explanation": "À défaut d'une date exacte, le clinicien aide le sujet à situer le début du trouble à l'aide de jalons biographiques connus (fêtes de famille, vacances, naissance d'un enfant)."},
            {"letter": "D", "text": "L'évolution dans le temps (caractère permanent ou intermittent, aggravation).", "explanation": "Il précise si la problématique est continue ou intermittente, s'il y a aggravation de la fréquence ou de l'intensité, et quels facteurs modulent les manifestations."}
        ],
        "correct": ["A", "C", "D"],
        "explanation": "Dans le schéma-type de l'anamnèse (étape 2 : description des problèmes actuels, polycopié p. 22), l'histoire chronologique de la pathologie repose systématiquement sur trois points : la date d'apparition, les facteurs déclenchants et l'évolution dans le temps."
    },
    {
        "q_num": "QCM7-13",
        "question": "Parmi les éléments suivants, lesquels relèvent de la troisième étape de l'entretien anamnestique (données anamnestiques générales) ?",
        "options": [
            {"letter": "A", "text": "Les relations familiales, conjugales (y compris la vie sexuelle) et professionnelles.", "explanation": "La rubrique 3c explore l'entente conjugale et la vie sexuelle, les relations avec les enfants, le ménage, ainsi que l'entente et la satisfaction au travail."},
            {"letter": "B", "text": "La vérification immédiate de l'orientation spatio-temporelle du patient.", "explanation": "L'orientation spatio-temporelle et identitaire constitue la 5e catégorie de l'examen de l'état mental, et non l'étape 3 des données biographiques anamnestiques."},
            {"letter": "C", "text": "Les conditions socio-économiques, qui influencent les habitudes de vie.", "explanation": "La rubrique 3b porte sur les conditions socio-économiques, susceptibles de conditionner les habitudes de vie et de déclencher ou d'aggraver certaines pathologies."},
            {"letter": "D", "text": "L'histoire professionnelle et la philosophie de vie du patient.", "explanation": "La rubrique 3 couvre également le parcours professionnel (expériences et difficultés rencontrées), l'occupation du temps libre et les valeurs/philosophie de vie de la personne."}
        ],
        "correct": ["A", "C", "D"],
        "explanation": "La 3e étape du schéma-type anamnestique (polycopié p. 22 et CM3) regroupe l'histoire développementale, scolaire, sociale et familiale : antécédents personnels/familiaux, conditions socio-économiques, relations familiales/conjugales/professionnelles, parcours professionnel et philosophie de vie."
    },
    {
        "q_num": "QCM7-14",
        "question": "Lors de la cinquième étape de l'entretien anamnestique, pourquoi le psychologue s'intéresse-t-il aux données somatiques et aux traitements médicamenteux en cours ?",
        "options": [
            {"letter": "A", "text": "Parce que le psychologue doit modifier lui-même la posologie des médicaments psychiatriques du patient.", "explanation": "La prescription et l'ajustement posologique des médicaments relèvent exclusivement de la compétence médicale."},
            {"letter": "B", "text": "Parce que l'état physique altère la qualité de vie et que certains troubles somatiques ou médicaments ont un impact direct sur l'humeur et le trouble psychique.", "explanation": "Comme l'indique l'étape 5 du schéma-type (polycopié p. 22), certains problèmes médicaux ou médicaments peuvent contribuer au trouble psychologique, altérer la qualité de vie et retentir directement sur l'humeur."},
            {"letter": "C", "text": "Uniquement pour remplir les données sociodémographiques administratives du dossier.", "explanation": "Les données sociodémographiques correspondent à la 1re étape (état civil, profession, statut marital) et ont une tout autre fonction."},
            {"letter": "D", "text": "Afin de calculer l'âge mental du patient par rapport à son âge chronologique.", "explanation": "Le rapport âge mental / âge chronologique concerne les tests psychométriques d'intelligence, sans lien avec le recueil des données somatiques."}
        ],
        "correct": ["B"],
        "explanation": "Dans une perspective biopsychosociale (étape 5 de l'anamnèse, polycopié p. 22), l'investigation de l'état de santé physique et des prises médicamenteuses est indispensable car les affections somatiques et les traitements pharmacologiques interfèrent avec la qualité de vie et l'humeur."
    },
    {
        "q_num": "QCM7-15",
        "question": "Nevid, Rathus et Greene (2009) soulignent que l'entretien clinique bénéficie de l'illusion d'être une méthode simplement « intuitive ». Que mettent-ils en avant pour corriger cette idée reçue ?",
        "options": [
            {"letter": "A", "text": "L'entretien exige un véritable savoir-faire acquis à partir de théories formalisées et de la pratique clinique.", "explanation": "Citation directe du polycopié (p. 23) : l'entretien « nécessite un savoir-faire qui s'acquiert sur la base des théories qui formalisent l'entretien et, bien sûr, sur la pratique clinique »."},
            {"letter": "B", "text": "L'empathie nuit à la validité scientifique de la base de données recueillie durant la rencontre.", "explanation": "Au contraire, l'écoute empathique et le climat de confiance améliorent directement la validité des informations recueillies (Shea, 2005)."},
            {"letter": "C", "text": "L'entretien doit être entièrement remplacé par des questionnaires informatisés pour éviter la subjectivité.", "explanation": "L'entretien demeure l'outil irremplaçable de la rencontre clinique permettant au patient d'expliquer comment il perçoit son problème."},
            {"letter": "D", "text": "Seuls les médecins sont autorisés à conduire des entretiens cliniques en raison de leur complexité.", "explanation": "L'entretien clinique est au cœur de l'exercice professionnel tant des psychologues cliniciens que des psychiatres."}
        ],
        "correct": ["A"],
        "explanation": "Nevid, Rathus et Greene (2009) rappellent que l'aisance apparente d'un entretien clinique ne relève pas de la simple intuition ordinaire, mais d'une compétence technique rigoureuse adossée à des modèles théoriques formalisés et à l'expérience clinique."
    },
    {
        "q_num": "QCM7-16",
        "question": "Parmi les propositions suivantes, lesquelles figurent parmi les sept objectifs principaux de l'entretien d'évaluation clinique définis par Shea (2005) ?",
        "options": [
            {"letter": "A", "text": "Réunir une base de données valides et formuler une hypothèse diagnostique.", "explanation": "Correspond exactement aux objectifs 2 (« Réunir une base de données valides ») et 4 (« Effectuer une évaluation d'où découle une hypothèse diagnostique ») de Shea (2005)."},
            {"letter": "B", "text": "Réduire en partie l'anxiété du patient, lui donner espoir et s'assurer qu'il reviendra au rendez-vous suivant.", "explanation": "Correspond exactement aux objectifs 6 (« Réduire en partie l'anxiété du patient ») et 7 (« Lui donner espoir et s'assurer qu'il viendra au rendez-vous suivant ») de Shea (2005)."},
            {"letter": "C", "text": "Développer une compréhension évolutive du patient fondée sur l'empathie.", "explanation": "Correspond littéralement à l'objectif 3 défini par Shea (2005) — aux côtés de l'engagement dans l'alliance thérapeutique (1) et du plan de traitement approprié (5)."},
            {"letter": "D", "text": "Administrer un test de Rorschach dès la première rencontre pour valider l'alliance thérapeutique.", "explanation": "La passation d'un test projectif dès le premier entretien ne fait nullement partie des sept objectifs de l'entretien d'évaluation de Shea."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Les 7 objectifs de l'entretien d'évaluation selon Shea (2005, polycopié p. 23) sont : 1) alliance thérapeutique, 2) base de données valides, 3) compréhension évolutive fondée sur l'empathie, 4) hypothèse diagnostique, 5) plan de traitement approprié, 6) réduction de l'anxiété, 7) donner espoir et assurer la venue au rendez-vous suivant."
    },
    {
        "q_num": "QCM7-17",
        "question": "Dans quel ordre temporel Shea (2005) découpe-t-il le déroulement d'un entretien clinique ?",
        "options": [
            {"letter": "A", "text": "L'accueil, l'anamnèse, le test projectif, le diagnostic et la prescription.", "explanation": "Mélange des méthodes distinctes (tests projectifs) et un acte médical (prescription) étrangers au découpage séquentiel de l'entretien chez Shea."},
            {"letter": "B", "text": "L'introduction, l'ouverture, le corps, la clôture et la fin.", "explanation": "Shawn Christopher Shea (2005, La conduite de l'entretien psychiatrique) structure classiquement le déroulement temporel de l'entretien en cinq phases successives : 1) l'introduction, 2) l'ouverture, 3) le corps de l'entretien, 4) la clôture et 5) la fin."},
            {"letter": "C", "text": "La prise de contact, la passation d'échelles, la clôture et le suivi téléphonique.", "explanation": "La passation d'échelles et le suivi téléphonique ne constituent pas les étapes internes de l'entretien selon Shea."},
            {"letter": "D", "text": "L'observation non verbale, le questionnement directif, l'analyse fonctionnelle et la synthèse.", "explanation": "Il s'agit d'outils ou de techniques cliniques et non des cinq temps chronologiques décrits par Shea (2005)."}
        ],
        "correct": ["B"],
        "explanation": "Selon Shea (2005, CM3), tout entretien clinique d'évaluation traverse cinq phases chronologiques : l'introduction (accueil et mise en confiance), l'ouverture (question ouverte sur le motif), le corps de l'entretien (exploration structurée des thèmes), la clôture (synthèse, questions) et la fin (congé et suite convenue)."
    },
    {
        "q_num": "QCM7-18",
        "question": "Comment se définit l'examen de l'état mental selon Barlow et Durand (2007) et Bureau et al. (2013) ?",
        "options": [
            {"letter": "A", "text": "Un questionnaire papier-crayon rempli par les parents pour évaluer les troubles du comportement de l'enfant.", "explanation": "Cette définition correspond à une échelle d'hétéro-évaluation parentale telle que la CBCL (Child Behavior Checklist)."},
            {"letter": "B", "text": "Un bilan neurologique complet réalisé à l'aide de la figure de Rey.", "explanation": "La figure complexe de Rey est un test neuropsychologique évaluant les capacités visuo-constructives, la planification et la mémoire."},
            {"letter": "C", "text": "Une méthode d'association libre face à des taches d'encre ambiguës.", "explanation": "Cette description correspond au test projectif du Rorschach."},
            {"letter": "D", "text": "Une technique d'observation systématique du comportement permettant de capter le reflet non verbal de l'état mental durant l'entretien.", "explanation": "Définition exacte du polycopié (p. 23) combinant Barlow & Durand (2007 : « technique d'évaluation qui implique une observation systématique du comportement d'un individu ») et Bureau et al. (2013 : « observation du reflet de l'état mental de la personne s'exprimant de façon non verbale »)."}
        ],
        "correct": ["D"],
        "explanation": "Réalisé de façon formelle ou informelle pendant l'entretien clinique, l'examen de l'état mental consiste en une observation systématique des manifestations comportementales, verbales et non verbales reflétant le fonctionnement mental actuel du patient."
    },
    {
        "q_num": "QCM7-19",
        "question": "Lors d'une consultation, un patient porte des vêtements très inadaptés à la saison, garde une posture figée et ne sait ni quel jour nous sommes ni dans quelle ville il se trouve. Quelles sont les deux catégories de l'examen de l'état mental principalement mobilisées par ces observations ?",
        "options": [
            {"letter": "A", "text": "L'apparence et les comportements, ainsi que l'orientation.", "explanation": "L'habillement inadapté et la posture figée relèvent de « l'apparence et les comportements du patient », tandis que la méconnaissance de la date et du lieu relève de « l'orientation » spatio-temporelle (Barlow & Durand, 2007, polycopié p. 23)."},
            {"letter": "B", "text": "Les processus de pensée et le fonctionnement intellectuel.", "explanation": "Les processus de pensée concernent le rythme, la continuité et le contenu du discours ; le fonctionnement intellectuel concerne le vocabulaire et les capacités d'abstraction."},
            {"letter": "C", "text": "Les antécédents somatiques et la philosophie de vie.", "explanation": "Ces dimensions appartiennent à l'entretien anamnestique et non aux cinq catégories de l'examen de l'état mental."},
            {"letter": "D", "text": "L'humeur et l'affect, ainsi que l'anamnèse.", "explanation": "L'humeur et l'affect désignent l'état émotionnel prédominant et les affects accompagnant le discours ; l'anamnèse n'est pas une catégorie de l'examen mental."}
        ],
        "correct": ["A"],
        "explanation": "Parmi les 5 catégories de l'examen de l'état mental (Barlow & Durand, 2007), la tenue vestimentaire et la posture relèvent de « l'apparence et les comportements », et le repérage dans le temps et l'espace relève de « l'orientation »."
    },
    {
        "q_num": "QCM7-20",
        "question": "Un clinicien note que son patient utilise un vocabulaire très riche et manie aisément les métaphores et les concepts abstraits, mais que son discours saute sans transition logique d'un sujet à un autre (coq-à-l'âne) sur un débit très accéléré. Comment ces deux observations se répartissent-elles dans l'examen de l'état mental ?",
        "options": [
            {"letter": "A", "text": "Les métaphores relèvent des tests projectifs et le coq-à-l'âne relève de l'apparence.", "explanation": "Ces indices sont recueillis directement dans le discours lors de l'examen de l'état mental, indépendamment de tout test projectif ou de l'apparence physique."},
            {"letter": "B", "text": "Les deux observations appartiennent uniquement à la catégorie de l'affect.", "explanation": "L'affect concerne la tonalité émotionnelle exprimée sur l'instant, et non la richesse lexicale ni l'enchaînement formel des idées."},
            {"letter": "C", "text": "Le vocabulaire relève de l'orientation identitaire et le débit accéléré relève de l'humeur.", "explanation": "L'orientation identitaire concerne la conscience de sa propre identité et de celle de l'interlocuteur, tandis que le débit verbal caractérise le cours de la pensée."},
            {"letter": "D", "text": "Le vocabulaire et les métaphores relèvent du fonctionnement intellectuel, tandis que le débit et le coq-à-l'âne relèvent des processus de pensée.", "explanation": "D'après Barlow et Durand (2007, polycopié p. 23), le type de vocabulaire utilisé et le maniement des abstractions/métaphores renseignent sur le « fonctionnement intellectuel », tandis que le rythme (débit accéléré) et la continuité du discours (coq-à-l'âne) relèvent des « processus de pensée »."}
        ],
        "correct": ["D"],
        "explanation": "Dans la grille des 5 catégories de l'examen de l'état mental (polycopié p. 23), richesse du vocabulaire, abstractions et métaphores évaluent le fonctionnement intellectuel, alors que rythme, continuité et contenu du discours évaluent les processus de pensée."
    },
    {
        "q_num": "QCM7-21",
        "question": "Dans le cadre de l'examen de l'état mental, quelle est la différence entre l'humeur et l'affect ?",
        "options": [
            {"letter": "A", "text": "L'humeur est le sentiment prédominant et durable du patient, tandis que l'affect est l'émotion qui accompagne ses propos sur l'instant.", "explanation": "Distinction exacte du polycopié (p. 23) : l'humeur correspond au sentiment prédominant et soutenu de la personne, tandis que l'affect désigne le sentiment ou l'expression émotionnelle momentanée qui accompagne ce qu'elle dit."},
            {"letter": "B", "text": "L'humeur est toujours mesurée par un test biologique, tandis que l'affect est mesuré par le MMPI.", "explanation": "Humeur et affect sont tous deux évalués cliniquement dans l'examen de l'état mental (aucun marqueur biologique ne mesure l'humeur)."},
            {"letter": "C", "text": "L'humeur concerne uniquement les enfants, tandis que l'affect ne s'observe que chez l'adulte.", "explanation": "Les deux notions s'observent à tous les âges de la vie."},
            {"letter": "D", "text": "L'humeur désigne les idées délirantes, tandis que l'affect désigne le rythme de la parole.", "explanation": "Les idées délirantes (contenu du discours) et le rythme de la parole relèvent tous deux de la catégorie des processus de pensée."}
        ],
        "correct": ["A"],
        "explanation": "L'examen de l'état mental distingue l'humeur (climat thymique de fond, sentiment prédominant et durable du sujet) et l'affect (réactivité émotionnelle immédiate accompagnant le discours et pouvant être congruente ou discordante)."
    },
    {
        "q_num": "QCM7-22",
        "question": "Quelles exigences scientifiques et déontologiques encadrent la pratique des tests psychologiques ?",
        "options": [
            {"letter": "A", "text": "L'utilisation d'un étalonnage permettant de situer le score d'un individu par rapport à une population de référence.", "explanation": "La cotation d'un test psychométrique repose sur un étalonnage permettant de positionner le résultat individuel par rapport à un groupe normatif de référence."},
            {"letter": "B", "text": "Le respect de procédures standardisées garantissant des conditions uniformes (temps alloué, consignes, correction).", "explanation": "La standardisation impose l'uniformité rigoureuse des conditions de passation (temps imparti, directives/consignes, matériel et règles de cotation)."},
            {"letter": "C", "text": "La possibilité d'adapter librement les consignes et le temps imparti selon l'intuition du clinicien.", "explanation": "Modifier librement les consignes ou le temps alloué rompt la standardisation et invalide toute comparaison à l'étalonnage."},
            {"letter": "D", "text": "Une formation spécialisée et un comportement éthique lors de la passation, de l'interprétation et de la restitution des résultats.", "explanation": "La passation de tests est un acte professionnel exigeant une formation spécifique et une posture éthique à chaque étape : passation, interprétation et communication des résultats (polycopié p. 24)."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "Outils scientifiques d'investigation (polycopié p. 24), les tests psychologiques requièrent formation spécialisée, rigueur éthique (passation, interprétation, restitution), standardisation stricte des consignes/temps, étalonnage, validité et fidélité."
    },
    {
        "q_num": "QCM7-23",
        "question": "Un chercheur conçoit un nouveau questionnaire censé évaluer l'anxiété. Lors des essais, un même participant obtient exactement le même score à trois reprises à une semaine d'intervalle, mais l'analyse montre que les questions mesurent en réalité la fatigue physique plutôt que l'anxiété. Quelle qualité psychométrique fait défaut à ce test ?",
        "options": [
            {"letter": "A", "text": "La validité, car le test ne mesure pas ce qu'il prétend mesurer.", "explanation": "La validité désigne le degré de pertinence du test à mesurer effectivement le construit qu'il prétend mesurer (ici l'anxiété et non la fatigue physique)."},
            {"letter": "B", "text": "La projectivité, car les items ne sont pas assez ambigus.", "explanation": "Un questionnaire psychométrique d'anxiété n'a pas vocation à être un test projectif ambigu."},
            {"letter": "C", "text": "L'alliance thérapeutique, car le patient a dû passer le test trois fois.", "explanation": "Le re-test expérimental sert à vérifier la stabilité temporelle (fidélité test-retest) et ne constitue pas une propriété psychométrique nommée alliance."},
            {"letter": "D", "text": "La fidélité, car les scores ne sont pas suffisamment variables.", "explanation": "La fidélité désigne justement la constance du test à fournir la même mesure lors de passations répétées : ici, obtenir trois fois le même score prouve au contraire une excellente fidélité !"}
        ],
        "correct": ["A"],
        "explanation": "Ce questionnaire possède une forte fidélité (constance de la mesure lors du test-retest) mais manque de validité (degré de pertinence d'un outil à mesurer réellement ce qu'il est censé mesurer, polycopié p. 24)."
    },
    {
        "q_num": "QCM7-24",
        "question": "Quel est le principe commun aux tests projectifs tels que le Rorschach, le TAT ou le Patte Noire ?",
        "options": [
            {"letter": "A", "text": "Évaluer les séquelles d'un traumatisme crânien sur la planification des tâches.", "explanation": "Cet objectif relève des tests neuropsychologiques (évaluation des fonctions exécutives après lésion cérébrale)."},
            {"letter": "B", "text": "Comparer l'âge mental à l'âge chronologique à travers des tâches de logique et de mémoire.", "explanation": "Ce principe correspond aux tests psychométriques d'intelligence."},
            {"letter": "C", "text": "Proposer une longue série d'énoncés auxquels il faut répondre uniquement par Vrai ou Faux.", "explanation": "Ce format correspond aux inventaires objectifs de personnalité de type MMPI."},
            {"letter": "D", "text": "Présenter un matériel ambigu ou des images sur lesquels la personne projette des contenus psychiques et des désirs inconscients.", "explanation": "Définition exacte du polycopié (p. 24) : les tests projectifs (Rorschach, TAT, Patte Noire) sollicitent l'association libre face à un matériel peu structuré ou des planches figuratives afin de permettre la projection de contenus psychiques et de désirs inconscients."}
        ],
        "correct": ["D"],
        "explanation": "Appuyés sur l'hypothèse psychanalytique de l'inconscient, les tests projectifs (Rorschach, TAT, Patte Noire) utilisent des stimuli ambigus ou des scènes imagées sur lesquels le sujet projette sa dynamique pulsionnelle, ses conflits et ses mécanismes de défense."
    },
    {
        "q_num": "QCM7-25",
        "question": "Sur quel principe repose le MMPI (Minnesota Multiphasic Personality Inventory) ?",
        "options": [
            {"letter": "A", "text": "Sur des énoncés Vrai/Faux permettant d'identifier une tendance cognitive et une prédiction comportementale, basés sur les réponses de groupes cliniques.", "explanation": "Définition exacte du polycopié (p. 24) : le MMPI est un test de personnalité composé d'une série d'énoncés Vrai/Faux fondés sur l'observation empirique que les individus partageant un même trouble tendent à y répondre de manière similaire."},
            {"letter": "B", "text": "Sur l'interprétation libre de planches représentant des taches d'encre symétriques.", "explanation": "Il s'agit du test projectif du Rorschach."},
            {"letter": "C", "text": "Sur la copie de mémoire d'une figure géométrique complexe.", "explanation": "Il s'agit du test neuropsychologique de la figure complexe de Rey."},
            {"letter": "D", "text": "Sur le repérage de comportements problématiques chez l'enfant par ses parents ou ses enseignants.", "explanation": "Il s'agit de la CBCL (Child Behavior Checklist), échelle d'hétéro-évaluation pédiatrique."}
        ],
        "correct": ["A"],
        "explanation": "Contrairement aux épreuves projectives, le MMPI est un inventaire psychométrique objectif de personnalité reposant sur une série d'items Vrai/Faux étalonnés empiriquement auprès de groupes cliniques de référence (polycopié p. 24)."
    },
    {
        "q_num": "QCM7-26",
        "question": "Quelles affirmations concernant les tests d'intelligence (et notamment les échelles de Wechsler) sont exactes ?",
        "options": [
            {"letter": "A", "text": "Les tests de Wechsler se déclinent selon l'âge : WPPSI (pré-scolaire), WISC (âge scolaire) et WAIS (adultes).", "explanation": "Les trois échelles de Wechsler couvrent chaque tranche d'âge : WPPSI pour le pré-scolaire, WISC pour l'enfant d'âge scolaire et WAIS pour l'adulte."},
            {"letter": "B", "text": "Ils évaluent des tâches cognitives telles que l'attention, la perception, la mémoire, le raisonnement et la compréhension du langage.", "explanation": "Liste exacte des fonctions cognitives évaluées par les tests d'intelligence mentionnée dans le polycopié (p. 24)."},
            {"letter": "C", "text": "Ils sont uniquement utilisés lorsque l'on suspecte une lésion cérébrale traumatique.", "explanation": "Ce sont les tests neuropsychologiques qui ciblent spécifiquement les répercussions d'une lésion ou pathologie cérébrale ; les échelles de Wechsler ont un champ d'application clinique et développemental beaucoup plus large."},
            {"letter": "D", "text": "Le QI est de 100 lorsque l'âge mental correspond à l'âge chronologique.", "explanation": "Rappel historique et psychométrique figurant littéralement dans le polycopié (p. 24) : la moyenne de référence du QI est fixée à 100 lorsque la performance correspond à celle attendue pour l'âge chronologique."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "Les tests d'intelligence (polycopié p. 24) évaluent diverses fonctions cognitives (attention, perception, mémoire, raisonnement, langage) avec une moyenne centrée à 100, et se déclinent chez Wechsler en WPPSI (pré-scolaire), WISC (scolaire) et WAIS (adulte)."
    },
    {
        "q_num": "QCM7-27",
        "question": "À la suite d'un accident vasculaire cérébral, un patient présente des difficultés à planifier ses actions quotidiennes et à encoder de nouvelles informations. Quelle famille de tests le psychologue utilisera-t-il prioritairement pour évaluer ces atteintes ?",
        "options": [
            {"letter": "A", "text": "Les tests projectifs, tels que le Patte Noire.", "explanation": "Le test de Patte Noire explore les conflits affectifs inconscients (notamment chez l'enfant) et non les déficits cognitifs post-AVC."},
            {"letter": "B", "text": "Les échelles d'anxiété sociale, telles que l'échelle de Liebowitz.", "explanation": "L'échelle de Liebowitz évalue spécifiquement la phobie sociale."},
            {"letter": "C", "text": "Les tests neuropsychologiques, tels que la figure de Rey.", "explanation": "Adossés aux neurosciences, les tests neuropsychologiques (ex. figure de Rey) évaluent précisément les conséquences d'une lésion cérébrale (AVC, traumatisme, maladie) sur les fonctions cognitives (perception, encodage mnésique) et exécutives (planification, résolution de problèmes)."},
            {"letter": "D", "text": "Les entretiens non structurés d'accueil.", "explanation": "Un entretien libre ne permet pas d'objectiver ni de quantifier de manière standardisée des troubles de l'encodage et des fonctions exécutives."}
        ],
        "correct": ["C"],
        "explanation": "Lorsqu'une atteinte cérébrale est connue ou suspectée (ici un AVC), le psychologue recourt aux tests neuropsychologiques (comme la figure complexe de Rey) pour objectiver les déficits cognitifs (encodage) et exécutifs (planification) (polycopié p. 24)."
    },
    {
        "q_num": "QCM7-28",
        "question": "Parmi les outils suivants, lesquels sont des échelles d'auto ou d'hétéro-évaluation ciblant des troubles ou des populations spécifiques ?",
        "options": [
            {"letter": "A", "text": "Le TAT (Thematic Apperception Test), qui mesure le QI verbal.", "explanation": "Double erreur : le TAT est un test projectif thématique (planches figuratives) et il ne mesure nullement le QI verbal."},
            {"letter": "B", "text": "La CBCL (Child Behavior Checklist), pouvant être complétée par les parents ou les enseignants.", "explanation": "La CBCL est un questionnaire d'hétéro-évaluation rempli par les parents ou les enseignants pour repérer les comportements problématiques chez l'enfant (polycopié p. 24)."},
            {"letter": "C", "text": "L'échelle de phobie sociale de Liebowitz et l'EDI (Eating Disorder Inventory) chez l'adulte.", "explanation": "Ces échelles cliniques ciblent respectivement des troubles spécifiques chez l'adulte : l'anxiété/phobie sociale (Liebowitz) et les troubles des conduites alimentaires (EDI)."},
            {"letter": "D", "text": "La VABS (Vineland Adaptive Behavior Scale) et l'ADOS (Autism Diagnostic Observation Schedule) chez l'enfant.", "explanation": "Citées explicitement dans le polycopié (p. 24) parmi les échelles d'évaluation spécifiques à l'enfant (comportement adaptatif pour la Vineland/VABS, autisme pour l'ADOS)."}
        ],
        "correct": ["B", "C", "D"],
        "explanation": "Les échelles d'auto- et d'hétéro-évaluation ciblent des troubles précis (Liebowitz pour la phobie sociale, EDI pour les TCA) ou des populations spécifiques comme l'enfant (VABS/Vineland, ADOS, CBCL complétée par parents ou enseignants)."
    },
    {
        "q_num": "QCM7-29",
        "question": "Selon Norimatsu et Pigem (2008), quels sont les intérêts et avantages majeurs de l'observation directe du comportement par rapport à l'entretien ?",
        "options": [
            {"letter": "A", "text": "Elle permet de connaître avec précision les antécédents médicaux familiaux sur trois générations.", "explanation": "La reconstitution des antécédents familiaux transgénérationnels relève de l'entretien anamnestique et non de l'observation directe."},
            {"letter": "B", "text": "Elle est particulièrement pertinente auprès des jeunes enfants ou des personnes ayant des difficultés d'expression verbale.", "explanation": "Souligné dans le polycopié (p. 25) : l'observation s'avère parfois beaucoup plus pertinente que l'entretien, notamment auprès des enfants ou des sujets en difficulté pour s'exprimer verbalement."},
            {"letter": "C", "text": "Elle permet une analyse rigoureuse grâce à une grille de cotation et une vérification par plusieurs expérimentateurs.", "explanation": "Lorsqu'elle est formelle (comportements spécifiques, observables et mesurables), l'observation autorise un codage rigoureux via une grille de cotation et un accord inter-juges entre plusieurs observateurs."},
            {"letter": "D", "text": "Elle permet d'étudier simultanément les interactions verbales et non verbales ainsi que l'enchaînement de plusieurs comportements.", "explanation": "Elle donne directement accès aux dynamiques d'interactions verbales et non verbales in situ ainsi qu'à la séquence temporelle des comportements."}
        ],
        "correct": ["B", "C", "D"],
        "explanation": "D'après Norimatsu et Pigem (2008, polycopié p. 25), l'observation directe complète avantageusement l'entretien : adaptée aux jeunes enfants et aux sujets peu verbaux, elle saisit les interactions verbales/non verbales et les séquences comportementales avec une cotation inter-juges rigoureuse."
    },
    {
        "q_num": "QCM7-30",
        "question": "Un thérapeute demande à un patient souffrant de crises d'angoisse de noter chaque jour dans un carnet ce qu'il faisait juste avant l'apparition d'une crise (comportement cible) et ce qui s'est passé juste après. Quelles deux modalités d'observation sont combinées dans cette consigne ?",
        "options": [
            {"letter": "A", "text": "L'analyse fonctionnelle (antécédents et conséquences) et l'auto-observation (self-monitoring).", "explanation": "Repérer ce qui précède et ce qui suit un comportement cible correspond à l'évaluation comportementale / analyse fonctionnelle (antécédents et conséquences), et le fait que le patient recueille lui-même ces observations au quotidien définit l'auto-observation ou self-monitoring (polycopié p. 25)."},
            {"letter": "B", "text": "L'observation en situation simulée et le test projectif.", "explanation": "Les crises sont relevées dans la vie quotidienne naturelle du sujet (et non en jeu de rôle simulé) sans aucun matériel projectif."},
            {"letter": "C", "text": "L'entretien structuré et la cotation par plusieurs expérimentateurs.", "explanation": "Le relevé est effectué par le patient seul dans son milieu quotidien, hors entretien et sans observateurs externes multiples."},
            {"letter": "D", "text": "L'examen de l'état mental et l'hétéro-évaluation parentale.", "explanation": "Il ne s'agit ni d'une observation non verbale menée par le clinicien en séance, ni d'un questionnaire rempli par un proche."}
        ],
        "correct": ["A"],
        "explanation": "Cette consigne articule l'évaluation comportementale / analyse fonctionnelle (cibler un comportement et identifier ses antécédents et ses conséquences en contexte) et l'auto-observation (self-monitoring) réalisée par le patient lui-même (polycopié p. 25)."
    }
]


def main():
    # 1. Register the document in 304/config.json
    config_path = os.path.join(UE_304_DIR, "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    docs = cfg.get("official_documents", [])
    if not any(d.get("id") == DOC_CONFIG["id"] for d in docs):
        docs.append(DOC_CONFIG)
        cfg["official_documents"] = docs
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
        print(f"✓ Added document '{DOC_NAME}' to 304/config.json (total: {len(docs)} docs)")

    # 2. Append the 30 QCMs to 304/data/questions_database.json
    qcm_path = os.path.join(DATA_DIR, "questions_database.json")
    with open(qcm_path, "r", encoding="utf-8") as f:
        qcms = json.load(f)

    existing_keys = {(q.get("document"), str(q.get("q_num"))) for q in qcms}
    next_id = max((q["id"] for q in qcms if isinstance(q.get("id"), int)), default=0) + 1

    added = 0
    for item in RAW_QUESTIONS:
        key = (DOC_NAME, str(item["q_num"]))
        if key in existing_keys:
            continue
        qcms.append({
            "id": next_id,
            "document": DOC_NAME,
            "source": "QCM 7 – Méthode clinique pour l'évaluation psychologique (Partie 2 – CM3/TD3)",
            "q_num": str(item["q_num"]),
            "theme": THEME_P2_METHODES,
            "question": item["question"],
            "options": item["options"],
            "correct": item["correct"],
            "type": "qcm",
            "correction_source_type": "syllabus",
            "correction_source": "Polycopié Partie 2 & CM3/TD3",
            "correction_source_detail": "PY00304T Partie 2 – Les méthodes en psychologie (p. 20-25, A. Rousseau & N. Séjourné)",
            "explanation": item["explanation"]
        })
        existing_keys.add(key)
        next_id += 1
        added += 1

    with open(qcm_path, "w", encoding="utf-8") as f:
        json.dump(qcms, f, indent=2, ensure_ascii=False)
    print(f"✓ Added {added} QCMs to 304/data/questions_database.json (total: {len(qcms)} QCMs)")


if __name__ == "__main__":
    main()
