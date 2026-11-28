# -*- coding: utf-8 -*-
"""
UE 303 - Statistiques en Psychologie
Exams Data Part 2:
4. 2023-2024 – Examen Blanc n°2 (15 QCM)
5. 2022-2023 – Session 1 (16 QCM)
6. 2016-2017 – Session 1 (18 QCM)
"""

EXAMS_PART2 = [
    # =========================================================================
    # 4. 2023-2024 – Examen Blanc n°2
    # =========================================================================
    {
        "document": "2023-2024 – Examen Blanc n°2",
        "source": "303 Examen blanc 2023 n°2.pdf",
        "c_type": "syllabus",
        "c_src": "PDF du cours",
        "c_detail": "PY00303T-SI_26-27-R-IRIS.pdf (Polycopié officiel S. Perrissol)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Thérapies du stress (MBSR vs Ateliers de dessin)",
                "context": "Des psychologues praticiens s'interrogent sur l'efficacité des thérapies dans la prise en charge du stress chez les adultes jeunes (moyenne = 25 ans). Ils réalisent une étude auprès de 45 patients bénéficiant de deux prises en charge différentes : 27 patients suivent des ateliers de dessin et 18 patients bénéficient d'une thérapie basée sur la méditation de pleine conscience (MBSR). Ils évaluent le niveau de stress avec l'échelle de stress perçu de Cohen (scores entre 0 et 40 ; plus le score augmente, plus le stress est élevé). Ils souhaitent tester si l'une ou l'autre des prises en charge s'avère plus efficiente.",
                "question": "Dans cette étude :",
                "options": {
                    "A": "La variable indépendante est repérée (= provoquée)",
                    "B": "La variable indépendante est repérée (= invoquée)",
                    "C": "La variable indépendante est manipulée (= provoquée)",
                    "D": "La variable indépendante est manipulée (= invoquée)",
                    "E": "La variable indépendante est manipulée (= repérée)",
                    "F": "Aucune des réponses précédentes n'est correcte"
                },
                "answer": "C",
                "explanation": "La variable indépendante est le type de prise en charge thérapeutique (ateliers dessin vs méditation MBSR). S'agissant d'une étude évaluant l'efficacité de deux dispositifs thérapeutiques mis en place, la modalité de prise en charge est considérée comme une variable indépendante manipulée (= provoquée).",
                "option_explanations": {
                    "A": "Faux : « repérée » est synonyme d'« invoquée » et non de « provoquée ».",
                    "B": "Faux : le type de thérapie suivie dans le dispositif expérimental correspond à une condition de traitement (VI manipulée/provoquée).",
                    "C": "Exact : le type de prise en charge (dessin vs MBSR) constitue la condition expérimentale étudiée : c'est une VI manipulée (= provoquée).",
                    "D": "Faux : « manipulée » et « invoquée » sont des antonymes.",
                    "E": "Faux : « manipulée » et « repérée » sont des antonymes.",
                    "F": "Faux : la proposition C est exacte."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Thérapies du stress (MBSR vs Ateliers de dessin)",
                "context": "Des psychologues praticiens s'interrogent sur l'efficacité des thérapies dans la prise en charge du stress chez les adultes jeunes (moyenne = 25 ans). Ils réalisent une étude auprès de 45 patients bénéficiant de deux prises en charge différentes : 27 patients suivent des ateliers de dessin et 18 patients bénéficient d'une thérapie basée sur la méditation de pleine conscience (MBSR). Ils évaluent le niveau de stress avec l'échelle de stress perçu de Cohen (scores entre 0 et 40 ; plus le score augmente, plus le stress est élevé). Ils souhaitent tester si l'une ou l'autre des prises en charge s'avère plus efficiente.",
                "question": "La variable indépendante est une variable :",
                "options": {
                    "A": "Nominale",
                    "B": "Nomologique",
                    "C": "Ordinale",
                    "D": "Ordinaire",
                    "E": "D'intervalles",
                    "F": "D'intérêt",
                    "G": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Les deux modalités de la variable indépendante (« ateliers de dessin » et « thérapie MBSR ») sont deux catégories qualitatives entre lesquelles il n'existe aucun ordre hiérarchique naturel : c'est une variable nominale (dichotomique).",
                "option_explanations": {
                    "A": "Exact : le type de thérapie (dessin vs MBSR) comporte deux modalités qualitatives non ordonnées, c'est donc une variable nominale.",
                    "B": "Faux : distracteur lexical.",
                    "C": "Faux : il n'y a pas de hiérarchie intrinsèque entre « dessin » et « MBSR ».",
                    "D": "Faux : distracteur lexical.",
                    "E": "Faux : c'est la variable dépendante (score de stress de 0 à 40) qui est d'intervalles, pas la variable indépendante !",
                    "F": "Faux : ce terme ne désigne pas une échelle de mesure.",
                    "G": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 2 (2.1) Nature de l'hypothèse : unilatérale vs bilatérale",
                "context_title": "Exercice 1 : Thérapies du stress (MBSR vs Ateliers de dessin)",
                "context": "Des psychologues praticiens s'interrogent sur l'efficacité des thérapies dans la prise en charge du stress chez les adultes jeunes (moyenne = 25 ans). Ils réalisent une étude auprès de 45 patients bénéficiant de deux prises en charge différentes : 27 patients suivent des ateliers de dessin et 18 patients bénéficient d'une thérapie basée sur la méditation de pleine conscience (MBSR). Ils évaluent le niveau de stress avec l'échelle de stress perçu de Cohen (scores entre 0 et 40 ; plus le score augmente, plus le stress est élevé). Ils souhaitent tester si l'une ou l'autre des prises en charge s'avère plus efficiente.",
                "question": "L'hypothèse posée par le chercheur est :",
                "options": {
                    "A": "Unilatérale",
                    "B": "Universelle",
                    "C": "Unisérielle",
                    "D": "Bilatérale",
                    "E": "Biverselle",
                    "F": "Bisérielle",
                    "G": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "L'énoncé précise qu'ils veulent savoir « si l'une ou l'autre des prises en charge s'avère plus efficiente », sans prédire à l'avance laquelle des deux (dessin ou MBSR) donnera le score de stress le plus bas. Le sens n'étant pas fixé en faveur d'un groupe spécifique, l'hypothèse est bilatérale.",
                "option_explanations": {
                    "A": "Faux : l'expression « si l'une ou l'autre s'avère plus efficiente » laisse les deux directions ouvertes (dessin > MBSR ou MBSR > dessin), ce n'est donc pas unilatéral.",
                    "B": "Faux : distracteur lexical.",
                    "C": "Faux : distracteur lexical.",
                    "D": "Exact : les psychologues ne prédisent pas quelle thérapie surpassera l'autre (« l'une ou l'autre »), l'hypothèse est donc bilatérale (µ1 ≠ µ2).",
                    "E": "Faux : terme inexistant.",
                    "F": "Faux : renvoie à la corrélation entre rangs bisériés.",
                    "G": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 3 (3.2) Interprétation du test d'homogénéité des variances de Levene",
                "context_title": "Exercice 1 : Thérapies du stress (MBSR vs Ateliers de dessin)",
                "context": "Des psychologues praticiens s'interrogent sur l'efficacité des thérapies dans la prise en charge du stress chez les adultes jeunes (moyenne = 25 ans). Ils réalisent une étude auprès de 45 patients bénéficiant de deux prises en charge différentes : 27 patients suivent des ateliers de dessin et 18 patients bénéficient d'une thérapie basée sur la méditation de pleine conscience (MBSR). Ils évaluent le niveau de stress avec l'échelle de stress perçu de Cohen (scores entre 0 et 40 ; plus le score augmente, plus le stress est élevé). Ils souhaitent tester si l'une ou l'autre des prises en charge s'avère plus efficiente.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Test d'homogénéité des variances (Levene)</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3 text-right">F</th>
                        <th class="py-1.5 px-3 text-right">df</th>
                        <th class="py-1.5 px-3 text-right">df2</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-4 font-medium">scorePSScohenglobal</td>
                        <td class="py-1.5 px-3 text-right">0.01</td>
                        <td class="py-1.5 px-3 text-right">1</td>
                        <td class="py-1.5 px-3 text-right">43</td>
                        <td class="py-1.5 pl-3 text-right">0.942</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard de ce premier tableau je peux dire que :",
                "options": {
                    "A": "Les variances sont homogènes car F = 0.01",
                    "B": "Les variances ne sont pas homogènes car F = 0.01",
                    "C": "Les variances sont homogènes car p = .94",
                    "D": "Les variances ne sont pas homogènes car p = .94",
                    "E": "La normalité des distributions a été vérifiée car F = 0.01",
                    "F": "La normalité des distributions a été vérifiée car p = .94",
                    "G": "La normalité des distributions n'a pas été vérifiée car p = .94",
                    "H": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Le test de Levene vérifie l'homogénéité des variances entre les deux groupes. La valeur de probabilité p = .942 (arrondie à .94) étant supérieure au seuil .05, on conclut que les variances sont homogènes car p = .94.",
                "option_explanations": {
                    "A": "Faux : la conclusion est juste mais la décision se justifie par la valeur p (.94 > .05) et non par la statistique F = 0.01.",
                    "B": "Faux : les variances sont homogènes.",
                    "C": "Exact : au test de Levene, p = .942 (> .05) permet d'affirmer que les variances des deux groupes sont homogènes.",
                    "D": "Faux : c'est lorsque p < .05 que les variances ne sont pas homogènes.",
                    "E": "Faux : le test de Levene porte sur l'homogénéité des variances et non sur la normalité des distributions.",
                    "F": "Faux : confusion entre test de Levene et test de Shapiro-Wilk.",
                    "G": "Faux : confusion entre test de Levene et test de Shapiro-Wilk.",
                    "H": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 3 (3.2) Interprétation du test de normalité de Shapiro-Wilk",
                "context_title": "Exercice 1 : Thérapies du stress (MBSR vs Ateliers de dessin)",
                "context": "Des psychologues praticiens s'interrogent sur l'efficacité des thérapies dans la prise en charge du stress chez les adultes jeunes (moyenne = 25 ans). Ils réalisent une étude auprès de 45 patients bénéficiant de deux prises en charge différentes : 27 patients suivent des ateliers de dessin et 18 patients bénéficient d'une thérapie basée sur la méditation de pleine conscience (MBSR). Ils évaluent le niveau de stress avec l'échelle de stress perçu de Cohen (scores entre 0 et 40 ; plus le score augmente, plus le stress est élevé). Ils souhaitent tester si l'une ou l'autre des prises en charge s'avère plus efficiente.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Test de normalité (Shapiro-Wilk)</div>
                  <table class="w-full max-w-md text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3 text-right">W</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-4 font-medium">scorePSScohenglobal</td>
                        <td class="py-1.5 px-3 text-right">0.98</td>
                        <td class="py-1.5 pl-3 text-right">0.592</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard de ce deuxième tableau je peux dire que :",
                "options": {
                    "A": "Les variances sont homogènes car W = .98",
                    "B": "Les variances sont homogènes car p = .59",
                    "C": "Les variances ne sont pas homogènes car p = .59",
                    "D": "La distribution est normale car W = .98",
                    "E": "La distribution n'est pas normale car W = .98",
                    "F": "La distribution est normale car p = .59",
                    "G": "La distribution n'est pas normale car p = .59",
                    "H": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Le test de Shapiro-Wilk évalue la normalité de la distribution. Comme la valeur p = .592 (soit .59) est supérieure au seuil .05, on conclut que la distribution est normale car p = .59.",
                "option_explanations": {
                    "A": "Faux : Shapiro-Wilk teste la normalité de la distribution, pas l'homogénéité des variances.",
                    "B": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances.",
                    "C": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances.",
                    "D": "Faux : la conclusion est juste, mais c'est la p-value (p = .59 > .05) et non la statistique W qui justifie la décision.",
                    "E": "Faux : la distribution est normale.",
                    "F": "Exact : la valeur p = .592 (> .05) associée au test de Shapiro-Wilk confirme que la distribution suit une loi normale.",
                    "G": "Faux : c'est lorsque p < .05 que la distribution n'est pas normale ; ici .59 > .05.",
                    "H": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 1 : Thérapies du stress (MBSR vs Ateliers de dessin)",
                "context": "Des psychologues praticiens s'interrogent sur l'efficacité des thérapies dans la prise en charge du stress chez les adultes jeunes (moyenne = 25 ans). Ils réalisent une étude auprès de 45 patients bénéficiant de deux prises en charge différentes : 27 patients suivent des ateliers de dessin et 18 patients bénéficient d'une thérapie basée sur la méditation de pleine conscience (MBSR). Ils évaluent le niveau de stress avec l'échelle de stress perçu de Cohen (scores entre 0 et 40 ; plus le score augmente, plus le stress est élevé). Ils souhaitent tester si l'une ou l'autre des prises en charge s'avère plus efficiente.\n(Rappel : Levene p = 0.942 et Shapiro-Wilk p = 0.592).",
                "question": "Compte tenu des éléments précédents, je dois formuler l'hypothèse alternative (H1) suivante :",
                "options": {
                    "A": "Soit µ1 la moyenne du score de stress perçu au niveau de la population parente des patients bénéficiant des ateliers dessin et µ2 la moyenne du score de stress au niveau de la population parente des patients bénéficiant des séances de thérapie MBSR H1 : µ1 = µ2",
                    "B": "Soit µ1 la moyenne du score de stress perçu au niveau de la population parente des patients bénéficiant des ateliers dessin et µ2 la moyenne du score de stress au niveau de la population parente des patients bénéficiant des séances de thérapie MBSR H1 : µ1 ≠ µ2",
                    "C": "Soit µ1 la moyenne du score de stress perçu au niveau de la population parente des patients bénéficiant des ateliers dessin et µ2 la moyenne du score de stress au niveau de la population parente des patients bénéficiant des séances de thérapie MBSR H1 : µ1 < µ2",
                    "D": "Soit µ1 la moyenne du score de stress perçu au niveau de la population parente des patients bénéficiant des ateliers dessin et µ2 la moyenne du score de stress au niveau de la population parente des patients bénéficiant des séances de thérapie MBSR H1 : µ1 > µ2",
                    "E": "Le rang moyen des scores de stress perçu ne diffère pas significativement entre les patients qui bénéficient des séances de thérapie MBSR et ceux qui bénéficient des ateliers dessin",
                    "F": "Le rang moyen des scores de stress perçu diffère significativement entre les patients qui bénéficient des séances de thérapie MBSR et ceux qui bénéficient des ateliers dessin",
                    "G": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Toutes les conditions d'application du t de Student pour échantillons indépendants étant vérifiées (VD d'intervalles, Levene p = .942 > .05, Shapiro-Wilk p = .592 > .05), l'hypothèse porte sur les moyennes µ1 et µ2 des populations parentes. Comme l'hypothèse est bilatérale (« tester si l'une ou l'autre s'avère plus efficiente »), H1 s'écrit H1 : µ1 ≠ µ2.",
                "option_explanations": {
                    "A": "Faux : µ1 = µ2 est l'hypothèse nulle (H0) et non l'hypothèse alternative (H1).",
                    "B": "Exact : pour un t de Student avec hypothèse bilatérale, H1 postule une différence entre les moyennes des deux populations parentes : H1 : µ1 ≠ µ2.",
                    "C": "Faux : µ1 < µ2 est une hypothèse unilatérale, or l'énoncé (« l'une ou l'autre ») est bilatéral.",
                    "D": "Faux : µ1 > µ2 est une hypothèse unilatérale.",
                    "E": "Faux : formulation en rangs moyens (Mann-Whitney) de H0.",
                    "F": "Faux : la formulation en rangs moyens s'applique à Mann-Whitney, or ici les conditions d'application du t de Student sont satisfaites.",
                    "G": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 2 (2.3) Règle de décision statistique (rejet vs non-rejet de H0, p-value)",
                "context_title": "Exercice 1 : Thérapies du stress (MBSR vs Ateliers de dessin)",
                "context": "Des psychologues praticiens s'interrogent sur l'efficacité des thérapies dans la prise en charge du stress chez les adultes jeunes (moyenne = 25 ans). Ils réalisent une étude auprès de 45 patients bénéficiant de deux prises en charge différentes : 27 patients suivent des ateliers de dessin et 18 patients bénéficient d'une thérapie basée sur la méditation de pleine conscience (MBSR). Ils évaluent le niveau de stress avec l'échelle de stress perçu de Cohen (scores entre 0 et 40 ; plus le score augmente, plus le stress est élevé). Ils souhaitent tester si l'une ou l'autre des prises en charge s'avère plus efficiente.\n(Rappel : Levene p = 0.942 → variances homogènes ; Shapiro-Wilk p = 0.592 → distribution normale).",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Independent Samples T-Test</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3 text-right">statistic</th>
                        <th class="py-1.5 px-3 text-right">df</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr><td class="py-1 pr-4 font-medium">scorePSScohenglobal</td><td class="py-1 px-3">Student's t</td><td class="py-1 px-3 text-right">2.78</td><td class="py-1 px-3 text-right">43.00</td><td class="py-1 pl-3 text-right">0.004</td></tr>
                      <tr><td class="py-1 pr-4"></td><td class="py-1 px-3">Welch's t</td><td class="py-1 px-3 text-right">2.78</td><td class="py-1 px-3 text-right">36.61</td><td class="py-1 pl-3 text-right">0.004</td></tr>
                      <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">Mann-Whitney U</td><td class="py-1.5 px-3 text-right">128.50</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 pl-3 text-right">0.004</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard de ce troisième tableau, nous pouvons décider de :",
                "options": {
                    "A": "Accepter H0 car t = 2.78",
                    "B": "Accepter H0 car p = .004",
                    "C": "Accepter H0 car U = 128.5",
                    "D": "Accepter H0 car df = 43",
                    "E": "Ne pas rejeter H0 car t = 2.78",
                    "F": "Ne pas rejeter H0 car p = .004",
                    "G": "Ne pas rejeter H0 car U = 128.5",
                    "H": "Ne pas rejeter H0 car df = 43",
                    "I": "Aucune de ces réponses"
                },
                "answer": "I",
                "explanation": "Piège redoutable ! Comme p = .004 < .05, la bonne décision statistique est de REJETER H0 (car p = .004). Or toutes les propositions A à H proposent soit d'« Accepter H0 » soit de « Ne pas rejeter H0 » ! Aucune ne propose « Rejeter H0 car p = .004 ». La bonne réponse est donc « Aucune de ces réponses » (I).",
                "option_explanations": {
                    "A": "Faux : on ne dit jamais « Accepter H0 », et ici p = .004 < .05 donc on rejette H0.",
                    "B": "Faux : p = .004 < .05 impose de rejeter H0.",
                    "C": "Faux : on rejette H0.",
                    "D": "Faux : on rejette H0.",
                    "E": "Faux : puisque p = .004 < .05, on REJETTE H0 (on ne conserve pas H0).",
                    "F": "Faux : attention à la lecture ! Lorsque p = .004 (< .05), on REJETTE H0, et non « Ne pas rejeter H0 ».",
                    "G": "Faux : on rejette H0.",
                    "H": "Faux : on rejette H0.",
                    "I": "Exact : avec p = .004 (< .05), la décision correcte est « Rejeter H0 car p = .004 ». Comme toutes les options A à H proposent d'accepter ou de ne pas rejeter H0, aucune n'est correcte !"
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 4 (4.4) Rédaction des conclusions aux normes APA",
                "context_title": "Exercice 1 : Thérapies du stress (MBSR vs Ateliers de dessin)",
                "context": "Des psychologues praticiens s'interrogent sur l'efficacité des thérapies dans la prise en charge du stress chez les adultes jeunes (moyenne = 25 ans). Ils réalisent une étude auprès de 45 patients bénéficiant de deux prises en charge différentes : 27 patients suivent des ateliers de dessin et 18 patients bénéficient d'une thérapie basée sur la méditation de pleine conscience (MBSR). Ils évaluent le niveau de stress avec l'échelle de stress perçu de Cohen (scores entre 0 et 40 ; plus le score augmente, plus le stress est élevé). Ils souhaitent tester si l'une ou l'autre des prises en charge s'avère plus efficiente.\n(Rappel : Levene p = 0.942 → variances homogènes ; Shapiro-Wilk p = 0.592 → distribution normale).",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Independent Samples T-Test</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3 text-right">statistic</th>
                        <th class="py-1.5 px-3 text-right">df</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr><td class="py-1 pr-4 font-medium">scorePSScohenglobal</td><td class="py-1 px-3">Student's t</td><td class="py-1 px-3 text-right">2.78</td><td class="py-1 px-3 text-right">43.00</td><td class="py-1 pl-3 text-right">0.004</td></tr>
                      <tr><td class="py-1 pr-4"></td><td class="py-1 px-3">Welch's t</td><td class="py-1 px-3 text-right">2.78</td><td class="py-1 px-3 text-right">36.61</td><td class="py-1 pl-3 text-right">0.004</td></tr>
                      <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">Mann-Whitney U</td><td class="py-1.5 px-3 text-right">128.50</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 pl-3 text-right">0.004</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "On peut donc conclure aux normes APA que (2 points) :",
                "options": {
                    "A": "Le type de prise en charge ne semble pas avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients t(43) = 128.5, p = .004",
                    "B": "Le type de prise en charge semble avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients t(43) = 128.5, p = .004",
                    "C": "Le type de prise en charge ne semble pas avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients U = 2.78, p = .004",
                    "D": "Le type de prise en charge semble avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients U = 2.78, p = .004",
                    "E": "Le type de prise en charge ne semble pas avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients t(43) = 2.78, p = .004",
                    "F": "Le type de prise en charge semble avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients t(43) = 2.78, p = .004",
                    "G": "Le type de prise en charge ne semble pas avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients U = 128.5, p = .004",
                    "H": "Le type de prise en charge semble avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients U = 128.5, p = .004"
                },
                "answer": "F",
                "explanation": "Le test retenu est le t de Student pour échantillons indépendants (car la VD est d'intervalles, la normalité et l'homogénéité des variances sont vérifiées), avec t = 2.78, ddl = 43 et p = .004. Comme p < .05, on rejette H0 : le type de prise en charge semble avoir un impact significatif sur le niveau moyen de stress ressenti chez les patients, t(43) = 2.78, p = .004.",
                "option_explanations": {
                    "A": "Faux : conclut à une absence d'impact alors que p = .004 < .05, et mélange t(43) avec la valeur de U (128.5).",
                    "B": "Faux : 128.5 est la valeur du U de Mann-Whitney et non du t de Student (qui vaut 2.78).",
                    "C": "Faux : mélange U et la valeur de t (2.78), et conclut à tort à une absence d'effet.",
                    "D": "Faux : 2.78 est la valeur de t(43) et non de U.",
                    "E": "Faux : la notation t(43) = 2.78, p = .004 est juste, mais p < .05 indique qu'il Y A un impact significatif (et non qu'il n'y en a pas).",
                    "F": "Exact : conclusion substantive positive (p = .004 < .05) accompagnée de la statistique paramétrique exacte aux normes APA : t(43) = 2.78, p = .004.",
                    "G": "Faux : utilise U au lieu de t et conclut à une absence d'impact.",
                    "H": "Faux : les conditions d'application du t de Student étant toutes vérifiées (Q4 et Q5), on doit rapporter t(43) = 2.78 et non le U de Mann-Whitney (128.5)."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 2 : Suivi MBSR à 6 et 12 mois",
                "context": "Les psychologues ont poursuivi leurs observations auprès du groupe ayant bénéficié de la prise en charge MBSR pendant un an. Leur hypothèse consistait à considérer que la thérapie pouvait améliorer le niveau d'affects positifs ressentis par les patients à long terme. Ils ont évalué à l'aide de l'échelle SPANE le niveau d'affects 6 mois puis 12 mois après le début de la thérapie MBSR (score numérique : plus il augmente, plus les individus ressentent d'affects positifs). Compte tenu de la mortalité expérimentale, 11 patients (5 hommes et 6 femmes) ont effectué les deux évaluations (à 6 mois : M = 22.64, SD = 4.20 ; à 12 mois : M = 24.64, SD = 4.30).",
                "question": "Dans cette étude, la variable indépendante est :",
                "options": {
                    "A": "Le type de thérapie",
                    "B": "Le score d'affects positifs",
                    "C": "Le score d'affects négatifs",
                    "D": "Le moment de la mesure",
                    "E": "Le sexe des participants",
                    "F": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Dans ce second exercice, tous les patients suivent la même thérapie MBSR et sont évalués à deux moments successifs : à 6 mois et à 12 mois. La variable indépendante (intra-sujets à 2 modalités) est donc le moment de la mesure (6 mois vs 12 mois après le début de la thérapie).",
                "option_explanations": {
                    "A": "Faux : dans l'exercice 2, seul le groupe MBSR est suivi ; le type de thérapie ne varie plus.",
                    "B": "Faux : le score d'affects positifs est la variable dépendante (VD) mesurée.",
                    "C": "Faux : l'étude mesure ici les affects positifs (VD).",
                    "D": "Exact : la variable indépendante (intra-sujets) est le moment de l'évaluation (2 modalités : 6 mois vs 12 mois).",
                    "E": "Faux : le sexe des participants n'est pas le facteur étudié.",
                    "F": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 2 : Suivi MBSR à 6 et 12 mois",
                "context": "Les psychologues ont poursuivi leurs observations auprès du groupe ayant bénéficié de la prise en charge MBSR pendant un an. Leur hypothèse consistait à considérer que la thérapie pouvait améliorer le niveau d'affects positifs ressentis par les patients à long terme. Ils ont évalué à l'aide de l'échelle SPANE le niveau d'affects 6 mois puis 12 mois après le début de la thérapie MBSR (score numérique : plus il augmente, plus les individus ressentent d'affects positifs). Compte tenu de la mortalité expérimentale, 11 patients (5 hommes et 6 femmes) ont effectué les deux évaluations (à 6 mois : M = 22.64, SD = 4.20 ; à 12 mois : M = 24.64, SD = 4.30).",
                "question": "Dans cette étude, la variable dépendante est :",
                "options": {
                    "A": "Le type de thérapie",
                    "B": "Le score d'affects positifs",
                    "C": "Le score d'affects négatifs",
                    "D": "Le moment de la mesure",
                    "E": "Le sexe des participants",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Le niveau d'affects positifs mesuré par le score numérique à l'échelle SPANE est la réponse psychologique évaluée à 6 mois et 12 mois : c'est la variable dépendante (VD).",
                "option_explanations": {
                    "A": "Faux : tous les patients suivent la thérapie MBSR.",
                    "B": "Exact : le score d'affects positifs (échelle SPANE) est la mesure recueillie à chaque passation, soit la variable dépendante.",
                    "C": "Faux : l'énoncé précise explicitement que le score évalue le niveau d'affects positifs.",
                    "D": "Faux : le moment de la mesure (6 mois vs 12 mois) est la variable indépendante (VI).",
                    "E": "Faux : le sexe n'est pas la variable mesurée.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique approprié",
                "context_title": "Exercice 2 : Suivi MBSR à 6 et 12 mois",
                "context": "Les psychologues ont poursuivi leurs observations auprès du groupe ayant bénéficié de la prise en charge MBSR pendant un an. Leur hypothèse consistait à considérer que la thérapie pouvait améliorer le niveau d'affects positifs ressentis par les patients à long terme. Ils ont évalué à l'aide de l'échelle SPANE le niveau d'affects 6 mois puis 12 mois après le début de la thérapie MBSR (score numérique : plus il augmente, plus les individus ressentent d'affects positifs). 11 patients ont effectué les deux évaluations, et la normalité de la distribution est vérifiée (Shapiro-Wilk W = 0.92, p = 0.322).",
                "question": "Pour vérifier l'hypothèse du chercheur, il convient de réaliser :",
                "options": {
                    "A": "Un test t de Student pour échantillons indépendants",
                    "B": "Un test t de Student pour échantillons appariés",
                    "C": "Un test t pour échantillon unique",
                    "D": "Un t de Welch",
                    "E": "Un test de Levene",
                    "F": "Un test de Wilcoxon à mesures indépendantes",
                    "G": "Un test de Mann-Whitney",
                    "H": "Un test de Shapiro-Wilk"
                },
                "answer": "B",
                "explanation": "La VI est dichotomique en intra-sujets (les mêmes 11 patients évalués à 6 mois et 12 mois = échantillons appariés), la VD est numérique (d'intervalles) et la normalité est respectée (p = .322 > .05) : il convient donc de réaliser un test t de Student pour échantillons appariés.",
                "option_explanations": {
                    "A": "Faux : ce sont les mêmes 11 patients évalués aux deux temps (échantillons appariés et non indépendants).",
                    "B": "Exact : VI intra-sujets à 2 modalités + VD numérique d'intervalles + normalité vérifiée = test t de Student pour échantillons appariés.",
                    "C": "Faux : il y a deux mesures répétées à comparer entre elles (6 mois vs 12 mois).",
                    "D": "Faux : le t de Welch concerne les échantillons indépendants à variances inégales.",
                    "E": "Faux : le test de Levene vérifie l'homogénéité des variances en inter-sujets.",
                    "F": "Faux : le test de Wilcoxon s'applique à des mesures appariées (et non indépendantes), et ici le test paramétrique t de Student est applicable.",
                    "G": "Faux : Mann-Whitney s'applique à des échantillons indépendants.",
                    "H": "Faux : Shapiro-Wilk ne teste que la condition de normalité, pas l'hypothèse du chercheur."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 2 : Suivi MBSR à 6 et 12 mois",
                "context": "Les psychologues ont poursuivi leurs observations auprès du groupe ayant bénéficié de la prise en charge MBSR pendant un an. Leur hypothèse consistait à considérer que la thérapie pouvait améliorer le niveau d'affects positifs ressentis par les patients à long terme. Ils ont évalué à l'aide de l'échelle SPANE le niveau d'affects 6 mois puis 12 mois après le début de la thérapie MBSR (score numérique : plus il augmente, plus les individus ressentent d'affects positifs). 11 patients ont effectué les deux évaluations.",
                "question": "L'hypothèse alternative (H1) est :",
                "options": {
                    "A": "Soit µ1 le score moyen d'affects positifs dans la condition parente 6 mois après le début de la thérapie et µ2 le score moyen d'affects positifs dans la condition parente 12 mois après le début de la thérapie H1 : µ1 > µ2",
                    "B": "Soit µ1 le score moyen d'affects positifs dans la condition parente 6 mois après le début de la thérapie et µ2 le score moyen d'affects positifs dans la condition parente 12 mois après le début de la thérapie H1 : µ1 ≠ µ2",
                    "C": "Soit µ1 le score moyen d'affects positifs dans la condition parente 6 mois après le début de la thérapie et µ2 le score moyen d'affects positifs dans la condition parente 12 mois après le début de la thérapie H1 : µ1 < µ2",
                    "D": "Soit µ1 la moyenne du moment dans la condition parente et µ2 la moyenne du moment dans la condition parente H1 : µ1 ≠ µ2",
                    "E": "Le rang moyen des scores d'affects positifs 6 mois après le début de la thérapie est significativement supérieur au rang moyen des scores d'affects positifs 12 mois après le début de la thérapie",
                    "F": "Le rang moyen des scores d'affects positifs 6 mois après le début de la thérapie est significativement inférieur au rang moyen des scores d'affects positifs 12 mois après le début de la thérapie",
                    "G": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Avec une amélioration attendue des affects positifs à long terme, le score moyen à 6 mois (µ1) doit être inférieur au score moyen à 12 mois (µ2) au niveau de la population parente, soit H1 : µ1 < µ2.",
                "option_explanations": {
                    "A": "Faux : µ1 > µ2 signifierait que les affects positifs sont plus élevés à 6 mois qu'à 12 mois (diminution au lieu d'une amélioration).",
                    "B": "Faux : µ1 ≠ µ2 est une hypothèse bilatérale, alors que les psychologues prédisent une amélioration (« améliorer le niveau d'affects positifs » → unilatérale).",
                    "C": "Exact : si la thérapie améliore les affects positifs entre 6 et 12 mois, la moyenne µ1 (à 6 mois) est inférieure à la moyenne µ2 (à 12 mois), d'où H1 : µ1 < µ2.",
                    "D": "Faux : on compare la moyenne de la VD (score d'affects positifs) et non « la moyenne du moment ».",
                    "E": "Faux : formulation en rangs moyens (Wilcoxon) avec sens inversé.",
                    "F": "Faux : la VD étant numérique et normale, on utilise le t de Student qui porte sur les moyennes µ1 et µ2 et non sur les rangs moyens.",
                    "G": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 3 (3.2) Interprétation du test de normalité de Shapiro-Wilk",
                "context_title": "Exercice 2 : Suivi MBSR à 6 et 12 mois",
                "context": "Les psychologues ont poursuivi leurs observations auprès du groupe ayant bénéficié de la prise en charge MBSR pendant un an. Leur hypothèse consistait à considérer que la thérapie pouvait améliorer le niveau d'affects positifs ressentis par les patients à long terme. Ils ont évalué à l'aide de l'échelle SPANE le niveau d'affects 6 mois puis 12 mois après le début de la thérapie MBSR (score numérique) chez 11 patients.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Test de normalité (Shapiro-Wilk)</div>
                  <table class="w-full max-w-md text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-3"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3 text-right">W</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-3 font-medium">mesure à 6 mois</td>
                        <td class="py-1.5 px-3 font-medium">- mesure à 12 mois</td>
                        <td class="py-1.5 px-3 text-right">0.92</td>
                        <td class="py-1.5 pl-3 text-right">0.322</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard de ce premier tableau nous pouvons dire que :",
                "options": {
                    "A": "Les variances sont homogènes car W = .92",
                    "B": "Les variances sont homogènes car p = .32",
                    "C": "Les variances ne sont pas homogènes car p = .32",
                    "D": "La normalité de la distribution a été vérifiée car W = .92",
                    "E": "La normalité de la distribution n'a pas été vérifiée car W = .92",
                    "F": "La normalité de la distribution a été vérifiée car p = .32",
                    "G": "La normalité de la distribution n'a pas été vérifiée car p = .32",
                    "H": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Le test de Shapiro-Wilk porte sur la normalité de la distribution des différences entre les deux mesures. La valeur p = .322 (soit .32) étant supérieure à .05, la normalité de la distribution a été vérifiée car p = .32.",
                "option_explanations": {
                    "A": "Faux : Shapiro-Wilk teste la normalité et non l'homogénéité des variances.",
                    "B": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances (qui n'est d'ailleurs jamais requise en échantillons appariés).",
                    "C": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances.",
                    "D": "Faux : la conclusion est juste mais elle se justifie par la valeur p = .32 (> .05) et non par la statistique W = .92.",
                    "E": "Faux : la normalité est vérifiée.",
                    "F": "Exact : p = .322 (> .05) au test de Shapiro-Wilk atteste que la normalité de la distribution est vérifiée.",
                    "G": "Faux : la normalité n'est rejetée que lorsque p < .05 ; ici .32 > .05.",
                    "H": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 2 (2.3) Règle de décision statistique (rejet vs non-rejet de H0, p-value)",
                "context_title": "Exercice 2 : Suivi MBSR à 6 et 12 mois",
                "context": "Les psychologues ont poursuivi leurs observations auprès du groupe ayant bénéficié de la prise en charge MBSR pendant un an. Leur hypothèse consistait à considérer que la thérapie pouvait améliorer le niveau d'affects positifs ressentis par les patients à long terme. Ils ont évalué à l'aide de l'échelle SPANE le niveau d'affects 6 mois puis 12 mois après le début de la thérapie MBSR (score numérique) chez 11 patients.\n(Rappel : Shapiro-Wilk W = 0.92, p = 0.322 → normalité vérifiée).",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Paired Samples T-Test</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-3"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3 text-right">statistic</th>
                        <th class="py-1.5 px-3 text-right">df</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr><td class="py-1 pr-3 font-medium">mesure à 6 mois</td><td class="py-1 px-3 font-medium">mesure à 12 mois</td><td class="py-1 px-3">Student's t</td><td class="py-1 px-3 text-right">-1.05</td><td class="py-1 px-3 text-right">10.00</td><td class="py-1 pl-3 text-right">0.159</td></tr>
                      <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-3"></td><td class="py-1.5 px-3"></td><td class="py-1.5 px-3">Wilcoxon W</td><td class="py-1.5 px-3 text-right">24.50</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 pl-3 text-right">0.237</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard des résultats du premier et du deuxième tableau ci-dessus, nous pouvons décider (2 points) :",
                "options": {
                    "A": "Accepter H0 car t = 10",
                    "B": "Accepter H0 car p = .159",
                    "C": "Accepter H0 car W = .237",
                    "D": "Accepter H0 car t = -1.05",
                    "E": "Ne pas rejeter H0 car t = -1.05",
                    "F": "Ne pas rejeter H0 car p = .159",
                    "G": "Ne pas rejeter H0 car W = 24.5",
                    "H": "Ne pas rejeter H0 car p = .237",
                    "I": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "La normalité étant vérifiée, on lit la ligne du t de Student pour échantillons appariés : t(10) = -1.05, p = .159. Comme p = .159 ≥ .05, la différence n'est pas statistiquement significative : on décide de ne pas rejeter H0 car p = .159 (et rappel : on ne dit jamais « Accepter H0 »).",
                "option_explanations": {
                    "A": "Faux : on ne dit jamais « Accepter H0 » et 10 est le degré de liberté (df).",
                    "B": "Faux : piège fondamental ! Même lorsque p > .05 (.159), on ne peut jamais dire « Accepter H0 », on doit dire « Ne pas rejeter H0 ».",
                    "C": "Faux : on ne dit jamais « Accepter H0 ».",
                    "D": "Faux : on ne dit jamais « Accepter H0 ».",
                    "E": "Faux : dans une sortie Jamovi, la décision de ne pas rejeter H0 se justifie par la valeur de probabilité p = .159 (> .05) et non par la statistique t = -1.05 seule.",
                    "F": "Exact : sur la ligne du t de Student apparié, la valeur p = .159 est supérieure au seuil .05, ce qui nous conduit à ne pas rejeter H0.",
                    "G": "Faux : la normalité étant vérifiée (Q13), on utilise le t de Student et non le W de Wilcoxon (et on justifie par p).",
                    "H": "Faux : .237 est la p-value de Wilcoxon, alors que les conditions du t de Student (p = .159) sont remplies.",
                    "I": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 15,
                "theme": "Ch. 5 (5.1) t de Student pour échantillons appariés et rédaction aux normes APA",
                "context_title": "Exercice 2 : Suivi MBSR à 6 et 12 mois",
                "context": "Les psychologues ont poursuivi leurs observations auprès du groupe ayant bénéficié de la prise en charge MBSR pendant un an. Leur hypothèse consistait à considérer que la thérapie pouvait améliorer le niveau d'affects positifs ressentis par les patients à long terme. Ils ont évalué à l'aide de l'échelle SPANE le niveau d'affects 6 mois puis 12 mois après le début de la thérapie MBSR (score numérique) chez 11 patients.\n(Rappel : Shapiro-Wilk W = 0.92, p = 0.322 → normalité vérifiée).",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Paired Samples T-Test</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-3"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3 text-right">statistic</th>
                        <th class="py-1.5 px-3 text-right">df</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr><td class="py-1 pr-3 font-medium">mesure à 6 mois</td><td class="py-1 px-3 font-medium">mesure à 12 mois</td><td class="py-1 px-3">Student's t</td><td class="py-1 px-3 text-right">-1.05</td><td class="py-1 px-3 text-right">10.00</td><td class="py-1 pl-3 text-right">0.159</td></tr>
                      <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-3"></td><td class="py-1.5 px-3"></td><td class="py-1.5 px-3">Wilcoxon W</td><td class="py-1.5 px-3 text-right">24.50</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 pl-3 text-right">0.237</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Nous pouvons donc conclure que (2 points) :",
                "options": {
                    "A": "La durée de la thérapie améliore significativement le score moyen d'affects positifs t(10) = 24.5, p = .237",
                    "B": "La durée de la thérapie n'améliore pas significativement le score moyen d'affects positifs t(10) = 24.5, p = .237",
                    "C": "La durée de la thérapie améliore significativement le score moyen d'affects positifs W = 24.5, p = .237",
                    "D": "La durée de la thérapie n'améliore pas significativement le score moyen d'affects positifs W = 24.5, p = .237",
                    "E": "La durée de la thérapie améliore significativement le score moyen d'affects positifs W = -1.05, p = .159",
                    "F": "La durée de la thérapie n'améliore pas significativement le score moyen d'affects positifs W = -1.05, p = .159",
                    "G": "La durée de la thérapie améliore significativement le score moyen d'affects positifs t(10) = -1.05, p = .159",
                    "H": "La durée de la thérapie n'améliore pas significativement le score moyen d'affects positifs t(10) = -1.05, p = .159"
                },
                "answer": "H",
                "explanation": "Puisque l'on n'a pas rejeté H0 (p = .159 > .05), on conclut que la durée de la thérapie (entre 6 et 12 mois) n'améliore pas significativement le score moyen d'affects positifs, en rapportant les résultats du t de Student aux normes APA : t(10) = -1.05, p = .159.",
                "option_explanations": {
                    "A": "Faux : p > .05 donc l'amélioration n'est pas significative, et 24.5 est la valeur de W et non de t.",
                    "B": "Faux : mélange la notation t(10) avec les valeurs du test de Wilcoxon (24.5 et p = .237).",
                    "C": "Faux : il n'y a pas d'amélioration significative et le test retenu est Student.",
                    "D": "Faux : la normalité étant vérifiée, on rapporte le t de Student t(10) = -1.05, p = .159 et non le test de Wilcoxon.",
                    "E": "Faux : mélange W avec la valeur de t (-1.05) et conclut à tort à un effet significatif.",
                    "F": "Faux : -1.05 est la valeur de t(10), pas de W.",
                    "G": "Faux : la notation APA t(10) = -1.05, p = .159 est exacte, mais comme p = .159 > .05, il n'y a PAS d'amélioration significative !",
                    "H": "Exact : p = .159 (> .05) montre que l'augmentation observée n'est pas statistiquement significative, et la notation APA t(10) = -1.05, p = .159 est parfaitement conforme."
                }
            }
        ]
    },

    # =========================================================================
    # 5. 2022-2023 – Session 1
    # =========================================================================
    {
        "document": "2022-2023 – Session 1",
        "source": "303 Annale - 2022_2023 - session 1.pdf",
        "c_type": "syllabus",
        "c_src": "PDF du cours",
        "c_detail": "PY00303T-SI_26-27-R-IRIS.pdf (Polycopié officiel S. Perrissol)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.",
                "question": "Dans cette étude, l'âge des participants constitue :",
                "options": {
                    "A": "Une variable indépendante repérée (= provoquée)",
                    "B": "Une variable indépendante repérée (= invoquée)",
                    "C": "Une variable indépendante manipulée (= provoquée)",
                    "D": "Une variable indépendante manipulée (= invoquée)",
                    "E": "Une variable indépendante manipulée (= repérée)",
                    "F": "Une variable dépendante",
                    "G": "Aucune de ces réponses"
                },
                "answer": "G",
                "explanation": "L'âge des participants est réparti de manière strictement identique dans les deux panels (15 personnes de moins de 30 ans et 15 de plus de 30 ans dans chaque groupe) afin de neutraliser son effet : il s'agit d'une variable contrôlée. Comme « variable contrôlée » n'est pas proposée dans les choix A à F, la bonne réponse est « Aucune de ces réponses » (G).",
                "option_explanations": {
                    "A": "Faux : l'âge est une variable contrôlée ici, et « repérée » ne signifie pas « provoquée ».",
                    "B": "Faux : le service marketing ne teste aucune hypothèse sur l'effet de l'âge ; il l'a équilibré (15 < 30 ans et 15 > 30 ans par groupe) à titre de variable contrôlée.",
                    "C": "Faux : l'âge n'est ni manipulé ni la variable indépendante de l'étude.",
                    "D": "Faux : termes contradictoires.",
                    "E": "Faux : termes contradictoires.",
                    "F": "Faux : la variable dépendante est la somme dépensée.",
                    "G": "Exact : l'âge est ici une variable contrôlée maintenue constante dans les deux groupes, donc « Aucune de ces réponses »."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.",
                "question": "Dans cette étude, la somme dépensée constitue :",
                "options": {
                    "A": "Une variable indépendante repérée (= provoquée)",
                    "B": "Une variable indépendante repérée (= invoquée)",
                    "C": "Une variable indépendante manipulée (= provoquée)",
                    "D": "Une variable indépendante manipulée (= invoquée)",
                    "E": "Une variable indépendante manipulée (= repérée)",
                    "F": "Une variable dépendante",
                    "G": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "La somme dépensée (en euros) par chaque client dans le mois qui suit l'envoi du mail est le comportement d'achat mesuré pour évaluer l'effet de la présentation du rabais : il s'agit de la variable dépendante (VD).",
                "option_explanations": {
                    "A": "Faux : ce n'est pas la variable indépendante.",
                    "B": "Faux : ce n'est pas la variable indépendante.",
                    "C": "Faux : la VI manipulée (= provoquée) est le type de mail envoyé (avec ou sans présentation de rabais), pas la somme dépensée.",
                    "D": "Faux : termes contradictoires.",
                    "E": "Faux : termes contradictoires.",
                    "F": "Exact : la somme dépensée est la mesure recueillie (l'effet étudié), c'est donc la variable dépendante.",
                    "G": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.",
                "question": "La variable indépendante est une variable :",
                "options": {
                    "A": "Nominale",
                    "B": "Nomologique",
                    "C": "Ordinale",
                    "D": "Ordinaire",
                    "E": "D'intervalles",
                    "F": "D'intérêt",
                    "G": "Intermittente",
                    "H": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "La variable indépendante est le format de présentation du mail (« Sans rabais » vs « Avec présentation d'un rabais fictif de 30% », alors que le prix réel est identique). Il s'agit d'une variable qualitative à 2 modalités (dichotomique) : c'est une variable nominale.",
                "option_explanations": {
                    "A": "Exact : la VI comporte deux modalités qualitatives (« Sans rabais » vs « Avec rabais »), il s'agit d'une variable nominale.",
                    "B": "Faux : distracteur lexical.",
                    "C": "Faux : ce sont deux conditions qualitatives de cadrage marketing (variable nominale dichotomique).",
                    "D": "Faux : distracteur lexical.",
                    "E": "Faux : c'est la variable dépendante (somme dépensée) qui est d'intervalles/numérique, pas la VI.",
                    "F": "Faux : ne désigne pas une échelle de mesure.",
                    "G": "Faux : distracteur lexical.",
                    "H": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 2 (2.1) Nature de l'hypothèse : unilatérale vs bilatérale",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.",
                "question": "L'hypothèse posée par le chercheur est :",
                "options": {
                    "A": "Unilatérale",
                    "B": "Universelle",
                    "C": "Unisérielle",
                    "D": "Bilatérale",
                    "E": "Biverselle",
                    "F": "Bisérielle",
                    "G": "Uninter",
                    "H": "Unintra",
                    "I": "Unistats",
                    "J": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "L'hypothèse spécifie le sens de la différence attendue (« dépenseront davantage que ») : il s'agit donc d'une hypothèse unilatérale.",
                "option_explanations": {
                    "A": "Exact : le sens de l'effet est prédit (dépenses avec rabais > dépenses sans rabais), c'est une hypothèse unilatérale.",
                    "B": "Faux : distracteur lexical.",
                    "C": "Faux : distracteur lexical.",
                    "D": "Faux : une hypothèse bilatérale prédirait simplement une différence de dépenses sans préciser quel groupe dépenserait le plus.",
                    "E": "Faux : terme inexistant.",
                    "F": "Faux : renvoie à la corrélation entre rangs bisériés.",
                    "G": "Faux : distracteur inventé.",
                    "H": "Faux : distracteur inventé.",
                    "I": "Faux : distracteur inventé.",
                    "J": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 3 (3.2) Interprétation du test d'homogénéité des variances de Levene",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="text-slate-700">Voici le premier tableau de résultats obtenu à l'aide du logiciel Jamovi</div>
                  <div class="font-semibold text-slate-800">Test de Levene :</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3 text-right">F</th>
                        <th class="py-1.5 px-3 text-right">ddl</th>
                        <th class="py-1.5 px-3 text-right">ddl2</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-4 font-medium">Somme dépensée</td>
                        <td class="py-1.5 px-3 text-right">0.728</td>
                        <td class="py-1.5 px-3 text-right">1</td>
                        <td class="py-1.5 px-3 text-right">58</td>
                        <td class="py-1.5 pl-3 text-right">0.397</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard du test de Levene, je peux dire que (2 points) :",
                "options": {
                    "A": "Les variances sont homogènes car F = 0.728",
                    "B": "Les variances ne sont pas homogènes car F = 0.728",
                    "C": "Les variances sont homogènes car p = .397",
                    "D": "Les variances ne sont pas homogènes car p = .397",
                    "E": "La normalité des distributions a été vérifiée car F = 0.728",
                    "F": "La normalité des distributions n'a pas été vérifiée car F = 0.728",
                    "G": "La normalité des distributions a été vérifiée car p = .397",
                    "H": "La normalité des distributions n'a pas été vérifiée car p = .397",
                    "I": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Au test de Levene, la valeur p = .397 est supérieure au seuil .05 : l'hypothèse d'égalité des variances est respectée, on conclut que les variances sont homogènes car p = .397.",
                "option_explanations": {
                    "A": "Faux : la conclusion est juste mais elle doit être justifiée par la valeur p = .397 (> .05) et non par la statistique F = 0.728.",
                    "B": "Faux : les variances sont homogènes.",
                    "C": "Exact : p = .397 étant supérieur à .05 au test de Levene, les variances des deux groupes sont homogènes.",
                    "D": "Faux : c'est lorsque p < .05 que les variances ne sont pas homogènes.",
                    "E": "Faux : le test de Levene porte sur l'homogénéité des variances, pas sur la normalité des distributions.",
                    "F": "Faux : le test de Levene ne porte pas sur la normalité des distributions.",
                    "G": "Faux : confusion entre test de Levene et test de Shapiro-Wilk.",
                    "H": "Faux : confusion entre test de Levene et test de Shapiro-Wilk.",
                    "I": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 3 (3.2) Interprétation du test de normalité de Shapiro-Wilk",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="text-slate-700">Voici le deuxième tableau obtenu à l'aide du logiciel Jamovi :</div>
                  <div class="font-semibold text-slate-800">Statistiques descriptives</div>
                  <table class="w-full max-w-md text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3">Type de mail</th>
                        <th class="py-1.5 pl-3 text-right">Somme dépensée</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr><td class="py-0.5 pr-4 font-medium">N</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">30</td></tr>
                      <tr><td class="py-0.5 pr-4"></td><td class="py-0.5 px-3">Avec rabais</td><td class="py-0.5 pl-3 text-right">30</td></tr>
                      <tr><td class="py-0.5 pr-4 font-medium">Manquants</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">0</td></tr>
                      <tr><td class="py-0.5 pr-4"></td><td class="py-0.5 px-3">Avec rabais</td><td class="py-0.5 pl-3 text-right">0</td></tr>
                      <tr><td class="py-0.5 pr-4 font-medium">Moyenne</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">111</td></tr>
                      <tr><td class="py-0.5 pr-4"></td><td class="py-0.5 px-3">Avec rabais</td><td class="py-0.5 pl-3 text-right">133</td></tr>
                      <tr><td class="py-0.5 pr-4 font-medium">Médiane</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">54.5</td></tr>
                      <tr><td class="py-0.5 pr-4"></td><td class="py-0.5 px-3">Avec rabais</td><td class="py-0.5 pl-3 text-right">72.0</td></tr>
                      <tr><td class="py-0.5 pr-4 font-medium">Écart-type</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">114</td></tr>
                      <tr><td class="py-0.5 pr-4"></td><td class="py-0.5 px-3">Avec rabais</td><td class="py-0.5 pl-3 text-right">153</td></tr>
                      <tr><td class="py-0.5 pr-4 font-medium">Minimum</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">0</td></tr>
                      <tr><td class="py-0.5 pr-4"></td><td class="py-0.5 px-3">Avec rabais</td><td class="py-0.5 pl-3 text-right">5</td></tr>
                      <tr><td class="py-0.5 pr-4 font-medium">Maximum</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">432</td></tr>
                      <tr><td class="py-0.5 pr-4"></td><td class="py-0.5 px-3">Avec rabais</td><td class="py-0.5 pl-3 text-right">552</td></tr>
                      <tr><td class="py-0.5 pr-4 font-medium">W de Shapiro-Wilk</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">0.814</td></tr>
                      <tr><td class="py-0.5 pr-4"></td><td class="py-0.5 px-3">Avec rabais</td><td class="py-0.5 pl-3 text-right">0.723</td></tr>
                      <tr><td class="py-0.5 pr-4 font-medium">Valeur p de Shapiro-Wilk</td><td class="py-0.5 px-3">Sans rabais</td><td class="py-0.5 pl-3 text-right">&lt; .001</td></tr>
                      <tr class="border-b-2 border-slate-800"><td class="py-1 pr-4"></td><td class="py-1 px-3">Avec rabais</td><td class="py-1 pl-3 text-right">&lt; .001</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard de ce deuxième tableau, je peux dire que (2 points) :",
                "options": {
                    "A": "Les variances sont homogènes car W = .814 et W = .723",
                    "B": "Les variances ne sont pas homogènes car W = .814 et W = .723",
                    "C": "Les variances sont homogènes car p < .001",
                    "D": "Les variances ne sont pas homogènes car p < .001",
                    "E": "Les distributions peuvent être considérées comme normales car W = .814 et W = .723",
                    "F": "Les distributions ne peuvent pas être considérées comme normales car W = .814 et W = .723",
                    "G": "Les distributions peuvent être considérées comme normales car p < .001",
                    "H": "Les distributions ne peuvent pas être considérées comme normales car p < .001",
                    "I": "Aucune de ces réponses"
                },
                "answer": "H",
                "explanation": "Les valeurs p associées au test de normalité de Shapiro-Wilk sont inférieures à .001 (donc p < .05) dans les deux groupes. La condition de normalité est donc violée : les distributions ne peuvent pas être considérées comme normales car p < .001.",
                "option_explanations": {
                    "A": "Faux : W et p de Shapiro-Wilk évaluent la normalité des distributions et non l'homogénéité des variances.",
                    "B": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances.",
                    "C": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances.",
                    "D": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances.",
                    "E": "Faux : les distributions ne sont pas normales et on conclut avec p.",
                    "F": "Faux : la conclusion sur la non-normalité est juste, mais ce sont les valeurs p (< .001, donc < .05) et non les statistiques W qui fondent la décision.",
                    "G": "Faux : lorsque p < .05 au test de Shapiro-Wilk, la distribution s'écarte significativement de la loi normale (elle n'est donc PAS normale).",
                    "H": "Exact : p < .001 étant inférieur au seuil .05, l'assomption de normalité est rejetée pour les deux distributions (ce qui impose d'utiliser le test non paramétrique de Mann-Whitney à la question suivante).",
                    "I": "Faux : la réponse H est exacte."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 2 (2.3) Règle de décision statistique (rejet vs non-rejet de H0, p-value)",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.\n(Rappel des tableaux 1 et 2 : Levene F = 0.728, p = 0.397 ; Shapiro-Wilk : Sans rabais W = 0.814, p < .001 ; Avec rabais W = 0.723, p < .001).",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div class="text-slate-700">Les troisième et quatrième tableaux obtenus à l'aide du logiciel Jamovi sont les suivants :</div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Statistiques descriptives des groupes</div>
                    <table class="w-full max-w-xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3">Groupe</th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Moyenne</th>
                          <th class="py-1.5 px-3 text-right">Médiane</th>
                          <th class="py-1.5 px-3 text-right">Écart-type</th>
                          <th class="py-1.5 pl-3 text-right">Erreur standard</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Somme dépensée</td><td class="py-1 px-3">Sans rabais</td><td class="py-1 px-3 text-right">30</td><td class="py-1 px-3 text-right">111</td><td class="py-1 px-3 text-right">54.5</td><td class="py-1 px-3 text-right">114</td><td class="py-1 pl-3 text-right">20.9</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">Avec rabais</td><td class="py-1.5 px-3 text-right">30</td><td class="py-1.5 px-3 text-right">133</td><td class="py-1.5 px-3 text-right">72.0</td><td class="py-1.5 px-3 text-right">153</td><td class="py-1.5 pl-3 text-right">27.9</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Test t pour échantillons indépendants</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3 text-right">Statistique</th>
                          <th class="py-1.5 px-3 text-right">ddl</th>
                          <th class="py-1.5 pl-3 text-right">p</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Somme dépensée</td><td class="py-1 px-3">t de Student</td><td class="py-1 px-3 text-right">-0.633</td><td class="py-1 px-3 text-right">58.0</td><td class="py-1 pl-3 text-right">0.265</td></tr>
                        <tr><td class="py-1 pr-4"></td><td class="py-1 px-3">t de Welch</td><td class="py-1 px-3 text-right">-0.744</td><td class="py-1 px-3 text-right">53.7</td><td class="py-1 pl-3 text-right">0.275</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">U de Mann-Whitney</td><td class="py-1.5 px-3 text-right">411</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 pl-3 text-right">0.285</td></tr>
                      </tbody>
                    </table>
                  </div>
                </div>
                """,
                "question": "Au regard de ces tableaux, nous pouvons décider de (2 points) :",
                "options": {
                    "A": "Accepter H0 et rejeter H1 car t = -0.633",
                    "B": "Accepter H0 et rejeter H1 car p = .265",
                    "C": "Accepter H0 et rejeter H1 car t = -0.744",
                    "D": "Accepter H0 et rejeter H1 car p = .275",
                    "E": "Accepter H0 et rejeter H1 car U = 411",
                    "F": "Accepter H0 et rejeter H1 car p = .285",
                    "G": "Aucune de ces réponses"
                },
                "answer": "G",
                "explanation": "Piège fondamental du cours de S. Perrissol (section 4.2.3 « Pourquoi ne peut-on pas tout simplement accepter l'hypothèse nulle ? ») : « Avec les tests statistiques que nous serons amenés à utiliser, on ne peut JAMAIS dire l'on accepte H0 ». Même si l'on regarde la bonne ligne du U de Mann-Whitney (car la normalité n'est pas vérifiée à la Q6) où p = .285 > .05, la décision correcte est « On ne peut pas rejeter H0 car p = .285 » et jamais « Accepter H0 » ! Comme toutes les propositions A à F commencent par « Accepter H0 », la seule réponse exacte est G (« Aucune de ces réponses »). Sur la copie scannée de l'étudiant qui avait entouré F, l'enseignant a d'ailleurs inscrit « -1 » point !",
                "option_explanations": {
                    "A": "Faux : on ne peut jamais dire « Accepter H0 », et le t de Student est inapplicable car la normalité est violée.",
                    "B": "Faux : on ne dit jamais « Accepter H0 » et le t de Student est inapplicable.",
                    "C": "Faux : on ne dit jamais « Accepter H0 » et le t de Welch est inapplicable.",
                    "D": "Faux : on ne dit jamais « Accepter H0 ».",
                    "E": "Faux : on ne dit jamais « Accepter H0 ».",
                    "F": "Faux : piège classique dans lequel tombent de nombreux étudiants ! On a certes bien repéré la p-value du test de Mann-Whitney (p = .285 > .05), mais en statistiques inférentielles on ne peut JAMAIS « accepter H0 » : on doit dire « ne pas rejeter H0 ».",
                    "G": "Exact : aucune des propositions A à F n'est valide car elles affirment toutes « Accepter H0 », ce qui est formellement faux en statistiques inférentielles (avec p = .285 > .05, on ne peut pas rejeter H0)."
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 2 (2.3) Règle de décision statistique (rejet vs non-rejet de H0, p-value)",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.\n(Rappel des tableaux 1 et 2 : Levene F = 0.728, p = 0.397 ; Shapiro-Wilk : Sans rabais W = 0.814, p < .001 ; Avec rabais W = 0.723, p < .001).",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div class="text-slate-700">Les troisième et quatrième tableaux obtenus à l'aide du logiciel Jamovi sont les suivants :</div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Statistiques descriptives des groupes</div>
                    <table class="w-full max-w-xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3">Groupe</th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Moyenne</th>
                          <th class="py-1.5 px-3 text-right">Médiane</th>
                          <th class="py-1.5 px-3 text-right">Écart-type</th>
                          <th class="py-1.5 pl-3 text-right">Erreur standard</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Somme dépensée</td><td class="py-1 px-3">Sans rabais</td><td class="py-1 px-3 text-right">30</td><td class="py-1 px-3 text-right">111</td><td class="py-1 px-3 text-right">54.5</td><td class="py-1 px-3 text-right">114</td><td class="py-1 pl-3 text-right">20.9</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">Avec rabais</td><td class="py-1.5 px-3 text-right">30</td><td class="py-1.5 px-3 text-right">133</td><td class="py-1.5 px-3 text-right">72.0</td><td class="py-1.5 px-3 text-right">153</td><td class="py-1.5 pl-3 text-right">27.9</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Test t pour échantillons indépendants</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3 text-right">Statistique</th>
                          <th class="py-1.5 px-3 text-right">ddl</th>
                          <th class="py-1.5 pl-3 text-right">p</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Somme dépensée</td><td class="py-1 px-3">t de Student</td><td class="py-1 px-3 text-right">-0.633</td><td class="py-1 px-3 text-right">58.0</td><td class="py-1 pl-3 text-right">0.265</td></tr>
                        <tr><td class="py-1 pr-4"></td><td class="py-1 px-3">t de Welch</td><td class="py-1 px-3 text-right">-0.744</td><td class="py-1 px-3 text-right">53.7</td><td class="py-1 pl-3 text-right">0.275</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">U de Mann-Whitney</td><td class="py-1.5 px-3 text-right">411</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 pl-3 text-right">0.285</td></tr>
                      </tbody>
                    </table>
                  </div>
                </div>
                """,
                "question": "Au regard de ces tableaux, nous pouvons décider de (2 points) :",
                "options": {
                    "A": "Accepter H1 car t = -0.633",
                    "B": "Accepter H1 car p = .265",
                    "C": "Accepter H1 car t = -0.744",
                    "D": "Accepter H1 car p = .275",
                    "E": "Accepter H1 car U = 411",
                    "F": "Accepter H1 car p = .285",
                    "G": "Aucune de ces réponses"
                },
                "answer": "G",
                "explanation": "La valeur de probabilité associée au test de Mann-Whitney est p = .285, ce qui est supérieur au seuil α = .05. On ne peut donc pas rejeter H0, et par conséquent on ne peut en aucun cas accepter H1 ! La bonne réponse est donc à nouveau « Aucune de ces réponses » (G).",
                "option_explanations": {
                    "A": "Faux : p > .05, on ne rejette pas H0 et on n'accepte donc pas H1.",
                    "B": "Faux : p = .265 > .05 ne permet jamais de valider H1.",
                    "C": "Faux : on ne valide pas H1.",
                    "D": "Faux : p = .275 > .05 ne permet pas de valider H1.",
                    "E": "Faux : le test n'est pas significatif (p = .285 > .05), donc H1 n'est pas validée.",
                    "F": "Faux : avec p = .285 (> .05), on ne rejette pas H0, donc on ne peut pas accepter H1.",
                    "G": "Exact : comme p = .285 ≥ .05, l'hypothèse alternative H1 n'est pas validée ; aucune des propositions A à F n'est correcte."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 2 (2.3) Interprétation concrète de la décision statistique",
                "context_title": "Exercice 1 : Enseigne Amozan Express et présentation des rabais",
                "context": "Le service marketing de l'enseigne Amozan Express voudrait tester l'impact de la présentation des rabais sur le comportement d'achat des clients. Dans cette optique, l'enseigne envoie par mail une sélection de produits avec le prix de vente à un panel de 30 clients (15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans). Elle envoie un mail à un autre panel de 30 clients (également répartis en 15 personnes de moins de 30 ans et 15 personnes de plus de 30 ans) qui présente les mêmes produits au même prix que dans le premier mail en laissant croire qu'il y a un rabais de 30%.\nLe service marketing calcule la somme dépensée par chacun des clients sur les produits ciblés dans le mail dans le mois qui suit. Il fait l'hypothèse que les personnes qui ont eu le mail avec le rabais dépenseront davantage que les personnes ayant eu le mail sans présentation de rabais.\n(Rappel des tableaux 1 et 2 : Levene F = 0.728, p = 0.397 ; Shapiro-Wilk : Sans rabais W = 0.814, p < .001 ; Avec rabais W = 0.723, p < .001).",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div class="text-slate-700">Les troisième et quatrième tableaux obtenus à l'aide du logiciel Jamovi sont les suivants :</div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Statistiques descriptives des groupes</div>
                    <table class="w-full max-w-xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3">Groupe</th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Moyenne</th>
                          <th class="py-1.5 px-3 text-right">Médiane</th>
                          <th class="py-1.5 px-3 text-right">Écart-type</th>
                          <th class="py-1.5 pl-3 text-right">Erreur standard</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Somme dépensée</td><td class="py-1 px-3">Sans rabais</td><td class="py-1 px-3 text-right">30</td><td class="py-1 px-3 text-right">111</td><td class="py-1 px-3 text-right">54.5</td><td class="py-1 px-3 text-right">114</td><td class="py-1 pl-3 text-right">20.9</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">Avec rabais</td><td class="py-1.5 px-3 text-right">30</td><td class="py-1.5 px-3 text-right">133</td><td class="py-1.5 px-3 text-right">72.0</td><td class="py-1.5 px-3 text-right">153</td><td class="py-1.5 pl-3 text-right">27.9</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Test t pour échantillons indépendants</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3 text-right">Statistique</th>
                          <th class="py-1.5 px-3 text-right">ddl</th>
                          <th class="py-1.5 pl-3 text-right">p</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Somme dépensée</td><td class="py-1 px-3">t de Student</td><td class="py-1 px-3 text-right">-0.633</td><td class="py-1 px-3 text-right">58.0</td><td class="py-1 pl-3 text-right">0.265</td></tr>
                        <tr><td class="py-1 pr-4"></td><td class="py-1 px-3">t de Welch</td><td class="py-1 px-3 text-right">-0.744</td><td class="py-1 px-3 text-right">53.7</td><td class="py-1 pl-3 text-right">0.275</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">U de Mann-Whitney</td><td class="py-1.5 px-3 text-right">411</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 pl-3 text-right">0.285</td></tr>
                      </tbody>
                    </table>
                  </div>
                </div>
                """,
                "question": "On peut donc conclure au seuil α = .05 que :",
                "options": {
                    "A": "La présentation des rabais augmente significativement les dépenses",
                    "B": "La présentation des rabais diminue significativement les dépenses",
                    "C": "La présentation des rabais n'a pas d'impact sur les dépenses",
                    "D": "Il y a une différence significative de dépenses selon le format de présentation avec ou sans rabais",
                    "E": "Aucune de ces réponses"
                },
                "answer": "E",
                "explanation": "Subtilité méthodologique directe du cours (section 4.2.3, problème du Petit Chaperon Rouge) : lorsque p > .05 (ici p = .285) et qu'on ne peut pas rejeter H0, on ne peut JAMAIS affirmer avec certitude que la VI « n'a pas d'impact » (ce qui reviendrait à accepter H0) ! On doit utiliser une formulation prudente telle que « la présentation des rabais ne semble pas avoir d'impact significatif sur les dépenses » (ou « nous n'avons pas réussi à mettre en évidence un effet significatif »). Sur la copie scannée, l'étudiant qui a coché C (« n'a pas d'impact ») a été sanctionné de -0,5 point ! La bonne réponse est donc E (« Aucune de ces réponses »).",
                "option_explanations": {
                    "A": "Faux : p = .285 > .05, l'augmentation n'est pas statistiquement significative.",
                    "B": "Faux : il n'y a aucune diminution significative.",
                    "C": "Faux : piège du cours ! Affirmer catégoriquement que la VI « n'a pas d'impact » équivaut à accepter H0. Or quand p > .05, on doit écrire que la variable « ne semble pas avoir d'impact significatif » (soit il n'y a pas d'effet, soit on n'a pas réussi à le mettre en évidence).",
                    "D": "Faux : la différence n'est pas significative (p = .285 > .05).",
                    "E": "Exact : aucune des affirmations A à D n'est statistiquement rigoureuse (p > .05 interdit A, B, D, et l'impossibilité d'accepter H0 interdit l'affirmation catégorique C sans la nuance « ne semble pas avoir d'impact significatif »)."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 1 (1.4) Plans expérimentaux : échantillons indépendants (inter-sujets) vs appariés (intra-sujets)",
                "context_title": "Exercice 2 : Frustration des chasseurs",
                "context": "Un chercheur fait l'hypothèse que le plaisir que les chasseurs ont à donner la mort à des animaux permet de réduire la frustration qu'ils ressentent dans leur vie. Afin de vérifier son hypothèse, le chercheur fait passer l'échelle de frustration de Willy à un groupe de 11 chasseurs (3 femmes et 8 hommes) un samedi matin avant de partir à la chasse puis une seconde fois quelques heures plus tard c'est-à-dire une fois qu'ils sont allés « prélever » quelques sangliers et chevreuils. L'échelle de Willy est une échelle ordinale constituée de 4 modalités (1 pas du tout frustré, 2 un peu frustré, 3 moyennement frustré, 4 tout à fait frustré).",
                "question": "La variable indépendante de l'expérience renvoie à :",
                "options": {
                    "A": "Des groupes indépendants = variable intrasujets",
                    "B": "Des groupes indépendants = variable intersujets",
                    "C": "Des groupes appariés = variable intrasujets",
                    "D": "Des groupes appariés = groupes indépendants",
                    "E": "Une variable intersujets = variable intrasujets",
                    "F": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Les mêmes 11 chasseurs passent l'échelle de frustration à deux reprises (avant la chasse puis après la chasse). Il s'agit donc de groupes (ou échantillons) appariés, ce qui correspond à une variable indépendante intra-sujets.",
                "option_explanations": {
                    "A": "Faux : « groupes indépendants » correspond à une variable inter-sujets.",
                    "B": "Faux : ici ce sont les mêmes 11 chasseurs interrogés avant et après, donc les mesures sont appariées et non indépendantes.",
                    "C": "Exact : évaluer le même groupe de 11 chasseurs avant et après la chasse constitue un plan à groupes appariés (= variable intra-sujets).",
                    "D": "Faux : groupes appariés et groupes indépendants sont opposés.",
                    "E": "Faux : intersujets et intrasujets sont opposés.",
                    "F": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 2 : Frustration des chasseurs",
                "context": "Un chercheur fait l'hypothèse que le plaisir que les chasseurs ont à donner la mort à des animaux permet de réduire la frustration qu'ils ressentent dans leur vie. Afin de vérifier son hypothèse, le chercheur fait passer l'échelle de frustration de Willy à un groupe de 11 chasseurs (3 femmes et 8 hommes) un samedi matin avant de partir à la chasse puis une seconde fois quelques heures plus tard c'est-à-dire une fois qu'ils sont allés « prélever » quelques sangliers et chevreuils. L'échelle de Willy est une échelle ordinale constituée de 4 modalités (1 pas du tout frustré, 2 un peu frustré, 3 moyennement frustré, 4 tout à fait frustré).",
                "question": "Dans cette étude, la variable dépendante est :",
                "options": {
                    "A": "Le score de frustration",
                    "B": "Le fait d'être chasseur",
                    "C": "L'effet de la chasse",
                    "D": "Le moment de la mesure",
                    "E": "Le sexe des participants",
                    "F": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "La variable mesurée chez les participants avant et après la chasse à l'aide de l'échelle de Willy (de 1 à 4) est le score de frustration : c'est la variable dépendante (VD).",
                "option_explanations": {
                    "A": "Exact : le score de frustration recueilli sur l'échelle de Willy est la mesure permettant d'observer l'effet de la chasse, soit la variable dépendante.",
                    "B": "Faux : tous les participants de l'étude sont des chasseurs (population étudiée).",
                    "C": "Faux : formulation vague qui ne désigne pas la variable mesurée.",
                    "D": "Faux : le moment de la mesure (avant vs après la chasse) est la variable indépendante (VI).",
                    "E": "Faux : le sexe (3 femmes, 8 hommes) est une caractéristique descriptive de l'échantillon.",
                    "F": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique approprié",
                "context_title": "Exercice 2 : Frustration des chasseurs",
                "context": "Un chercheur fait l'hypothèse que le plaisir que les chasseurs ont à donner la mort à des animaux permet de réduire la frustration qu'ils ressentent dans leur vie. Afin de vérifier son hypothèse, le chercheur fait passer l'échelle de frustration de Willy à un groupe de 11 chasseurs (3 femmes et 8 hommes) un samedi matin avant de partir à la chasse puis une seconde fois quelques heures plus tard c'est-à-dire une fois qu'ils sont allés « prélever » quelques sangliers et chevreuils. L'échelle de Willy est une échelle ordinale constituée de 4 modalités (1 pas du tout frustré, 2 un peu frustré, 3 moyennement frustré, 4 tout à fait frustré).",
                "question": "Pour vérifier l'hypothèse du chercheur, il convient de réaliser :",
                "options": {
                    "A": "Un test T de Student pour échantillons indépendants",
                    "B": "Un test T de Student pour échantillons appariés",
                    "C": "Un test T pour échantillon unique",
                    "D": "Un T de Welch",
                    "E": "Un test de Levene",
                    "F": "Un test de Wilcoxon à mesures indépendantes",
                    "G": "Un test de Mann Whitney",
                    "H": "Un d de Cohen",
                    "I": "Un test de Shapiro-Wilk",
                    "J": "Aucune de ces réponses"
                },
                "answer": "J",
                "explanation": "Pour une VI dichotomique intra-sujets (échantillons appariés) et une VD ordinale, le test approprié est le test des rangs signés de Wilcoxon pour échantillons appariés (ou à mesures répétées). Or la proposition F mentionne « Un test de Wilcoxon à mesures indépendantes » (piège de vocabulaire !) et aucune proposition ne mentionne le test de Wilcoxon pour échantillons appariés ! Il faut donc cocher J (« Aucune de ces réponses »).",
                "option_explanations": {
                    "A": "Faux : les mesures sont appariées et la VD est ordinale.",
                    "B": "Faux : la VD étant ordinale, on ne peut pas calculer de moyenne ni de t de Student.",
                    "C": "Faux : il y a deux mesures appariées et une VD ordinale.",
                    "D": "Faux : le t de Welch s'applique à des échantillons indépendants avec VD d'intervalles.",
                    "E": "Faux : le test de Levene teste l'homogénéité des variances.",
                    "F": "Faux : piège ! Le test de Wilcoxon est un test pour échantillons APPARIÉS (à mesures répétées), et non « à mesures indépendantes ».",
                    "G": "Faux : le test de Mann-Whitney s'applique à des échantillons indépendants (inter-sujets), alors qu'ici ce sont les mêmes 11 chasseurs évalués avant et après.",
                    "H": "Faux : le d de Cohen est l'indice de taille d'effet du t de Student.",
                    "I": "Faux : avec une VD ordinale, on choisit directement un test non paramétrique sans faire de test de normalité de Shapiro-Wilk.",
                    "J": "Exact : le test requis est le test de Wilcoxon pour échantillons appariés (mesures répétées). La proposition F étant faussée par les mots « à mesures indépendantes », la bonne réponse est « Aucune de ces réponses »."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 2 : Frustration des chasseurs",
                "context": "Un chercheur fait l'hypothèse que le plaisir que les chasseurs ont à donner la mort à des animaux permet de réduire la frustration qu'ils ressentent dans leur vie. Afin de vérifier son hypothèse, le chercheur fait passer l'échelle de frustration de Willy à un groupe de 11 chasseurs (3 femmes et 8 hommes) un samedi matin avant de partir à la chasse puis une seconde fois quelques heures plus tard c'est-à-dire une fois qu'ils sont allés « prélever » quelques sangliers et chevreuils. L'échelle de Willy est une échelle ordinale constituée de 4 modalités (1 pas du tout frustré, 2 un peu frustré, 3 moyennement frustré, 4 tout à fait frustré).",
                "question": "L'hypothèse alternative est :",
                "options": {
                    "A": "Soit µ1 le score moyen de frustration des chasseurs dans la condition parente avant la chasse et µ2 le score moyen de frustration dans la condition parente après la chasse H1 : µ1 > µ2",
                    "B": "Soit µ1 le score moyen de frustration des chasseurs dans la condition parente avant la chasse et µ2 le score moyen de frustration dans la condition parente après la chasse H1 : µ1 ≠ µ2",
                    "C": "Soit µ1 le score moyen de frustration des chasseurs dans la condition parente avant la chasse et µ2 le score moyen de frustration dans la condition parente après la chasse H1 : µ1 < µ2",
                    "D": "Le rang moyen des scores de frustration avant la chasse est significativement supérieur au rang moyen des scores de frustration après la chasse",
                    "E": "Le rang moyen des scores de frustration avant la chasse est significativement inférieur au rang moyen des scores de frustration après la chasse",
                    "F": "Le rang moyen des scores de frustration avant la chasse est significativement différent du rang moyen des scores de frustration après la chasse",
                    "G": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "La VD étant ordinale, le test utilisé est le test de Wilcoxon : l'hypothèse se formule donc obligatoirement en termes de « rang moyen » (et non de moyenne µ1 / µ2). Comme le chercheur prédit que la chasse réduit la frustration, les scores de frustration doivent être plus élevés avant la chasse qu'après : le rang moyen des scores de frustration avant la chasse est donc significativement supérieur au rang moyen des scores de frustration après la chasse.",
                "option_explanations": {
                    "A": "Faux : le sens (> ) est bon, mais avec une VD ordinale et un test de Wilcoxon, on ne formule pas l'hypothèse avec les moyennes µ1 et µ2.",
                    "B": "Faux : utilise les moyennes µ et une formulation bilatérale.",
                    "C": "Faux : utilise les moyennes µ et inverse le sens.",
                    "D": "Exact : pour le test de Wilcoxon, H1 s'exprime en rangs moyens, et une réduction de la frustration après la chasse signifie que le rang moyen avant la chasse est significativement supérieur au rang moyen après la chasse.",
                    "E": "Faux : sens inversé (si le rang moyen avant était inférieur au rang moyen après, la frustration aurait augmenté après la chasse).",
                    "F": "Faux : formulation bilatérale (« différent ») alors que le chercheur prédit une réduction (hypothèse unilatérale).",
                    "G": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 5 (5.2) Calcul manuel du W des rangs signés de Wilcoxon",
                "context_title": "Exercice 2 : Frustration des chasseurs",
                "context": "Un chercheur fait l'hypothèse que le plaisir que les chasseurs ont à donner la mort à des animaux permet de réduire la frustration qu'ils ressentent dans leur vie. Afin de vérifier son hypothèse, le chercheur fait passer l'échelle de frustration de Willy à un groupe de 11 chasseurs (3 femmes et 8 hommes) un samedi matin avant de partir à la chasse puis une seconde fois quelques heures plus tard c'est-à-dire une fois qu'ils sont allés « prélever » quelques sangliers et chevreuils. L'échelle de Willy est une échelle ordinale constituée de 4 modalités (1 pas du tout frustré, 2 un peu frustré, 3 moyennement frustré, 4 tout à fait frustré).",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Voici les résultats bruts obtenus :</div>
                    <table class="w-full max-w-md text-left border-collapse font-sans border border-slate-300">
                      <thead>
                        <tr class="bg-slate-100 border-b border-slate-300 text-slate-800 font-bold">
                          <th class="py-1.5 px-3 border-r border-slate-300">📊 Avant la chasse</th>
                          <th class="py-1.5 px-3">📊 Après la chasse</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900 divide-y divide-slate-200">
                        <tr><td class="py-1 px-3 border-r border-slate-200">1 Pas du tout</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">2 Plutôt pas</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">1 Pas du tout</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">2 Plutôt pas</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Voici les statistiques descriptives :</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Moyenne</th>
                          <th class="py-1.5 px-3 text-right">Médiane</th>
                          <th class="py-1.5 px-3 text-right">Écart-type</th>
                          <th class="py-1.5 pl-3 text-right">Erreur standard</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Avant la chasse</td><td class="py-1 px-3 text-right">11</td><td class="py-1 px-3 text-right">2.64</td><td class="py-1 px-3 text-right">3</td><td class="py-1 px-3 text-right">1.120</td><td class="py-1 pl-3 text-right">0.338</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4 font-medium">Après la chasse</td><td class="py-1.5 px-3 text-right">11</td><td class="py-1.5 px-3 text-right">1.91</td><td class="py-1.5 px-3 text-right">2</td><td class="py-1.5 px-3 text-right">0.944</td><td class="py-1.5 pl-3 text-right">0.285</td></tr>
                      </tbody>
                    </table>
                  </div>
                </div>
                """,
                "question": "Calculez la valeur du test d'après les éléments fournis. La valeur du test est égale à une valeur comprise (2 points) :",
                "options": {
                    "A": "Entre 2.8 et 3.2",
                    "B": "Entre 3.3 et 3.7",
                    "C": "Entre 3.9 et 4.7",
                    "D": "Entre 4.8 et 5.2",
                    "E": "Entre 30 et 35",
                    "F": "Entre 36 et 40",
                    "G": "Entre 41 et 45",
                    "H": "Entre 46 et 50",
                    "I": "Entre 51 et plus",
                    "J": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Calcul détaillé pas-à-pas du W de Wilcoxon :\n1. Différences d = Avant - Après pour les 11 chasseurs :\n   - Ch.1 : 1 - 1 = 0 (exclu)\n   - Ch.2 : 2 - 3 = -1 (|d| = 1, signe -)\n   - Ch.3 : 3 - 1 = +2 (|d| = 2, signe +)\n   - Ch.4 : 2 - 1 = +1 (|d| = 1, signe +)\n   - Ch.5 : 4 - 3 = +1 (|d| = 1, signe +)\n   - Ch.6 : 4 - 3 = +1 (|d| = 1, signe +)\n   - Ch.7 : 3 - 2 = +1 (|d| = 1, signe +)\n   - Ch.8 : 2 - 1 = +1 (|d| = 1, signe +)\n   - Ch.9 : 1 - 1 = 0 (exclu)\n   - Ch.10 : 4 - 3 = +1 (|d| = 1, signe +)\n   - Ch.11 : 3 - 2 = +1 (|d| = 1, signe +)\n2. Après exclusion des 2 différences nulles (Ch.1 et Ch.9), il reste N = 9 différences non nulles : huit ont |d| = 1 et une a |d| = 2 (Ch.3).\n3. Attribution des rangs : les 8 valeurs |d| = 1 sont ex-aequo aux rangs 1 à 8 → Rang moyen = (1+2+3+4+5+6+7+8)/8 = 36/8 = 4.5. La valeur |d| = 2 reçoit le rang 9.\n4. Sommes des rangs : W- (unique différence négative, Ch.2 avec |d| = 1) = 4.5. W+ (sept différences +1 et une différence +2) = 7 × 4.5 + 9 = 31.5 + 9 = 40.5.\n5. On retient le plus petit des deux W : W = min(4.5 ; 40.5) = 4.5, valeur comprise entre 3.9 et 4.7 !",
                "option_explanations": {
                    "A": "Faux : le calcul exact donne W = 4.5.",
                    "B": "Faux : 3.5 était la valeur de l'exercice avec 6 ex-aequo ; ici il y a 8 ex-aequo de valeur 1, donc le rang moyen est (1+...+8)/8 = 4.5.",
                    "C": "Exact : les 8 différences de valeur absolue 1 partagent les rangs 1 à 8, soit un rang moyen de 36/8 = 4.5. Comme il n'y a qu'une seule différence négative (de valeur -1), W- = 4.5 (tandis que W+ = 40.5). La valeur du test W = 4.5 est bien comprise entre 3.9 et 4.7.",
                    "D": "Faux : 4.5 est inférieur à 4.8.",
                    "E": "Faux : correspond à une somme partielle de rangs positifs.",
                    "F": "Faux : 40.5 est W+ (le grand W), mais on conserve le plus petit W (4.5).",
                    "G": "Faux : 40.5 est W+, or W = min(W+, W-) = 4.5.",
                    "H": "Faux : dépasse la somme totale des 9 rangs (45).",
                    "I": "Faux : dépasse la somme totale des 9 rangs.",
                    "J": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 15,
                "theme": "Ch. 5 (5.3) Lecture de la table critique de Wilcoxon et règle de décision",
                "context_title": "Exercice 2 : Frustration des chasseurs",
                "context": "Un chercheur fait l'hypothèse que le plaisir que les chasseurs ont à donner la mort à des animaux permet de réduire la frustration qu'ils ressentent dans leur vie. Afin de vérifier son hypothèse, le chercheur fait passer l'échelle de frustration de Willy à un groupe de 11 chasseurs (3 femmes et 8 hommes) un samedi matin avant de partir à la chasse puis une seconde fois quelques heures plus tard c'est-à-dire une fois qu'ils sont allés « prélever » quelques sangliers et chevreuils. L'échelle de Willy est une échelle ordinale constituée de 4 modalités (1 pas du tout frustré, 2 un peu frustré, 3 moyennement frustré, 4 tout à fait frustré).",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Voici les résultats bruts obtenus :</div>
                    <table class="w-full max-w-md text-left border-collapse font-sans border border-slate-300">
                      <thead>
                        <tr class="bg-slate-100 border-b border-slate-300 text-slate-800 font-bold">
                          <th class="py-1.5 px-3 border-r border-slate-300">📊 Avant la chasse</th>
                          <th class="py-1.5 px-3">📊 Après la chasse</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900 divide-y divide-slate-200">
                        <tr><td class="py-1 px-3 border-r border-slate-200">1 Pas du tout</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">2 Plutôt pas</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">1 Pas du tout</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">2 Plutôt pas</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Voici les statistiques descriptives :</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Moyenne</th>
                          <th class="py-1.5 px-3 text-right">Médiane</th>
                          <th class="py-1.5 px-3 text-right">Écart-type</th>
                          <th class="py-1.5 pl-3 text-right">Erreur standard</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Avant la chasse</td><td class="py-1 px-3 text-right">11</td><td class="py-1 px-3 text-right">2.64</td><td class="py-1 px-3 text-right">3</td><td class="py-1 px-3 text-right">1.120</td><td class="py-1 pl-3 text-right">0.338</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4 font-medium">Après la chasse</td><td class="py-1.5 px-3 text-right">11</td><td class="py-1.5 px-3 text-right">1.91</td><td class="py-1.5 px-3 text-right">2</td><td class="py-1.5 px-3 text-right">0.944</td><td class="py-1.5 pl-3 text-right">0.285</td></tr>
                      </tbody>
                    </table>
                  </div>
                </div>
                """,
                "question": "La valeur de la table est égale à (2 points) :",
                "options": {
                    "A": "1.725",
                    "B": "1.812",
                    "C": "Entre 2 et 3",
                    "D": "5",
                    "E": "8",
                    "F": "10",
                    "G": "13",
                    "H": "18",
                    "I": "34",
                    "J": "Aucune de ces réponses"
                },
                "answer": "E",
                "explanation": "Dans la table de Wilcoxon, on entre avec N = nombre de différences non nulles = 11 - 2 = 9. L'hypothèse étant unilatérale (« réduire la frustration »), on lit à la ligne N = 9 dans la colonne Unilatéral (.05) la valeur critique W = 8 (associée à α = .0488 ≤ .05).",
                "option_explanations": {
                    "A": "Faux : valeur issue de la table du t de Student (ddl = 20).",
                    "B": "Faux : valeur issue de la table du t de Student (ddl = 10 en unilatéral).",
                    "C": "Faux : la valeur critique pour N = 9 en unilatéral est 8.",
                    "D": "Faux : 5 est la valeur critique de Wilcoxon pour N = 9 en test bilatéral, or ici l'hypothèse (« réduire la frustration ») est unilatérale.",
                    "E": "Exact : avec N = 9 différences non nulles (11 chasseurs moins 2 ex-aequo Avant=Après) et une hypothèse unilatérale à α = .05, la table de Wilcoxon donne W_table = 8.",
                    "F": "Faux : 10 correspond à N = 11 en bilatéral (ou N = 10 en unilatéral).",
                    "G": "Faux : 13 correspond à N = 11 en unilatéral (erreur consistant à oublier de retirer les 2 différences nulles).",
                    "H": "Faux : 18 correspond à N = 12 en unilatéral.",
                    "I": "Faux : 34 correspond à N = 15 en unilatéral.",
                    "J": "Faux : la réponse E est exacte."
                }
            },
            {
                "q_num": 16,
                "theme": "Ch. 5 (5.3) Lecture de la table critique de Wilcoxon et règle de décision",
                "context_title": "Exercice 2 : Frustration des chasseurs",
                "context": "Un chercheur fait l'hypothèse que le plaisir que les chasseurs ont à donner la mort à des animaux permet de réduire la frustration qu'ils ressentent dans leur vie. Afin de vérifier son hypothèse, le chercheur fait passer l'échelle de frustration de Willy à un groupe de 11 chasseurs (3 femmes et 8 hommes) un samedi matin avant de partir à la chasse puis une seconde fois quelques heures plus tard c'est-à-dire une fois qu'ils sont allés « prélever » quelques sangliers et chevreuils. L'échelle de Willy est une échelle ordinale constituée de 4 modalités (1 pas du tout frustré, 2 un peu frustré, 3 moyennement frustré, 4 tout à fait frustré).\n(Rappel : N = 9 différences non nulles → valeur critique de la table de Wilcoxon W_table = 8).",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Voici les résultats bruts obtenus :</div>
                    <table class="w-full max-w-md text-left border-collapse font-sans border border-slate-300">
                      <thead>
                        <tr class="bg-slate-100 border-b border-slate-300 text-slate-800 font-bold">
                          <th class="py-1.5 px-3 border-r border-slate-300">📊 Avant la chasse</th>
                          <th class="py-1.5 px-3">📊 Après la chasse</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900 divide-y divide-slate-200">
                        <tr><td class="py-1 px-3 border-r border-slate-200">1 Pas du tout</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">2 Plutôt pas</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">2 Plutôt pas</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">1 Pas du tout</td><td class="py-1 px-3">1 Pas du tout</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">4 Tout à fait</td><td class="py-1 px-3">3 Moyennement</td></tr>
                        <tr><td class="py-1 px-3 border-r border-slate-200">3 Moyennement</td><td class="py-1 px-3">2 Plutôt pas</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Voici les statistiques descriptives :</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Moyenne</th>
                          <th class="py-1.5 px-3 text-right">Médiane</th>
                          <th class="py-1.5 px-3 text-right">Écart-type</th>
                          <th class="py-1.5 pl-3 text-right">Erreur standard</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Avant la chasse</td><td class="py-1 px-3 text-right">11</td><td class="py-1 px-3 text-right">2.64</td><td class="py-1 px-3 text-right">3</td><td class="py-1 px-3 text-right">1.120</td><td class="py-1 pl-3 text-right">0.338</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4 font-medium">Après la chasse</td><td class="py-1.5 px-3 text-right">11</td><td class="py-1.5 px-3 text-right">1.91</td><td class="py-1.5 px-3 text-right">2</td><td class="py-1.5 px-3 text-right">0.944</td><td class="py-1.5 pl-3 text-right">0.285</td></tr>
                      </tbody>
                    </table>
                  </div>
                </div>
                """,
                "question": "Si la valeur calculée du test était égale à 2, nous pourrions donc conclure que :",
                "options": {
                    "A": "La chasse réduit la frustration des chasseurs car p < .05",
                    "B": "La chasse réduit la frustration des chasseurs car p > .05",
                    "C": "La chasse augmente la frustration des chasseurs car p < .05",
                    "D": "La chasse augmente la frustration des chasseurs car p > .05",
                    "E": "La chasse n'a pas d'effet sur la frustration des chasseurs car p < .05",
                    "F": "La chasse n'a pas d'effet sur la frustration des chasseurs car p > .05",
                    "G": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Pour le test de Wilcoxon, on rejette H0 lorsque W_calculé ≤ W_table. Ici, W_calculé = 2 ≤ W_table = 8 : on rejette donc H0 avec p < .05. Comme les scores de frustration diminuent entre avant (Mdn = 3) et après la chasse (Mdn = 2), on conclut que la chasse réduit la frustration des chasseurs car p < .05.",
                "option_explanations": {
                    "A": "Exact : W_calculé (2) étant inférieur à la valeur critique de la table (8), la différence est significative (p < .05) et valide que la chasse réduit la frustration des chasseurs.",
                    "B": "Faux : on ne peut conclure à un effet significatif que lorsque p < .05 (et non p > .05).",
                    "C": "Faux : les scores diminuent après la chasse (Mdn passe de 3 à 2), donc la frustration est réduite et non augmentée.",
                    "D": "Faux : ni le sens ni la valeur p ne sont corrects.",
                    "E": "Faux : si p < .05, on rejette H0 et on conclut à un effet significatif.",
                    "F": "Faux : avec W_calculé = 2 < W_table = 8, on a p < .05 (rejet de H0).",
                    "G": "Faux : la réponse A est exacte."
                }
            }
        ]
    },

    # =========================================================================
    # 6. 2016-2017 – Session 1
    # =========================================================================
    {
        "document": "2016-2017 – Session 1",
        "source": "303 Annale - 2016-2017 Session 1-1.pdf",
        "c_type": "syllabus",
        "c_src": "PDF du cours",
        "c_detail": "PY00303T-SI_26-27-R-IRIS.pdf (+ Tables statistiques jointes au sujet 2016-2017)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.3) Échelles de mesure de la variable dépendante (nominale, ordinale, d'intervalles)",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "La question sur François Hollande correspond à une échelle :",
                "options": {
                    "A": "Nominale",
                    "B": "Nomologique",
                    "C": "Ordinaire",
                    "D": "Ordinale",
                    "E": "D'intervalle",
                    "F": "D'intérêt",
                    "G": "Intermittente"
                },
                "answer": "D",
                "explanation": "L'échelle de réponse comporte 4 modalités verbales ordonnées selon le degré d'accord (« Pas du tout d'accord » à « Tout à fait d'accord ») : il s'agit d'une échelle ordinale.",
                "option_explanations": {
                    "A": "Faux : les 4 modalités sont hiérarchisées selon le niveau d'accord.",
                    "B": "Faux : distracteur lexical.",
                    "C": "Faux : piège orthographique (« ordinaire » au lieu d'« ordinale »).",
                    "D": "Exact : une échelle de Likert à 4 modalités ordonnées correspond à une échelle ordinale.",
                    "E": "Faux : les écarts psychologiques entre les 4 modalités verbales ne sont pas strictement constants.",
                    "F": "Faux : ne désigne pas une échelle de mesure.",
                    "G": "Faux : distracteur lexical."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "La première VI de l'expérience est :",
                "options": {
                    "A": "Le moment de la mesure",
                    "B": "L'attitude à l'égard de François Hollande",
                    "C": "Les vœux de François Hollande",
                    "D": "Le sexe des participants",
                    "E": "Il n'y en a pas"
                },
                "answer": "A",
                "explanation": "Les participants sont interrogés à deux moments : le 26 décembre (avant les vœux télévisés du 31 décembre) et le 2 janvier (après les vœux). La variable indépendante (intra-sujets à 2 modalités) est donc le moment de la mesure (avant vs après les vœux).",
                "option_explanations": {
                    "A": "Exact : la variable indépendante intra-sujets qui distingue les deux mesures (26 décembre vs 2 janvier) est le moment de la mesure (avant vs après les vœux).",
                    "B": "Faux : l'attitude à l'égard de François Hollande est la variable dépendante (VD) mesurée.",
                    "C": "Faux : tous les participants retenus ont regardé les vœux ; la variable à deux modalités est le moment de la mesure (avant vs après ces vœux).",
                    "D": "Faux : le sexe des participants (8 hommes et 8 femmes) est une variable contrôlée.",
                    "E": "Faux : toute étude comparative avant/après comporte une VI intra-sujets (le moment de la mesure)."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "La deuxième VI de l'expérience est :",
                "options": {
                    "A": "Le moment de la mesure",
                    "B": "L'attitude à l'égard de François Hollande",
                    "C": "Les vœux de François Hollande",
                    "D": "Le sexe des participants",
                    "E": "Il n'y a pas de deuxième VI"
                },
                "answer": "E",
                "explanation": "L'expérience ne teste l'effet que d'une seule variable indépendante (le moment de la mesure : avant vs après les vœux télévisés). Le sexe (8 hommes et 8 femmes) est contrôlé et ne fait l'objet d'aucune hypothèse. Il n'y a donc pas de deuxième VI.",
                "option_explanations": {
                    "A": "Faux : c'est la première (et unique) VI.",
                    "B": "Faux : c'est la variable dépendante (VD).",
                    "C": "Faux : cela renvoie au même facteur que le moment avant/après les vœux.",
                    "D": "Faux : le sexe est une variable contrôlée (8H / 8F) sur laquelle le chercheur ne formule aucune hypothèse.",
                    "E": "Exact : le plan expérimental ne comporte qu'une seule variable indépendante."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "VI signifie :",
                "options": {
                    "A": "Vecteur innovant",
                    "B": "Variable indépendante",
                    "C": "Vecteur indépendant",
                    "D": "Variation indépendante",
                    "E": "Variation innovante"
                },
                "answer": "B",
                "explanation": "En méthodologie expérimentale et statistiques, VI est l'abréviation de Variable Indépendante (le facteur manipulé ou repéré par le chercheur dont on étudie l'effet sur la Variable Dépendante, VD).",
                "option_explanations": {
                    "A": "Faux : distracteur inventé.",
                    "B": "Exact : VI = Variable Indépendante.",
                    "C": "Faux : il s'agit d'une variable et non d'un vecteur.",
                    "D": "Faux : il s'agit d'une variable.",
                    "E": "Faux : distracteur inventé."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "La première VD de l'expérience est :",
                "options": {
                    "A": "Le moment de la mesure",
                    "B": "L'attitude à l'égard de François Hollande",
                    "C": "Les vœux de François Hollande",
                    "D": "Le sexe des participants",
                    "E": "Il n'y en a pas"
                },
                "answer": "B",
                "explanation": "Ce que le chercheur mesure chez les participants avant et après les vœux est leur attitude à l'égard du président François Hollande : c'est la variable dépendante (VD).",
                "option_explanations": {
                    "A": "Faux : le moment de la mesure est la variable indépendante (VI).",
                    "B": "Exact : l'attitude à l'égard de François Hollande est la réponse mesurée chez les participants, soit la variable dépendante (VD).",
                    "C": "Faux : les vœux constituent le contexte de la VI.",
                    "D": "Faux : le sexe est une variable contrôlée.",
                    "E": "Faux : l'attitude mesurée est bien la VD."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "La deuxième VD de l'expérience est :",
                "options": {
                    "A": "Le moment de la mesure",
                    "B": "L'attitude à l'égard de François Hollande",
                    "C": "Les vœux de François Hollande",
                    "D": "Le sexe des participants",
                    "E": "Il n'y a pas de deuxième VD"
                },
                "answer": "E",
                "explanation": "Une seule question est posée aux participants (évaluant leur attitude à l'égard de François Hollande). Il n'y a donc qu'une seule variable dépendante dans cette étude.",
                "option_explanations": {
                    "A": "Faux : c'est la VI.",
                    "B": "Faux : c'est la première (et unique) VD.",
                    "C": "Faux : ce n'est pas une VD.",
                    "D": "Faux : c'est une variable contrôlée.",
                    "E": "Exact : seule l'attitude envers le président est mesurée, il n'y a donc pas de deuxième VD."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique approprié",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "Le test adapté pour vérifier l'hypothèse est :",
                "options": {
                    "A": "Le T de Student pour échantillons indépendants",
                    "B": "Le T de Student pour échantillons appariés",
                    "C": "Le test du signe",
                    "D": "Le test de Mann Withney pour petits échantillons",
                    "E": "Le d de Cohen",
                    "F": "Le test de Mann Withney pour grands échantillons"
                },
                "answer": "C",
                "explanation": "La VI est intra-sujets (échantillons appariés) et la VD est ordinale : il faut donc un test non paramétrique pour échantillons appariés (le test du signe ou le test de Wilcoxon). Parmi les propositions, seul le test du signe (C) est un test non paramétrique pour échantillons appariés (le t de Student est paramétrique et Mann-Whitney est pour échantillons indépendants).",
                "option_explanations": {
                    "A": "Faux : les échantillons sont appariés et la VD est ordinale.",
                    "B": "Faux : la VD étant ordinale, on ne peut pas utiliser le t de Student (test paramétrique basé sur les moyennes).",
                    "C": "Exact : pour deux mesures appariées (avant/après) sur une variable ordinale, on utilise un test non paramétrique pour échantillons appariés — ici le test du signe (basé sur le décompte des différences positives et négatives).",
                    "D": "Faux : le test de Mann-Whitney s'applique uniquement à des échantillons indépendants (inter-sujets).",
                    "E": "Faux : le d de Cohen est un indice de taille d'effet associé au t de Student.",
                    "F": "Faux : le test de Mann-Whitney s'applique à des échantillons indépendants."
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 2 (2.1) Nature de l'hypothèse : unilatérale vs bilatérale",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "L'hypothèse formulée par le chercheur correspond à une hypothèse :",
                "options": {
                    "A": "Bidimensionnelle",
                    "B": "Bilatérale",
                    "C": "Unidimensionnelle",
                    "D": "Unilatérale",
                    "E": "Trilatérale"
                },
                "answer": "B",
                "explanation": "Le verbe « modifieront » indique un changement d'attitude sans préciser si l'attitude deviendra plus favorable ou plus défavorable après les vœux : l'hypothèse est donc bilatérale.",
                "option_explanations": {
                    "A": "Faux : on parle d'hypothèse bilatérale et non bidimensionnelle.",
                    "B": "Exact : « modifieront l'attitude » ne spécifie pas le sens de la variation (amélioration ou détérioration), il s'agit d'une hypothèse bilatérale.",
                    "C": "Faux : terme inapproprié.",
                    "D": "Faux : une hypothèse unilatérale aurait précisé « amélioreront » ou « dégraderont » l'attitude.",
                    "E": "Faux : terme inexistant."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "question": "L'hypothèse formulée par le chercheur correspond à :",
                "options": {
                    "A": "L'hypothèse nulle H0",
                    "B": "L'hypothèse alternative H0",
                    "C": "L'hypothèse nulle H1",
                    "D": "L'hypothèse alternative H1"
                },
                "answer": "D",
                "explanation": "L'hypothèse du chercheur qui postule l'existence d'un effet de la VI sur la VD (« modifieront l'attitude ») correspond par définition à l'hypothèse alternative, notée H1 (tandis que l'hypothèse nulle, qui postule l'absence d'effet, est notée H0).",
                "option_explanations": {
                    "A": "Faux : l'hypothèse nulle H0 postule au contraire l'absence d'effet (aucune modification).",
                    "B": "Faux : l'hypothèse alternative est notée H1 (ou Ha), jamais H0.",
                    "C": "Faux : l'hypothèse nulle est notée H0, et l'hypothèse du chercheur est l'hypothèse alternative.",
                    "D": "Exact : la traduction statistique de l'hypothèse du chercheur postulant un effet s'appelle l'hypothèse alternative et se note H1."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 2 (2.3) Règle de décision statistique (rejet vs non-rejet de H0, p-value)",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div class="text-slate-700 font-medium">Voici les résultats obtenus :</div>
                  <div class="p-3 border border-slate-400 rounded-md bg-white max-w-md space-y-4">
                    <div>
                      <div class="font-bold text-center text-slate-900 mb-1.5">Fréquences</div>
                      <table class="w-full text-left border-collapse font-sans border border-slate-800">
                        <thead>
                          <tr class="border-b border-slate-800 text-slate-900 font-semibold">
                            <th class="py-1 px-2" colspan="2"></th>
                            <th class="py-1 px-3 text-center border-l border-slate-800 w-16">N</th>
                          </tr>
                        </thead>
                        <tbody class="text-slate-900">
                          <tr>
                            <td class="py-1 px-2 align-top font-medium">après - avant</td>
                            <td class="py-1 px-2">Différences négatives<sup>a</sup></td>
                            <td class="py-1 px-3 text-right border-l border-slate-800">1</td>
                          </tr>
                          <tr>
                            <td class="py-1 px-2"></td>
                            <td class="py-1 px-2">Différences positives<sup>b</sup></td>
                            <td class="py-1 px-3 text-right border-l border-slate-800">5</td>
                          </tr>
                          <tr>
                            <td class="py-1 px-2"></td>
                            <td class="py-1 px-2">Ex aequo<sup>c</sup></td>
                            <td class="py-1 px-3 text-right border-l border-slate-800">10</td>
                          </tr>
                          <tr class="border-b border-slate-800">
                            <td class="py-1 px-2"></td>
                            <td class="py-1 px-2">Total</td>
                            <td class="py-1 px-3 text-right border-l border-slate-800">16</td>
                          </tr>
                        </tbody>
                      </table>
                      <div class="text-[11px] text-slate-800 mt-1.5 pl-3 space-y-0.5">
                        <div>a. après &lt; avant</div>
                        <div>b. après &gt; avant</div>
                        <div>c. après = avant</div>
                      </div>
                    </div>
                    <div>
                      <div class="font-bold text-center text-slate-900 mb-1.5 w-72">Test<sup>a</sup></div>
                      <table class="w-72 text-left border-collapse font-sans border border-slate-800">
                        <thead>
                          <tr class="border-b border-slate-800 text-slate-900 font-semibold">
                            <th class="py-1 px-2"></th>
                            <th class="py-1 px-3 text-center border-l border-slate-800">après - avant</th>
                          </tr>
                        </thead>
                        <tbody class="text-slate-900">
                          <tr>
                            <td class="py-1.5 px-2 leading-tight">Signification exacte<br>(bilatérale)</td>
                            <td class="py-1.5 px-3 text-right align-top border-l border-slate-800">,219<sup>b</sup></td>
                          </tr>
                        </tbody>
                      </table>
                    </div>
                  </div>
                </div>
                """,
                "question": "Au regard des résultats, on peut conclure que :",
                "options": {
                    "A": "On accepte H0",
                    "B": "On peut rejeter H0",
                    "C": "On accepte H1",
                    "D": "On ne peut pas rejeter H0"
                },
                "answer": "D",
                "explanation": "La signification exacte (valeur p) est égale à .219. Comme p = .219 ≥ .05, le résultat n'est pas statistiquement significatif : on ne peut pas rejeter H0 (et rappel : on ne dit jamais « on accepte H0 »).",
                "option_explanations": {
                    "A": "Faux : règle d'or du cours ! On ne peut jamais dire « On accepte H0 », on doit dire « On ne peut pas rejeter H0 ».",
                    "B": "Faux : pour rejeter H0, il faudrait que p < .05, or ici p = .219 > .05.",
                    "C": "Faux : H1 n'est acceptée que si l'on rejette H0 (p < .05).",
                    "D": "Exact : p = .219 étant supérieur au seuil α = .05, on ne peut pas rejeter H0."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 2 (2.3) Interprétation concrète de la décision statistique",
                "context_title": "Exercice 1 : Vœux télévisés de François Hollande",
                "context": "Un chercheur s'intéresse à l'impact des vœux télévisés de fin d'année sur l'attitude des français à l'égard du président. Il fait l'hypothèse que les vœux télévisés modifieront l'attitude des français. Pour cela, il pose la question suivante à un échantillon de 50 personnes le 26 décembre :\n« Je trouve que François Hollande est un bon président : Pas du tout d'accord / plutôt pas d'accord / Plutôt d'accord / Tout à fait d'accord »\nPuis, il recontacte le même groupe de français le 2 janvier pour leur faire répondre une nouvelle fois à la question. Il ne retient dans son effectif que les personnes qui ont regardé les vœux du président le 31 décembre. Au final, entre les personnes qui n'ont pas regardé les vœux et celles qui n'ont pas répondu à ses sollicitations la deuxième fois, il peut compter sur un effectif de huit hommes et huit femmes pour effectuer ses analyses.",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div class="text-slate-700 font-medium">Voici les résultats obtenus :</div>
                  <div class="p-3 border border-slate-400 rounded-md bg-white max-w-md space-y-4">
                    <div>
                      <div class="font-bold text-center text-slate-900 mb-1.5">Fréquences</div>
                      <table class="w-full text-left border-collapse font-sans border border-slate-800">
                        <thead>
                          <tr class="border-b border-slate-800 text-slate-900 font-semibold">
                            <th class="py-1 px-2" colspan="2"></th>
                            <th class="py-1 px-3 text-center border-l border-slate-800 w-16">N</th>
                          </tr>
                        </thead>
                        <tbody class="text-slate-900">
                          <tr>
                            <td class="py-1 px-2 align-top font-medium">après - avant</td>
                            <td class="py-1 px-2">Différences négatives<sup>a</sup></td>
                            <td class="py-1 px-3 text-right border-l border-slate-800">1</td>
                          </tr>
                          <tr>
                            <td class="py-1 px-2"></td>
                            <td class="py-1 px-2">Différences positives<sup>b</sup></td>
                            <td class="py-1 px-3 text-right border-l border-slate-800">5</td>
                          </tr>
                          <tr>
                            <td class="py-1 px-2"></td>
                            <td class="py-1 px-2">Ex aequo<sup>c</sup></td>
                            <td class="py-1 px-3 text-right border-l border-slate-800">10</td>
                          </tr>
                          <tr class="border-b border-slate-800">
                            <td class="py-1 px-2"></td>
                            <td class="py-1 px-2">Total</td>
                            <td class="py-1 px-3 text-right border-l border-slate-800">16</td>
                          </tr>
                        </tbody>
                      </table>
                      <div class="text-[11px] text-slate-800 mt-1.5 pl-3 space-y-0.5">
                        <div>a. après &lt; avant</div>
                        <div>b. après &gt; avant</div>
                        <div>c. après = avant</div>
                      </div>
                    </div>
                    <div>
                      <div class="font-bold text-center text-slate-900 mb-1.5 w-72">Test<sup>a</sup></div>
                      <table class="w-72 text-left border-collapse font-sans border border-slate-800">
                        <thead>
                          <tr class="border-b border-slate-800 text-slate-900 font-semibold">
                            <th class="py-1 px-2"></th>
                            <th class="py-1 px-3 text-center border-l border-slate-800">après - avant</th>
                          </tr>
                        </thead>
                        <tbody class="text-slate-900">
                          <tr>
                            <td class="py-1.5 px-2 leading-tight">Signification exacte<br>(bilatérale)</td>
                            <td class="py-1.5 px-3 text-right align-top border-l border-slate-800">,219<sup>b</sup></td>
                          </tr>
                        </tbody>
                      </table>
                    </div>
                  </div>
                </div>
                """,
                "question": "On peut donc en conclure que :",
                "options": {
                    "A": "L'hypothèse du chercheur est validée",
                    "B": "L'hypothèse du chercheur n'est pas validée"
                },
                "answer": "B",
                "explanation": "Puisque l'on ne peut pas rejeter H0 (p = .219 > .05), la différence observée n'est pas statistiquement significative : l'hypothèse du chercheur (H1) n'est donc pas validée.",
                "option_explanations": {
                    "A": "Faux : l'hypothèse du chercheur n'est validée que lorsque l'on rejette H0 (p < .05).",
                    "B": "Exact : en l'absence de rejet de H0 (p = .219 > .05), l'hypothèse du chercheur n'est pas validée."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 2 : Sympathisants de gauche vs de droite",
                "context": "Le chercheur voudrait à présent mesurer la satisfaction envers les réformes menées par le président selon que l'on est sympathisant de gauche (groupe 1) ou de droite (groupe 2). Il interroge donc un groupe de 6 participants (3 hommes et 3 femmes) plutôt de gauche âgés en moyenne de 25 ans et un groupe de 5 participants (3 hommes et 2 femmes) plutôt de droite et du même âge. Le chercheur fait l'hypothèse que le niveau de satisfaction des sympathisants de gauche sera plus élevé que celui des sympathisants de droite.\nPour rendre compte de la satisfaction, la question posée est la suivante : « Je trouve que l'action du président a été plutôt bénéfique pour la France : 1 (Pas du tout Bénéfique) — 2 (Plutôt pas bénéfique) — 3 (Plutôt bénéfique) — 4 (Tout à fait bénéfique) ».",
                "question": "La VI de l'expérience est :",
                "options": {
                    "A": "Le sexe des participants",
                    "B": "L'appartenance politique (gauche / droite)",
                    "C": "La satisfaction",
                    "D": "L'âge des participants",
                    "E": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Le chercheur compare deux groupes définis par leur orientation politique (sympathisants de gauche vs sympathisants de droite) pour voir son effet sur la satisfaction : l'appartenance politique (gauche / droite) est donc la variable indépendante (VI).",
                "option_explanations": {
                    "A": "Faux : le sexe est une variable contrôlée.",
                    "B": "Exact : l'appartenance politique (2 modalités : gauche vs droite) est le facteur explicatif étudié, soit la VI.",
                    "C": "Faux : la satisfaction est la variable dépendante (VD) mesurée.",
                    "D": "Faux : l'âge (25 ans en moyenne dans les deux groupes) est une variable contrôlée.",
                    "E": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 2 : Sympathisants de gauche vs de droite",
                "context": "Le chercheur voudrait à présent mesurer la satisfaction envers les réformes menées par le président selon que l'on est sympathisant de gauche (groupe 1) ou de droite (groupe 2). Il interroge donc un groupe de 6 participants (3 hommes et 3 femmes) plutôt de gauche âgés en moyenne de 25 ans et un groupe de 5 participants (3 hommes et 2 femmes) plutôt de droite et du même âge. Le chercheur fait l'hypothèse que le niveau de satisfaction des sympathisants de gauche sera plus élevé que celui des sympathisants de droite.\nPour rendre compte de la satisfaction, la question posée est la suivante : « Je trouve que l'action du président a été plutôt bénéfique pour la France : 1 (Pas du tout Bénéfique) — 2 (Plutôt pas bénéfique) — 3 (Plutôt bénéfique) — 4 (Tout à fait bénéfique) ».",
                "question": "La VD de l'expérience est :",
                "options": {
                    "A": "Le sexe des participants",
                    "B": "L'appartenance politique (gauche / droite)",
                    "C": "La satisfaction",
                    "D": "L'âge des participants",
                    "E": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Le niveau de satisfaction envers les réformes menées par le président (mesuré sur une échelle ordinale de 1 à 4) est la réponse évaluée chez les participants : c'est la variable dépendante (VD).",
                "option_explanations": {
                    "A": "Faux : variable contrôlée.",
                    "B": "Faux : c'est la variable indépendante (VI).",
                    "C": "Exact : la satisfaction envers l'action du président est la variable mesurée (VD).",
                    "D": "Faux : variable contrôlée.",
                    "E": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique approprié",
                "context_title": "Exercice 2 : Sympathisants de gauche vs de droite",
                "context": "Le chercheur voudrait à présent mesurer la satisfaction envers les réformes menées par le président selon que l'on est sympathisant de gauche (groupe 1) ou de droite (groupe 2). Il interroge donc un groupe de 6 participants (3 hommes et 3 femmes) plutôt de gauche âgés en moyenne de 25 ans et un groupe de 5 participants (3 hommes et 2 femmes) plutôt de droite et du même âge. Le chercheur fait l'hypothèse que le niveau de satisfaction des sympathisants de gauche sera plus élevé que celui des sympathisants de droite.\nPour rendre compte de la satisfaction, la question posée est la suivante : « Je trouve que l'action du président a été plutôt bénéfique pour la France : 1 (Pas du tout Bénéfique) — 2 (Plutôt pas bénéfique) — 3 (Plutôt bénéfique) — 4 (Tout à fait bénéfique) ».",
                "question": "Le test adapté pour vérifier l'hypothèse est :",
                "options": {
                    "A": "Le T de Student pour échantillons indépendants",
                    "B": "Le T de Student pour échantillons appariés",
                    "C": "Le test du signe",
                    "D": "Le test de Mann Withney pour petits échantillons",
                    "E": "Le d de Cohen",
                    "F": "Le test de Mann Withney pour grands échantillons"
                },
                "answer": "D",
                "explanation": "La VI est dichotomique en inter-sujets (deux groupes indépendants : gauche vs droite), la VD est ordinale, et les effectifs sont petits (n1 = 6 et n2 = 5, tous deux ≤ 20) : le test adapté est donc le test U de Mann-Whitney pour petits échantillons.",
                "option_explanations": {
                    "A": "Faux : la VD est ordinale (échelle de 1 à 4) et les effectifs sont très faibles (6 et 5), on ne fait donc pas de t de Student.",
                    "B": "Faux : les deux groupes sont indépendants et la VD est ordinale.",
                    "C": "Faux : le test du signe s'applique à des échantillons appariés (intra-sujets).",
                    "D": "Exact : VI inter-sujets à 2 modalités + VD ordinale + effectifs n1 = 6 et n2 = 5 (≤ 20) = test de Mann-Whitney pour petits échantillons.",
                    "E": "Faux : indice de taille d'effet du t de Student.",
                    "F": "Faux : l'approximation normale pour grands échantillons du Mann-Whitney ne s'applique que lorsque n2 > 20 (comme précisé dans le formulaire p. 7 du sujet)."
                }
            },
            {
                "q_num": 15,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 2 : Sympathisants de gauche vs de droite",
                "context": "Le chercheur voudrait à présent mesurer la satisfaction envers les réformes menées par le président selon que l'on est sympathisant de gauche (groupe 1) ou de droite (groupe 2). Il interroge donc un groupe de 6 participants (3 hommes et 3 femmes) plutôt de gauche âgés en moyenne de 25 ans et un groupe de 5 participants (3 hommes et 2 femmes) plutôt de droite et du même âge. Le chercheur fait l'hypothèse que le niveau de satisfaction des sympathisants de gauche sera plus élevé que celui des sympathisants de droite.\nPour rendre compte de la satisfaction, la question posée est la suivante : « Je trouve que l'action du président a été plutôt bénéfique pour la France : 1 (Pas du tout Bénéfique) — 2 (Plutôt pas bénéfique) — 3 (Plutôt bénéfique) — 4 (Tout à fait bénéfique) ».",
                "question": "Parmi ces énoncés, identifiez l'hypothèse alternative :",
                "options": {
                    "A": "Les distributions des scores de satisfaction envers le président pour le groupe de gauche et le groupe de droite sont identiques",
                    "B": "p(xi < yi) = p(xi > yi), au plan de l'ensemble parent de mesures",
                    "C": "La distribution de la satisfaction sous la modalité « de gauche » est stochastiquement différente que celle de la modalité « de droite »",
                    "D": "p(xi < yi) ≠ p(xi > yi), au plan de l'ensemble parent de mesures",
                    "E": "µ1 = µ2 au plan des ensembles parents de mesure",
                    "F": "µ1 < µ2 au plan des ensembles parents de mesure",
                    "G": "Aucune de ces réponses"
                },
                "answer": "G",
                "explanation": "Analysons chaque proposition :\n- A et B sont des formulations de l'hypothèse nulle H0.\n- C et D sont des formulations d'une hypothèse alternative BILATÉRALE (« stochastiquement différente », « ≠ »), or l'hypothèse du chercheur est UNILATÉRALE (« sera plus élevé que » → « stochastiquement supérieure » ou p(xi > yi) > p(xi < yi)).\n- E et F utilisent les moyennes µ1 et µ2 (réservées au t de Student, et en plus F inverse le sens).\nAucune proposition ne formule l'hypothèse alternative unilatérale non paramétrique : la bonne réponse est donc G (« Aucune de ces réponses »).",
                "option_explanations": {
                    "A": "Faux : c'est l'hypothèse nulle H0.",
                    "B": "Faux : l'égalité des probabilités de dominance stochastique correspond à H0.",
                    "C": "Faux : « stochastiquement différente » est une formulation bilatérale, alors que l'hypothèse du chercheur (« plus élevé que ») est unilatérale (« stochastiquement supérieure »).",
                    "D": "Faux : le signe « ≠ » traduit une hypothèse bilatérale et non unilatérale.",
                    "E": "Faux : µ1 = µ2 est l'hypothèse nulle paramétrique.",
                    "F": "Faux : utilise les moyennes µ (paramétrique) au lieu des rangs/distributions pour Mann-Whitney.",
                    "G": "Exact : aucune des propositions ne formule l'hypothèse alternative unilatérale du test de Mann-Whitney (qui postulerait que la distribution ou le rang moyen des sympathisants de gauche est stochastiquement/significativement supérieur à celui des sympathisants de droite)."
                }
            },
            {
                "q_num": 16,
                "theme": "Ch. 4 (4.1) Calcul du t de Student et du U de Mann-Whitney pour échantillons indépendants",
                "context_title": "Exercice 2 : Sympathisants de gauche vs de droite",
                "context": "Le chercheur voudrait à présent mesurer la satisfaction envers les réformes menées par le président selon que l'on est sympathisant de gauche (groupe 1) ou de droite (groupe 2). Il interroge donc un groupe de 6 participants (3 hommes et 3 femmes) plutôt de gauche âgés en moyenne de 25 ans et un groupe de 5 participants (3 hommes et 2 femmes) plutôt de droite et du même âge. Le chercheur fait l'hypothèse que le niveau de satisfaction des sympathisants de gauche sera plus élevé que celui des sympathisants de droite.\nPour rendre compte de la satisfaction, la question posée est la suivante : « Je trouve que l'action du président a été plutôt bénéfique pour la France : 1 (Pas du tout Bénéfique) — 2 (Plutôt pas bénéfique) — 3 (Plutôt bénéfique) — 4 (Tout à fait bénéfique) ».",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Voici les résultats obtenus :</div>
                  <table class="w-full max-w-xs text-left border-collapse font-sans border border-slate-400">
                    <thead>
                      <tr class="bg-slate-100 border-b border-slate-400 text-slate-900 font-bold">
                        <th class="py-1 px-3 border-r border-slate-400">sympathisant</th>
                        <th class="py-1 px-3 text-right">satisfaction</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900 font-mono divide-y divide-slate-300">
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">1,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">1,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">4,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">4,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "La valeur du test est égale à 1,5 :",
                "options": {
                    "A": "Vrai",
                    "B": "Faux"
                },
                "answer": "B",
                "explanation": "Calculons le U de Mann-Whitney pas-à-pas sur les N = 11 scores ordonnés par ordre croissant :\n- Valeur 1,00 (2 ex-aequo : G, G) → rangs 1 et 2 → rang moyen = (1+2)/2 = 1,5.\n- Valeur 2,00 (4 ex-aequo : G, G, G, D) → rangs 3, 4, 5, 6 → rang moyen = (3+4+5+6)/4 = 4,5.\n- Valeur 3,00 (3 ex-aequo : G, D, D) → rangs 7, 8, 9 → rang moyen = (7+8+9)/3 = 8.\n- Valeur 4,00 (2 ex-aequo : D, D) → rangs 10 et 11 → rang moyen = (10+11)/2 = 10,5.\nSomme des rangs de Gauche (n1 = 6) : S1 = 1,5 + 1,5 + 4,5 + 4,5 + 4,5 + 8 = 24,5.\nSomme des rangs de Droite (n2 = 5) : S2 = 4,5 + 8 + 8 + 10,5 + 10,5 = 41,5.\nApplication de la formule : U1 = n1×n2 + n1(n1+1)/2 - S1 = 6×5 + 6×7/2 - 24,5 = 30 + 21 - 24,5 = 26,5.\nEt U2 = n1×n2 - U1 = 30 - 26,5 = 3,5 (ou U2 = 30 + 5×6/2 - 41,5 = 45 - 41,5 = 3,5).\nOn retient le plus petit des deux U : U = min(26,5 ; 3,5) = 3,5 (et non 1,5 !). L'affirmation est donc Fausse.",
                "option_explanations": {
                    "A": "Faux : le calcul exact des rangs donne S1 = 24,5 et S2 = 41,5, d'où U = min(26,5 ; 3,5) = 3,5 et non 1,5.",
                    "B": "Exact : la valeur réelle du U de Mann-Whitney est égale à 3,5 (et non 1,5), l'affirmation est donc Fausse."
                }
            },
            {
                "q_num": 17,
                "theme": "Ch. 4 (4.1) Calcul du t de Student et du U de Mann-Whitney pour échantillons indépendants",
                "context_title": "Exercice 2 : Sympathisants de gauche vs de droite",
                "context": "Le chercheur voudrait à présent mesurer la satisfaction envers les réformes menées par le président selon que l'on est sympathisant de gauche (groupe 1) ou de droite (groupe 2). Il interroge donc un groupe de 6 participants (3 hommes et 3 femmes) plutôt de gauche âgés en moyenne de 25 ans et un groupe de 5 participants (3 hommes et 2 femmes) plutôt de droite et du même âge. Le chercheur fait l'hypothèse que le niveau de satisfaction des sympathisants de gauche sera plus élevé que celui des sympathisants de droite.\nPour rendre compte de la satisfaction, la question posée est la suivante : « Je trouve que l'action du président a été plutôt bénéfique pour la France : 1 (Pas du tout Bénéfique) — 2 (Plutôt pas bénéfique) — 3 (Plutôt bénéfique) — 4 (Tout à fait bénéfique) ».",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Voici les résultats obtenus :</div>
                  <table class="w-full max-w-xs text-left border-collapse font-sans border border-slate-400">
                    <thead>
                      <tr class="bg-slate-100 border-b border-slate-400 text-slate-900 font-bold">
                        <th class="py-1 px-3 border-r border-slate-400">sympathisant</th>
                        <th class="py-1 px-3 text-right">satisfaction</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900 font-mono divide-y divide-slate-300">
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">1,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">1,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">4,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">4,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "La valeur de la table est égale à :",
                "options": {
                    "A": "1",
                    "B": "2",
                    "C": "3",
                    "D": "4",
                    "E": "5",
                    "F": "6",
                    "G": "7",
                    "H": "8"
                },
                "answer": "E",
                "explanation": "En lisant la table des valeurs critiques de Mann-Whitney pour α = 0,05 en test unilatéral (page 6 du sujet), à l'intersection de la colonne n1 = 6 et de la ligne n2 = 5 (ou inversement n1 = 5, n2 = 6), on lit la valeur critique U_table = 5.",
                "option_explanations": {
                    "A": "Faux : 1 correspond à (n1=5, n2=3) ou (n1=4, n2=4).",
                    "B": "Faux : 2 correspond à (n1=5, n2=4) ou (n1=6, n2=3).",
                    "C": "Faux : 3 correspond à (n1=6, n2=4).",
                    "D": "Faux : 4 correspond à (n1=5, n2=5).",
                    "E": "Exact : à l'intersection de n1 = 6 et n2 = 5 dans la table unilatérale de Mann-Whitney à α = .05, la valeur critique est U = 5.",
                    "F": "Faux : 6 correspond à (n1=7, n2=5).",
                    "G": "Faux : 7 correspond à (n1=6, n2=6).",
                    "H": "Faux : 8 correspond à (n1=8, n2=5)."
                }
            },
            {
                "q_num": 18,
                "theme": "Ch. 2 (2.3) Règle de décision statistique (rejet vs non-rejet de H0, p-value)",
                "context_title": "Exercice 2 : Sympathisants de gauche vs de droite",
                "context": "Le chercheur voudrait à présent mesurer la satisfaction envers les réformes menées par le président selon que l'on est sympathisant de gauche (groupe 1) ou de droite (groupe 2). Il interroge donc un groupe de 6 participants (3 hommes et 3 femmes) plutôt de gauche âgés en moyenne de 25 ans et un groupe de 5 participants (3 hommes et 2 femmes) plutôt de droite et du même âge. Le chercheur fait l'hypothèse que le niveau de satisfaction des sympathisants de gauche sera plus élevé que celui des sympathisants de droite.\nPour rendre compte de la satisfaction, la question posée est la suivante : « Je trouve que l'action du président a été plutôt bénéfique pour la France : 1 (Pas du tout Bénéfique) — 2 (Plutôt pas bénéfique) — 3 (Plutôt bénéfique) — 4 (Tout à fait bénéfique) ».\n(Rappel : pour n₁ = 6 et n₂ = 5 à α = .05 en unilatéral, la valeur critique de la table de Mann-Whitney est U_table = 5).",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Voici les résultats obtenus :</div>
                  <table class="w-full max-w-xs text-left border-collapse font-sans border border-slate-400">
                    <thead>
                      <tr class="bg-slate-100 border-b border-slate-400 text-slate-900 font-bold">
                        <th class="py-1 px-3 border-r border-slate-400">sympathisant</th>
                        <th class="py-1 px-3 text-right">satisfaction</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900 font-mono divide-y divide-slate-300">
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">1,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">1,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de gauche</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">4,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">3,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">4,00</td></tr>
                      <tr><td class="py-0.5 px-3 font-sans border-r border-slate-300">de droite</td><td class="py-0.5 px-3 text-right">2,00</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Imaginons que la valeur du test soit bien égale à 1,5, alors, au regard de ce résultat, on peut en conclure que :",
                "options": {
                    "A": "On accepte H0",
                    "B": "On ne peut pas rejeter H0",
                    "C": "On accepte H1",
                    "D": "On ne peut pas rejeter H1",
                    "E": "Aucune de ces propositions"
                },
                "answer": "C",
                "explanation": "Dans la logique d'application de la règle de décision mécanique enseignée en TD sur la comparaison entre U_calculé et U_table : pour le test de Mann-Whitney, dès lors que U_calculé (1,5) ≤ U_table (5), on rejette H0 et par conséquent « on accepte H1 » (proposition C, puisque « On rejette H0 » ne figurait pas parmi les choix proposés).",
                "option_explanations": {
                    "A": "Faux : on ne dit jamais « On accepte H0 », et ici U_calculé (1,5) < U_table (5).",
                    "B": "Faux : pour Mann-Whitney, lorsque U_calculé (1,5) est inférieur à la valeur critique U_table (5), le test est significatif (p < .05) et on rejette H0.",
                    "C": "Exact : comme U_calculé (1,5) ≤ U_table (5), la règle de décision du test U conduit à rejeter H0 et donc implicitement à accepter H1 (seule proposition correspondant au rejet de H0 dans la liste).",
                    "D": "Faux : formulation statistiquement incorrecte (les décisions portent sur le rejet de H0 ou l'acceptation de H1).",
                    "E": "Faux : la proposition C traduit le rejet de H0 (U_calculé < U_table)."
                }
            }
        ]
    }
]
