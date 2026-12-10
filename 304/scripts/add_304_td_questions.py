#!/usr/bin/env python3
"""Add 8 targeted QCMs for each of the 5 files in /Users/kbgm4/Documents/U2T2J/S3/304_PSYCHO_CLINIQUE/TD
(40 QCMs total, strictly within the UE 304 partiel perimeter: TD 1 to TD 4):
  1. UE 304-TD1-Diapo.pdf (8 QCMs)
  2. UE 304 - TD 2 symptome.pptx (8 QCMs)
  3. Diapo TD 3 PY 304.pdf (8 QCMs)
  4. PPT TD 4 - La psychose.pptx (8 QCMs)
  5. Poly TD 2025 - copie.pdf — Textes & études de cas TD 1 à TD 4 (8 QCMs)
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UE_304_DIR = os.path.join(ROOT, "304")
DATA_DIR = os.path.join(UE_304_DIR, "data")

DOC_TD1 = "TD 1 – Diapo : Une psychologie dite clinique (Casper & Gumpper)"
DOC_TD2 = "TD 2 – Diapo : Le symptôme et la causalité psychique"
DOC_TD3 = "TD 3 – Diapo : Approche structurale & Névroses"
DOC_TD4 = "TD 4 – Diapo : La psychose (Schreber & Cas Vincent)"
DOC_POLY = "TD – Polycopié des Textes & Études de Cas (TD 1 à 4)"

TD_DOC_CONFIGS = [
    {
        "id": "doc-td1-diapo",
        "name": DOC_TD1,
        "filename": "UE 304-TD1-Diapo.pdf",
        "format": "8 QCM Ciblés",
        "year": "2025-2026",
        "session": "Travaux Dirigés – TD 1",
        "description": "Histoire et enjeux contemporains du qualificatif « clinique » d'après M.-C. Casper & S. Gumpper (2018) : Janet, Hartenberg & Valentin, Hesnard & Régis, Lagache, Favez-Boutonier, Anzieu et réformes des Masters."
    },
    {
        "id": "doc-td2-diapo",
        "name": DOC_TD2,
        "filename": "UE 304 - TD 2 symptome.pptx",
        "format": "8 QCM Ciblés",
        "year": "2025-2026",
        "session": "Travaux Dirigés – TD 2",
        "description": "Définition psychanalytique du symptôme (conflit actuel/inactuel, énigme/hiéroglyphes, caractère hybride, bénéfice secondaire) et opposition « trouble à réduire » vs « symptôme à entendre » (Metz & Thevenot, 2006)."
    },
    {
        "id": "doc-td3-diapo",
        "name": DOC_TD3,
        "filename": "Diapo TD 3 PY 304.pdf",
        "format": "8 QCM Ciblés",
        "year": "2025-2026",
        "session": "Travaux Dirigés – TD 3",
        "description": "Approche structurale de la personnalité (métaphore du bloc de cristal, Freud/Lacan vs Bergeret, tableau des 3 lignées, organisations hystérique, obsessionnelle et phobique, synthèse des 4 cas cliniques)."
    },
    {
        "id": "doc-td4-diapo",
        "name": DOC_TD4,
        "filename": "PPT TD 4 - La psychose.pptx",
        "format": "8 QCM Ciblés",
        "year": "2025-2026",
        "session": "Travaux Dirigés – TD 4",
        "description": "Organisation psychotique, classification des psychoses (chroniques dissociatives/non dissociatives, affectives, aiguës) et études cliniques détaillées du Président Schreber et du cas de Vincent."
    },
    {
        "id": "doc-td-poly-2025",
        "name": DOC_POLY,
        "filename": "Poly TD 2025 - copie.pdf",
        "format": "8 QCM Approfondis",
        "year": "2025-2026",
        "session": "Recueil Textes TD 1 à 4",
        "description": "Questions approfondies sur les textes intégraux du polycopié de TD (jusqu'au TD 4 inclus au partiel) : Freud (XVIIe Leçon, cas de la tache d'encre et du cérémonial du coucher), Metz & Thevenot (cas Bertrand), cas de Mme L., cas de Vincent et Président Schreber."
    }
]

RAW_TD_QUESTIONS = [
    # =========================================================================
    # FICHIER 1 : UE 304-TD1-Diapo.pdf (8 questions)
    # =========================================================================
    {
        "document": DOC_TD1,
        "source": "UE 304-TD1-Diapo.pdf (M.-C. Casper & S. Gumpper, 2018)",
        "correction_source": "Diapo TD 1",
        "correction_source_detail": "UE 304-TD1-Diapo.pdf (Pages 1-2) & Casper et Gumpper (2018)",
        "q_num": "TD1-01",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "D'après le diaporama du TD 1 (page 2) consacré à l'article de M.-C. Casper et S. Gumpper (2018), comment se caractérisent les jalons historiques précurseurs posés par Pierre Janet ainsi que Paul Hartenberg et Paul Valentin à la fin du XIXe siècle ?",
        "options": [
            {"letter": "A", "text": "Pour Janet ainsi que pour Hartenberg et Valentin, la « psychologie clinique » naissante est étroitement assimilée à une « psychologie médicale ».", "explanation": "La page 2 du diaporama TD 1 résume explicitement ce premier jalon : « Janet et Hartenberg & Valentin : psychologie clinique = psychologie médicale »."},
            {"letter": "B", "text": "Janet évoque dès 1896-1897 un cours de « psychologie clinique » à la Salpêtrière et promeut une « méthode pathologique » visant à éclairer les fonctions normales par leurs altérations morbides.", "explanation": "Suppléant de Ribot, Janet s'appuie sur la psychologie pathologique appliquée à la neurologie et à la clinique aliéniste."},
            {"letter": "C", "text": "En 1897, Hartenberg et Valentin fondent la Revue de Psychologie Clinique et Thérapeutique, passant initialement de la suggestion verbale (école de Nancy) à un positivisme cérébral définissant la psychologie comme science de l'écorce cérébrale.", "explanation": "Cette revue disparaît en décembre 1901, ouvrant une éclipse de près de quarante ans du terme « psychologie clinique » en France."},
            {"letter": "D", "text": "Pierre Janet et Paul Valentin fondent dès 1897 la Société Psychanalytique de Paris (SPP) avec Sigmund Freud.", "explanation": "Janet demeure hostile au freudisme ; la SPP ne sera fondée qu'en 1926 autour notamment d'Hesnard, Laforgue et Marie Bonaparte."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "À la fin du XIXe siècle (Janet à la Salpêtrière, Hartenberg et Valentin dans leur revue de 1897-1901), l'expression « psychologie clinique » émerge dans le giron médical comme synonyme de psychologie médicale avant de connaître une longue éclipse."
    },
    {
        "document": DOC_TD1,
        "source": "UE 304-TD1-Diapo.pdf (M.-C. Casper & S. Gumpper, 2018)",
        "correction_source": "Diapo TD 1",
        "correction_source_detail": "UE 304-TD1-Diapo.pdf (Page 2) & Casper et Gumpper (2018)",
        "q_num": "TD1-02",
        "theme": "P1 – Ch.1 (1.2) Apports de la psychanalyse à la psychologie clinique",
        "question": "Quel rôle historique le diaporama du TD 1 (page 2) attribue-t-il à Angelo Hesnard et Emmanuel Régis dans la genèse de la psychologie clinique française ?",
        "options": [
            {"letter": "A", "text": "Ils introduisent officiellement la psychanalyse dans les sphères médicales françaises dès 1914.", "explanation": "Hesnard et son maître Régis publient en 1914 La Psychanalyse des névroses et des psychoses (tout en l'infléchissant vers un esprit « latin » méfiant envers le pansexualisme)."},
            {"letter": "B", "text": "Hesnard participe à la fondation de la Société Psychanalytique de Paris (SPP) ainsi qu'à la revue L'Évolution psychiatrique (avec René Laforgue).", "explanation": "La page 2 du diapo TD 1 retient : « Hesnard & Régis : introduisent la psychanalyse et fondent la SPP », et L'Évolution psychiatrique (1925/1929) porte en sous-titre « Psychanalyse – Psychologie clinique »."},
            {"letter": "C", "text": "Ils font disparaître définitivement toute référence à l'inconscient dans la psychopathologie française.", "explanation": "Au contraire, le groupe de L'Évolution psychiatrique opère une rupture épistémologique avec la doctrine des constitutions pour intégrer les mécanismes psychologiques et l'inconscient."},
            {"letter": "D", "text": "Ils rédigent la loi de 1985 protégeant le titre professionnel de psychologue.", "explanation": "Anachronisme : Régis décède en 1918 et Hesnard en 1969."}
        ],
        "correct": ["A", "B"],
        "explanation": "Dans la frise historique du TD 1, Hesnard et Régis constituent le maillon charnière qui introduit la psychanalyse en France (1914) et participe à l'institutionnalisation analytique (SPP, L'Évolution psychiatrique) préparant l'œuvre de Lagache."
    },
    {
        "document": DOC_TD1,
        "source": "UE 304-TD1-Diapo.pdf (M.-C. Casper & S. Gumpper, 2018)",
        "correction_source": "Diapo TD 1",
        "correction_source_detail": "UE 304-TD1-Diapo.pdf (Page 2) & Casper et Gumpper (2018)",
        "q_num": "TD1-03",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Selon le TD 1 (diapo page 2 et texte de Casper & Gumpper), comment Juliette Favez-Boutonier et Didier Anzieu ajustent-ils le cadre définitionnel de la psychologie clinique après sa fondation universitaire par Daniel Lagache ?",
        "options": [
            {"letter": "A", "text": "Juliette Favez-Boutonier (succédant à Lagache à la Sorbonne en 1955) affirme que la psychologie clinique est irréductible à la psychologie médicale (qui a pour objet de soigner) et la définit comme « l'étude de l'individu en situation et en évolution ».", "explanation": "Elle trace une ligne de démarcation nette vis-à-vis de la médecine tout en étudiant l'homme normal éventuellement confronté à une limite avec le pathologique."},
            {"letter": "B", "text": "Favez-Boutonier (1968) récuse tout « éclectisme méthodologique douteux » et soutient que l'identité de la psychologie clinique repose sur ses méthodes propres et sur les voies ouvertes par la psychanalyse (sans les confondre).", "explanation": "Contrairement à la conciliation diplomatique de Lagache, elle va jusqu'à qualifier d'inconciliables certaines postures expérimentales et cliniques."},
            {"letter": "C", "text": "Didier Anzieu (1979, « La psychanalyse au service de la psychologie ») montre que la psychologie clinique a conquis son autonomie scientifique et un exercice professionnel indépendant grâce à la caution théorique et pratique de la psychanalyse.", "explanation": "Premier titulaire non médecin de la chaire de Strasbourg (1955-1964) puis professeur à Nanterre, Anzieu scelle l'autonomie professionnelle des psychologues cliniciens."},
            {"letter": "D", "text": "Favez-Boutonier et Anzieu demandent que les psychologues demeurent de simples psychotechniciens auxiliaires soumis à l'Ordre des médecins.", "explanation": "Cette position était celle du président du Conseil de l'Ordre des médecins en 1970, à laquelle Favez-Boutonier et Anzieu se sont précisément opposés pour défendre l'autonomie des psychologues."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Après l'acte fondateur de Lagache (1947-1949), Favez-Boutonier et Anzieu consolident l'indépendance universitaire et professionnelle de la psychologie clinique en l'émancipant de la tutelle médicale et en adossant sa spécificité à l'hypothèse freudienne de l'inconscient."
    },
    {
        "document": DOC_TD1,
        "source": "UE 304-TD1-Diapo.pdf (M.-C. Casper & S. Gumpper, 2018)",
        "correction_source": "Diapo TD 1",
        "correction_source_detail": "UE 304-TD1-Diapo.pdf (Page 3)",
        "q_num": "TD1-04",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Quels constats majeurs dressent la page 3 du diaporama du TD 1 au sujet de l'évolution contemporaine du champ de la psychologie clinique ?",
        "options": [
            {"letter": "A", "text": "C'est un champ de pratiques et de recherches qui ne cesse de croître.", "explanation": "Premier point mis en avant page 3 du diapo TD 1 (reprenant également le constat d'Annick Ohayon, 2006)."},
            {"letter": "B", "text": "La psychologie clinique conceptualise et renouvelle les pratiques concernant le malaise contemporain : situations d'inadaptation, de déficience ou de souffrance psychologique.", "explanation": "Deuxième point textuel de la page 3 du diapo TD 1."},
            {"letter": "C", "text": "On assiste aujourd'hui à une remise en question de l'affinité historique entre psychanalyse et psychologie clinique, accompagnée d'une appropriation du signifiant « clinique » dans le choix des intitulés de Masters.", "explanation": "Troisième et quatrième points clés de la page 3 : diverses sous-disciplines investissent et remodèlent l'adjectif « clinique »."},
            {"letter": "D", "text": "La psychologie clinique a intégralement disparu des universités françaises depuis la réforme LMD de 2005.", "explanation": "Loin de disparaître, l'étiquette « clinique » a connu une inflation et une extension transversale dans les maquettes universitaires."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La diapositive 3 du TD 1 synthétise la tension actuelle : essor continu des pratiques autour du malaise contemporain, mais remise en cause de l'arrimage psychanalytique historique via la captation élargie du qualificatif « clinique » dans les intitulés universitaires."
    },
    {
        "document": DOC_TD1,
        "source": "UE 304-TD1-Diapo.pdf (M.-C. Casper & S. Gumpper, 2018)",
        "correction_source": "Diapo TD 1",
        "correction_source_detail": "UE 304-TD1-Diapo.pdf (Pages 4-5)",
        "q_num": "TD1-05",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Selon les pages 4 et 5 du diaporama du TD 1, quelle mutation sémantique affecte désormais l'adjectif « clinique » dans le paysage universitaire et professionnel contemporain ?",
        "options": [
            {"letter": "A", "text": "L'adjectif « clinique » ne suffit plus à désigner spécifiquement une psychologie qui se réfère à l'inconscient.", "explanation": "Affirmation littérale de la page 4 : « L'adjectif clinique ne désigne plus une psychologie qui se réfère à l'inconscient »."},
            {"letter": "B", "text": "« Clinique » tend désormais à désigner toute psychologie proposant une prise en charge de type évaluative, thérapeutique et/ou rééducative.", "explanation": "Affirmation littérale de la page 4 : l'usage du terme s'est étendu hors de toute spécificité méthodologique psychanalytique."},
            {"letter": "C", "text": "La psychologie clinique cesse d'être une discipline délimitée pour devenir un équivalent de l'orientation professionnelle appliquée de la psychologie, quelle que soit la structure (soin, éducative, pédagogique ou médico-sociale).", "explanation": "Synthèse exacte de la fin de la page 4 et de la page 5 du diaporama TD 1."},
            {"letter": "D", "text": "L'adjectif « clinique » est désormais légalement réservé aux seuls médecins psychiatres hospitaliers.", "explanation": "Il est au contraire revendiqué par la quasi-totalité des spécialités professionnalisantes de la psychologie (neuropsychologie clinique, TCC clinique, développement clinique)."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Les diapositives 4 et 5 du TD 1 résument la thèse centrale de Casper et Gumpper (2018) : par dilution et déspécialisation sémantique, « clinique » devient synonyme de toute pratique psychologique de terrain (évaluative, thérapeutique ou rééducative), au risque de marginaliser la clinique du sujet de l'inconscient."
    },
    {
        "document": DOC_TD1,
        "source": "UE 304-TD1-Diapo.pdf (M.-C. Casper & S. Gumpper, 2018)",
        "correction_source": "Diapo TD 1",
        "correction_source_detail": "UE 304-TD1-Diapo.pdf & Texte TD 1 (p. 179, 185-186)",
        "q_num": "TD1-06",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Dans l'article du TD 1 (Casper & Gumpper, 2018), quelle est l'origine étymologique du mot « clinique » et comment Daniel Lagache (1949) distingue-t-il « psychologie médicale » et « psychologie clinique » ?",
        "options": [
            {"letter": "A", "text": "Étymologiquement, « clinique » dérive du grec ancien klinë (« lit ») et du latin clinice, désignant dès 1626 la méthode médicale consistant à examiner le malade au chevet de son lit.", "explanation": "Note étymologique liminaire (p. 179) rappelant la dette et l'ambiguïté originelles vis-à-vis de la médecine."},
            {"letter": "B", "text": "Pour Lagache (1949), la psychologie médicale a pour objet le trouble pathologique et sa classification nosographique, tandis que la psychologie clinique étudie la conduite humaine individuelle — adaptée et inadaptée — en repérant un moment évolutif de l'histoire du sujet.", "explanation": "Distinction opérée par Lagache lors de sa conférence de 1949 à L'Évolution psychiatrique (p. 185-186)."},
            {"letter": "C", "text": "Dans L'Unité de la psychologie (1949), Lagache exclut catégoriquement l'usage des tests de la méthode clinique.", "explanation": "Lagache intègre au contraire les tests parmi les outils cliniques (aux côtés des techniques historiques, de l'observation et des techniques psychanalytiques) au service de la compréhension de l'« homme total en situation »."},
            {"letter": "D", "text": "Lagache considère la psychanalyse et la psychologie sociale comme les deux socles majeurs ayant nourri l'édification de la psychologie clinique.", "explanation": "Rappelé p. 190 (citant Lagache, 1949 et Ohayon, 2006) : transfert, résistance et abréaction ont eu une influence décisive sur les théories de la conduite."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "Issu de klinë (au chevet du lit), le terme clinique est réinvesti par Lagache en 1949 pour désigner l'étude concrète et historique de la personne totale en situation (adaptée ou inadaptée), appuyée notamment sur la psychanalyse, l'observation et les tests cliniques."
    },
    {
        "document": DOC_TD1,
        "source": "UE 304-TD1-Diapo.pdf (M.-C. Casper & S. Gumpper, 2018)",
        "correction_source": "Diapo TD 1",
        "correction_source_detail": "UE 304-TD1-Diapo.pdf (Pages 3-4) & Texte TD 1 (p. 188-193)",
        "q_num": "TD1-07",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Comment l'institutionnalisation des diplômes universitaires en France a-t-elle accompagné les transformations du qualificatif « clinique » analysées dans le TD 1 ?",
        "options": [
            {"letter": "A", "text": "Après la création de la licence de psychologie en 1947, c'est avec l'instauration des DESS en 1974 (puis la loi du 25 juillet 1985 protégeant le titre de psychologue) que l'intitulé « Psychologie clinique et pathologique » s'impose comme formation professionnalisante de référence.", "explanation": "En 2002, les DESS « cliniques » représentent environ un tiers de l'ensemble des DESS de psychologie en France."},
            {"letter": "B", "text": "À partir du passage au LMD (2005) puis de l'arrêté du 4 février 2014 fixant les 5 mentions nationales de Master, la référence psychanalytique se trouve isolée dans une mention séparée (« Psychologie : psychopathologie clinique psychanalytique »), dissociée de la mention élargie « Psychologie clinique, psychopathologie et psychologie de la santé ».", "explanation": "Analyse centrale des pages 3-4 du diapo et p. 189-192 de l'article : cet affichage réglementaire redessine les frontières disciplinaires à l'Université."},
            {"letter": "C", "text": "L'exemple de l'Université de Strasbourg illustre l'extension du terme « clinique » aux Masters de neuropsychologie cognitive (2008), développement (2011) et TCC (2013), parallèlement à un recul de la part des enseignements cliniques traditionnels en Licence (de 40 % en 1990 à 21 % en 2013).", "explanation": "Données chiffrées précises fournies par Casper et Gumpper (p. 192-193) pour illustrer l'effet des politiques de recrutement et d'insertion sur les mêmes postes sanitaires et médico-sociaux."},
            {"letter": "D", "text": "La réforme de 2014 a supprimé tous les Masters de psychologie sociale et de psychologie de l'éducation en France.", "explanation": "Ces deux mentions (« Psychologie sociale, du travail et des organisations » et « Psychologie de l'éducation et de la formation ») figurent bien parmi les 5 mentions nationales."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Le TD 1 montre comment l'histoire réglementaire des diplômes (Licence 1947, DESS 1974, Loi sur le titre 1985, LMD 2005, nomenclature des 5 mentions de Master en 2014) façonne directement l'identité et les pratiques des psychologues sur le terrain."
    },
    {
        "document": DOC_TD1,
        "source": "UE 304-TD1-Diapo.pdf (M.-C. Casper & S. Gumpper, 2018)",
        "correction_source": "Diapo TD 1",
        "correction_source_detail": "UE 304-TD1-Diapo.pdf & Texte TD 1 (p. 186, 188, 191)",
        "q_num": "TD1-08",
        "theme": "P1 – Ch.1 (1.2) Apports de la psychanalyse à la psychologie clinique",
        "question": "Face au risque de « brouillage » et de « nivellement des pensées » décrit en ouverture du TD 1 (Casper & Gumpper, 2018 ; Gori & Miollan, 1983), qu'est-ce qui fonde l'originalité irréductible d'une psychologie clinique référencée à la psychanalyse ?",
        "options": [
            {"letter": "A", "text": "Par rapport à la médecine, elle affirme son originalité dans l'élucidation du sens singulier du symptôme (au-delà du simple signe nosographique à éradiquer).", "explanation": "Citation de Gori & Miollan / Bonnet (1983) mise en exergue p. 191 de l'article."},
            {"letter": "B", "text": "Par rapport aux autres orientations de la psychologie, elle intègre « l'intime subjectivité de la personne » et l'hypothèse de l'inconscient dans la rencontre clinique.", "explanation": "Ce « nouvel espace » consacré au sujet psychique (Samacher, 1998) assure la cohérence théorique et pratique de sa démarche."},
            {"letter": "C", "text": "Comme le soulignait déjà Jacques Gagey (1975), « le lieu d'enracinement de la psychologie clinique n'est l'hôpital que par accident » : sa spécificité tient à sa posture méthodologique et non au seul décor médical.", "explanation": "Note importante de la page 188 distinguant l'acte clinique du lieu institutionnel."},
            {"letter": "D", "text": "Elle repose sur l'équivalence supposée de tous les savoirs et la standardisation intégrale des protocoles comportementaux d'évaluation.", "explanation": "C'est précisément ce « nivellement » et cette illusion d'équivalence des savoirs et des pratiques que dénoncent les auteurs dès la première page de l'article."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Contre l'aplanissement contemporain des repères épistémologiques, une psychologie clinique adossée à la psychanalyse se distingue par l'accueil de la subjectivité inconsciente et le déchiffrement de la fonction singulière du symptôme."
    },

    # =========================================================================
    # FICHIER 2 : UE 304 - TD 2 symptome.pptx (8 questions)
    # =========================================================================
    {
        "document": DOC_TD2,
        "source": "UE 304 - TD 2 symptome.pptx (Freud, 1917 ; Metz & Thevenot, 2006)",
        "correction_source": "Diapo TD 2",
        "correction_source_detail": "UE 304 - TD 2 symptome.pptx (Slide 2)",
        "q_num": "TD2-01",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "Selon la diapositive 2 du TD 2 (« Définition du symptôme »), quels attributs caractérisent fondamentalement le symptôme en clinique psychanalytique ?",
        "options": [
            {"letter": "A", "text": "Il est une manifestation de l'inconscient et le signe de la singularité du sujet.", "explanation": "Deux premiers items de la slide 2 : contrairement au signe médical anonyme, le symptôme porte l'empreinte unique du sujet."},
            {"letter": "B", "text": "Il constitue une « solution subjective » qui répond au déplaisir et à la souffrance.", "explanation": "Le symptôme est une tentative d'auto-traitement du conflit psychique inventée par le sujet."},
            {"letter": "C", "text": "Il présente un caractère involontaire et répétitif (illustré par le cérémonial du coucher du cas n°2 de Freud) tout en demeurant une énigme pour le sujet lui-même.", "explanation": "Le patient subit la contrainte répétitive sans en connaître consciemment la signification."},
            {"letter": "D", "text": "Il résulte d'une décision volontaire et pleinement consciente prise par le patient pour manipuler son entourage.", "explanation": "Le symptôme névrotique est strictement involontaire ; son sens échappe à la conscience du sujet."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La slide 2 du TD 2 définit le symptôme par six traits : manifestation de l'inconscient, signe de la singularité, solution subjective, caractère involontaire et répétitif, énigme pour le sujet et réponse au déplaisir."
    },
    {
        "document": DOC_TD2,
        "source": "UE 304 - TD 2 symptome.pptx (Freud, 1917 ; Metz & Thevenot, 2006)",
        "correction_source": "Diapo TD 2",
        "correction_source_detail": "UE 304 - TD 2 symptome.pptx (Slide 3)",
        "q_num": "TD2-02",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "Dans la diapositive 3 du TD 2 (« Symptôme comme expression d'un conflit psychique »), que signifie l'affirmation selon laquelle le symptôme est « à la fois actuel ET inactuel » ?",
        "options": [
            {"letter": "A", "text": "Il est une formation de compromis actuelle (qui se donne à voir dans le présent de la vie quotidienne) tout en réactualisant une scène ou un conflit passé refoulé (« inactuel », comme la nuit de noces dans le cas n°1 de Freud).", "explanation": "Explication exacte de la slide 3 : le symptôme noue une manifestation présente répétée et une trace historique refoulée toujours active dans l'inconscient."},
            {"letter": "B", "text": "Le refoulement porte sur la représentation inconciliable, et le symptôme matérialise le retour déformé de ce refoulé.", "explanation": "Mécanisme métapsychologique rappelé slide 3 : « Refoulement porte sur la représentation -> retour du refoulé sous forme de symptôme »."},
            {"letter": "C", "text": "La résistance traduit le fait que « le sujet ne veut rien savoir du symptôme » : bien qu'il se donne à voir, le sujet en ignore le sens (il lui paraît « hors sens »).", "explanation": "Formulation textuelle des deux derniers points de la slide 3."},
            {"letter": "D", "text": "« Inactuel » signifie que le symptôme a totalement cessé d'exister et ne produit plus aucun effet psychique.", "explanation": "En psychanalyse, l'inconscient ignore le temps : l'inactuel désigne l'infantile ou le passé non dépassé qui conserve toute sa charge actuelle."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Formation de compromis issue du retour du refoulé, le symptôme conjugue deux temporalités (actuelle dans son exécution compulsive, inactuelle dans sa racine historique refoulée) et se heurte à la résistance du sujet qui en ignore le sens."
    },
    {
        "document": DOC_TD2,
        "source": "UE 304 - TD 2 symptome.pptx (Freud, 1917 ; Metz & Thevenot, 2006)",
        "correction_source": "Diapo TD 2",
        "correction_source_detail": "UE 304 - TD 2 symptome.pptx (Slide 4)",
        "q_num": "TD2-03",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "À quelle métaphore freudienne la diapositive 4 du TD 2 (« Le symptôme comme énigme/rébus ») compare-t-elle le déchiffrement clinique du symptôme ?",
        "options": [
            {"letter": "A", "text": "À l'image des hiéroglyphes (Freud, Le mot d'esprit et sa relation à l'inconscient) : le symptôme est « déguisé » et demande à être déchiffré à travers la parole associative du sujet.", "explanation": "Référence explicite de la slide 4 : comme un rébus ou une écriture hiéroglyphique, le symptôme ne se lit pas selon son apparence brute mais selon ses liaisons signifiantes."},
            {"letter": "B", "text": "Cette dimension d'énigme ouvre directement la question de la demande du patient et de son adresse à un interlocuteur dans le transfert.", "explanation": "Point souligné slide 4 : le symptôme s'adresse à un autre (comme les troubles du comportement de Bertrand adressés à ses parents)."},
            {"letter": "C", "text": "À un dictionnaire médical universel où chaque symptôme possède une traduction fixe identique pour tous les patients sans écouter le sujet.", "explanation": "Contresens total : la psychanalyse récuse toute clé des songes standardisée au profit des associations singulières du patient."},
            {"letter": "D", "text": "Dans l'exemple du cas Bertrand cité sur cette diapositive, le conflit psychique s'exprime de manière déguisée à travers les troubles du comportement.", "explanation": "Mention explicite au bas de la slide 4 : « Cf : Cas Bertrand : Le conflit psychique est exprimé par les troubles du comportement »."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "La slide 4 du TD 2 présente le symptôme comme un rébus ou un hiéroglyphe déguisé qui appelle un travail de déchiffrement dans un cadre d'adresse transférentielle, à l'image des agirs comportementaux de Bertrand."
    },
    {
        "document": DOC_TD2,
        "source": "UE 304 - TD 2 symptome.pptx (Freud, 1917 ; Metz & Thevenot, 2006)",
        "correction_source": "Diapo TD 2",
        "correction_source_detail": "UE 304 - TD 2 symptome.pptx (Slide 5)",
        "q_num": "TD2-04",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "D'après la diapositive 5 du TD 2 (« Le symptôme entre souffrance et bénéfice »), en quoi le symptôme est-il qualifié d'« hybride » dans l'économie psychique ?",
        "options": [
            {"letter": "A", "text": "Parce que le psychisme est en lutte dynamique pour maintenir l'homéostasie (l'équilibre psychique) : le symptôme est à la fois pathologique ET doté d'une fonction régulatrice dans l'économie psychique du sujet.", "explanation": "Définition textuelle de la slide 5 : cette double face (pathologique + fonction économique équilibrante) fonde son statut hybride."},
            {"letter": "B", "text": "La souffrance pousse à consulter lorsque le symptôme « coûte trop cher » psychiquement au sujet ou à son entourage.", "explanation": "Tant que le compromis reste économique, il peut être toléré ; c'est l'excès de coût psychique qui génère la plainte."},
            {"letter": "C", "text": "Le « bénéfice secondaire » du symptôme (avantages relationnels ou narcissiques tirés après coup de l'état morbide) alimente la résistance à la disparition du symptôme et nécessite un travail d'élaboration.", "explanation": "Dernier point de la slide 5 : le Moi intègre le symptôme et tire profit de ses bénéfices secondaires, freinant la guérison."},
            {"letter": "D", "text": "« Hybride » signifie qu'un symptôme associe toujours à parts égales une lésion bactérienne infectieuse et une mutation chromosomique.", "explanation": "Aucune rapport avec le concept psychanalytique d'hybridité économique du symptôme."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La slide 5 éclaire le paradoxe économique du symptôme : hybride entre souffrance pathologique et maintien de l'homéostasie psychique, il s'entoure de défenses et de bénéfices secondaires qui résistent à sa levée sans élaboration."
    },
    {
        "document": DOC_TD2,
        "source": "UE 304 - TD 2 symptome.pptx (Metz & Thevenot, 2006)",
        "correction_source": "Diapo TD 2 & Texte Metz et Thevenot (2006)",
        "correction_source_detail": "UE 304 - TD 2 symptome.pptx (Slide 1) & Poly TD 2 (p. 438-440)",
        "q_num": "TD2-05",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "Dans l'article étudié au TD 2 « Trouble ou symptôme, comment penser la psychopathologie contemporaine ? » (C. Metz & A. Thevenot, 2006), quelle critique les auteures adressent-elles à l'inflation contemporaine de la notion de « trouble » ?",
        "options": [
            {"letter": "A", "text": "L'usage actuel du mot « trouble » (expertise Inserm sur le trouble des conduites, DSM-IV) privilégie la quantification de comportements observables dérangeant l'ordre social (« trublion »), au risque de prendre les effets pour les causes.", "explanation": "Analyse développée p. 438 et 444 : le trouble désigne ce qui échappe à la maîtrise et dérange l'ordre, occultant les enjeux psychiques sous-jacents."},
            {"letter": "B", "text": "Dans la logique « un trouble à réduire » (modèle neuroscientifique / TCC / Ritaline, repérage préconisé dès 36 mois dans le carnet de santé), les notions de structure psychique, de conflit inconscient et de modalités défensives sont écartées.", "explanation": "Pages 439-440 : le trouble n'est plus à élucider mais à abraser par médicament ou rééducation d'autogestion émotionnelle."},
            {"letter": "C", "text": "Comme le souligne Roger Misès (2005), la catégorie « trouble du comportement » regroupe artificiellement des sujets très différents sur le plan psychopathologique (troubles réactionnels, névrotiques, psychotiques, pathologies limites ou narcissiques) appelant pourtant des prises en charge distinctes.", "explanation": "Argument clinique central cité p. 440 : une symptomatologie comportementale semblable recouvre des structures radicalement différentes."},
            {"letter": "D", "text": "Metz et Thevenot préconisent d'éradiquer immédiatement tout symptôme comportemental dès la première séance par des conseils éducatifs directifs aux parents.", "explanation": "Elles avertissent au contraire (p. 441, 444) que vouloir éradiquer d'emblée le symptôme revient à ne pas entendre son message et risque de le déplacer ou de le renforcer."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Metz et Thevenot (2006) opposent deux paradigmes aux conséquences cliniques radicalement divergentes : « un trouble à réduire » (quantification comportementale athéorique) versus « un symptôme à entendre » dans l'organisation psychodynamique singulière et familiale de l'enfant."
    },
    {
        "document": DOC_TD2,
        "source": "UE 304 - TD 2 symptome.pptx (Metz & Thevenot, 2006)",
        "correction_source": "Diapo TD 2 & Texte Metz et Thevenot (2006)",
        "correction_source_detail": "UE 304 - TD 2 symptome.pptx & Poly TD 2 (p. 440-444)",
        "q_num": "TD2-06",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "Quelles formules théoriques de Maud Mannoni et de Jacques Lacan sont mobilisées par Metz et Thevenot (2006, TD 2) pour penser le « symptôme à entendre » chez l'enfant ?",
        "options": [
            {"letter": "A", "text": "Pour Maud Mannoni (1967) : « le symptôme vient à la place d'une parole qui manque créée à l'attention de l'interlocuteur ».", "explanation": "Citation exacte p. 440 : supprimer le symptôme d'emblée revient à bâillonner ce message adressé à l'autre."},
            {"letter": "B", "text": "Pour Jacques Lacan (1973), le symptôme comporte une part de jouissance/satisfaction, et pour certains sujets il peut même avoir une fonction de prothèse (« sinthome », 1962) nouant le Réel, le Symbolique et l'Imaginaire afin d'éviter l'effondrement.", "explanation": "Page 441 : Lacan distingue ainsi le « sinthome » qui soutient la structure et ne chute pas, du symptôme névrotique qui tombe « de surcroît » lorsque le sujet accède à sa parole."},
            {"letter": "C", "text": "Pour Jacques Lacan (1986, Deux notes sur l'enfant) : « le symptôme de l'enfant se trouve en place de répondre à ce qu'il y a de symptomatique dans la structure familiale ».", "explanation": "Citation clé de la page 444 éclairant l'intrication du symptôme infantile avec les conflits du couple parental et l'histoire transgénérationnelle."},
            {"letter": "D", "text": "Pour Lacan et Mannoni, le symptôme de l'enfant est strictement héréditaire et indépendant de la dynamique parentale.", "explanation": "Tout leur apport démontre au contraire l'inscription langagière, intersubjective et familiale du symptôme de l'enfant."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "L'article du TD 2 articule ces trois repères majeurs (Mannoni 1967 sur la parole manquante adressée, Lacan 1962/1973 sur jouissance et prothèse/sinthome, Lacan 1986 sur la réponse au symptôme de la structure familiale) pour fonder l'écoute psychothérapique."
    },
    {
        "document": DOC_TD2,
        "source": "UE 304 - TD 2 symptome.pptx (Cas Bertrand – Metz & Thevenot, 2006)",
        "correction_source": "Diapo TD 2 & Texte Metz et Thevenot (2006)",
        "correction_source_detail": "UE 304 - TD 2 symptome.pptx (Slides 4-5) & Poly TD 2 (p. 441-444)",
        "q_num": "TD2-07",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "Dans la vignette clinique de Bertrand (près de 8 ans, suivi en CMPP pour « troubles du comportement » et agressivité scolaire, TD 2), quelle dynamique familiale et psychique l'écoute analytique met-elle en lumière ?",
        "options": [
            {"letter": "A", "text": "Une emprise et une intrusion corporelle maternelles marquées (baiser sur la bouche en entretien, surveillance à la grille de l'école, mère parlant à sa place, co-sommeil en cas de maladie, éloignement géographique du père chez les grands-parents maternels).", "explanation": "Section 3.2.1 (p. 442-443) : « Un symptôme en réponse à l'emprise maternelle » — la proximité corporelle entretient une excitation œdipienne angoissante."},
            {"letter": "B", "text": "Un père blessé dans sa propre histoire infantile (orphelin de mère à 11 ans, père mutique et violent) qui peine à exercer une autorité tierce séparatrice (« je préfère la carotte au fait de me fâcher »).", "explanation": "L'unique entretien avec le père révèle comment sa crainte de répéter la violence paternelle entrave sa fonction de tiers face à la mère."},
            {"letter": "C", "text": "L'agressivité de Bertrand prend tout son sens de formation de compromis : elle lui sert de défense vitale contre l'emprise maternelle pour tenter de conquérir un corps et un espace à lui (illustré dès le 1er entretien par le modelage d'un « cobra à deux têtes qui veulent chacun un corps »).", "explanation": "Interprétation centrale (p. 442-443) : se bagarrer permet à Bertrand d'exister autrement que livré passivement au corps maternel."},
            {"letter": "D", "text": "Le clinicien obtient la guérison en soumettant Bertrand à un programme intensif de punitions comportementales et de conseils éducatifs à chaque séance.", "explanation": "Les auteures soulignent explicitement (p. 441, 444) que les « troubles du comportement » n'ont fait l'objet d'aucun travail direct ni conseil éducatif, et ont pourtant cessé « de surcroît » grâce à la symbolisation."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Chez Bertrand, l'agitation agressive n'est pas un déficit neurologique isolé mais une formation de compromis défensive face à la proximité incestuelle/intrusive maternelle et à la défaillance du tiers paternel."
    },
    {
        "document": DOC_TD2,
        "source": "UE 304 - TD 2 symptome.pptx (Freud, 1917 ; Metz & Thevenot, 2006)",
        "correction_source": "Diapo TD 2 & Textes TD 2",
        "correction_source_detail": "UE 304 - TD 2 symptome.pptx & Poly TD 2 (p. 441-444)",
        "q_num": "TD2-08",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "Comment s'opèrent la « séparation psychique et la chute du symptôme » dans le second temps de la psychothérapie de Bertrand (Metz & Thevenot, 2006, TD 2) ?",
        "options": [
            {"letter": "A", "text": "Le dispositif consistant à recevoir Bertrand et sa mère séparément (après le premier entretien commun) instaure concrètement dans le cadre une différenciation des espaces psychiques.", "explanation": "Direction du travail précisée p. 441 : offrir à l'enfant un lieu de parole propre soumis à la règle des associations libres."},
            {"letter": "B", "text": "En dessinant un ballon « en fer / très dur » puis en confiant un secret excluant sa mère (« on dit pas à maman »), Bertrand inaugure un espace psychique intime nécessaire à l'activité de penser.", "explanation": "Section 3.2.2 (p. 443) : pouvoir garder un secret vis-à-vis de la mère signe l'émergence d'une frontière psychique séparatrice."},
            {"letter": "C", "text": "Par ses dessins jubilatoires de personnages couturés et de monstres piquants et saignants, ainsi que l'évocation de ses sentiments amoureux et agressifs œdipiens, Bertrand passe « de l'agir à la représentation de la violence », transformant son agressivité en dynamisme scolaire et social.", "explanation": "Pages 442-444 : la figurabilité et la mise en mots dans le transfert rendent inutile le recours au symptôme agi."},
            {"letter": "D", "text": "De son côté, la mère passe des plaintes répétitives sur son fils à une interrogation sur elle-même (son retour chez ses propres parents, l'opération de Bertrand à 2 ans) et déplace ses critiques vers le père, desserrant son emprise sur l'enfant.", "explanation": "Le travail parallèle avec les parents permet de désintriquer l'enfant des angoisses transgénérationnelles parentales."}
        ],
        "correct": ["A", "B", "C", "D"],
        "explanation": "L'après-coup de la cure de Bertrand révèle deux temps exemplaires : le dévoilement de l'intrusion maternelle, puis la conquête d'une séparation psychique permettant le passage de l'agir à la représentation fantasmatique et la chute durable du symptôme."
    },

    # =========================================================================
    # FICHIER 3 : Diapo TD 3 PY 304.pdf (8 questions)
    # =========================================================================
    {
        "document": DOC_TD3,
        "source": "Diapo TD 3 PY 304.pdf (Approche structurale & Névroses)",
        "correction_source": "Diapo TD 3",
        "correction_source_detail": "Diapo TD 3 PY 304.pdf (Page 1)",
        "q_num": "TD3-01",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "Sur la diapositive 1 du TD 3 (« Approche Structurale de la Personnalité »), que signifie la « métaphore freudienne du bloc de cristal » appliquée aux structures compensées et décompensées ?",
        "options": [
            {"letter": "A", "text": "Comme un bloc de cristal qui, s'il tombe et se brise, ne se casse pas au hasard mais selon ses lignes de clivage internes préexistantes (invisibles tant qu'il était intact), un sujet décompense selon les lignes de force de sa structure psychique préalable.", "explanation": "Métaphore célèbre de Freud (1933) citée page 1 du diapo TD 3 pour illustrer le continuum normal/pathologique et le passage de la structure compensée à la structure décompensée."},
            {"letter": "B", "text": "Selon la définition de Jean Bergeret citée sur cette diapositive, la structure correspond, dans un état psychique morbide ou non, aux éléments métapsychologiques profonds et fondamentaux de la personnalité fixés en un assemblage stable et définitif.", "explanation": "Citation littérale de J. Bergeret figurant au centre de la page 1 du diapo TD 3."},
            {"letter": "C", "text": "Tant qu'une structure névrotique ou psychotique demeure « compensée », le sujet ne présente pas de pathologie mentale manifeste tout en possédant déjà son mode d'organisation structural.", "explanation": "C'est pourquoi structure de personnalité (repère métapsychologique chez le sujet sain ou malade) ne doit jamais être confondue avec maladie décompensée."},
            {"letter": "D", "text": "La métaphore du cristal signifie qu'un sujet de structure névrotique adulte se transforme librement en structure psychotique chaque fois qu'il subit un stress léger.", "explanation": "Chez Bergeret, une fois fixée en assemblage stable et définitif, une structure vraie ne permute pas avec l'autre ; elle décompense dans sa propre lignée."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La page 1 du TD 3 articule le continuum normal/pathologique via la métaphore freudienne du cristal et la définition de Bergeret : la structure préexiste à l'état compensé (sain) et détermine la forme des symptômes en cas de brisure (décompensation)."
    },
    {
        "document": DOC_TD3,
        "source": "Diapo TD 3 PY 304.pdf (Approche structurale & Névroses)",
        "correction_source": "Diapo TD 3",
        "correction_source_detail": "Diapo TD 3 PY 304.pdf (Pages 1-2)",
        "q_num": "TD3-02",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "D'après les diapositives 1 et 2 du TD 3, quelle différence distingue le découpage structural de Freud/Lacan de celui de Jean Bergeret, et quelles entités cliniques Bergeret rattache-t-il à chaque lignée ?",
        "options": [
            {"letter": "A", "text": "En psychanalyse (réf. Freud et Lacan), la trilogie distingue Névrose, Psychose et Perversions ; en psychopathologie clinique (réf. Bergeret), on distingue Structure Névrotique, Structure Psychotique et Organisation État-limite.", "explanation": "Opposition liminaire posée en haut de la page 1 du diapo TD 3."},
            {"letter": "B", "text": "La structure névrotique décompensée regroupe sur le diapo TD 3 les formes hystérique, obsessionnelle, phobique et traumatique.", "explanation": "Liste exacte figurant au bas de la page 1 du diapo TD 3."},
            {"letter": "C", "text": "La structure psychotique décompensée regroupe la schizophrénie, la Psychose Hallucinatoire Chronique (PHC), la paranoïa et la Psychose Maniaco-Dépressive (PMD).", "explanation": "Liste exacte figurant page 1 du diapo TD 3."},
            {"letter": "D", "text": "L'organisation État-limite exclut les personnalités narcissiques, borderline, psychopathiques et les aménagements caractériels ou psychosomatiques.", "explanation": "C'est l'inverse : la page 1 définit précisément l'organisation État-limite par les personnalités narcissiques, borderline, psychopathiques et les aménagements caractériels ou psychosomatiques."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Le TD 3 compare la triade psychanalytique (névrose/psychose/perversion) et le modèle de Bergeret (structures névrotique et psychotique vs organisation état-limite regroupant pathologies narcissiques, borderline, psychopathie et aménagements psychosomatiques)."
    },
    {
        "document": DOC_TD3,
        "source": "Diapo TD 3 PY 304.pdf (Approche structurale & Névroses)",
        "correction_source": "Diapo TD 3",
        "correction_source_detail": "Diapo TD 3 PY 304.pdf (Page 2)",
        "q_num": "TD3-03",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "Dans le tableau comparatif de la diapositive 2 du TD 3 (« Mode de fonctionnement et spécificité de chaque structure »), quelles associations [Lignée — Angoisse — Relation d'objet — Défense] sont exactes ?",
        "options": [
            {"letter": "A", "text": "Névrose : Angoisse de castration — Relation d'objet génitale (triangulation œdipienne) — Refoulement.", "explanation": "Première ligne exacte du tableau de la page 2 (symptômes : conversion corporelle, pensées/rituels obsessionnels, phobie)."},
            {"letter": "B", "text": "Psychose : Angoisse de morcellement et de mort — Relation d'objet fusionnelle / symbiotique — Déni de la réalité, rejet ou Forclusion du Nom-du-Père.", "explanation": "Deuxième ligne exacte du tableau de la page 2 (intégrant le concept lacanien de forclusion du Nom-du-Père au côté du déni de la réalité)."},
            {"letter": "C", "text": "État-limite : Angoisse de perte d'objet et d'abandon — Relation d'objet anaclitique (amour/haine) — Clivage.", "explanation": "Troisième ligne exacte du tableau de la page 2 du diapo TD 3."},
            {"letter": "D", "text": "État-limite : Angoisse de morcellement — Relation d'objet génitale triangulée — Refoulement secondaire.", "explanation": "Mélange erroné empruntant l'angoisse à la psychose et la relation d'objet / défense à la névrose."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Ce tableau matriciel du TD 3 (page 2) constitue la grille de lecture fondamentale pour toute étude de cas clinique en croisant symptômes, nature de l'angoisse, relation d'objet et mécanismes de défense."
    },
    {
        "document": DOC_TD3,
        "source": "Diapo TD 3 PY 304.pdf (Approche structurale & Névroses)",
        "correction_source": "Diapo TD 3",
        "correction_source_detail": "Diapo TD 3 PY 304.pdf (Pages 3-4)",
        "q_num": "TD3-04",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Que mettent en évidence les diapositives 3 et 4 du TD 3 concernant les caractéristiques générales de la névrose et le « Schéma des dynamiques inconscientes » ?",
        "options": [
            {"letter": "A", "text": "Dans la névrose, le Moi est organisé autour du génital et du complexe d'Œdipe, aux prises avec un conflit entre les désirs/pulsions du Ça et les interdits du Surmoi (notamment l'interdit de l'inceste), générant une angoisse de castration vécue comme culpabilité.", "explanation": "Synthèse exacte des trois premiers points de la page 3 du diapo TD 3."},
            {"letter": "B", "text": "Le maintien du contact avec la réalité se traduit chez le névrosé par la conscience du caractère pathologique de ses troubles, entraînant souffrance et critique de ses propres symptômes.", "explanation": "Quatrième point de la page 3, critère différentiel majeur face à la psychose."},
            {"letter": "C", "text": "Le schéma de la page 4 illustre comment une représentation refoulée dans le Système Inconscient subit une chaîne de déplacements (représentations substitutives 1 -> 2 -> 3 -> 4) pour franchir le Préconscient et émerger dans le Système Conscient sous forme de symptômes.", "explanation": "Lecture exacte du « Schéma des dynamiques inconscientes » de la diapositive 4."},
            {"letter": "D", "text": "Dans la névrose, la barrière entre Inconscient et Préconscient-Conscient est totalement abolie, provoquant un délire hallucinatoire permanent.", "explanation": "L'abolition des limites topiques relève de la décompensation psychotique ; la névrose témoigne au contraire de la vigueur du refoulement et du déplacement."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Les pages 3 et 4 du TD 3 montrent comment le conflit intrapsychique œdipien (Ça vs Surmoi), endigué par le refoulement, ne trouve d'issue consciente qu'au prix d'un déplacement associatif producteur de symptômes égodystoniques critiqués par le sujet."
    },
    {
        "document": DOC_TD3,
        "source": "Diapo TD 3 PY 304.pdf (Approche structurale & Névroses)",
        "correction_source": "Diapo TD 3",
        "correction_source_detail": "Diapo TD 3 PY 304.pdf (Page 5)",
        "q_num": "TD3-05",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Selon la diapositive 5 du TD 3 (« Les différentes organisations névrotiques »), quels traits relationnels et psychodynamiques distinguent spécifiquement l'hystérie, la névrose obsessionnelle et la névrose phobique ?",
        "options": [
            {"letter": "A", "text": "La névrose hystérique associe au polymorphisme des conversions somatiques (sans causalité organique) une forte composante émotionnelle et relationnelle marquée par un jeu de séduction, une érotisation de la relation, une théâtralisation et une tendance à la dramatisation.", "explanation": "Description littérale du premier bloc de la page 5 du diapo TD 3."},
            {"letter": "B", "text": "La névrose obsessionnelle met en jeu un conflit entre pulsions refoulées et un « Surmoi rigide et sadique », investissant la sphère de la pensée avec une volonté de maîtrise et une croyance en la « toute-puissance de la pensée ».", "explanation": "Description littérale du deuxième bloc de la page 5 du diapo TD 3 (idées fixes, ruminations, doutes, rituels)."},
            {"letter": "C", "text": "La névrose phobique implique le refoulement de désirs agressifs, suivis de mécanismes de projection, déplacement et concentration de l'angoisse sur un objet/situation externe, associés à l'évitement ou à des « comportements contra-phobiques ».", "explanation": "Description littérale du troisième bloc de la page 5 du diapo TD 3."},
            {"letter": "D", "text": "La névrose obsessionnelle se caractérise par l'absence totale de Surmoi et par une conversion motrice théâtrale sans aucune activité de rumination mentale.", "explanation": "Inversion complète avec l'hystérie et méconnaissance du Surmoi cruel/sadique de l'obsessionnel."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La diapositive 5 du TD 3 offre un condensé différentiel précieux : conversion polymorphe + érotisation/dramatisation relationnelle (hystérie) ; Surmoi rigide et sadique + maîtrise et toute-puissance de la pensée (obsessionnelle) ; refoulement agressif + projection/déplacement et conduites d'évitement ou contra-phobiques (phobie)."
    },
    {
        "document": DOC_TD3,
        "source": "Diapo TD 3 PY 304.pdf & Poly TD 3 (Cas de Mme L.)",
        "correction_source": "Diapo TD 3 & Étude de cas Mme L.",
        "correction_source_detail": "Diapo TD 3 PY 304.pdf (Page 6) & Poly TD 3 (p. 44-45)",
        "q_num": "TD3-06",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Dans l'étude de cas de Madame L. (45 ans, TD 3), quels éléments sémiologiques et relationnels orientent vers une organisation névrotique hystérique ?",
        "options": [
            {"letter": "A", "text": "Une présentation soignée, souriante, coquette et séductrice (« ne paraissant pas son âge »), venue consulter sans véritable demande personnelle sur l'insistance de son médecin traitant.", "explanation": "Modalité relationnelle typique décrite dès les premières lignes du cas Mme L. (séduction, demande portée par un tiers médical)."},
            {"letter": "B", "text": "Un polymorphisme fonctionnel somatique sans anomalie organique aux examens : troubles digestifs (gastralgies, intolérances), troubles gynécologiques tus par pudeur, céphalées/migraines, sensations vertigineuses avec crainte agoraphobique de sortir seule, et épisodes d'abattement avec clinophilie.", "explanation": "Ensemble des plaintes somatiques labiles et réversibles relevées dans l'observation, associées à des craintes hypocondriaques (peur d'un cancer caché) irritant l'entourage."},
            {"letter": "C", "text": "Une mise en échec et une disqualification des médecins généralistes et spécialistes jugés incompétents (à l'exception d'un homéopathe idéalisé « seul à la comprendre »), doublées d'un déni défensif de toute causalité psychologique.", "explanation": "Mécanisme classique de résistance et de quête affective de reconnaissance médicale tout en maintenant à distance le conflit intrapsychique."},
            {"letter": "D", "text": "Un syndrome dissociatif schizophrénique avec néologismes, barrages et hallucinations auditives impératives.", "explanation": "Mme L. ne présente aucun trouble du cours de la pensée ni phénomène délirant ou hallucinatoire."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "L'observation de Mme L. réunit la sémiologie somatique polymorphe sans substrat lésionnel, la tonalité relationnelle séductrice, la mise en échec du corps médical, les affects dépressifs/clinophiles et la méconnaissance défensive de l'origine psychique."
    },
    {
        "document": DOC_TD3,
        "source": "Diapo TD 3 PY 304.pdf & Poly TD 3 (Cas de Mme L.)",
        "correction_source": "Diapo TD 3 & Étude de cas Mme L.",
        "correction_source_detail": "Diapo TD 3 PY 304.pdf (Page 6) & Poly TD 3 (p. 45)",
        "q_num": "TD3-07",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Quelle hypothèse psychopathologique centrale la diapositive 6 du TD 3 et l'anamnèse de Madame L. permettent-elles de formuler quant à l'origine inconsciente de ses symptômes ?",
        "options": [
            {"letter": "A", "text": "Alors qu'elle banalise initialement son enfance (« Normale, il n'y a rien à en dire, d'ailleurs je n'ai plus de souvenirs... » — amnésie infantile/refoulement), elle révèle avoir été « adorée par son père, un homme merveilleux mort accidentellement quand elle avait 18 ans ».", "explanation": "Indice anamnestique majeur : le contraste entre l'affirmation d'oubli et l'idéalisation intacte du père brutalement disparu à l'entrée dans l'âge adulte."},
            {"letter": "B", "text": "Ses symptômes s'inscrivent dans une problématique œdipienne non résolue articulée au deuil pathologique de ce père idéalisé : elle épouse peu après un homme de 15 ans son aîné (substitut paternel qui « n'a pas su la consoler et l'a bien déçue »).", "explanation": "La page 6 du diapo TD 3 résume explicitement : « Cas de Mme L. 45 ans. Névrose Hystérique. Manifestations somatiques et affects dépressifs, problématique œdipienne en lien avec le deuil pathologique du père »."},
            {"letter": "C", "text": "Ses épisodes dépressifs et la recrudescence actuelle des troubles surviennent lorsque ses aménagements compensatoires vacillent : départ de son fils unique (pour lequel elle s'était « sacrifiée »), mise à la retraite d'un mari jugé trop dépendant, et regret d'une inclinaison amoureuse platonique écartée « par devoir ».", "explanation": "L'insatisfaction libidinale et la perte de sa position sacrificielle maternelle réactivent le conflit entre désir interdit et devoir surmoïque."},
            {"letter": "D", "text": "Ses troubles digestifs et vertigineux sont causés par une démence neurodégénérative précoce confirmée par l'imagerie cérébrale.", "explanation": "Tous les examens spécialisés se sont avérés strictement normaux."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Chez Mme L., le refoulement (amnésie déclarée), la fixation œdipienne au père idéalisé mort accidentellement lorsqu'elle avait 18 ans (deuil non élaboré), le choix conjugal substitutif décevant et le renoncement « par devoir » au désir amoureux s'expriment par conversion somatique et affects dépressifs."
    },
    {
        "document": DOC_TD3,
        "source": "Diapo TD 3 PY 304.pdf (Synthèse des 4 cas cliniques)",
        "correction_source": "Diapo TD 3",
        "correction_source_detail": "Diapo TD 3 PY 304.pdf (Page 6)",
        "q_num": "TD3-08",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Sur la diapositive 6 du TD 3 (« La névrose : étude des cas cliniques »), comment sont synthétisés et articulés les quatre cas cliniques étudiés entre les TD 2 et 3 ?",
        "options": [
            {"letter": "A", "text": "Les quatre cas (dame de 30 ans, jeune fille de 19 ans chez Freud ; Bertrand de 8 ans chez Metz & Thevenot ; Mme L. de 45 ans) illustrent chacun à leur manière le symptôme comme expression d'un conflit psychique témoignant d'une problématique œdipienne sous-jacente.", "explanation": "Chapeau fédérateur posé en haut de la diapositive 6 du TD 3."},
            {"letter": "B", "text": "Chez la jeune fille de 19 ans décrite par Freud, le tableau associe névrose obsessionnelle (rituels du cérémonial du coucher) et agoraphobie.", "explanation": "Double repérage diagnostique souligné tant par Freud (XVIIe Leçon) que par la diapositive 6 du TD 3."},
            {"letter": "C", "text": "Chez Bertrand (8 ans), dont le Moi est décrit sur la diapositive comme « pré-organisé sur un mode névrotique », les troubles du comportement agressifs constituent un symptôme répondant à une problématique familiale et œdipienne.", "explanation": "Précision métapsychologique explicite de la page 6 du diapo TD 3 : « (Moi pré-organisé sur un mode névrotique) »."},
            {"letter": "D", "text": "La diapositive 6 conclut que ces quatre patients relèvent d'une structure psychotique schizophrénique nécessitant un internement définitif.", "explanation": "Tous les quatre illustrent au contraire la clinique des organisations et pré-organisations névrotiques."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La page 6 du TD 3 relie magistralement les quatre vignettes cliniques au programme : derrière la diversité des âges (8, 19, 30, 45 ans) et des expressions (agirs infantiles, rituels obsessionnels, agoraphobie, conversions hystériques), le symptôme exprime toujours un compromis face à la conflictualité œdipienne."
    },

    # =========================================================================
    # FICHIER 4 : PPT TD 4 - La psychose.pptx (8 questions)
    # =========================================================================
    {
        "document": DOC_TD4,
        "source": "PPT TD 4 - La psychose.pptx",
        "correction_source": "Diapo TD 4",
        "correction_source_detail": "PPT TD 4 - La psychose.pptx (Slides 2-4, 10)",
        "q_num": "TD4-01",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "D'après les diapositives 2, 3 et 10 du TD 4 (« La Psychose »), quels repères fondamentaux définissent l'organisation (ou structure) psychotique et sa décompensation ?",
        "options": [
            {"letter": "A", "text": "Être structuré sur un mode psychotique ne signifie pas présenter une pathologie mentale avérée : la maladie psychotique n'apparaît qu'en cas de « décompensation » suite à d'importantes difficultés internes ou externes.", "explanation": "Rappel liminaire de la slide 2 du TD 4 distinguant structure compensée et pathologie décompensée."},
            {"letter": "B", "text": "Dans l'organisation psychotique, l'instance dominante est le Ça, le conflit oppose le Ça (ou le Moi soumis au Ça) à la réalité extérieure rejetée, et les défenses prévalentes sont le clivage du Moi, le déni de la réalité et la projection.", "explanation": "Liste exacte des caractéristiques structurales de la slide 3 du TD 4."},
            {"letter": "C", "text": "La synthèse (slide 10) souligne l'angoisse de morcellement et de mort, la relation d'objet fusionnelle, le non-accès à l'Œdipe et à la différence des sexes, ainsi qu'une « porosité des limites » (absence de différenciation entre le dedans et le dehors).", "explanation": "Points textuels de la slide 10 éclairant l'instabilité relationnelle et les phénomènes hallucinatoires/d'influence."},
            {"letter": "D", "text": "Dans la psychose décompensée, l'instance dominante est le Surmoi œdipien et le patient critique lucidement le caractère morbide de son délire.", "explanation": "Le Surmoi œdipien domine dans la névrose ; dans la psychose, le sujet adhère à sa néo-réalité délirante sans reconnaître le caractère morbide de son trouble (slide 4)."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Le TD 4 rappelle la distinction structure/pathologie et synthétise l'organisation psychotique : primat du Ça, rejet de la réalité extérieure au profit d'une néo-réalité délirante, défenses archaïques (clivage, déni, projection), porosité dedans/dehors et angoisse de morcellement."
    },
    {
        "document": DOC_TD4,
        "source": "PPT TD 4 - La psychose.pptx",
        "correction_source": "Diapo TD 4",
        "correction_source_detail": "PPT TD 4 - La psychose.pptx (Slides 5-7)",
        "q_num": "TD4-02",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Comment les diapositives 5, 6 et 7 du TD 4 classent-elles précisément les « trois grands groupes de psychoses » ?",
        "options": [
            {"letter": "A", "text": "Parmi les psychoses chroniques, on distingue la psychose chronique dissociative — la schizophrénie (terme créé par Bleuler en 1911 : dissociation + délire paranoïde + autisme) — et les psychoses chroniques non dissociatives : paranoïa, psychose hallucinatoire chronique (PHC) et paraphrénie.", "explanation": "Classification exacte de la slide 5 : distinction essentielle entre psychose chronique dissociative et non dissociatives (paranoïa interprétative, PHC à prédominance hallucinatoire, paraphrénie)."},
            {"letter": "B", "text": "Les psychoses affectives (PMD / trouble bipolaire / trouble schizo-affectif) débutent typiquement par un premier accès vers 30 ans et se distinguent de la dépression simple par leurs aspects cyclique, transitoire (retour possible à l'état antérieur entre les accès) et la perte de contact avec la réalité.", "explanation": "Précisions cliniques et âge moyen d'entrée (« Premier accès vers 30 ans ») figurant sur la slide 6 du TD 4."},
            {"letter": "C", "text": "Les psychoses aiguës comprennent les bouffées délirantes aiguës (BDA), les psychoses puerpérales, mais aussi les psychoses toxiques ou organiques, la manie délirante, la mélancolie délirante et les états confusionnels.", "explanation": "Liste complète des psychoses aiguës donnée sur la slide 7 du TD 4."},
            {"letter": "D", "text": "La psychose hallucinatoire chronique (PHC) et la paranoïa sont classées parmi les névroses traumatiques aiguës.", "explanation": "Ce sont toutes deux des psychoses chroniques non dissociatives (slide 5)."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Les slides 5 à 7 du TD 4 fournissent une nosographie complète des psychoses en trois ensembles : chroniques (dissociative = schizophrénie de Bleuler 1911 vs non dissociatives = paranoïa, PHC, paraphrénie), affectives (PMD, 1er accès vers 30 ans) et aiguës (BDA, puerpérale, toxique/organique, états confusionnels)."
    },
    {
        "document": DOC_TD4,
        "source": "PPT TD 4 - La psychose.pptx (Cas du Président Schreber)",
        "correction_source": "Diapo TD 4",
        "correction_source_detail": "PPT TD 4 - La psychose.pptx (Slide 8)",
        "q_num": "TD4-03",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "D'après la diapositive 8 du TD 4 consacrée à l'étude freudienne du Président Daniel Paul Schreber (« Mémoires d'un névropathe »), quels éléments biographiques et sémiologiques jalonnent ses deux épisodes pathologiques ?",
        "options": [
            {"letter": "A", "text": "Freud n'a pas suivi Schreber en cure psychanalytique mais a analysé le récit autobiographique publié par ce haut magistrat lui-même.", "explanation": "Point méthodologique souligné en ouverture de la slide 8 et du Poly TD 4."},
            {"letter": "B", "text": "Deux épisodes liés selon le malade à des « surmenages de l'esprit » se succèdent : un premier internement en automne 1884 chez le Pr Flechsig à Leipzig (diagnostiqué « hypocondrie grave », guéri fin 1885), puis un second effondrement grave en 1893 lorsqu'il accède à ses hautes fonctions de juriste (président de la Cour d'Appel de Dresde).", "explanation": "Chronologie exacte des deux décompensations de Schreber résumée sur la slide 8."},
            {"letter": "C", "text": "Son délire paranoïaque systématisé s'articule autour de deux points majeurs : la mission de rédempteur (racheter le monde et lui rendre la béatitude perdue) et la transformation corporelle d'homme en femme.", "explanation": "Formulation explicite de la slide 8 : « 2 points majeurs du délire sont : le rôle de rédempteur et la transformation en femme »."},
            {"letter": "D", "text": "Schreber présentait une démence sénile déficitaire l'empêchant d'écrire ou de tenir le moindre raisonnement juridique.", "explanation": "Au contraire, même au cœur de son système délirant, Schreber conserva une mémoire, une intelligence et des compétences juridiques remarquables qui lui permirent de plaider et d'obtenir la levée de son interdiction."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "L'étude par Freud des Mémoires du Président Schreber met en évidence deux décompensations en contexte de promotion/responsabilité (1884 puis 1893) aboutissant à un délire paranoïaque systématisé articulant émasculation (transformation en femme) et rédemption mystique."
    },
    {
        "document": DOC_TD4,
        "source": "PPT TD 4 - La psychose.pptx (Cas du Président Schreber)",
        "correction_source": "Diapo TD 4",
        "correction_source_detail": "PPT TD 4 - La psychose.pptx (Slide 8)",
        "q_num": "TD4-04",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "Comment Freud explique-t-il, sur la diapositive 8 du TD 4, la genèse psychodynamique du délire de persécution et de grandeur du Président Schreber ?",
        "options": [
            {"letter": "A", "text": "Les persécuteurs désignés par le délire (d'abord le médecin Pr Flechsig, puis Dieu) remplacent une figure autrefois aimée et vénérée (enracinée dans le complexe paternel) : « l'être à présent haï et redouté à cause de sa persécution est un être qui fut autrefois aimé et vénéré ».", "explanation": "Citation clé de Freud reproduite sur la slide 8 : le transfert affectif sur Flechsig réactive la position infantile envers le père."},
            {"letter": "B", "text": "Selon Freud, la particularité de la paranoïa réside en ce que, pour se défendre contre une « fantaisie de souhait homosexuelle » (liée aussi à la frustration réelle d'un mariage sans enfant), le sujet réagit par un délire de persécution via la projection.", "explanation": "Thèse étiologique centrale de Freud résumée sur la slide 8."},
            {"letter": "C", "text": "Les mécanismes caractéristiques posés par Freud associent : fixation au narcissisme, homosexualité refoulée, régression de la libido sur le Moi (produisant le délire de grandeur) et projection défensive ; la formation délirante étant finalement « une tentative de guérison, une reconstruction ».", "explanation": "Synthèse finale exacte des deux derniers paragraphes de la slide 8."},
            {"letter": "D", "text": "Pour Freud, le délire de Schreber s'explique uniquement par une lésion infectieuse de l'oreille interne sans aucun lien avec le narcissisme ni avec le complexe paternel.", "explanation": "Toute la démonstration freudienne vise précisément à dégager la logique libidinale, narcissique et projective de la paranoïa."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "À travers Schreber, Freud dévoile le ressort métapsychologique de la paranoïa : fixation narcissique, défense projective contre un souhait homosexuel passif envers l'imago paternelle (transformant l'amour en persécution), reflux mégalomaniaque sur le Moi et fonction reconstructrice du délire."
    },
    {
        "document": DOC_TD4,
        "source": "PPT TD 4 - La psychose.pptx (Cas de Vincent)",
        "correction_source": "Diapo TD 4",
        "correction_source_detail": "PPT TD 4 - La psychose.pptx (Slide 9)",
        "q_num": "TD4-05",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Dans l'étude du cas de Vincent (18 ans, lycéen retrouvé pieds nus à Paris en tenant des propos délirants, diapositive 9 du TD 4), quels signes sémiologiques précis sont relevés ?",
        "options": [
            {"letter": "A", "text": "Un « voyage pathologique » (explicitement distingué sur la diapositive d'une simple fugue névrotique) accompagné d'un syndrome de dépersonnalisation et de déréalisation avec vécu d'étrangeté.", "explanation": "Premier point sémiologique de la slide 9 : le départ impulsif commandé par une expérience délirante constitue un voyage pathologique et non une fugue hystérique."},
            {"letter": "B", "text": "Une « ecmnésie », définie sur la diapositive comme l'émergence de souvenirs anciens revécus comme une expérience actuelle (dans le train, il revoit défiler tous les passages de sa vie).", "explanation": "Terme sémiologique précis défini sur la slide 9 du TD 4."},
            {"letter": "C", "text": "Un syndrome d'influence (guidé par le regard des passants, les lumières dans le ciel, des messages subliminaux) au sein d'un délire brutal et polymorphe mêlant thèmes hypocondriaque (conviction d'avoir le SIDA), mégalomaniaque (chèque de 500 000 F / Mick Jagger) et mystique.", "explanation": "Richesse polymorphe des thèmes et coexistence de tous les mécanismes : hallucinations auditives, visuelles, kinesthésiques (vent qui le soulève), interprétations, illusions et imagination."},
            {"letter": "D", "text": "Un délire chronique en secteur purement interprétatif évoluant à bas bruit depuis plus de quinze ans sans aucune hallucination.", "explanation": "Il s'agit au contraire d'une éclosion aiguë brutale chez un lycéen de 18 ans mêlant multiples mécanismes hallucinatoires et imaginatifs."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La slide 9 du TD 4 dresse le relevé sémiologique complet de Vincent : voyage pathologique, dépersonnalisation/déréalisation, syndrome d'influence, ecmnésie et délire aigu polymorphe (hypocondriaque, mégalomaniaque, mystique) à mécanismes multiples."
    },
    {
        "document": DOC_TD4,
        "source": "PPT TD 4 - La psychose.pptx (Cas de Vincent)",
        "correction_source": "Diapo TD 4",
        "correction_source_detail": "PPT TD 4 - La psychose.pptx (Slide 9)",
        "q_num": "TD4-06",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Sur la diapositive 9 du TD 4 consacrée à Vincent (18 ans), quel diagnostic principal est retenu et sur quels arguments reposent les trois diagnostics différentiels discutés ?",
        "options": [
            {"letter": "A", "text": "L'hypothèse diagnostique retenue est une bouffée délirante polymorphe (ou psychose délirante aiguë, BDA).", "explanation": "Diagnostic principal posé au centre de la slide 9 devant la brutalité, le polymorphisme et la résolution en un mois."},
            {"letter": "B", "text": "La schizophrénie est écartée dans l'immédiat car les troubles psychotiques sont trop récents et qu'il n'y a ni discordance évidente ni repli autistique installé.", "explanation": "Premier diagnostic différentiel argumenté sur la slide 9."},
            {"letter": "C", "text": "La PMD (troubles maniaques ou mélancoliques) n'est pas retenue d'emblée car il s'agit d'un premier épisode (les antécédents familiaux ne suffisant pas à eux seuls), et la confusion mentale est écartée car il n'y a pas de désorientation temporo-spatiale majeure.", "explanation": "Deuxième et troisième diagnostics différentiels détaillés sur la slide 9."},
            {"letter": "D", "text": "Le pronostic exclut tout risque d'évolution ultérieure vers une schizophrénie ou un trouble bipolaire en cas de récidive.", "explanation": "Au contraire, la slide 9 avertit : si l'épisode reste isolé, Vincent peut retrouver une structure psychotique compensée, mais si les épisodes se répètent, on doit craindre une évolution chronique vers un trouble bipolaire ou une schizophrénie (vu son jeune âge)."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "L'analyse clinique du TD 4 (slide 9) illustre une démarche exemplaire de diagnostic différentiel autour d'une BDA : élimination argumentée de la schizophrénie (pas de dissociation/autisme, durée brève), de la PMD (1er accès) et de la confusion mentale, tout en réservant le pronostic évolutif."
    },
    {
        "document": DOC_TD4,
        "source": "PPT TD 4 - La psychose.pptx (Cas de Vincent)",
        "correction_source": "Diapo TD 4 & Poly TD 4",
        "correction_source_detail": "PPT TD 4 - La psychose.pptx (Slide 9) & Poly TD 4 (p. 47)",
        "q_num": "TD4-07",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Quels éléments anamnestiques et psychodynamiques éclairent la vulnérabilité structurale de Vincent lors de sa décompensation (TD 4, slide 9 & texte) ?",
        "options": [
            {"letter": "A", "text": "Un contexte familial lourdement marqué par la maladie psychiatrique, source d'angoisse majeure pour lui : mère suivie pour PMD, père présentant des troubles sensitifs et paranoïaques avec épisodes dépressifs, frère aîné de 21 ans hospitalisé plusieurs fois pour psychoses aiguës maniaques et délirantes.", "explanation": "Anamnèse familiale précise du texte de Vincent : il exprime sa peur panique d'être malade comme ses parents et son frère."},
            {"letter": "B", "text": "Une relation maternelle fusionnelle et envahissante/intrusive (il se plaint que sa mère « le prend pour un petit garçon »), entravant l'individuation à l'heure des remaniements identitaires et amoureux de ses 18 ans.", "explanation": "La slide 9 souligne : « Relation fusionnelle maternelle (mère envahissante/intrusive) » et « Vincent apparaît débordé par des questions identitaires »."},
            {"letter": "C", "text": "Un mois après l'hospitalisation, bien qu'il ne délire plus, il ne critique que très partiellement son épisode délirant (fragilité du réaménagement défensif).", "explanation": "Détail clinique important de la fin de l'observation montrant la précarité de la critique post-critique."},
            {"letter": "D", "text": "Vincent évoluait dans une famille sans aucun antécédent psychiatrique et entretenait une relation parfaitement distanciée et triangulée avec ses deux parents.", "explanation": "En contradiction directe avec toute l'anamnèse du cas."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La décompensation aiguë de Vincent surgit à 18 ans au croisement d'une relation maternelle fusionnelle/intrusive, d'un émoi amoureux récent et d'une angoisse identificatoire massive face aux pathologies psychotiques de ses parents et de son frère aîné."
    },
    {
        "document": DOC_TD4,
        "source": "PPT TD 4 - La psychose.pptx",
        "correction_source": "Diapo TD 4",
        "correction_source_detail": "PPT TD 4 - La psychose.pptx (Slides 5, 8, 9)",
        "q_num": "TD4-08",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "En comparant les deux études de cas du TD 4 — le Président Schreber et le jeune Vincent — quelles différences sémiologiques et évolutives majeures ressortent ?",
        "options": [
            {"letter": "A", "text": "Schreber illustre une psychose chronique non dissociative systématisée (paranoïa) construite sur des années en un système théologico-délirant fixe et ordonné, tandis que Vincent illustre une psychose délirante aiguë (BDA) brutale, polymorphe et résolutive en un mois.", "explanation": "Cette comparaison justifie le jumelage pédagogique des deux textes dans le TD 4."},
            {"letter": "B", "text": "En dehors de son système délirant, Schreber conserve l'ordre logique de son discours et ses hautes capacités intellectuelles et juridiques, alors que Vincent traverse un état aigu d'errance désorganisée (pieds nus, oubli de composter son billet, chèque de 500 000 F).", "explanation": "Contraste classique entre l'adaptation sectorisée du paranoïaque chronique et la désorganisation comportementale aiguë de la BDA."},
            {"letter": "C", "text": "Malgré leurs formes cliniques différentes, les deux cas manifestent un conflit entre le Moi/Ça et la réalité extérieure décevante ou angoissante, conduisant à la création d'une néo-réalité délirante.", "explanation": "Objectif pédagogique explicite formulé en page 4 du Poly TD pour l'ensemble du TD 4."},
            {"letter": "D", "text": "Vincent présente une paranoïa systématisée chronique apparue à 50 ans tandis que Schreber présente une bouffée délirante adolescente résolue en 48 heures.", "explanation": "Inversion complète des deux observations cliniques."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La mise en regard de Schreber et de Vincent au TD 4 permet d'appréhender l'unité structurale du registre psychotique (rejet de la réalité et néo-réalité délirante) tout en différenciant psychose chronique systématisée (paranoïa) et psychose délirante aiguë polymorphe (BDA)."
    },

    # =========================================================================
    # FICHIER 5 : Poly TD 2025 - copie.pdf — Textes intégraux TD 1 à 4 (8 questions)
    # =========================================================================
    {
        "document": DOC_POLY,
        "source": "Poly TD 2025 - copie.pdf (Freud, 1916/1917 – XVIIe Leçon « Le sens des symptômes »)",
        "correction_source": "Polycopié TD (TD 2)",
        "correction_source_detail": "Poly TD 2025 - copie.pdf (Pages 23-26 – Freud, XVIIe Leçon)",
        "q_num": "POLYTD-01",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "Au début de la XVIIe Leçon « Le sens des symptômes » reproduite dans le Polycopié de TD (p. 23-26), quels constats Freud formule-t-il au sujet de Pierre Janet, de la psychiatrie de son temps et de la névrose obsessionnelle ?",
        "options": [
            {"letter": "A", "text": "Après avoir reconnu à Breuer et à Janet la découverte du sens des symptômes, Freud reproche à Janet d'avoir réduit plus tard l'inconscient à une simple « façon de parler » ne correspondant selon lui à rien de réel.", "explanation": "Passage textuel des pages 23-24 du Poly TD : Freud note que Janet s'est ainsi « fait beaucoup de tort »."},
            {"letter": "B", "text": "Freud souligne que la névrose obsessionnelle, moins bruyante que l'hystérie, « se comporte plutôt comme une affaire privée du malade », renonçant presque complètement au saut mystérieux dans le somatique pour concentrer ses symptômes dans le domaine psychique.", "explanation": "Page 24 du Poly TD : pensées obsédantes épuisantes, impulsions terrifiantes (qui ne sont jamais exécutées) et actes cérémonieux inoffensifs."},
            {"letter": "C", "text": "Le patient obsessionnel, bien que lucide, ne peut pas supprimer sa contrainte par la simple raison : « il peut déplacer la contrainte, mais il est impuissant à la supprimer », ce déplacement éloignant progressivement le symptôme de sa forme primitive.", "explanation": "Page 25 du Poly TD : le déplacement perpétuel de la contrainte et le doute envahissant sont deux caractères majeurs de la névrose obsessionnelle."},
            {"letter": "D", "text": "Freud approuve sans réserve la psychiatrie lorsqu'elle explique la névrose obsessionnelle en qualifiant simplement les malades (comme Émile Zola) de « dégénérés » ou « dégénérés supérieurs ».", "explanation": "Pages 25-26 : Freud ironise au contraire sur cette étiquette de « dégénérés », qu'il qualifie de « jugement de valeur, une condamnation » et non d'explication, démontrant que la psychanalyse permet de guérir durablement ces symptômes."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Dans l'ouverture de la XVIIe Leçon (Poly TD p. 23-26), Freud démarque la psychanalyse à la fois de Janet (qui déréalise l'inconscient) et de la psychiatrie descriptive (qui se contente de classer et de taxer de dégénérescence), tout en décrivant la lucidité impuissante, le doute et le pouvoir de déplacement propres à la névrose obsessionnelle."
    },
    {
        "document": DOC_POLY,
        "source": "Poly TD 2025 - copie.pdf (Freud, 1916/1917 – XVIIe Leçon, Cas n°1)",
        "correction_source": "Polycopié TD (TD 2)",
        "correction_source_detail": "Poly TD 2025 - copie.pdf (Pages 26-28 – Cas de la dame de 30 ans)",
        "q_num": "POLYTD-02",
        "theme": "P1 – Ch.3 (3.4.2) Névrose obsessionnelle",
        "question": "Dans le premier cas clinique de la XVIIe Leçon de Freud (Poly TD, p. 26-28 : la dame de 30 ans courant plusieurs fois par jour de sa chambre vers une table tachée d'encre rouge avant de sonner sa femme de chambre), que révèle l'analyse de cette action obsédante ?",
        "options": [
            {"letter": "A", "text": "L'action renvoie à sa nuit de noces dix ans plus tôt : son mari plus âgé, resté impuissant malgré ses courses répétées d'une chambre à l'autre, avait versé de l'encre rouge sur le drap (mais au mauvais endroit) par honte devant la femme de chambre.", "explanation": "Souvenir découvert par la patiente elle-même (p. 26-27) éclairant immédiatement le déplacement symbolique du lit/drap vers la table/tapis de table."},
            {"letter": "B", "text": "Dans son symptôme, la patiente s'identifie à son mari et ne se contente pas de répéter la scène : elle la « corrige » et la rend réussie en forçant la femme de chambre à voir la tache à la bonne place (« Non, il n'avait pas à avoir honte ; il ne fut pas impuissant »).", "explanation": "Page 27 : comme dans un rêve, l'action obsédante figure un désir comme accompli pour élever et réhabiliter son mari au-dessus de son échec passé."},
            {"letter": "C", "text": "Cette action anodine conduit au noyau le plus intime de sa névrose : bien que vivant séparée de ce mari, elle reste liée à lui par une fidélité scrupuleuse qui le protège des médisances et la met elle-même à l'abri de toute tentation.", "explanation": "Page 27 : la maladie entière justifie leur séparation tout en idéalisant l'époux."},
            {"letter": "D", "text": "Le sens de ce symptôme a été entièrement inventé et imposé par suggestion hypnotique par Freud contre l'avis de la patiente qui avait subi une amnésie totale de sa nuit de noces.", "explanation": "Page 28 : Freud insiste sur le fait exceptionnel que l'explication a été trouvée d'emblée par la malade seule, à partir d'un souvenir d'âge adulte resté intact dans sa mémoire, réfutant ainsi toute objection de suggestion."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Ce premier cas célèbre du Poly TD démontre de manière irréfutable qu'une action obsédante en apparence absurde possède un sens historique et affectif intime : par identification et déplacement symbolique (lit -> table), la patiente répare magiquement l'impuissance conjugale de la nuit de noces."
    },
    {
        "document": DOC_POLY,
        "source": "Poly TD 2025 - copie.pdf (Freud, 1916/1917 – XVIIe Leçon, Cas n°2)",
        "correction_source": "Polycopié TD (TD 2)",
        "correction_source_detail": "Poly TD 2025 - copie.pdf (Pages 28-31 – Cérémonial du coucher)",
        "q_num": "POLYTD-03",
        "theme": "P1 – Ch.3 (3.4.2) Névrose obsessionnelle",
        "question": "Dans le second cas clinique de la XVIIe Leçon (Poly TD, p. 28-31 : la jeune fille de 19 ans au cérémonial du coucher durant une à deux heures chaque soir), quelles significations inconscientes surdéterminées l'analyse met-elle au jour derrière ses rationalisations ?",
        "options": [
            {"letter": "A", "text": "Sous le prétexte apparent d'éliminer le bruit, l'exclusion de toutes les pendules et même de sa petite montre-bracelet renvoie au symbole génital féminin (périodicité menstruelle) et surtout à l'angoisse du tic-tac figurant les battements clitoridiens d'excitation sexuelle nocturne.", "explanation": "Explication détaillée par Freud en page 30 du Poly TD."},
            {"letter": "B", "text": "Le rassemblement des pots à fleurs et vases (symboles féminins) pour éviter qu'ils ne tombent et se brisent la nuit se rattache à un souvenir infantile de coupure saignante et à son complexe angoissant autour de la virginité et du saignement de la nuit de noces.", "explanation": "Page 30 : double protestation contre la crainte de saigner et celle de ne pas saigner."},
            {"letter": "C", "text": "L'interdiction absolue que l'oreiller (« femme ») touche le bois de lit (« homme »), jointe à l'obligation de bloquer ouverte la porte de la chambre parentale, vise magiquement à séparer ses parents pour empêcher leur coït (prolongeant ses manœuvres infantiles où elle s'immisçait dans leur lit pour prendre la place de la mère auprès du père).", "explanation": "Pages 30-31 : noyau œdipien central du cérémonial (attirance érotique infantile pour le père et hostilité envers la mère)."},
            {"letter": "D", "text": "Le gonflement puis l'aplatissement immédiat de l'édredon figurent une grossesse provoquée puis effacée (crainte infantile d'un frère ou d'une sœur rival), montrant que le cérémonial condense de multiples fantasmes traduisant les désirs sexuels tantôt positivement (substitutions), tantôt négativement (défenses).", "explanation": "Page 31 : surdétermination exemplaire du symptôme névrotique, dont l'élaboration personnelle par la patiente entraîne l'abandon complet du cérémonial."}
        ],
        "correct": ["A", "B", "C", "D"],
        "explanation": "Le cérémonial du coucher de la jeune fille de 19 ans (Poly TD p. 28-31) illustre magistralement la différence entre habitude normale souple et rituel névrotique rigide : rationalisé par un besoin de calme, chaque détail (pendules, vases, oreiller/bois de lit, porte ouverte, édredon, losange) condense en réalité ses désirs œdipiens et ses défenses contre eux."
    },
    {
        "document": DOC_POLY,
        "source": "Poly TD 2025 - copie.pdf (Freud, 1916/1917 – XVIIe Leçon, fin)",
        "correction_source": "Polycopié TD (TD 2)",
        "correction_source_detail": "Poly TD 2025 - copie.pdf (Pages 32-33 – Symptômes individuels vs typiques)",
        "q_num": "POLYTD-04",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "En conclusion de la XVIIe Leçon (Poly TD, p. 32-33), quelle distinction méthodologique Freud établit-il entre les symptômes « individuels » et les symptômes « typiques » des névroses ?",
        "options": [
            {"letter": "A", "text": "Les symptômes « individuels » (comme l'action de la tache d'encre rouge) se rattachent directement au vécu biographique singulier du malade, tandis que les symptômes « typiques » (répétition, lavage, traits constants de l'agoraphobie appelée « hystérie d'angoisse ») se retrouvent presque identiques d'un patient à l'autre et servent d'appui pour poser le diagnostic.", "explanation": "Page 32 du Poly TD : les symptômes typiques effacent les différences individuelles, rendant leur rétrospection historique plus ardue mais guidant le repérage diagnostique."},
            {"letter": "B", "text": "Freud compare cette difficulté à celle des « rêves typiques » (rêves de chute, de vol, de nage, d'entrave ou de nudité) dont le canevas uniforme se retrouve chez tous les êtres humains tout en s'animant de détails individuels.", "explanation": "Analogie développée page 33 du Poly TD."},
            {"letter": "C", "text": "Pour Freud, il n'existe pas de fossé insurmontable entre les deux : si les symptômes individuels renvoient à un événement singulier, les symptômes typiques remontent probablement à des expériences ou réactions typiques communes à tous les humains.", "explanation": "Hypothèse unificatrice formulée page 33 annonçant l'étude des fantasmes originaires et de la structure même des névroses."},
            {"letter": "D", "text": "Freud conclut que les symptômes typiques n'ont strictement aucun rapport avec le psychisme et relèvent uniquement d'une intoxication alimentaire.", "explanation": "Freud maintient l'unité psychogénétique des deux catégories de symptômes."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La fin de la XVIIe Leçon (Poly TD p. 32-33) nuance finement la clinique psychanalytique : sur le fond commun des symptômes « typiques » (utiles au diagnostic et liés à des expériences humaines universelles ou aux lois mêmes de la névrose), chaque sujet brode ses conditions et fantaisies « individuelles »."
    },
    {
        "document": DOC_POLY,
        "source": "Poly TD 2025 - copie.pdf (Casper & Gumpper, 2018 – Texte TD 1)",
        "correction_source": "Polycopié TD (TD 1)",
        "correction_source_detail": "Poly TD 2025 - copie.pdf (Pages 12, 15, 18 – Texte Casper & Gumpper)",
        "q_num": "POLYTD-05",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Dans le texte intégral de Casper et Gumpper (Poly TD, p. 12-18), quels repères précis concernent les « cinq outils cliniques » de Lagache (1949), la position de René Zazzo au symposium de Milan (1952) et la protection légale du titre de psychologue ?",
        "options": [
            {"letter": "A", "text": "En 1949, Lagache recense cinq outils pour explorer la conduite individuelle : les techniques historiques, l'observation, les tests, les techniques auxiliaires (à l'époque morphopsychologie/graphologie) et les techniques psychanalytiques — suscitant l'inquiétude de psychiatres comme Le Guillant, Minkowski ou Ey face à la perte du monopole médical sur les tâches psychothérapeutiques.", "explanation": "Détail historique précis de la page 12 du Poly TD (p. 186 de l'article)."},
            {"letter": "B", "text": "Au symposium de Milan (1952), René Zazzo souligne les « ambiguïtés de vocabulaire, confusions de méthodes, oppositions de doctrines et rivalités professionnelles », soutenant que « l'attitude clinique » appartient à tout psychologue (« il n'y a pas de psychologie individuelle sans méthode clinique ») et appelant à un statut légal.", "explanation": "Analyse d'épistémologie historique exposée page 12 du Poly TD."},
            {"letter": "C", "text": "En France, le titre professionnel unique et protégé de psychologue est créé par l'article 44 de la loi n°85-772 du 25 juillet 1985 (complétée par le décret du 22 mars 1990 fixant les diplômes requis).", "explanation": "Référence législative fondamentale rappelée en notes des pages 14-15 du Poly TD."},
            {"letter": "D", "text": "À l'Université de Strasbourg, Didier Anzieu fut le seul titulaire de la chaire de psychologie entre 1919 et 1972 à être chirurgien neurologue sans aucune formation philosophique ni psychanalytique.", "explanation": "C'est l'inverse (note 19, p. 18 du Poly TD) : entre Blondel, Lagache, Favez-Boutonier, Anzieu et Lantéri-Laura, Didier Anzieu (agrégé de philosophie et psychanalyste) fut précisément « le seul de cette liste à être non médecin »."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Le texte du TD 1 éclaire les rivalités fondatrices entre médecins et psychologues (réactions à Lagache en 1949, symposium de Milan avec Zazzo en 1952, non-médecins comme Anzieu) qui ont abouti à la reconnaissance légale autonome du titre de psychologue en 1985."
    },
    {
        "document": DOC_POLY,
        "source": "Poly TD 2025 - copie.pdf (Freud, 1911 – Le Président Schreber, Texte TD 4)",
        "correction_source": "Polycopié TD (TD 4)",
        "correction_source_detail": "Poly TD 2025 - copie.pdf (Pages 49-53 – Freud, Le Président Schreber)",
        "q_num": "POLYTD-06",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "Dans le texte intégral de Freud sur le Président Schreber (Poly TD 4, p. 49-53), pourquoi Freud juge-t-il légitime d'analyser les Mémoires publiés d'un paranoïaque qu'il n'a jamais vu, et que révèle l'expertise médico-légale du Dr Weber (1899) ?",
        "options": [
            {"letter": "A", "text": "Freud explique que les praticiens libéraux hors asile ne peuvent généralement pas traiter longtemps les paranoïaques (faute de perspective de succès thérapeutique classique), mais que les paranoïaques ont la particularité de « trahir, certes sur un mode déformé, justement ce que d'autres névrosés gardent secret », rendant un rapport autobiographique imprimé parfaitement analysable.", "explanation": "Justification méthodologique célèbre de Freud aux pages 49-50 du Poly TD (p. 263-264 des Cinq psychanalyses)."},
            {"letter": "B", "text": "Dans son expertise de 1899 (p. 51-52), le Dr Weber constate qu'en dehors de son système d'idées morbides fixes et inaccessibles à la critique objective, Schreber ne présente « ni confusion, ni abattement psychique, ni diminution notable de l'intelligence » : sa mémoire est excellente, son jugement juridique intact et sa conversation à table aimable et pleine d'humour.", "explanation": "Tableau clinique exemplaire de la conservation des facultés intellectuelles et de l'adaptation hors secteur délirant dans la paranoïa systématisée."},
            {"letter": "C", "text": "L'étude des Mémoires montre que l'idée d'être transformé en femme (émasculation) fut en réalité le « délire primaire », ressenti d'abord comme une persécution grave et une injure (complot d'« assassinat d'âme » imputé à Flechsig), et qu'elle ne s'articula que secondairement (novembre 1895) à la mission sacrée de rédemption pour devenir acceptable par le Moi.", "explanation": "Renversement décisif démontré par Freud aux pages 53-54 du Poly TD (p. 270-272) : la mission de rédempteur vient rationaliser et réconcilier Schreber avec l'émasculation."},
            {"letter": "D", "text": "Pour obtenir sa sortie de l'asile en 1902, Schreber dissimula entièrement son délire aux juges et renonça à publier ses Mémoires.", "explanation": "Page 52 (p. 268) : Freud souligne au contraire que dans ses requêtes au tribunal, Schreber ne dissimulait nullement son délire ni sa détermination à publier ses Mémoires, et obtint pourtant la levée de son interdiction grâce à la rigueur juridique de son argumentation."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Les pages 49 à 54 du Poly TD montrent toute la finesse clinique du texte de Freud : transparence projective de l'écrit paranoïaque, contraste saisissant décrit par le Dr Weber entre intégrité intellectuelle et noyau délirant inébranlable, et antériorité du délire primaire d'émasculation sur la mégalomanie rédemptrice."
    },
    {
        "document": DOC_POLY,
        "source": "Poly TD 2025 - copie.pdf (Freud, 1911 – Le Président Schreber, Texte TD 4)",
        "correction_source": "Polycopié TD (TD 4)",
        "correction_source_detail": "Poly TD 2025 - copie.pdf (Pages 54-60 – Freud, Le Président Schreber)",
        "q_num": "POLYTD-07",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Dans les dernières pages de l'extrait sur le Président Schreber (Poly TD 4, p. 54-60), comment Freud interprète-t-il le vécu de « fin du monde » (les autres hommes réduits à des « ombres bâclées à la six-quatre-deux ») et le mécanisme de la projection dans la paranoïa ?",
        "options": [
            {"letter": "A", "text": "La conviction délirante d'une « fin du monde » est la projection extérieure d'une catastrophe subjective interne : le malade a retiré des personnes de son entourage et du monde extérieur l'investissement libidinal jusque-là tourné vers eux, rendant l'univers indifférent et dépeuplé.", "explanation": "Explication métapsychologique majeure de la page 60 du Poly TD (p. 314 des Cinq psychanalyses)."},
            {"letter": "B", "text": "Par son travail délirant (commerce des « rayons divins », « nerfs de volupté » féminins, « langue fondamentale »), le paranoïaque « rebâtit l'univers, non pas à la vérité plus splendide, mais du moins tel qu'il puisse de nouveau y vivre » : ce processus de reconstruction ramène la libido vers les objets autrefois délaissés (fût-ce sous un signe hostile).", "explanation": "Page 60 (p. 315) : le processus de guérison supprime le refoulement/retrait et reconquiert un rapport aux êtres et aux choses."},
            {"letter": "C", "text": "En conclusion de l'extrait, Freud rectifie la définition habituelle de la projection psychotique : « Il n'était pas juste de dire que le sentiment réprimé au-dedans fût projeté au-dehors ; on devrait plutôt dire, nous le voyons à présent, que ce qui a été aboli au-dedans revient du dehors ».", "explanation": "Formule finale célèbre de la page 60 du Poly TD (p. 315) que Lacan reprendra pour théoriser la forclusion."},
            {"letter": "D", "text": "Freud soutient qu'avant sa maladie, Schreber menait une vie dissolue et débauchée dépourvue de toute retenue morale.", "explanation": "Page 58 (p. 281) : c'est exactement l'inverse ! Avant sa maladie, Schreber était un homme d'une haute austérité morale et d'une retenue sexuelle ascétique, qui se renverse dans le délire en « devoir de cultiver la volupté féminine » pour Dieu."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "La clôture de l'extrait de Schreber dans le Poly TD (p. 60) contient trois thèses capitales pour le partiel : la « fin du monde » comme retrait catastrophique des investissements libidinaux, la reconstruction délirante d'un univers habitable, et la formule princeps « ce qui a été aboli au-dedans revient du dehors »."
    },
    {
        "document": DOC_POLY,
        "source": "Poly TD 2025 - copie.pdf (Synthèse transversale des cas TD 2, TD 3, TD 4)",
        "correction_source": "Polycopié TD (TD 1 à 4)",
        "correction_source_detail": "Poly TD 2025 - copie.pdf (Pages 34-60 – Bertrand, Mme L., Vincent, Schreber)",
        "q_num": "POLYTD-08",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "Lecture clinique différentielle sur l'ensemble des observations du Polycopié de TD (jusqu'au TD 4 inclus au partiel) : quelles correspondances entre le patient, le statut de la réalité et la fonction du symptôme sont exactes ?",
        "options": [
            {"letter": "A", "text": "Chez la jeune fille de 19 ans (TD 2) et chez Madame L. (TD 3), l'épreuve de réalité est préservée (absence de délire et d'hallucinations) et les symptômes (cérémonial obsessionnel/agoraphobie ou conversions somatiques polymorphes) constituent des formations de compromis face à des désirs œdipiens refoulés.", "explanation": "Unité structurale du pôle névrotique illustrée par les cas des TD 2 et 3."},
            {"letter": "B", "text": "Chez Bertrand (8 ans, TD 2), ne s'attacher qu'au « trouble du comportement » observable conduirait à manquer la valeur d'adresse et de défense de son agressivité contre l'emprise maternelle au sein d'une problématique familiale sur deux générations.", "explanation": "Enseignement central de Metz & Thevenot (2006) dans le Poly TD 2."},
            {"letter": "C", "text": "Chez Vincent (18 ans, TD 4) et chez le Président Schreber (TD 4), le conflit oppose le Moi/Ça à une réalité extérieure devenue intolérable, entraînant une rupture du contact avec le sens commun et l'édification d'une néo-réalité délirante et hallucinatoire (aiguë et polymorphe chez Vincent ; chronique et systématisée chez Schreber).", "explanation": "Unité structurale et diversité évolutive du pôle psychotique illustrées par les deux textes du TD 4."},
            {"letter": "D", "text": "Selon le Polycopié de TD, le traitement psychanalytique consiste à appliquer exactement la même grille d'interprétation dogmatique et standardisée à Bertrand, Mme L., Vincent et Schreber sans tenir compte de leur structure psychique.", "explanation": "Tant Misès (cité au TD 2) que la démarche d'analyse structurale et processuelle (TD 3 et TD 4) rappellent l'impératif de différencier rigoureusement les organisations psychiques pour orienter l'écoute et la prise en charge."}
        ],
        "correct": ["A", "B", "C"],
        "explanation": "Cette synthèse transversale des textes du Polycopié (TD 1 à 4) résume l'objectif pédagogique fixé par D. Vavassori en page 2-4 du livret : repérer finement la sémiologie et articuler la fonction singulière du symptôme (compromis œdipien névrotique vs néo-réalité reconstructrice psychotique)."
    }
]


def main():
    # 1. Update 304/config.json with the 5 TD document entries
    config_path = os.path.join(UE_304_DIR, "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    docs = cfg.get("official_documents", [])
    existing_doc_ids = {d["id"] for d in docs}
    added_docs = 0
    for td_doc in TD_DOC_CONFIGS:
        if td_doc["id"] not in existing_doc_ids:
            docs.append(td_doc)
            existing_doc_ids.add(td_doc["id"])
            added_docs += 1

    if added_docs:
        cfg["official_documents"] = docs
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
        print(f"✓ Added {added_docs} TD documents to 304/config.json (total: {len(docs)} docs)")

    # 2. Append the 40 TD QCMs to 304/data/questions_database.json
    qcm_path = os.path.join(DATA_DIR, "questions_database.json")
    with open(qcm_path, "r", encoding="utf-8") as f:
        qcms = json.load(f)

    existing_keys = {(q.get("document"), str(q.get("q_num"))) for q in qcms}
    next_id = max((q["id"] for q in qcms if isinstance(q.get("id"), int)), default=0) + 1

    added_qcms = 0
    for item in RAW_TD_QUESTIONS:
        key = (item["document"], str(item["q_num"]))
        if key in existing_keys:
            continue
        qcms.append({
            "id": next_id,
            "document": item["document"],
            "source": item["source"],
            "q_num": str(item["q_num"]),
            "theme": item["theme"],
            "question": item["question"],
            "options": item["options"],
            "correct": item["correct"],
            "type": "qcm",
            "correction_source_type": "syllabus",
            "correction_source": item["correction_source"],
            "correction_source_detail": item["correction_source_detail"],
            "explanation": item["explanation"]
        })
        existing_keys.add(key)
        next_id += 1
        added_qcms += 1

    with open(qcm_path, "w", encoding="utf-8") as f:
        json.dump(qcms, f, indent=2, ensure_ascii=False)
    print(f"✓ Added {added_qcms} TD QCMs (8 per file x 5 files) to 304/data/questions_database.json (total: {len(qcms)} QCMs)")


if __name__ == "__main__":
    main()
