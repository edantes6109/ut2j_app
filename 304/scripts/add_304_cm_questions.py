#!/usr/bin/env python3
"""Add 18 QCMs and 2 open questions directly based on CM 1 (2025), CM 3-4, and CM 5 for UE 304.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UE_304_DIR = os.path.join(ROOT, "304")
DATA_DIR = os.path.join(UE_304_DIR, "data")

DOC_NAME = "CM 1, 3, 4 & 5 (Cours Magistraux) – Harrati & Vavassori"
DOC_SOURCE = "CM 1 (2025), CM 3-4 & CM 5 (S. Harrati & D. Vavassori, UT2J)"
DOC_DETAIL = "Diaporamas & notes des Cours Magistraux L2 (CM 1, CM 3-4, CM 5)"

NEW_QCMS = [
    # =========================================================================
    # CM 1 (2025) : Épistémologie, Tendances, Weisberg (2008), Freud (1938)
    # =========================================================================
    {
        "id": 146,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM1-01",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Dans le CM 1, quelle distinction oppose la « tendance naturaliste » à la « tendance humaniste » en psychologie clinique ?",
        "options": [
            {
                "letter": "A",
                "text": "La tendance naturaliste est objectivante, privilégie une clinique instrumentale et se rapproche du modèle des sciences de la nature.",
                "explanation": "La tendance naturaliste vise l'objectivation des faits psychiques via des instruments standardisés, sur le modèle des sciences de la nature."
            },
            {
                "letter": "B",
                "text": "La tendance humaniste est subjectivante, vise une compréhension de la personne à partir de la clinique de la parole et s'appuie sur la psychanalyse et la phénoménologie.",
                "explanation": "La tendance humaniste — dont relève explicitement l'enseignement de S. Harrati et D. Vavassori — privilégie la subjectivité et la clinique de la parole."
            },
            {
                "letter": "C",
                "text": "L'enseignement de psychologie clinique et psychopathologie clinique de L2 (Harrati & Vavassori) relève de la tendance naturaliste.",
                "explanation": "Le CM 1 précise explicitement que cet enseignement relève de la tendance humaniste de la clinique, et non de la tendance naturaliste."
            },
            {
                "letter": "D",
                "text": "La conception du symptôme inspirée de la clinique médicale psychiatrique l'envisage comme le signe d'un dysfonctionnement objectif, là où la psychanalyse y voit la marque du sujet et une fonction dans sa structure subjective.",
                "explanation": "Le CM 1 oppose la lecture médicale (signe objectif, classification critériologique athéorique) à la lecture psychanalytique (fonction singulière du symptôme)."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slides 11-12)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le CM 1 distingue deux traditions issues du clivage historique de la psychologie clinique : la tendance naturaliste (objectivante, instrumentale, médicale) et la tendance humaniste (subjectivante, clinique de la parole, psychanalytique/phénoménologique), à laquelle se rattache ce cours."
    },
    {
        "id": 147,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM1-02",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Selon l'étude de Weisberg et al. (2008) « The seductive allure of neuroscience explanations » présentée dans le CM 1, quel biais affecte l'évaluation des explications psychologiques ?",
        "options": [
            {
                "letter": "A",
                "text": "Chez les novices et les étudiants, le simple ajout d'informations neuroscientifiques logiquement inutiles rend les explications — surtout les mauvaises — nettement plus convaincantes.",
                "explanation": "Weisberg et al. (2008) montrent que des détails neuroscientifiques non pertinents (« détails séduisants ») trompent les novices en donnant une illusion de solidité aux mauvaises explications."
            },
            {
                "letter": "B",
                "text": "Suivre un semestre de cours de neurosciences suffit à immuniser complètement les étudiants contre cet effet de séduction.",
                "explanation": "L'étude montre précisément les limites de la formation : suivre un semestre de cours de neurosciences ne suffit pas à corriger ce biais chez les étudiants."
            },
            {
                "letter": "C",
                "text": "Chez les experts, cet effet disparaît et ils jugent même certaines bonnes explications moins satisfaisantes lorsqu'elles sont « polluées » par des détails neuroscientifiques inutiles.",
                "explanation": "Les experts détectent l'absence de valeur explicative de ces ajouts et pénalisent les explications inutilement alourdies par du jargon neuroscientifique."
            },
            {
                "letter": "D",
                "text": "Ce biais expose les non-experts (justice, éducation, politique) au risque d'être indûment influencés par des arguments « neuro » réductionnistes et de rejeter d'autres approches cliniques.",
                "explanation": "Le CM 1 souligne l'enjeu sociétal et épistémologique : l'attrait trompeur des explications réductionnistes peut conduire à discréditer les approches cliniques non biologiques."
            }
        ],
        "correct": ["A", "C", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slides 14-15)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Dans le CM 1, l'étude de Weisberg et al. (2008) illustre le piège des « détails séduisants » et du réductionnisme biologique : les novices (même après un semestre de neurosciences) surestiment la valeur des mauvaises explications dès qu'elles contiennent du jargon neuroscientifique, contrairement aux experts."
    },
    {
        "id": 148,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM1-03",
        "theme": "P1 – Ch.1 (1.2) Apports de la psychanalyse à la psychologie clinique",
        "question": "Au regard des enjeux épistémologiques et de la posture clinique développés dans le CM 1 (Chagnon, 2014 ; Missonnier, 2013), quelles propositions sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "La psychologie clinique doit éviter à la fois l'enfermement doctrinal (référence exclusive à un modèle) et l'éclectisme théorique sans rigueur épistémologique.",
                "explanation": "La slide 13 du CM 1 met en garde contre ces deux écueils symétriques : le dogmatisme d'un enfermement doctrinal et le mélange incohérent d'un éclectisme théorique."
            },
            {
                "letter": "B",
                "text": "Selon Chagnon (2014), la posture clinique relève de l'écoute des associations verbales et non verbales du sujet, mais aussi des propres associations du psychologue coproduites dans le cadre.",
                "explanation": "Pour Chagnon (2014), l'examen clinique est une rencontre intersubjective mobilisant la résonance associative du clinicien lui-même."
            },
            {
                "letter": "C",
                "text": "Selon Missonnier (2013), la psychologie clinique d'orientation psychanalytique offre un espace/cadre de rencontre visant la mise en sens de la conflictualité consciente et inconsciente.",
                "explanation": "Missonnier (2013) définit la psychologie clinique par ce cadre de rencontre articulant réalité psychique intrapsychique et intersubjective."
            },
            {
                "letter": "D",
                "text": "La psychologie clinique et la psychanalyse sont une seule et même discipline rigoureusement identique.",
                "explanation": "La slide 8 du CM 1 rappelle d'emblée : « La psychanalyse ne doit pas être confondue avec la psychologie clinique. Il s'agit de deux disciplines différentes. »"
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slides 8, 13, 16, 18)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le CM 1 distingue nettement psychologie clinique et psychanalyse tout en précisant leurs apports réciproques : refus de l'enfermement doctrinal comme de l'éclectisme, rencontre intersubjective (Chagnon, 2014) et mise en sens de la conflictualité dans un cadre d'écoute (Missonnier, 2013)."
    },
    {
        "id": 149,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM1-04",
        "theme": "P1 – Ch.1 (1.4) Aspect psychogénétique : stades et Œdipe",
        "question": "Dans le CM 1 (slide sur l'« Abrégé de psychanalyse », 1938), quel constat Freud dresse-t-il à la fin de son œuvre au sujet de la différence des sexes et de la bisexualité psychologique ?",
        "options": [
            {
                "letter": "A",
                "text": "La psychanalyse a définitivement résolu l'énigme biologique de l'existence de deux sexes grâce à la théorie du complexe d'Œdipe.",
                "explanation": "Freud écrit au contraire que la psychanalyse « n'a contribué en rien à résoudre ce problème qui est sans doute tout entier d'ordre biologique »."
            },
            {
                "letter": "B",
                "text": "Freud constate la « mobilité de la libido » (facilité avec laquelle elle passe d'un objet à l'autre) et le fait que « le corps tout entier est érogène ».",
                "explanation": "Cette mobilité libidinale et l'érogénéité globale du corps montrent que le sexuel humain ne se laisse pas enfermer dans des repères rigides."
            },
            {
                "letter": "C",
                "text": "Le fait de la bisexualité psychologique pèse sur les recherches psychanalytiques et rend toute description simple difficile.",
                "explanation": "Freud souligne que la différence des sexes et la bisexualité psychologique ne constituent pas des repères fixes et fiables."
            },
            {
                "letter": "D",
                "text": "Le corps, le sexe et la sexualité restent « trop indisciplinés » pour relever simplement de bi-catégories fixes.",
                "explanation": "C'est la conclusion explicite de la slide 33 du CM 1 sur la lecture freudienne tardive (1938)."
            }
        ],
        "correct": ["B", "C", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slide 33)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Dans l'Abrégé de psychanalyse (1938, cité en slide 33 du CM 1), Freud reconnaît la limite biologique de la psychanalyse face à l'énigme de la différence des sexes, insistant sur la bisexualité psychique, la mobilité de la libido et l'indiscipline du sexuel face aux bi-catégories rigides."
    },

    # =========================================================================
    # CM 3 & 4 : Processus/Organisation/Structure, Névroses (Hystérie, TOC, Phobie)
    # =========================================================================
    {
        "id": 150,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM34-01",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "Dans le CM 3-4 (page 8 : « Processus, organisation et structure psychiques »), comment s'articulent ces trois niveaux de description du fonctionnement psychique ?",
        "options": [
            {
                "letter": "A",
                "text": "Les processus psychiques désignent « ce qui se passe » : les opérations dynamiques observables qui transforment, déplacent ou régulent les excitations (ex : refoulement, projection, déplacement).",
                "explanation": "Les processus sont les opérations dynamiques élémentaires directement observables dans le fonctionnement clinique."
            },
            {
                "letter": "B",
                "text": "L'organisation psychique désigne « comment cela s'agence » : l'agencement relativement cohérent des processus, conflits, défenses et angoisses à un moment donné (plus ou moins souple ou stable).",
                "explanation": "L'organisation renvoie à l'équilibre et aux modalités de compromis défensifs repérables à un moment donné."
            },
            {
                "letter": "C",
                "text": "La structure psychique désigne « ce qui organise durablement » : le mode d'organisation profond, relativement stable, constituant un repère métapsychologique et non un simple diagnostic.",
                "explanation": "La structure donne sa cohérence générale durable au fonctionnement et détermine ses modalités potentielles de décompensation."
            },
            {
                "letter": "D",
                "text": "Les processus psychiques sont totalement invisibles en clinique, tandis que la structure est un simple diagnostic descriptif du DSM.",
                "explanation": "C'est l'inverse : les processus sont observables dans le fonctionnement clinique, et la structure est un repère métapsychologique (non réductible à un diagnostic DSM)."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Page 8)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La lecture clinique enseignée dans le CM 3-4 distingue trois niveaux emboîtés : les processus observables (« ce qui se passe »), l'organisation (« comment cela s'agence » à un moment donné) et la structure (« ce qui organise durablement » et oriente les modalités de décompensation)."
    },
    {
        "id": 151,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM34-02",
        "theme": "P1 – Ch.3 (3.1) Définition de la psychopathologie",
        "question": "D'après le CM 3-4, quelles distinctions fondent les deux niveaux d'analyse complémentaires de la psychopathologie et les conceptions du normal et du pathologique ?",
        "options": [
            {
                "letter": "A",
                "text": "Le niveau de description relève de l'identification des signes concrets permettant de reconnaître un trouble ; le niveau d'explication vise l'étiologie (« pourquoi ? ») et la pathogénie (« comment ? »).",
                "explanation": "Le CM 3-4 (page 5) définit précisément la description (phénomènes concrets) et l'explication (étiologie = pourquoi, pathogénie = comment)."
            },
            {
                "letter": "B",
                "text": "La conception discontinuiste oppose nettement le normal et le pathologique (point de vue médical), tandis que la conception continuiste (inspirée de la psychanalyse) postule un continuum sans rupture nette.",
                "explanation": "Dans la conception continuiste psychanalytique, santé et pathologie partagent les mêmes mécanismes psychiques à des degrés d'intensité et d'équilibre différents."
            },
            {
                "letter": "C",
                "text": "La perception du normal et du pathologique est entièrement indépendante du contexte social, économique et culturel du sujet.",
                "explanation": "Le CM 3-4 (page 6) rappelle que la perception du normal et du pathologique est assujettie au contexte social, économique et culturel du clinicien et surtout du sujet."
            },
            {
                "letter": "D",
                "text": "La psychopathologie clinique psychanalytique permet de relever, d'analyser et d'interpréter les éléments qui s'échangent dans la relation avec le sujet (attitudes et contre-attitudes).",
                "explanation": "Elle s'appuie sur la dynamique relationnelle concrète (transfert/contre-transfert, attitudes et contre-attitudes)."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 4-6)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La psychopathologie articule description sémiologique et explication étiopathogénique (pourquoi / comment). Contrairement au modèle médical discontinuiste, la psychopathologie psychanalytique adopte une perspective continuiste et contextualisée, attentive aux mouvements relationnels."
    },
    {
        "id": 152,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM34-03",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Selon le CM 3-4 (pages 12-15), que caractérisent les décompensations névrotiques et l'évolution contemporaine du concept d'« hystérie » ?",
        "options": [
            {
                "letter": "A",
                "text": "Lors de la décompensation névrotique, la perte de contrôle de l'angoisse oriente le sujet vers le repli ou l'activisme pathologique (moteur, mental, fantasmatique ou interprétatif), qui restent ses seuls moyens de rester « socialisé ».",
                "explanation": "Le CM 3-4 précise que ces transformations de l'angoisse permettent malgré tout au sujet névrotique de maintenir son lien social."
            },
            {
                "letter": "B",
                "text": "Dans les classifications médicales (DSM, CIM), le terme « hystérie » a été abandonné au profit des troubles de conversion, somatoformes, dissociatifs ou à symptôme somatique.",
                "explanation": "Le mot « hystérie », jugé trop connoté historiquement et trop flou, a disparu du vocabulaire médical nosographique (DSM/CIM)."
            },
            {
                "letter": "C",
                "text": "L'abandon du terme « hystérie » par le DSM signifie que la psychanalyse a elle aussi définitivement abandonné ce concept.",
                "explanation": "Le CM 3-4 souligne au contraire que dans le champ psychanalytique, le terme d'hystérie « se reformule, se transforme, se repense, au regard des évolutions sociétales »."
            },
            {
                "letter": "D",
                "text": "Les symptômes psychiques intermittents de l'hystérie comprennent l'amnésie psychogène (analogue à l'amnésie infantile), la fugue psychogène et la persistance d'accès de somnambulisme chez l'adulte.",
                "explanation": "Le CM 3-4 (page 16) regroupe sous « symptômes psychiques intermittents » ces trois manifestations transitoires."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 13-16)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Dans la névrose, les symptômes constituent un compromis permettant le maintien de la socialisation malgré l'exacerbation de l'angoisse. L'hystérie, bien que renommée dans le DSM (conversion, troubles dissociatifs, symptômes somatiques), demeure un axe majeur de la clinique psychanalytique, incluant symptômes somatiques réversibles et symptômes psychiques intermittents."
    },
    {
        "id": 153,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM34-04",
        "theme": "P1 – Ch.3 (3.4.2) Névrose obsessionnelle",
        "question": "Dans le CM 3-4 (pages 17-19), comment se distinguent les trois variétés d'obsessions ainsi que les compulsions et les rituels obsessionnels ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans l'obsession phobique, l'angoisse apparaît à la simple évocation mentale de l'objet et persiste même en l'absence de l'objet (à la différence de la phobie simple).",
                "explanation": "Critère différentiel clé du CM 3-4 : la phobie s'apaise en l'absence de l'objet phobogène, alors que l'obsession phobique persiste mentalement en son absence."
            },
            {
                "letter": "B",
                "text": "L'obsession impulsive (ou phobie d'impulsion) consiste en la crainte angoissante de commettre un acte absurde, sacrilège ou criminel ; cet acte redouté n'est pratiquement jamais commis.",
                "explanation": "Le sujet lutte avec angoisse contre cette pensée intrusive sans jamais passer à l'acte (contrairement aux passages à l'acte impulsifs psychotiques)."
            },
            {
                "letter": "C",
                "text": "Les rituels obsessionnels ont un caractère conjuratoire et magique (sans la logique directe d'une compulsion de lavage ou de vérification) ; la résistance au rite augmente l'angoisse.",
                "explanation": "Le CM 3-4 distingue la logique immédiate de certaines compulsions (lavage contre saleté) du caractère magique/conjuratoire des rituels, pris dans le cycle Angoisse -> Rituel -> Apaisement temporaire -> Répétition."
            },
            {
                "letter": "D",
                "text": "Le sujet souffrant de névrose obsessionnelle est incapable de reconnaître le caractère irrationnel ou excessif de ses obsessions et compulsions.",
                "explanation": "Le CM 3-4 rappelle explicitement que le névrosé obsessionnel reconnaît la nature irrationnelle ou excessive de ses comportements et en souffre (critique maintenue, contrairement à la paranoïa)."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 17-19)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le CM 3-4 détaille l'obsession phobique (qui persiste en l'absence de l'objet), l'obsession idéative (ruminations morales/métaphysiques), l'obsession impulsive (phobie d'impulsion sans passage à l'acte), ainsi que la différence entre compulsions et rituels magiques conjuratoires — le tout avec conscience et critique du trouble par le patient."
    },
    {
        "id": 154,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM34-05",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Concernant la névrose phobique dans le CM 3-4 (pages 20-23), quelles affirmations correspondent au cours ?",
        "options": [
            {
                "letter": "A",
                "text": "La phobie remplace l'angoisse d'un danger interne par la peur d'un danger externe, grâce au déplacement et au contre-investissement, ce qui libère le reste du fonctionnement psychique.",
                "explanation": "En circonscrivant l'angoisse à un objet externe évitable, le symptôme phobique protège le reste de la vie psychique."
            },
            {
                "letter": "B",
                "text": "L'agoraphobie désigne la peur d'un endroit ou d'une situation d'où il serait difficile de s'échapper ou dans lequel aucun secours ne pourrait être dispensé en cas de crise.",
                "explanation": "C'est la définition exacte donnée dans le CM 3-4 (page 21), au-delà de la simple « peur des grands espaces »."
            },
            {
                "letter": "C",
                "text": "Dans les phobies sociales, la peur est liée au regard et au jugement négatif d'autrui, s'accompagnant souvent d'une anxiété anticipatoire avant la confrontation.",
                "explanation": "La peur d'être humilié, de rougir, trembler ou perdre le contrôle sous le regard d'autrui caractérise la phobie sociale."
            },
            {
                "letter": "D",
                "text": "La gravité de la pathologie phobique est indépendante des conduites d'évitement organisées par le sujet.",
                "explanation": "Le CM 3-4 (page 22) indique au contraire que l'intensité de l'anxiété et l'extension des conduites d'évitement sont les indicateurs mêmes de la gravité du trouble."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 20-23)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La névrose phobique procède par déplacement d'un danger pulsionnel interne sur un objet ou une situation externe (phobie simple, agoraphobie, phobie sociale). Sa sévérité clinique se mesure à l'intensité de l'anxiété (y compris anticipatoire) et au caractère invalidant des conduites d'évitement."
    },

    # =========================================================================
    # CM 5 : La Psychose (Fonctionnement, Chroniques, Aiguës, Affectives)
    # =========================================================================
    {
        "id": 155,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM5-01",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Dans le CM 5 (pages 2-6), quels éléments caractérisent le fonctionnement psychotique et la spécificité du délire ?",
        "options": [
            {
                "letter": "A",
                "text": "Le développement fragmentaire du Moi entraîne une angoisse de morcellement, un mode de relation fusionnel (confusion Moi/non-Moi) et un conflit entre le Moi et la réalité extérieure.",
                "explanation": "L'indifférenciation Moi/non-Moi interdit la relation objectale génitale et expose au risque d'éclatement identitaire."
            },
            {
                "letter": "B",
                "text": "L'échec du narcissisme conduit à un repli autistique, au désinvestissement des objets de la réalité et à une néo-construction objectale ou « néo-réalité » (le délire).",
                "explanation": "Le CM 5 (pages 3-4) lie directement l'échec narcissique au repli autistique et à la création d'une néo-réalité délirante."
            },
            {
                "letter": "C",
                "text": "Les idées délirantes se distinguent du mensonge, de la fabulation (productions imaginaires présentées comme des souvenirs) et de l'idée fausse (qui suppose une possibilité de correction).",
                "explanation": "La page 6 du CM 5 pose ces trois distinctions sémiologiques précises, en soulignant la certitude inébranlable et le caractère individuel du délire."
            },
            {
                "letter": "D",
                "text": "Dans le tableau psychotique, le sujet garde une pleine conscience critique du caractère pathologique de ses troubles.",
                "explanation": "La méconnaissance de l'état morbide (anosognosie psychique) fait partie des éléments sémiologiques communs à toutes les psychoses (page 5)."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 2-6)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le fonctionnement psychotique repose sur une fragilité identitaire, une angoisse de morcellement et un conflit Moi/réalité conduisant au déni, à la projection et à la construction d'une néo-réalité délirante avec méconnaissance de l'état morbide. Le délire se distingue nettement de l'erreur rectifiable, du mensonge et de la fabulation."
    },
    {
        "id": 156,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM5-02",
        "theme": "P1 – Ch.3 (3.5.2) La schizophrénie",
        "question": "D'après le CM 5 (pages 7-11), quelles manifestations sémiologiques relèvent de la dissociation schizophrénique et du syndrome autistique ?",
        "options": [
            {
                "letter": "A",
                "text": "Sur le plan étymologique, « schizophrénie » (coupure de l'esprit) désigne une perte de contact avec la réalité et un conflit Moi/réalité, et non une « double personnalité ».",
                "explanation": "Le CM 5 corrige d'emblée l'idée reçue populaire : schizo-phrénie ne signifie pas « personnalités multiples »."
            },
            {
                "letter": "B",
                "text": "La dissociation de la pensée peut inclure la schizophasie (langage hermétique), des néologismes, des paralogismes et une pensée déréelle ou magique.",
                "explanation": "La page 8 détaille ces troubles du cours de la pensée, du langage et du système logique."
            },
            {
                "letter": "C",
                "text": "La dissociation dans la sphère corporelle se manifeste notamment par l'apragmatisme (absence d'actions et d'initiatives), le négativisme, les stéréotypies et des passages à l'acte impulsifs immotivés.",
                "explanation": "La page 10 regroupe l'apragmatisme, les attitudes paradoxales, les signes catatoniques et les passages à l'acte impulsifs."
            },
            {
                "letter": "D",
                "text": "Le délire paranoïde schizophrénique est strictement limité à un seul thème logique, cohérent et systématisé sans aucune hallucination.",
                "explanation": "C'est le délire paranoïaque qui est systématisé et cohérent. Le délire paranoïde est au contraire polymorphe, flou, variable, non systématisé et mêle tous les mécanismes (hallucinations, illusions, interprétations)."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 7-11)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La schizophrénie associe trois grands troubles : la dissociation (intellectuelle, affective et corporelle — incluant apragmatisme, schizophasie et négativisme), le délire paranoïde (flou, polymorphe, non systématisé) et l'autisme (repli dans un monde intérieur hermétique)."
    },
    {
        "id": 157,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM5-03",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "Dans le CM 5 (pages 12-13), comment différencier les obsessions et rituels parfois observés dans la paranoïa des symptômes de la névrose obsessionnelle ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans la paranoïa, l'idée obsédante est liée à une interprétation délirante et le sujet n'a pas conscience du caractère pathologique de son état.",
                "explanation": "Le paranoïaque adhère sans critique à son interprétation délirante et à ses vérifications (ex : vérifier les serrures par conviction d'espionnage)."
            },
            {
                "letter": "B",
                "text": "Dans la névrose obsessionnelle, le sujet garde conscience du caractère absurde ou excessif de ses symptômes et en souffre.",
                "explanation": "Le névrosé obsessionnel critique ses propres pensées intrusives et lutte contre elles avec angoisse."
            },
            {
                "letter": "C",
                "text": "Les délires paranoïaques se réduisent exclusivement aux thématiques de persécution.",
                "explanation": "La page 12 avertit expressément : si paranoïa évoque la persécution dans le langage courant, les délires paranoïaques incluent aussi les délires de relation/référence et les délires passionnels (érotomanie, jalousie)."
            },
            {
                "letter": "D",
                "text": "Le délire de relation (ou de référence) correspond à l'illusion délirante d'être l'objet de l'attention particulière d'autrui.",
                "explanation": "Définition exacte donnée page 13 du CM 5 parmi les trois grands types de délires paranoïaques."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 12-13)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le diagnostic différentiel entre rituels paranoïaques et TOC névrotique repose sur l'adhésion délirante et la méconnaissance de l'état morbide chez le paranoïaque, opposées à la critique lucide et à la souffrance égodystonique du névrosé obsessionnel."
    },
    {
        "id": 158,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM5-04",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Concernant les psychoses délirantes aiguës (bouffées délirantes aiguës) présentées dans le CM 5 (pages 14-15), quelles affirmations sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "Il s'agit d'un état délirant transitoire d'installation brutale, à la symptomatologie riche et polymorphe, dont l'évolution à court terme se fait habituellement en quelques jours ou semaines vers la guérison.",
                "explanation": "La bouffée délirante aiguë (BDA) se caractérise par son début brutal (« coup de tonnerre dans un ciel serein ») et sa résolution rapide avec retour à l'état antérieur."
            },
            {
                "letter": "B",
                "text": "Elle peut associer des hallucinations psychiques sans sensorialité (écho de la pensée, pensée devinée ou imposée) et des hallucinations psycho-sensorielles (notamment cénesthésiques et kinesthésiques).",
                "explanation": "Le CM 5 distingue hallucinations psychiques (sans sensorialité) et psycho-sensorielles (auditivo-verbales, cénesthésiques = transformation dans le corps, kinesthésiques = mouvements)."
            },
            {
                "letter": "C",
                "text": "La persistance du délire au-delà de quelques semaines doit faire récuser le diagnostic de bouffée délirante et faire craindre une évolution vers une schizophrénie chronique ou une PMD.",
                "explanation": "C'est un critère pronostique essentiel du CM 5 (page 15) : la BDA reste par définition brève et résolutive."
            },
            {
                "letter": "D",
                "text": "Le délire de la bouffée délirante est toujours systématisé sur un thème unique et vécu sans aucune fluctuation émotionnelle.",
                "explanation": "Au contraire, le délire y est polymorphe, variable d'un moment à l'autre, et accompagné de fluctuations thymiques intenses (de l'euphorie à l'angoisse et la tristesse)."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 14-15)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La bouffée délirante aiguë (psychose délirante aiguë) est un épisode brutal, polymorphe et résolutif en quelques jours à quelques semaines, mêlant hallucinations psychiques et psycho-sensorielles avec labilité thymique intense et conviction totale. Si le tableau persiste, on s'oriente vers une pathologie chronique (schizophrénie ou PMD)."
    },
    {
        "id": 159,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM5-05",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "D'après le CM 5 (page 16), comment se caractérise cliniquement la « psychose puerpérale » ?",
        "options": [
            {
                "letter": "A",
                "text": "Elle survient généralement entre le 5e et le 25e jour suivant l'accouchement, parfois précédée d'une phase post-partum avec ruminations, insomnie et agitation nocturne.",
                "explanation": "La fenêtre temporelle classique enseignée dans le CM 5 est du 5e au 25e jour post-partum."
            },
            {
                "letter": "B",
                "text": "Elle présente un tableau confusionnel avec vécu oniroïde généralement centré sur l'enfant (naissance niée, enfant supposé inexistant ou pas du sexe déclaré à l'état civil).",
                "explanation": "Les troubles de l'identification et du lien à l'enfant nouveau-né sont au cœur du délire oniroïde."
            },
            {
                "letter": "C",
                "text": "Elle peut s'exprimer sur un mode persécutoire centré sur l'enfant (crainte qu'il meure, soit tué ou enlevé) accompagné d'oscillations thymiques et d'angoisse intense.",
                "explanation": "L'angoisse extrême, la stupeur ou l'abattement dépressif accompagnent fréquemment les thèmes persécutoires."
            },
            {
                "letter": "D",
                "text": "La psychose puerpérale est strictement synonyme du « baby-blues » bénin et physiologique des premiers jours.",
                "explanation": "Le baby-blues est une phase dépressive transitoire banale, à ne pas confondre avec la psychose puerpérale qui constitue une urgence psychiatrique confusionnelle et délirante."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Page 16)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La psychose puerpérale (5e au 25e jour après l'accouchement) est une psychose aiguë grave marquée par un état confusionnel et oniroïde centré sur le nouveau-né (déni de naissance, persécution) et des oscillations thymiques intenses."
    },
    {
        "id": 160,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM5-06",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Dans le CM 5 (pages 17-19), comment la psychose maniaco-dépressive (PMD / trouble bipolaire psychotique) se distingue-t-elle d'une dépression non psychotique, et quels signes marquent les accès mélancoliques et maniaques ?",
        "options": [
            {
                "letter": "A",
                "text": "La PMD se différencie de la dépression par son aspect cyclique et transitoire (avec intervalles libres de tout symptôme) et par la perte de contact avec la réalité.",
                "explanation": "Dans la dépression non psychotique, le sujet conserve conscience de ses troubles et garde le contact avec la réalité, contrairement aux accès délirants de la PMD."
            },
            {
                "letter": "B",
                "text": "Dans la PMD, le risque suicidaire est constant tout au long de l'évolution et particulièrement élevé au moment de la levée de l'inhibition psychomotrice.",
                "explanation": "Point clinique crucial souligné page 17 : lorsque le ralentissement moteur s'allège avant la douleur morale, le patient retrouve l'énergie physique pour passer à l'acte."
            },
            {
                "letter": "C",
                "text": "L'accès mélancolique associe douleur morale intense, ralentissement psychomoteur et idéation délirante à thèmes d'indignité, d'incurabilité, de damnation ou de ruine.",
                "explanation": "Ce sont les quatre thèmes délirants classiques de la mélancolie listés page 18 du CM 5."
            },
            {
                "letter": "D",
                "text": "L'accès maniaque se caractérise par une hyperactivité, une fuite des idées (« du coq à l'âne »), une insomnie sans fatigue et des idées mégalomaniaques quasi délirantes.",
                "explanation": "La page 19 décrit l'excitation psychomotrice, la tachypsychie et les intuitions prophétiques ou de grandeur de l'épisode maniaque."
            }
        ],
        "correct": ["A", "B", "C", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 17-19)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le CM 5 classe la psychose maniaco-dépressive parmi les psychoses affectives : alternance d'accès mélancoliques (indignité, ruine, damnation, incurabilité) et maniaques (fuite des idées, mégalomanie) séparés par des intervalles libres, avec perte de contact avec la réalité et pic du risque suicidaire lors de la levée de l'inhibition."
    },
    {
        "id": 161,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM5-07",
        "theme": "P1 – Ch.3 (3.5.2) La schizophrénie",
        "question": "Selon le CM 5 (page 9), comment s'exprime concrètement la « dissociation affective » chez le patient schizophrène ?",
        "options": [
            {
                "letter": "A",
                "text": "Par l'indifférence apparente, le détachement, le négativisme et l'émoussement affectif.",
                "explanation": "L'émoussement affectif et la froideur apparente reflètent le retrait émotionnel protecteur."
            },
            {
                "letter": "B",
                "text": "Par l'ambivalence affective : coexistence simultanée d'affects violents et paradoxaux, tantôt intenses, tantôt hostiles envers un même objet.",
                "explanation": "L'ambivalence schizophrénique (Bleuler) juxtapose amour et haine massifs sans synthèse possible."
            },
            {
                "letter": "C",
                "text": "Par des régressions pulsionnelles archaïques orales (boulimies, tabagisme forcené, balancements) et anales (incurie, stéréotypies), ainsi qu'une régression dans la sexualité.",
                "explanation": "La page 9 du CM 5 détaille explicitement ces expressions régressives de la sphère affective et pulsionnelle."
            },
            {
                "letter": "D",
                "text": "Par la « belle indifférence » exclusivement liée à une paralysie motrice de conversion œdipienne.",
                "explanation": "La « belle indifférence » face à un symptôme somatique symbolique relève de la névrose hystérique, et non de la dissociation affective schizophrénique."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Page 9)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La dissociation affective décrite dans le CM 5 associe l'émoussement affectif, le détachement, l'ambivalence affective paradoxale et des régressions libidinales archaïques (orales, anales, auto-érotiques)."
    },
    {
        "id": 162,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM1-05",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : théorie des pulsions",
        "question": "Dans le CM 1 (slides 21-27), comment s'articulent les quatre caractéristiques de la pulsion (Trieb) et les stades libidinaux ?",
        "options": [
            {
                "letter": "A",
                "text": "La pulsion se définit par sa source (excitation corporelle localisée), sa poussée (quantité d'excitation), son but (apaisement de la tension) et son objet (intermédiaire permettant d'atteindre le but).",
                "explanation": "C'est le quatuor métapsychologique freudien de 1905/1915 rappelé en slide 21 du CM 1."
            },
            {
                "letter": "B",
                "text": "Au stade oral (0-1 an), l'enfant est dans une indifférenciation Moi/non-Moi, une relation symbiotique au sein maternel et un plaisir autoérotique ; la fin correspond au sevrage qui peut être traumatique.",
                "explanation": "Slide 23 : stade oral marqué par l'incorporation d'objets partiels et l'indifférenciation primitive."
            },
            {
                "letter": "C",
                "text": "Au stade anal (1-4 ans), l'objet fécal est vécu comme une « partie de son propre corps » que l'enfant peut donner (obéissance/amour) ou refuser (hostilité), fondant l'appellation de sadique-anal.",
                "explanation": "Slide 24 : le contrôle sphinctérien inaugure la distinction objet interne/externe et l'ambivalence relationnelle."
            },
            {
                "letter": "D",
                "text": "La période de latence (6 ans à la puberté) voit disparaître toute formation réactionnelle telle que la pudeur, la honte ou le dégoût.",
                "explanation": "C'est exactement l'inverse (slide 26) : la période de latence est marquée par le développement des formations réactionnelles (honte, pudeur, dégoût) qui endiguent la sexualité infantile."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slides 21-27)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le CM 1 retrace l'évolution psychosexuelle de la pulsion (source, poussée, but, objet) : du stade oral symbiotique au stade anal (ambivalence don/refus), puis au stade phallique/œdipien, suivi de la latence (formations réactionnelles : honte, pudeur, dégoût) et de la réactivation pubertaire au stade génital."
    },
    {
        "id": 163,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM1-06",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : point de vue topique (1re topique)",
        "question": "Dans le CM 1 (slides 28-32), quelle opposition résume les processus primaires et les processus secondaires sur les plans topique et économico-dynamique ?",
        "options": [
            {
                "letter": "A",
                "text": "Topiquement, les processus primaires caractérisent le système Inconscient tandis que les processus secondaires caractérisent le système Préconscient-Conscient.",
                "explanation": "La slide 32 oppose nettement les deux registres topiques."
            },
            {
                "letter": "B",
                "text": "Économico-dynamiquement, dans le processus primaire l'énergie psychique s'écoule librement (pensée dominée par les pulsions), alors que dans le processus secondaire l'énergie est « liée » avant de s'écouler de façon contrôlée.",
                "explanation": "Le processus secondaire permet l'ajournement de la décharge, la pensée vigile, l'attention, le jugement et l'action contrôlée."
            },
            {
                "letter": "C",
                "text": "Le Surmoi (2e topique) correspond au pôle pulsionnel inné régi uniquement par le principe de plaisir.",
                "explanation": "C'est le Ça qui constitue le réservoir pulsionnel inné et refoulé ; le Surmoi est l'instance censrice et morale issue de l'intériorisation des interdits parentaux."
            },
            {
                "letter": "D",
                "text": "Le point de vue économique soumet l'appareil psychique au principe de constance, visant à maintenir aussi bas que possible la quantité d'excitations qu'il contient.",
                "explanation": "Définition littérale donnée en slide 30 du CM 1 (distinguant excitations externes discontinues et excitations internes continues dites pulsions)."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slides 28-32)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La métapsychologie freudienne articule les trois points de vue (topique, économique, dynamique) : les processus primaires (énergie libre, Inconscient) s'opposent aux processus secondaires (énergie liée, Préconscient-Conscient, jugement et principe de réalité)."
    }
]

NEW_OPEN = [
    {
        "id": "OPEN-13",
        "type": "open",
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM34-OUV-01",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "D'après le CM 3-4, définissez et distinguez les trois niveaux d'analyse du fonctionnement psychique : processus psychiques, organisation psychique et structure psychique. Illustrez chaque niveau par un exemple issu du cours.",
        "points": "6",
        "max_lines": "15",
        "guidelines": [
            "1. Processus psychiques (« ce qui se passe ») : opérations dynamiques observables transformant/régulant excitations et représentations (ex : refoulement, projection, déplacement, processus primaires/secondaires) (2 pts)",
            "2. Organisation psychique (« comment cela s'agence ») : agencement relativement cohérent de processus, conflits, défenses, angoisses à un moment donné, plus ou moins souple/stable (ex : équilibre/compromis défensif névrotique) (2 pts)",
            "3. Structure psychique (« ce qui organise durablement ») : mode d'organisation profond et relativement stable, repère métapsychologique non réductible à un simple diagnostic, qui oriente les modalités de décompensation (ex : structure névrotique, psychotique) (2 pts)"
        ],
        "model_answer": "Pour décrire le fonctionnement psychique en psychopathologie clinique, le CM 3-4 invite à distinguer trois niveaux d'analyse complémentaires :\n\n1. Les processus psychiques (« ce qui se passe ») :\nCe sont les opérations dynamiques directement observables dans le discours et le fonctionnement du sujet qui transforment, déplacent ou régulent les excitations et les représentations (par exemple : processus primaires/secondaires, mécanismes de défense tels que le refoulement, le déplacement ou la projection).\n\n2. L'organisation psychique (« comment cela s'agence ») :\nElle désigne l'agencement relativement cohérent, à un moment donné du fonctionnement du sujet, de ses processus, conflits, défenses, angoisses et relations d'objet. Elle rend compte des équilibres et compromis défensifs actuels et peut être plus ou moins souple ou stable.\n\n3. La structure psychique (« ce qui organise durablement ») :\nElle renvoie au mode d'organisation inconscient le plus profond et le plus durable, qui se constitue dans les premières années de la vie (chez le sujet sain comme chez le sujet malade). C'est un repère métapsychologique — et non une simple étiquette diagnostique — qui donne sa cohérence d'ensemble au fonctionnement et détermine ses modalités de décompensation (par exemple : structure névrotique, psychotique, ou aménagements états-limites/perversion).",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 7-8)",
        "correction_source_detail": DOC_DETAIL
    },
    {
        "id": "OPEN-14",
        "type": "open",
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "CM5-OUV-01",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "À partir du CM 5, comparez les psychoses chroniques (schizophrénie vs paranoïa) et les psychoses aiguës (bouffée délirante aiguë vs psychose puerpérale) sur le plan du délire, de la conscience morbide et de l'évolution.",
        "points": "8",
        "max_lines": "20",
        "guidelines": [
            "1. Points communs des psychoses : perte de contact avec la réalité (néo-réalité délirante), perturbations identitaires, méconnaissance de l'état morbide (2 pts)",
            "2. Psychoses chroniques – Schizophrénie vs Paranoïa : délire paranoïde (flou, polymorphe, non systématisé, dissociation, autisme) vs délire paranoïaque (systématisé, cohérent, interprétatif, conservation de l'adaptation hors secteur délirant) (2.5 pts)",
            "3. Psychoses aiguës – Bouffée délirante aiguë (début brutal, polymorphe, hallucinations psychiques et psycho-sensorielles, labilité thymique, résolution rapide en quelques jours/semaines) (2 pts)",
            "4. Psychose puerpérale (entre le 5e et 25e jour post-partum, tableau confusionnel oniroïde centré sur l'enfant, mode persécutoire et oscillations thymiques) (1.5 pt)"
        ],
        "model_answer": "En psychopathologie clinique (CM 5), l'ensemble des psychoses partage des traits sémiologiques communs : une rupture avec la réalité (construction d'une néo-réalité délirante), des perturbations identitaires et une méconnaissance de l'état morbide. Elles se différencient toutefois nettement selon leur organisation et leur évolution :\n\n1. Les psychoses chroniques :\n- La schizophrénie associe dissociation (de la pensée, affective et corporelle), repli autistique et un délire paranoïde flou, polymorphe, variable et non systématisé (thèmes multiples de persécution, influence, transformation corporelle).\n- La paranoïa regroupe les délires chroniques systématisés : le délire (d'interprétation, de relation/référence ou passionnel) est ordonné, logique et cohérent, avec préservation des capacités d'adaptation sociale en dehors du secteur délirant.\n\n2. Les psychoses aiguës :\n- La bouffée délirante aiguë (BDA) survient brutalement avec un délire polymorphe changeant d'un moment à l'autre, mêlant hallucinations psychiques sans sensorialité (écho, vol ou imposition de pensée) et hallucinations psycho-sensorielles, dans un climat de fluctuations thymiques intenses. Son évolution spontanée se fait en quelques jours ou semaines vers la guérison (sa persistance fait craindre une entrée dans la schizophrénie ou la PMD).\n- La psychose puerpérale survient entre le 5e et le 25e jour après l'accouchement sous la forme d'un tableau confusionnel au vécu oniroïde ou persécutoire centré sur l'enfant (déni de la naissance, doute sur le sexe, crainte d'enlèvement ou de mort), accompagné d'oscillations thymiques marquées.",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 5-16)",
        "correction_source_detail": DOC_DETAIL
    }
]

def main():
    # 1. Update config.json
    config_path = os.path.join(UE_304_DIR, "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    doc_ids = [d["id"] for d in cfg.get("official_documents", [])]
    if "doc-cm-2025-2026" not in doc_ids:
        cfg["official_documents"].append({
            "id": "doc-cm-2025-2026",
            "name": DOC_NAME,
            "filename": "CM_1_3_4_5_Psycho_Clinique_2025_2026.pdf",
            "format": "18 QCM Ciblés • 2 Questions ouvertes",
            "year": "2025-2026",
            "session": "Cours Magistraux (CM 1, 3, 4, 5)",
            "description": "Questions issues directement des diaporamas et commentaires des CM 1 (tendance humaniste, Weisberg 2008, Freud 1938), CM 3-4 (processus/organisation/structure, névroses) et CM 5 (psychoses chroniques, BDA, psychose puerpérale, PMD)."
        })
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
        print(f"✓ Added '{DOC_NAME}' to 304/config.json (total: {len(cfg['official_documents'])} docs)")

    # 2. Update questions_database.json
    qcm_path = os.path.join(DATA_DIR, "questions_database.json")
    with open(qcm_path, "r", encoding="utf-8") as f:
        qcms = json.load(f)

    existing_ids = {q["id"] for q in qcms}
    added_qcms = 0
    for q in NEW_QCMS:
        if q["id"] not in existing_ids:
            qcms.append(q)
            existing_ids.add(q["id"])
            added_qcms += 1

    with open(qcm_path, "w", encoding="utf-8") as f:
        json.dump(qcms, f, indent=2, ensure_ascii=False)
    print(f"✓ Added {added_qcms} QCMs to 304/data/questions_database.json (total: {len(qcms)} QCMs)")

    # 3. Update open_questions.json
    open_path = os.path.join(DATA_DIR, "open_questions.json")
    with open(open_path, "r", encoding="utf-8") as f:
        opens = json.load(f)

    existing_open_ids = {q["id"] for q in opens}
    added_open = 0
    for q in NEW_OPEN:
        if q["id"] not in existing_open_ids:
            opens.append(q)
            existing_open_ids.add(q["id"])
            added_open += 1

    with open(open_path, "w", encoding="utf-8") as f:
        json.dump(opens, f, indent=2, ensure_ascii=False)
    print(f"✓ Added {added_open} open questions to 304/data/open_questions.json (total: {len(opens)} open questions)")

if __name__ == "__main__":
    main()
