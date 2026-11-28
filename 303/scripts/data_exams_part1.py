# -*- coding: utf-8 -*-
"""
UE 303 - Statistiques en Psychologie
Exams Data Part 1:
1. 2024-2025 – Session 1 (14 QCM)
2. 2024-2025 – Examen Blanc (14 QCM)
3. 2023-2024 – Session 1 (17 QCM)
"""

EXAMS_PART1 = [
    # =========================================================================
    # 1. 2024-2025 – Session 1
    # =========================================================================
    {
        "document": "2024-2025 – Session 1",
        "source": "303 Annale - 2024_2025 - session 1 - corrigé.pdf",
        "c_type": "official",
        "c_src": "Corrigé officiel",
        "c_detail": "303 Annale - 2024_2025 - session 1 - corrigé.pdf (S. Perrissol)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.",
                "question": "La variable genre des participants avec pour modalités masculin et féminin constitue :",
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
                "explanation": "Le genre des participants (14 hommes et 14 femmes) ne fait l'objet d'aucune hypothèse de recherche : il a été équilibré par le chercheur pour neutraliser son effet éventuel. Il s'agit donc d'une variable contrôlée (et non d'une VI ou d'une VD), d'où « Aucune de ces réponses ».",
                "option_explanations": {
                    "A": "Faux : d'une part le genre est une variable contrôlée ici, et d'autre part « repérée » équivaut à « invoquée » et non « provoquée ».",
                    "B": "Faux : le chercheur ne teste aucune hypothèse sur l'effet du genre ; c'est une variable contrôlée maintenue équilibrée (14H / 14F) et non une variable indépendante.",
                    "C": "Faux : le genre n'est ni manipulé expérimentalement ni la variable indépendante de l'étude.",
                    "D": "Faux : « manipulée » et « invoquée » sont deux termes contradictoires.",
                    "E": "Faux : « manipulée » et « repérée » sont antonymes.",
                    "F": "Faux : la variable dépendante mesurée est le score sur l'échelle de représentation du réchauffement climatique.",
                    "G": "Exact : le genre est ici une variable contrôlée (maintenue constante avec 14 hommes et 14 femmes). Comme « variable contrôlée » ne figure pas parmi les propositions, la bonne réponse est « Aucune de ces réponses »."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.3) Échelles de mesure de la variable dépendante (nominale, ordinale, d'intervalles)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.",
                "question": "Dans cette étude, le score obtenu à partir de l'échelle de représentation du réchauffement climatique (ligne continue de 10 cm allant de « est une invention » à « est une réalité ») est une variable :",
                "options": {
                    "A": "Dépendante nominale",
                    "B": "Dépendante ordinale",
                    "C": "Dépendante d'intervalles",
                    "D": "Indépendante d'intervalles",
                    "E": "Indépendante ordinale",
                    "F": "Contrôlée d'intervalles",
                    "G": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Le score mesuré en centimètres (de 0 à 10 cm) sur une échelle visuelle analogique continue est l'effet mesuré par le chercheur : c'est une variable dépendante (VD) mesurée sur une échelle d'intervalles (numérique continue où les écarts ont un sens mathématique).",
                "option_explanations": {
                    "A": "Faux : c'est bien la variable dépendante, mais une mesure continue sur 10 cm n'est pas nominale.",
                    "B": "Faux : l'échelle étant un segment continu de 10 cm (échelle visuelle analogique), la mesure est numérique d'intervalles (et non de simples modalités ordonnées, même si le barème de secours tolérait une lecture ordinale avec cohérence sur la suite).",
                    "C": "Exact : il s'agit du comportement/représentation mesuré (variable dépendante) sur une échelle métrique continue de 10 cm, soit une variable d'intervalles.",
                    "D": "Faux : il s'agit de la variable mesurée (VD) et non de la cause étudiée (VI).",
                    "E": "Faux : ce n'est ni une variable indépendante ni une échelle ordinale.",
                    "F": "Faux : c'est la variable d'intérêt mesurée (VD), pas une variable contrôlée.",
                    "G": "Faux : la proposition « Dépendante d'intervalles » est parfaitement exacte."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 1 (1.4) Plans expérimentaux : échantillons indépendants (inter-sujets) vs appariés (intra-sujets)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.",
                "question": "La variable indépendante renvoie à :",
                "options": {
                    "A": "Des groupes indépendants = variable intrasujets",
                    "B": "Des groupes indépendants = variable intersujets",
                    "C": "Des groupes appariés = variable intrasujets",
                    "D": "Des groupes appariés = variable intersujets",
                    "E": "Des groupes appariés = des groupes indépendants",
                    "F": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Les mêmes 28 habitants de Valence passent les deux conditions (avant et après les inondations). Chaque participant fournit donc deux mesures : il s'agit d'échantillons (ou groupes) appariés, ce qui est synonyme de variable intra-sujets (ou à mesures répétées).",
                "option_explanations": {
                    "A": "Faux : « groupes indépendants » correspond à une variable inter-sujets et non intra-sujets.",
                    "B": "Faux : l'équivalence terminologique est juste, mais dans cette étude ce sont les mêmes 28 habitants interrogés deux fois (donc groupes appariés).",
                    "C": "Exact : interroger les mêmes participants avant et après l'événement correspond à des échantillons/groupes appariés, c'est-à-dire une variable indépendante intra-sujets.",
                    "D": "Faux : des groupes appariés renvoient toujours à un plan intra-sujets, jamais inter-sujets.",
                    "E": "Faux : groupes appariés et groupes indépendants sont deux plans expérimentaux opposés.",
                    "F": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 2 (2.1) Nature de l'hypothèse : unilatérale vs bilatérale",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.",
                "question": "L'hypothèse posée par le chercheur est :",
                "options": {
                    "A": "Latérale",
                    "B": "Trilatérale",
                    "C": "Unilatérale",
                    "D": "Universelle",
                    "E": "Bilatérale",
                    "F": "Bisérielle",
                    "G": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "En utilisant le terme « davantage », le chercheur prédit le sens précis de la différence (le score après les inondations sera supérieur au score avant). Lorsqu'une direction est spécifiée (< ou >), l'hypothèse est unilatérale.",
                "option_explanations": {
                    "A": "Faux : ce terme n'existe pas pour qualifier une hypothèse statistique.",
                    "B": "Faux : distracteur inventé.",
                    "C": "Exact : le chercheur spécifie le sens de l'effet attendu (« davantage... qu'avant »), ce qui définit une hypothèse unilatérale.",
                    "D": "Faux : distracteur phonétique.",
                    "E": "Faux : une hypothèse bilatérale postulerait simplement une différence ou un changement sans préciser si le score augmente ou diminue.",
                    "F": "Faux : « bisérielle » renvoie au coefficient de corrélation de rangs bisériés (taille d'effet), pas à une hypothèse.",
                    "G": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 3 (3.4) Construction et lecture des graphiques (abscisse VI, ordonnée VD)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.",
                "question": "Le chercheur construit un diagramme en barres avec en abscisse « Moment de la mesure » (Avant les inondations / Après les inondations) et en ordonnée « Moyenne de représentation du réchauffement climatique » (barres à ~5.09 et ~5.90). Hormis le titre qui est manquant, on peut dire que :",
                "options": {
                    "A": "Le graphique n'est pas correct : le chercheur a inversé les données sur l'axe des abscisses et l'axe des ordonnées",
                    "B": "Le graphique n'est pas correct, le chercheur aurait dû prendre, au vu des caractéristiques de sa VD, la médiane comme référence et non la moyenne",
                    "C": "Le graphique n'est pas correct : il devrait être basé sur des écart-types et non sur des moyennes",
                    "D": "Le graphique n'est pas correct à cause de l'intitulé de l'axe des ordonnées",
                    "E": "Le graphique n'est pas correct à cause de l'intitulé de l'axe des abscisses",
                    "F": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Selon les règles du cours (section 5.1.5), un graphique doit toujours placer la VI en abscisse (ici « Moment de la mesure » : Avant / Après) et l'indicateur de tendance centrale de la VD en ordonnée (ici la moyenne car la VD est d'intervalles). Hormis le titre manquant, le graphique est donc tout à fait correct !",
                "option_explanations": {
                    "A": "Faux : la VI (moment de la mesure) est bien sur l'axe horizontal (abscisses) et la VD sur l'axe vertical (ordonnées).",
                    "B": "Faux : la VD étant mesurée sur une échelle d'intervalles (10 cm), l'utilisation de la moyenne est parfaitement légitime (cette réponse n'était acceptée que dans la grille secondaire pour ceux ayant codé la VD comme ordinale à la Q2).",
                    "C": "Faux : un graphique représente la tendance centrale (moyenne) et non l'écart-type seul.",
                    "D": "Faux : l'intitulé « Moyenne de représentation du réchauffement climatique » indique clairement l'indicateur et la VD.",
                    "E": "Faux : l'intitulé « Moment de la mesure » avec les modalités Avant/Après est exact.",
                    "F": "Exact : le graphique respecte toutes les conventions (VI en abscisse, moyenne de la VD en ordonnée) ; aucune critique proposée n'est fondée."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 3 (3.1) Conditions d'application des tests paramétriques",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.",
                "question": "Le chercheur a vérifié les modalités de sa VI (dichotomique intra-sujets) et les caractéristiques de sa VD (d'intervalles). Il lui reste à vérifier pour choisir le test adapté :",
                "options": {
                    "A": "La taille de l'effet",
                    "B": "L'homogénéité des variances",
                    "C": "La normalité des variances",
                    "D": "L'homogénéité des distributions",
                    "E": "La normalité des distributions",
                    "F": "Rien, il a déjà tout vérifié",
                    "G": "L'homogénéité des variances et la normalité des distributions"
                },
                "answer": "E",
                "explanation": "Pour un plan à échantillons appariés (intra-sujets) avec une VD d'intervalles, le test paramétrique candidat est le t de Student pour échantillons appariés. Contrairement au t pour échantillons indépendants, il ne nécessite PAS de vérifier l'homogénéité des variances (Levene), mais uniquement la normalité des distributions (Shapiro-Wilk).",
                "option_explanations": {
                    "A": "Faux : la taille de l'effet (d de Cohen ou rrb) se calcule après le test pour quantifier l'ampleur de l'effet, ce n'est pas une condition d'application.",
                    "B": "Faux : l'homogénéité des variances ne se vérifie que pour des échantillons indépendants (inter-sujets), jamais pour des échantillons appariés.",
                    "C": "Faux : l'expression « normalité des variances » n'a aucun sens statistique (on parle de normalité des distributions et d'homogénéité des variances).",
                    "D": "Faux : on vérifie la normalité des distributions, pas leur homogénéité.",
                    "E": "Exact : pour un t de Student à mesures répétées (échantillons appariés), seule la normalité des distributions (via le test de Shapiro-Wilk) reste à vérifier.",
                    "F": "Faux : avec une VD d'intervalles, on doit vérifier la normalité avant de choisir entre le t de Student apparié et le test de Wilcoxon.",
                    "G": "Faux : piège classique ! En intra-sujets (échantillons appariés), on ne vérifie jamais l'homogénéité des variances."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 3 (3.2) Interprétation du test de normalité de Shapiro-Wilk",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Descriptives (Test de normalité de Shapiro-Wilk)</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3 text-center">Avant les inondations</th>
                        <th class="py-1.5 pl-3 text-center">Après les inondations</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr>
                        <td class="py-1 pr-4 font-medium">W de Shapiro-Wilk</td>
                        <td class="py-1 px-3 text-center">0.961</td>
                        <td class="py-1 pl-3 text-center">0.962</td>
                      </tr>
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-4 font-medium">Valeur p de Shapiro-Wilk</td>
                        <td class="py-1.5 px-3 text-center">0.363</td>
                        <td class="py-1.5 pl-3 text-center">0.390</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard du tableau de données ci-dessus, on peut dire que :",
                "options": {
                    "A": "La distribution de la modalité « avant les inondations » ne suit pas la loi normale car p = 0.363 mais la distribution de la modalité « après les inondations » suit la loi normale car p = 0.390",
                    "B": "Les distributions des deux modalités ne suivent pas la loi normale car p = 0.363 (modalité « avant les inondations ») et p = 0.390 (modalité « après les inondations »)",
                    "C": "Les distributions des deux modalités ne suivent pas la loi normale car W = .961 (modalité « avant les inondations ») et W = .962 (modalité « après les inondations »)",
                    "D": "Les distributions des deux modalités suivent la loi normale car p = 0.363 (modalité « avant les inondations ») et p = 0.390 (modalité « après les inondations »)",
                    "E": "Les distributions des deux modalités suivent la loi normale car W = .961 (modalité « avant les inondations ») et W = .962 (modalité « après les inondations »)",
                    "F": "L'hypothèse du chercheur est validée car p = .363 et p = .390",
                    "G": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "La décision sur le test de Shapiro-Wilk se prend toujours à partir de la valeur de probabilité p (et non de la statistique W). Lorsque p ≥ .05, la condition de normalité est vérifiée. Ici, p = .363 > .05 et p = .390 > .05 : les deux distributions suivent donc la loi normale.",
                "option_explanations": {
                    "A": "Faux : les deux valeurs p (.363 et .390) sont toutes deux supérieures à .05, donc les deux distributions sont normales.",
                    "B": "Faux : c'est lorsque p < .05 que la distribution ne suit pas la loi normale. Ici p > .05 pour les deux modalités.",
                    "C": "Faux : non seulement les distributions sont normales, mais on justifie la décision par la valeur p et non par W.",
                    "D": "Exact : les deux valeurs p associées au test de Shapiro-Wilk (p = 0.363 et p = 0.390) étant supérieures au seuil .05, la normalité des distributions est vérifiée pour les deux modalités.",
                    "E": "Faux : la conclusion sur la normalité est juste, mais la justification par la statistique W au lieu de la p-value est rejetée aux examens de l'UE 303.",
                    "F": "Faux : le test de Shapiro-Wilk teste uniquement la condition de normalité, en aucun cas l'hypothèse de recherche du chercheur.",
                    "G": "Faux : la proposition D est exacte."
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique approprié",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.\n(Rappel : Shapiro-Wilk : Avant p = 0.363 ; Après p = 0.390).",
                "question": "Quel test est approprié pour répondre à l'hypothèse ?",
                "options": {
                    "A": "Le t de Student pour échantillons indépendants",
                    "B": "Le t de Welch pour échantillons indépendants",
                    "C": "Le U de Mann-Whitney pour échantillons indépendants",
                    "D": "Le t de Student à mesures répétées (= pour échantillons indépendants)",
                    "E": "Le t de Student à mesures répétées (= pour échantillons appariés)",
                    "F": "Le test de rang de Wilcoxon pour échantillons appariés",
                    "G": "Le test t pour échantillon unique"
                },
                "answer": "E",
                "explanation": "La VI est dichotomique intra-sujets (échantillons appariés / mesures répétées), la VD est d'intervalles et la normalité des distributions est respectée : toutes les conditions sont réunies pour appliquer le test paramétrique t de Student à mesures répétées (= pour échantillons appariés).",
                "option_explanations": {
                    "A": "Faux : les échantillons ne sont pas indépendants puisque les mêmes 28 habitants sont interrogés avant et après.",
                    "B": "Faux : le t de Welch s'applique à des échantillons indépendants lorsque les variances sont hétérogènes.",
                    "C": "Faux : le U de Mann-Whitney s'applique à des échantillons indépendants.",
                    "D": "Faux : piège de définition ! Des mesures répétées correspondent à des échantillons appariés et non indépendants.",
                    "E": "Exact : VI à 2 modalités en intra-sujets + VD d'intervalles + normalité vérifiée = t de Student à mesures répétées (pour échantillons appariés).",
                    "F": "Faux : le test de Wilcoxon pour échantillons appariés est non paramétrique ; on ne l'utilise que si la VD est ordinale ou si la normalité n'est pas respectée.",
                    "G": "Faux : le test t pour échantillon unique compare une seule moyenne à une norme fixe, alors qu'ici on compare deux mesures."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.\n(Rappel : VD d'intervalles et normalité vérifiée → t de Student pour échantillons appariés).",
                "question": "Si vous deviez formuler l'hypothèse nulle (H0) (2 points) :",
                "options": {
                    "A": "Soit µ1 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 = µ2",
                    "B": "Soit µ1 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 > µ2",
                    "C": "Soit µ1 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 ≠ µ2",
                    "D": "Soit µ1 le score de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 le score de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 = µ2",
                    "E": "Le rang moyen du score de représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) ne diffère pas significativement du rang moyen du score de représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue",
                    "F": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Pour un test t de Student, l'hypothèse nulle H0 porte obligatoirement sur l'égalité des moyennes (µ1 = µ2) au niveau des populations parentes. (Remarque : lors de l'examen officiel, « Aucune de ces réponses » avait aussi été acceptée en raison de l'expression « personnes qui ne l'ont pas vécue » au lieu de « avant qu'elles ne la vivent », mais la proposition A est la formulation canonique attendue dans la grille).",
                "option_explanations": {
                    "A": "Exact : µ1 et µ2 sont explicitement définies comme les moyennes dans les populations parentes, et l'hypothèse nulle postule toujours l'égalité H0 : µ1 = µ2.",
                    "B": "Faux : une inégalité stricte (µ1 > µ2) correspond à une hypothèse alternative unilatérale (H1) et jamais à l'hypothèse nulle (H0).",
                    "C": "Faux : une différence (µ1 ≠ µ2) correspond à une hypothèse alternative bilatérale (H1), jamais à H0.",
                    "D": "Faux : la lettre grecque µ désigne la moyenne de la population parente, et non « le score » individuel.",
                    "E": "Faux : la formulation en termes de « rang moyen » s'applique aux tests non paramétriques (Wilcoxon / Mann-Whitney), pas au t de Student.",
                    "F": "Faux : la proposition A fournit la structure formelle complète de H0 pour le t de Student."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 2 (2.3) Règle de décision statistique (rejet vs non-rejet de H0, p-value)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.\n(Rappel : Shapiro-Wilk : Avant p = 0.363, Après p = 0.390 → normalité vérifiée).",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Test t pour échantillons appariés</div>
                    <table class="w-full max-w-2xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-3"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3">test</th>
                          <th class="py-1.5 px-3 text-right">Statistique</th>
                          <th class="py-1.5 px-3 text-right">ddl</th>
                          <th class="py-1.5 px-3 text-right">p</th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 pl-3 text-right">Taille d'effet</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr>
                          <td class="py-1 pr-3 font-medium">Avant les inondations</td>
                          <td class="py-1 px-3 font-medium">Après les inondations</td>
                          <td class="py-1 px-3">t de Student</td>
                          <td class="py-1 px-3 text-right">-2.68</td>
                          <td class="py-1 px-3 text-right">27.0</td>
                          <td class="py-1 px-3 text-right">0.006</td>
                          <td class="py-1 px-3">d de Cohen</td>
                          <td class="py-1 pl-3 text-right">-0.506</td>
                        </tr>
                        <tr class="border-b-2 border-slate-800">
                          <td class="py-1.5 pr-3"></td>
                          <td class="py-1.5 px-3"></td>
                          <td class="py-1.5 px-3">W de Wilcoxon</td>
                          <td class="py-1.5 px-3 text-right">101</td>
                          <td class="py-1.5 px-3 text-right"></td>
                          <td class="py-1.5 px-3 text-right">0.029</td>
                          <td class="py-1.5 px-3">Corrélation entre rangs bisériés</td>
                          <td class="py-1.5 pl-3 text-right">-0.427</td>
                        </tr>
                      </tbody>
                    </table>
                  </div>
                </div>
                """,
                "question": "Au regard des résultats, je peux conclure que (2 points) :",
                "options": {
                    "A": "On ne rejette pas H0 avec une « probabilité de se tromper » inférieure à α car p = .006",
                    "B": "On accepte H0 avec une « probabilité de se tromper » inférieure à α car p = .006",
                    "C": "On rejette H0 avec une « probabilité de se tromper » inférieure à α car t = -2.68",
                    "D": "On rejette H0 avec une « probabilité de se tromper » inférieure à α car p = .006",
                    "E": "On rejette H0 avec une « probabilité de se tromper » inférieure à α car d = 0.506",
                    "F": "On rejette H0 avec une « probabilité de se tromper » supérieure à α car p = .006",
                    "G": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Sur la ligne du t de Student pour échantillons appariés, la valeur p = .006 est strictement inférieure au seuil α = .05. On rejette donc H0 avec une probabilité de se tromper (risque d'erreur de première espèce) inférieure à α, car p = .006.",
                "option_explanations": {
                    "A": "Faux : puisque p = .006 < .05, on rejette H0 (on ne conserve pas H0).",
                    "B": "Faux : non seulement on rejette H0 ici, mais en statistiques inférentielles on ne dit jamais « on accepte H0 ».",
                    "C": "Faux : dans une sortie Jamovi, c'est la valeur de probabilité p = .006 (< .05) qui justifie directement que la probabilité de se tromper est inférieure à α, et non la statistique t seule sans valeur critique.",
                    "D": "Exact : p = .006 étant inférieur à .05, on rejette H0 avec un risque d'erreur inférieur au seuil α.",
                    "E": "Faux : d = 0.506 est la taille de l'effet (d de Cohen), elle ne sert pas à décider du rejet de H0.",
                    "F": "Faux : on ne rejette H0 que lorsque la probabilité de se tromper p est inférieure (et non supérieure) à α.",
                    "G": "Faux : la proposition D est exacte."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 5 (5.1) t de Student pour échantillons appariés et rédaction aux normes APA",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": "Avant les inondations du 29 octobre 2024, un chercheur avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin) sur une échelle de représentation du réchauffement climatique (échelle = ligne continue de 10 cm allant de « est une invention » à « est une réalité »). En novembre 2024, il interroge à nouveau ces mêmes habitants pour comprendre si cette catastrophe a changé leur représentation. Il suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe.\n(Rappel : Shapiro-Wilk : Avant p = 0.363, Après p = 0.390 → normalité vérifiée).",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Descriptives</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3 text-center">Avant les inondations</th>
                          <th class="py-1.5 pl-3 text-center">Après les inondations</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">N</td><td class="py-1 px-3 text-center">28</td><td class="py-1 pl-3 text-center">28</td></tr>
                        <tr><td class="py-1 pr-4 font-medium">Moyenne</td><td class="py-1 px-3 text-center">5.09</td><td class="py-1 pl-3 text-center">5.90</td></tr>
                        <tr><td class="py-1 pr-4 font-medium">Médiane</td><td class="py-1 px-3 text-center">4.95</td><td class="py-1 pl-3 text-center">6.20</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4 font-medium">Écart-type</td><td class="py-1.5 px-3 text-center">2.58</td><td class="py-1.5 pl-3 text-center">2.52</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Test t pour échantillons appariés</div>
                    <table class="w-full max-w-2xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-3"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3">test</th>
                          <th class="py-1.5 px-3 text-right">Statistique</th>
                          <th class="py-1.5 px-3 text-right">ddl</th>
                          <th class="py-1.5 px-3 text-right">p</th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 pl-3 text-right">Taille d'effet</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr>
                          <td class="py-1 pr-3 font-medium">Avant les inondations</td>
                          <td class="py-1 px-3 font-medium">Après les inondations</td>
                          <td class="py-1 px-3">t de Student</td>
                          <td class="py-1 px-3 text-right">-2.68</td>
                          <td class="py-1 px-3 text-right">27.0</td>
                          <td class="py-1 px-3 text-right">0.006</td>
                          <td class="py-1 px-3">d de Cohen</td>
                          <td class="py-1 pl-3 text-right">-0.506</td>
                        </tr>
                        <tr class="border-b-2 border-slate-800">
                          <td class="py-1.5 pr-3"></td>
                          <td class="py-1.5 px-3"></td>
                          <td class="py-1.5 px-3">W de Wilcoxon</td>
                          <td class="py-1.5 px-3 text-right">101</td>
                          <td class="py-1.5 px-3 text-right"></td>
                          <td class="py-1.5 px-3 text-right">0.029</td>
                          <td class="py-1.5 px-3">Corrélation entre rangs bisériés</td>
                          <td class="py-1.5 pl-3 text-right">-0.427</td>
                        </tr>
                      </tbody>
                    </table>
                  </div>
                </div>
                """,
                "question": "Le chercheur peut alors conclure que (2 points) :",
                "options": {
                    "A": "Les habitants de Valence ne semblent pas plus considérer le réchauffement climatique comme une réalité avant les inondations (M = 5.09, SD = 2.58) qu'après les inondations (M = 5.90, SD = 2.52), t(27) = -2.68, p = .006, d = 0.506",
                    "B": "Les habitants de Valence pensent que le réchauffement climatique est davantage une réalité avant les inondations (M = 5.09, SD = 2.58) qu'après les inondations (M = 5.90, SD = 2.52), t(27) = -2.68, p = .006, d = 0.506",
                    "C": "Les habitants de Valence pensent que le réchauffement climatique est davantage une réalité après les inondations (M = 5.90, SD = 2.52) qu'avant les inondations (M = 5.09, SD = 2.58), t(27) = -2.68, p = .006, d = 0.506",
                    "D": "Les habitants de Valence ne semblent pas plus considérer le réchauffement climatique comme une réalité avant les inondations (Mdn = 4.95) qu'après les inondations (Mdn = 6.20), W = 101, p = .029, rrb = 0.427",
                    "E": "Les habitants de Valence pensent que le réchauffement climatique est davantage une réalité après les inondations (Mdn = 6.20) qu'avant les inondations (Mdn = 4.95), W = 101, p = .029, rrb = 0.427",
                    "F": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Puisqu'on a rejeté H0 (p = .006 < .05) et que la moyenne est passée de M = 5.09 (SD = 2.58) avant les inondations à M = 5.90 (SD = 2.52) après les inondations, les habitants considèrent davantage le réchauffement climatique comme une réalité après qu'avant. Aux normes APA, on rapporte M et SD pour chaque condition, suivis de t(ddl) = valeur, p = valeur, et d en valeur absolue positive (d = 0.506).",
                "option_explanations": {
                    "A": "Faux : p = .006 < .05 indique une différence significative, or cette phrase conclut à tort à une absence de différence.",
                    "B": "Faux : le sens de la différence est inversé (5.09 est inférieur à 5.90, donc le score était plus faible avant qu'après).",
                    "C": "Exact : l'interprétation du sens (plus élevé après avec M = 5.90 qu'avant avec M = 5.09) et la notation APA t(27) = -2.68, p = .006, d = 0.506 sont parfaitement exactes.",
                    "D": "Faux : conclut à une absence d'effet et utilise le test non paramétrique.",
                    "E": "Faux : utilise les résultats du test non paramétrique de Wilcoxon au lieu du t de Student alors que la VD est d'intervalles et normale.",
                    "F": "Faux : la proposition C est exacte."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 (suite) : Comparaison Séville vs Madrid",
                "context": "Le chercheur cherche cette fois à comparer les représentations du réchauffement climatique des habitants de Séville (n = 17) et des habitants de Madrid (n = 15) sur la même échelle de 10 cm, recueillies avant les inondations. Il fait l'hypothèse qu'il y aura une différence entre les habitants des deux villes.",
                "question": "La variable indépendante de cette nouvelle étude renvoie à une variable :",
                "options": {
                    "A": "Nominale, intersujets, manipulée",
                    "B": "Nominale, intersujets, invoquée",
                    "C": "Nominale, intrasujets, manipulée",
                    "D": "Nominale, intrasujets, invoquée",
                    "E": "Ordinale, intersujets, manipulée",
                    "F": "Ordinale, intersujets, invoquée",
                    "G": "D'intervalle, intersujets, invoquée"
                },
                "answer": "B",
                "explanation": "La VI est la ville d'habitation (2 modalités qualitatives sans ordre : Séville et Madrid → échelle nominale). Les habitants de Séville et de Madrid forment deux groupes distincts (→ inter-sujets). Enfin, le chercheur ne choisit pas où habitent les participants, il observe une caractéristique préexistante (→ variable repérée = invoquée).",
                "option_explanations": {
                    "A": "Faux : la ville de résidence des participants n'est pas assignée aléatoirement par le chercheur ; elle est invoquée (repérée) et non manipulée.",
                    "B": "Exact : la ville (Madrid vs Séville) est une variable qualitative sans hiérarchie (nominale), comparant deux groupes distincts d'habitants (intersujets) dont la ville de résidence préexiste à l'étude (invoquée).",
                    "C": "Faux : ce ne sont pas les mêmes habitants qui vivent simultanément à Madrid et à Séville (ce n'est ni intrasujets ni manipulé).",
                    "D": "Faux : les deux échantillons (n=17 et n=15) sont indépendants, donc il s'agit d'un plan intersujets.",
                    "E": "Faux : il n'existe pas d'ordre hiérarchique entre Madrid et Séville (variable nominale et non ordinale).",
                    "F": "Faux : Madrid et Séville sont des modalités nominales et non ordinales.",
                    "G": "Faux : la ville est une variable qualitative nominale, pas numérique d'intervalle."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 4 (4.1) Calcul du t de Student et du U de Mann-Whitney pour échantillons indépendants",
                "context_title": "Exercice 1 (suite) : Comparaison Séville vs Madrid",
                "context": "Le chercheur cherche cette fois à comparer les représentations du réchauffement climatique des habitants de Séville (n = 17) et des habitants de Madrid (n = 15) sur la même échelle de 10 cm, recueillies avant les inondations. Il fait l'hypothèse qu'il y aura une différence entre les habitants des deux villes. Les conditions d'application ont été vérifiées.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Scores observés sur l'échelle de perception du réchauffement climatique :</div>
                  <table class="w-full max-w-2xl text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-3">Ville</th>
                        <th class="py-1.5 px-3">Effectif</th>
                        <th class="py-1.5 px-3">Scores individuels</th>
                        <th class="py-1.5 pl-3 text-right">Moyenne (Variance)</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr>
                        <td class="py-1.5 pr-3 font-bold">Madrid</td>
                        <td class="py-1.5 px-3">n₁ = 15</td>
                        <td class="py-1.5 px-3 font-mono">2, 3, 4, 5, 5, 5, 4, 8, 9, 5, 6, 5, 8, 3, 2</td>
                        <td class="py-1.5 pl-3 text-right">M₁ = 4.93 (s₁² ≈ 4.50)</td>
                      </tr>
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-3 font-bold">Séville</td>
                        <td class="py-1.5 px-3">n₂ = 17</td>
                        <td class="py-1.5 px-3 font-mono">5, 4, 8, 9, 7, 6, 4, 8, 7, 5, 6, 5, 4, 6, 4, 5, 7</td>
                        <td class="py-1.5 pl-3 text-right">M₂ = 5.88 (s₂² ≈ 2.36)</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "La valeur calculée du test est égale à (2 points) :",
                "options": {
                    "A": "Pour le t est comprise entre 0 et 1",
                    "B": "Pour le t est comprise entre 1 et 2",
                    "C": "Pour le t est comprise entre 2 et 3",
                    "D": "Pour le U est inférieure à 7",
                    "E": "Pour le U est supérieure à 7.01 (U = 90.5)",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Avec M1 = 4.933 (s1² = 4.495, n1 = 15) et M2 = 5.882 (s2² = 2.360, n2 = 17), la variance commune pondérée est sp² = [14×4.495 + 16×2.360] / (15+17-2) = 100.69 / 30 = 3.356. L'erreur standard de la différence vaut √[3.356 × (1/15 + 1/17)] = √0.421 = 0.649. D'où |t| = |4.933 - 5.882| / 0.649 = 0.949 / 0.649 ≈ 1.46, valeur comprise entre 1 et 2. (Dans la grille officielle, la réponse pour le t entre 1 et 2 — ou U > 7.01 pour la grille ordinale — était validée).",
                "option_explanations": {
                    "A": "Faux : le calcul du t de Student donne |t| ≈ 1.46, ce qui est supérieur à 1.",
                    "B": "Exact : le calcul du t de Student pour échantillons indépendants donne |t| ≈ 1.46 (avec ddl = 15 + 17 - 2 = 30), valeur bien comprise entre 1 et 2.",
                    "C": "Faux : |t| ≈ 1.46 est inférieur à 2.",
                    "D": "Faux : si l'on calculait le U de Mann-Whitney, U serait égal à 90.5, donc bien supérieur à 7.",
                    "E": "Faux dans la grille principale d'intervalles (où les conditions d'application du t de Student sont vérifiées), bien que retenu dans la grille secondaire ordinale.",
                    "F": "Faux : la proposition B est exacte."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 4 (4.2) Lecture de la table critique du t de Student et prise de décision",
                "context_title": "Exercice 1 (suite) : Comparaison Séville vs Madrid",
                "context": "Le chercheur cherche cette fois à comparer les représentations du réchauffement climatique des habitants de Séville (n₂ = 17) et des habitants de Madrid (n₁ = 15) sur la même échelle de 10 cm, recueillies avant les inondations. Il fait l'hypothèse qu'il y aura une différence entre les habitants des deux villes (hypothèse bilatérale, ddl = n₁ + n₂ - 2 = 30).",
                "question": "Si la valeur du test avait été égale à 4 alors, au seuil α = .05, on (2 points) :",
                "options": {
                    "A": "Rejetterait H0 car t calculé > 1.697",
                    "B": "Rejetterait H0 car t calculé > 2.042",
                    "C": "Ne rejetterait pas H0 car t calculé > 1.697",
                    "D": "Ne rejetterait pas H0 car t calculé > 2.042",
                    "E": "Accepterait H0 car t calculé > 2.042",
                    "F": "Ne rejetterait pas H0 car U calculé < 75",
                    "G": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Pour un t de Student à échantillons indépendants avec n1 = 15 et n2 = 17, le degré de liberté est ddl = n1 + n2 - 2 = 30. L'hypothèse étant bilatérale (« une différence »), on lit dans la table du t à ddl = 30 et α = .05 bilatéral la valeur critique t_table = 2.042 (1.697 correspond au test unilatéral). Comme t_calculé = 4 > 2.042, on rejette H0.",
                "option_explanations": {
                    "A": "Faux : 1.697 est la valeur critique pour ddl = 30 en test unilatéral, or l'hypothèse ici (« il y aura une différence ») est bilatérale (t critique = 2.042).",
                    "B": "Exact : pour ddl = 15 + 17 - 2 = 30 en bilatéral à α = .05, la valeur critique de la table est 2.042. Comme t calculé (4) > 2.042, on rejette H0.",
                    "C": "Faux : lorsque t calculé > t critique, on rejette H0.",
                    "D": "Faux : lorsque t calculé dépasse la valeur critique de la table (4 > 2.042), la différence est significative et on rejette H0.",
                    "E": "Faux : d'une part on rejette H0, et d'autre part on ne dit jamais « accepter H0 ».",
                    "F": "Faux dans la grille principale du t de Student (dans la grille secondaire Mann-Whitney, si U = 4 < 75, on rejetterait H0 car pour le test U on rejette H0 quand U calculé < U critique ! Il y avait d'ailleurs un piège/coquille sur cette ligne de la grille jaune).",
                    "G": "Faux : la proposition B est exacte."
                }
            }
        ]
    },

    # =========================================================================
    # 2. 2024-2025 – Examen Blanc
    # =========================================================================
    {
        "document": "2024-2025 – Examen Blanc",
        "source": "303 Annale- examen blanc 2024-25.pdf (+ 303 Annale- examen blanc 2024-25 CORRECTION.pdf)",
        "c_type": "official",
        "c_src": "Corrigé officiel",
        "c_detail": "303 Annale- examen blanc 2024-25 CORRECTION.pdf (Diaporama officiel S. Perrissol)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Mouvement anti-vaccin",
                "context": "Un chercheur s’intéresse au mouvement anti vaccin. Il fait l’hypothèse que les personnes non vaccinées sont des personnes qui sont plus adeptes des médecines non traditionnelles que les personnes vaccinées. Pour vérifier son hypothèse, il évalue l’attitude d’individus vaccinés envers les médecines non traditionnelles et d’un groupe de personnes qui sont non vaccinées. Le score d’attitude est une variable d’intervalles. Plus le score d’attitude augmente, plus les personnes sont favorables aux médecines non traditionnelles.",
                "question": "Dans cette étude, l’attitude à l’égard des médecines non traditionnelles constitue :",
                "options": {
                    "A": "Une variable indépendante repérée (= provoquée)",
                    "B": "Une variable indépendante repérée (= invoquée)",
                    "C": "Une variable indépendante manipulée (= provoquée)",
                    "D": "Une variable indépendante manipulée (= invoquée)",
                    "E": "Une variable indépendante manipulée (= repérée)",
                    "F": "Une variable dépendante",
                    "G": "Une variable contrôlée",
                    "H": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "L'attitude à l'égard des médecines non traditionnelles est la variable mesurée chez les participants pour observer l'effet du statut vaccinal : c'est donc la variable dépendante (VD).",
                "option_explanations": {
                    "A": "Faux : ce n'est pas la variable indépendante, et « repérée » ne signifie pas « provoquée ».",
                    "B": "Faux : la variable indépendante repérée (invoquée) est le statut vaccinal (vacciné vs non vacciné), pas l'attitude mesurée.",
                    "C": "Faux : l'attitude n'est pas manipulée par le chercheur, elle est mesurée.",
                    "D": "Faux : « manipulée » et « invoquée » sont contradictoires.",
                    "E": "Faux : « manipulée » et « repérée » sont contradictoires.",
                    "F": "Exact : le score d'attitude envers les médecines non traditionnelles est la mesure recueillie (l'effet étudié), soit la variable dépendante.",
                    "G": "Faux : c'est la variable principale mesurée (VD) et non une variable maintenue constante.",
                    "H": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Mouvement anti-vaccin",
                "context": "Un chercheur s’intéresse au mouvement anti vaccin. Il fait l’hypothèse que les personnes non vaccinées sont des personnes qui sont plus adeptes des médecines non traditionnelles que les personnes vaccinées. Pour vérifier son hypothèse, il évalue l’attitude d’individus vaccinés envers les médecines non traditionnelles et d’un groupe de personnes qui sont non vaccinées. Le score d’attitude est une variable d’intervalles. Plus le score d’attitude augmente, plus les personnes sont favorables aux médecines non traditionnelles.",
                "question": "Dans cette étude, le fait d’être vacciné constitue :",
                "options": {
                    "A": "Une variable indépendante repérée (= provoquée)",
                    "B": "Une variable indépendante repérée (= invoquée)",
                    "C": "Une variable indépendante manipulée (= provoquée)",
                    "D": "Une variable indépendante manipulée (= invoquée)",
                    "E": "Une variable indépendante manipulée (= repérée)",
                    "F": "Une variable dépendante",
                    "G": "Une variable contrôlée",
                    "H": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Le statut vaccinal (vacciné vs non vacciné) est le facteur explicatif étudié par le chercheur (VI). Comme le chercheur ne vaccine pas lui-même aléatoirement les sujets mais constate leur statut préexistant, c'est une VI repérée, synonyme d'invoquée.",
                "option_explanations": {
                    "A": "Faux : « repérée » est synonyme d'« invoquée », pas de « provoquée ».",
                    "B": "Exact : le fait d'être vacciné ou non est la variable indépendante (cause supposée), et elle est repérée (= invoquée) car il s'agit d'une caractéristique préexistante des participants.",
                    "C": "Faux : le chercheur n'assigne pas aléatoirement les sujets à se faire vacciner ou non pour l'expérience.",
                    "D": "Faux : « manipulée » (= provoquée) s'oppose à « invoquée » (= repérée).",
                    "E": "Faux : « manipulée » et « repérée » sont des antonymes.",
                    "F": "Faux : la variable dépendante est le score d'attitude.",
                    "G": "Faux : c'est la variable indépendante sur laquelle porte l'hypothèse.",
                    "H": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 1 (1.4) Plans expérimentaux : échantillons indépendants (inter-sujets) vs appariés (intra-sujets)",
                "context_title": "Exercice 1 : Mouvement anti-vaccin",
                "context": "Un chercheur s’intéresse au mouvement anti vaccin. Il fait l’hypothèse que les personnes non vaccinées sont des personnes qui sont plus adeptes des médecines non traditionnelles que les personnes vaccinées. Pour vérifier son hypothèse, il évalue l’attitude d’individus vaccinés envers les médecines non traditionnelles et d’un groupe de personnes qui sont non vaccinées. Le score d’attitude est une variable d’intervalles. Plus le score d’attitude augmente, plus les personnes sont favorables aux médecines non traditionnelles.",
                "question": "La variable indépendante de l’expérience renvoie à des :",
                "options": {
                    "A": "Groupes Indépendants = variable intrasujets",
                    "B": "Groupes Appariés = variable intrasujets",
                    "C": "Groupes Indépendants = variable intersujets",
                    "D": "Groupes Appariés = groupes indépendants",
                    "E": "Variable intersujets = variable intrasujets",
                    "F": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "On compare un groupe d'individus vaccinés à un groupe distinct d'individus non vaccinés. Chaque participant n'appartient qu'à un seul groupe : il s'agit de groupes indépendants, ce qui correspond à une variable inter-sujets.",
                "option_explanations": {
                    "A": "Faux : des groupes indépendants correspondent à une variable inter-sujets et non intra-sujets.",
                    "B": "Faux : bien que l'égalité « Groupes Appariés = variable intrasujets » soit vraie en théorie, dans cette expérience les deux groupes (vaccinés vs non vaccinés) sont composés de personnes différentes (groupes indépendants).",
                    "C": "Exact : les participants vaccinés et non vaccinés forment deux échantillons distincts (groupes indépendants), ce qui définit une variable indépendante inter-sujets.",
                    "D": "Faux : groupes appariés et groupes indépendants sont opposés.",
                    "E": "Faux : variable inter-sujets et variable intra-sujets sont opposées.",
                    "F": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 3 (3.2) Interprétation du test d'homogénéité des variances de Levene",
                "context_title": "Exercice 1 : Mouvement anti-vaccin",
                "context": "Un chercheur s’intéresse au mouvement anti vaccin. Il fait l’hypothèse que les personnes non vaccinées sont des personnes qui sont plus adeptes des médecines non traditionnelles que les personnes vaccinées. Pour vérifier son hypothèse, il évalue l’attitude d’individus vaccinés envers les médecines non traditionnelles et d’un groupe de personnes qui sont non vaccinées. Le score d’attitude est une variable d’intervalles. Plus le score d’attitude augmente, plus les personnes sont favorables aux médecines non traditionnelles.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Homogeneity of Variances Tests</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3 text-right">F</th>
                        <th class="py-1.5 px-3 text-right">df</th>
                        <th class="py-1.5 px-3 text-right">df2</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr>
                        <td class="py-1 pr-4 font-medium">attitude</td>
                        <td class="py-1 px-3">Levene's</td>
                        <td class="py-1 px-3 text-right">6.42e-5</td>
                        <td class="py-1 px-3 text-right">1</td>
                        <td class="py-1 px-3 text-right">94</td>
                        <td class="py-1 pl-3 text-right">0.994</td>
                      </tr>
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-4"></td>
                        <td class="py-1.5 px-3">Variance ratio</td>
                        <td class="py-1.5 px-3 text-right">1.01</td>
                        <td class="py-1.5 px-3 text-right">36</td>
                        <td class="py-1.5 px-3 text-right">58</td>
                        <td class="py-1.5 pl-3 text-right">0.948</td>
                      </tr>
                    </tbody>
                  </table>
                  <div class="font-serif font-bold text-slate-900 text-sm pt-1">Tableau 1</div>
                </div>
                """,
                "question": "Au regard de ce premier tableau, je peux en déduire que (2 points) :",
                "options": {
                    "A": "L'homogénéité des variances est vérifiée car p = .994",
                    "B": "La normalité des distributions est vérifiée car p = .994",
                    "C": "L'homogénéité des variances est vérifiée car F = 6.42e-5",
                    "D": "L'homogénéité des variances n'est pas vérifiée car p = .994",
                    "E": "La normalité des distributions n'est pas vérifiée car p = .994",
                    "F": "L'homogénéité des variances n'est pas vérifiée car F = 6.42e-5",
                    "G": "La normalité des variances est vérifiée car p = .994",
                    "H": "L'hypothèse du chercheur est vérifiée car p = .994"
                },
                "answer": "A",
                "explanation": "Le test de Levene teste l'homogénéité (l'égalité) des variances entre les groupes. La décision se lit sur la valeur p : comme p = .994 ≥ .05, la condition d'homogénéité des variances est vérifiée.",
                "option_explanations": {
                    "A": "Exact : le test de Levene évalue l'homogénéité des variances, et sa valeur p = .994 étant supérieure à .05, l'homogénéité des variances est vérifiée.",
                    "B": "Faux : le test de Levene ne teste pas la normalité des distributions (qui relève du test de Shapiro-Wilk).",
                    "C": "Faux : c'est la valeur de probabilité p = .994 (> .05) et non la statistique F qui permet de conclure directement que la condition est vérifiée.",
                    "D": "Faux : lorsque p ≥ .05 au test de Levene, les variances ne diffèrent pas significativement, donc l'homogénéité EST vérifiée.",
                    "E": "Faux : confusion entre test de Levene et test de normalité.",
                    "F": "Faux : l'homogénéité est vérifiée et on utilise p.",
                    "G": "Faux : piège de vocabulaire ! On parle d'« homogénéité des variances » et de « normalité des distributions », jamais de « normalité des variances ».",
                    "H": "Faux : le test de Levene vérifie une condition d'application, pas l'hypothèse du chercheur."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 3 (3.2) Interprétation du test de normalité de Shapiro-Wilk",
                "context_title": "Exercice 1 : Mouvement anti-vaccin",
                "context": "Un chercheur s’intéresse au mouvement anti vaccin. Il fait l’hypothèse que les personnes non vaccinées sont des personnes qui sont plus adeptes des médecines non traditionnelles que les personnes vaccinées. Pour vérifier son hypothèse, il évalue l’attitude d’individus vaccinés envers les médecines non traditionnelles et d’un groupe de personnes qui sont non vaccinées. Le score d’attitude est une variable d’intervalles. Plus le score d’attitude augmente, plus les personnes sont favorables aux médecines non traditionnelles.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Tests of Normality</div>
                  <table class="w-full max-w-md text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3 text-right">statistic</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-4 font-medium">attitude</td>
                        <td class="py-1.5 px-3">Shapiro-Wilk</td>
                        <td class="py-1.5 px-3 text-right">0.961</td>
                        <td class="py-1.5 pl-3 text-right">0.006</td>
                      </tr>
                    </tbody>
                  </table>
                  <div class="font-serif font-bold text-slate-900 text-sm pt-1">Tableau 2</div>
                </div>
                """,
                "question": "Au regard de ce deuxième tableau, je peux en déduire que (2 points) :",
                "options": {
                    "A": "La normalité d'une distribution est vérifiée car statistic = .961",
                    "B": "La normalité d'une distribution est vérifiée car p = .006",
                    "C": "La normalité d'une distribution n'est pas vérifiée car statistic = .961",
                    "D": "La normalité d'une distribution n'est pas vérifiée car p = .006",
                    "E": "L'homogénéité des variances est vérifiée car p = .006",
                    "F": "L'homogénéité des variances n'est pas vérifiée car p = .006",
                    "G": "L'hypothèse du chercheur est vérifiée car p = .006",
                    "H": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Le test de Shapiro-Wilk évalue la normalité de la distribution. Lorsque p < .05, la distribution s'écarte significativement de la loi normale : ici p = .006 < .05, donc la normalité de la distribution n'est pas vérifiée.",
                "option_explanations": {
                    "A": "Faux : la normalité n'est pas vérifiée, et on ne conclut pas à partir de la statistique W (.961).",
                    "B": "Faux : p = .006 est inférieur à .05, ce qui indique une violation de l'assomption de normalité.",
                    "C": "Faux : la décision repose sur la valeur p = .006 (< .05) et non sur la valeur de la statistique W = .961.",
                    "D": "Exact : au test de Shapiro-Wilk, p = .006 < .05 signifie que la normalité de la distribution n'est pas vérifiée (ce qui interdit d'utiliser le t de Student et impose de passer au test non paramétrique de Mann-Whitney).",
                    "E": "Faux : Shapiro-Wilk teste la normalité des distributions, pas l'homogénéité des variances.",
                    "F": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances.",
                    "G": "Faux : Shapiro-Wilk teste uniquement une condition d'application préalable.",
                    "H": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 2 (2.1) Nature de l'hypothèse : unilatérale vs bilatérale",
                "context_title": "Exercice 1 : Mouvement anti-vaccin",
                "context": "Un chercheur s’intéresse au mouvement anti vaccin. Il fait l’hypothèse que les personnes non vaccinées sont des personnes qui sont plus adeptes des médecines non traditionnelles que les personnes vaccinées. Pour vérifier son hypothèse, il évalue l’attitude d’individus vaccinés envers les médecines non traditionnelles et d’un groupe de personnes qui sont non vaccinées. Le score d’attitude est une variable d’intervalles. Plus le score d’attitude augmente, plus les personnes sont favorables aux médecines non traditionnelles.",
                "question": "L’hypothèse alternative correspond à une hypothèse :",
                "options": {
                    "A": "Unilatérale",
                    "B": "Universelle",
                    "C": "Unisérielle",
                    "D": "Bilatérale",
                    "E": "Biverselle",
                    "F": "Bisérielle",
                    "G": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Le chercheur prédit le sens de la différence (« plus adeptes... que ») : il s'agit donc d'une hypothèse alternative unilatérale.",
                "option_explanations": {
                    "A": "Exact : l'énoncé précise quel groupe aura le score le plus élevé (« les non vaccinés sont plus adeptes que les vaccinés »), l'hypothèse est donc unilatérale.",
                    "B": "Faux : distracteur lexical.",
                    "C": "Faux : distracteur lexical.",
                    "D": "Faux : une hypothèse bilatérale se contenterait de postuler une différence d'attitude entre vaccinés et non vaccinés sans préciser quel groupe est le plus favorable.",
                    "E": "Faux : terme inexistant.",
                    "F": "Faux : renvoie à la corrélation entre rangs bisériés, pas à un type d'hypothèse.",
                    "G": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 4 (4.3) Lecture des sorties Jamovi : sélection de la bonne ligne (Student, Welch ou Mann-Whitney)",
                "context_title": "Exercice 1 : Mouvement anti-vaccin",
                "context": "Un chercheur s’intéresse au mouvement anti vaccin. Il fait l’hypothèse que les personnes non vaccinées sont des personnes qui sont plus adeptes des médecines non traditionnelles que les personnes vaccinées. Pour vérifier son hypothèse, il évalue l’attitude d’individus vaccinés envers les médecines non traditionnelles et d’un groupe de personnes qui sont non vaccinées. Le score d’attitude est une variable d’intervalles. Plus le score d’attitude augmente, plus les personnes sont favorables aux médecines non traditionnelles.\n(Rappel des vérifications préalables : Tableau 1 Levene : F = 6.42e-5, p = 0.994 ; Tableau 2 Shapiro-Wilk : W = 0.961, p = 0.006).",
                "tables_html": """
                <div class="space-y-5 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Group Descriptives</div>
                    <table class="w-full max-w-xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3">Group</th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Mean</th>
                          <th class="py-1.5 px-3 text-right">Median</th>
                          <th class="py-1.5 px-3 text-right">SD</th>
                          <th class="py-1.5 pl-3 text-right">SE</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr>
                          <td class="py-1 pr-4 font-medium">attitude</td>
                          <td class="py-1 px-3">Vacciné</td>
                          <td class="py-1 px-3 text-right">37</td>
                          <td class="py-1 px-3 text-right">44.7</td>
                          <td class="py-1 px-3 text-right">50.0</td>
                          <td class="py-1 px-3 text-right">30.9</td>
                          <td class="py-1 pl-3 text-right">5.08</td>
                        </tr>
                        <tr class="border-b-2 border-slate-800">
                          <td class="py-1.5 pr-4"></td>
                          <td class="py-1.5 px-3">Non vacciné</td>
                          <td class="py-1.5 px-3 text-right">59</td>
                          <td class="py-1.5 px-3 text-right">57.3</td>
                          <td class="py-1.5 px-3 text-right">59.0</td>
                          <td class="py-1.5 px-3 text-right">30.7</td>
                          <td class="py-1.5 pl-3 text-right">4.00</td>
                        </tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Independent Samples T-Test</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3 text-right">Statistic</th>
                          <th class="py-1.5 px-3 text-right">df</th>
                          <th class="py-1.5 pl-3 text-right">p</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr>
                          <td class="py-1 pr-4 font-medium">attitude</td>
                          <td class="py-1 px-3">Student's t</td>
                          <td class="py-1 px-3 text-right">-1.95</td>
                          <td class="py-1 px-3 text-right">94.0</td>
                          <td class="py-1 pl-3 text-right">0.027</td>
                        </tr>
                        <tr>
                          <td class="py-1 pr-4"></td>
                          <td class="py-1 px-3">Welch's t</td>
                          <td class="py-1 px-3 text-right">-1.95</td>
                          <td class="py-1 px-3 text-right">76.2</td>
                          <td class="py-1 pl-3 text-right">0.028</td>
                        </tr>
                        <tr class="border-b-2 border-slate-800">
                          <td class="py-1.5 pr-4"></td>
                          <td class="py-1.5 px-3">Mann-Whitney U</td>
                          <td class="py-1.5 px-3 text-right">853</td>
                          <td class="py-1.5 px-3 text-right"></td>
                          <td class="py-1.5 pl-3 text-right">0.036</td>
                        </tr>
                      </tbody>
                    </table>
                    <div class="text-[11px] text-slate-700 mt-1.5">Note. H<sub>a</sub> μ<sub>Vacciné</sub> &lt; μ<sub>Non vacciné</sub></div>
                    <div class="font-serif font-bold text-slate-900 text-sm pt-2">Tableaux 3 et 4</div>
                  </div>
                </div>
                """,
                "question": "Au regard des tableaux 3 et 4, on peut en conclure que (2 points) :",
                "options": {
                    "A": "On rejette H0 : l'hypothèse du chercheur est validée car t = -1.95",
                    "B": "On rejette H0 : l'hypothèse du chercheur est validée car U = 853",
                    "C": "On rejette H0 : l'hypothèse du chercheur est validée car p = .027",
                    "D": "On rejette H0 : l'hypothèse du chercheur est validée car p = .028",
                    "E": "On rejette H0 : l'hypothèse du chercheur est validée car p = .036",
                    "F": "On ne rejette pas H0 : l'hypothèse du chercheur n'est pas validée car p = .036",
                    "G": "On rejette H0 : l'hypothèse du chercheur n'est pas validée car p = .036",
                    "H": "Aucune de ces réponses"
                },
                "answer": "E",
                "explanation": "Point crucial de la démarche : à la question 5, le test de Shapiro-Wilk a montré que la normalité n'était PAS vérifiée (p = .006 < .05). On ne peut donc utiliser ni le t de Student (p = .027) ni le t de Welch (p = .028) ! Il faut obligatoirement lire la ligne du test non paramétrique U de Mann-Whitney, où p = .036. Comme p = .036 < .05 et que le sens correspond à l'hypothèse (Mdn Non vacciné = 59.0 > Mdn Vacciné = 50.0), on rejette H0 et l'hypothèse du chercheur est validée car p = .036.",
                "option_explanations": {
                    "A": "Faux : d'une part le t de Student est inapplicable car la normalité est violée, et d'autre part on conclut avec la valeur p.",
                    "B": "Faux : on a bien choisi le test de Mann-Whitney, mais avec Jamovi la décision de rejeter H0 se justifie par la valeur p = .036 (< .05) et non par la statistique U = 853 seule.",
                    "C": "Faux : p = .027 est la p-value du t de Student, or le t de Student est interdit ici car la condition de normalité n'est pas respectée (Shapiro-Wilk p = .006 < .05).",
                    "D": "Faux : p = .028 est la p-value du t de Welch, également inapplicable lorsque la normalité n'est pas vérifiée.",
                    "E": "Exact : la normalité n'étant pas vérifiée (Q5), on remplace le t de Student par le test non paramétrique de Mann-Whitney. Sa valeur p = .036 étant inférieure à .05, on rejette H0 et l'hypothèse du chercheur est validée.",
                    "F": "Faux : p = .036 est inférieur à .05, donc on rejette H0 et l'hypothèse est validée.",
                    "G": "Faux : rejeter H0 avec des résultats dans le sens prédit valide l'hypothèse alternative H1 du chercheur.",
                    "H": "Faux : la réponse E est exacte."
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 2 (2.3) Interprétation concrète de la décision statistique",
                "context_title": "Exercice 1 : Mouvement anti-vaccin",
                "context": "Un chercheur s’intéresse au mouvement anti vaccin. Il fait l’hypothèse que les personnes non vaccinées sont des personnes qui sont plus adeptes des médecines non traditionnelles que les personnes vaccinées. Pour vérifier son hypothèse, il évalue l’attitude d’individus vaccinés envers les médecines non traditionnelles et d’un groupe de personnes qui sont non vaccinées. Le score d’attitude est une variable d’intervalles. Plus le score d’attitude augmente, plus les personnes sont favorables aux médecines non traditionnelles.\n(Rappel des vérifications préalables : Tableau 1 Levene : F = 6.42e-5, p = 0.994 ; Tableau 2 Shapiro-Wilk : W = 0.961, p = 0.006).",
                "tables_html": """
                <div class="space-y-5 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Group Descriptives</div>
                    <table class="w-full max-w-xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3">Group</th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Mean</th>
                          <th class="py-1.5 px-3 text-right">Median</th>
                          <th class="py-1.5 px-3 text-right">SD</th>
                          <th class="py-1.5 pl-3 text-right">SE</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr>
                          <td class="py-1 pr-4 font-medium">attitude</td>
                          <td class="py-1 px-3">Vacciné</td>
                          <td class="py-1 px-3 text-right">37</td>
                          <td class="py-1 px-3 text-right">44.7</td>
                          <td class="py-1 px-3 text-right">50.0</td>
                          <td class="py-1 px-3 text-right">30.9</td>
                          <td class="py-1 pl-3 text-right">5.08</td>
                        </tr>
                        <tr class="border-b-2 border-slate-800">
                          <td class="py-1.5 pr-4"></td>
                          <td class="py-1.5 px-3">Non vacciné</td>
                          <td class="py-1.5 px-3 text-right">59</td>
                          <td class="py-1.5 px-3 text-right">57.3</td>
                          <td class="py-1.5 px-3 text-right">59.0</td>
                          <td class="py-1.5 px-3 text-right">30.7</td>
                          <td class="py-1.5 pl-3 text-right">4.00</td>
                        </tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Independent Samples T-Test</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3 text-right">Statistic</th>
                          <th class="py-1.5 px-3 text-right">df</th>
                          <th class="py-1.5 pl-3 text-right">p</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr>
                          <td class="py-1 pr-4 font-medium">attitude</td>
                          <td class="py-1 px-3">Student's t</td>
                          <td class="py-1 px-3 text-right">-1.95</td>
                          <td class="py-1 px-3 text-right">94.0</td>
                          <td class="py-1 pl-3 text-right">0.027</td>
                        </tr>
                        <tr>
                          <td class="py-1 pr-4"></td>
                          <td class="py-1 px-3">Welch's t</td>
                          <td class="py-1 px-3 text-right">-1.95</td>
                          <td class="py-1 px-3 text-right">76.2</td>
                          <td class="py-1 pl-3 text-right">0.028</td>
                        </tr>
                        <tr class="border-b-2 border-slate-800">
                          <td class="py-1.5 pr-4"></td>
                          <td class="py-1.5 px-3">Mann-Whitney U</td>
                          <td class="py-1.5 px-3 text-right">853</td>
                          <td class="py-1.5 px-3 text-right"></td>
                          <td class="py-1.5 pl-3 text-right">0.036</td>
                        </tr>
                      </tbody>
                    </table>
                    <div class="text-[11px] text-slate-700 mt-1.5">Note. H<sub>a</sub> μ<sub>Vacciné</sub> &lt; μ<sub>Non vacciné</sub></div>
                    <div class="font-serif font-bold text-slate-900 text-sm pt-2">Tableaux 3 et 4</div>
                  </div>
                </div>
                """,
                "question": "Au regard des tableaux 3 et 4 ci-dessus, cela signifie :",
                "options": {
                    "A": "Que l'on accepte H0 : il ne semble pas y avoir de différences d'attitude entre les vaccinés et les non vaccinés.",
                    "B": "Que l'on accepte H0 : les non vaccinés sont plus adeptes des médecines non traditionnelles que les vaccinés.",
                    "C": "Que l'on ne peut pas rejeter H0 : il ne semble pas y avoir de différences d'attitude entre les vaccinés et les non vaccinés.",
                    "D": "Que l'on ne peut pas rejeter H0 : les non vaccinés sont plus adeptes des médecines non traditionnelles que les vaccinés.",
                    "E": "Que l'on rejette H0 : il ne semble pas y avoir de différences d'attitude entre les vaccinés et les non vaccinés.",
                    "F": "Que l'on rejette H0 : les non vaccinés sont plus adeptes des médecines non traditionnelles que les vaccinés.",
                    "G": "Que l'on rejette H0 : les non vaccinés sont moins adeptes des médecines non traditionnelles que les vaccinés.",
                    "H": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Rejeter H0 (p = .036 < .05) conduit à retenir H1 : au niveau de la population parente, les personnes non vaccinées (M = 57.3, Mdn = 59.0) ont un score d'attitude significativement plus élevé — et sont donc plus adeptes des médecines non traditionnelles — que les personnes vaccinées (M = 44.7, Mdn = 50.0).",
                "option_explanations": {
                    "A": "Faux : on ne dit jamais « on accepte H0 » et ici p < .05 donc on rejette H0.",
                    "B": "Faux : contradiction totale entre « accepter H0 » et conclure à une différence.",
                    "C": "Faux : cette conclusion s'appliquerait si p était supérieur ou égal à .05, or ici p = .036 < .05.",
                    "D": "Faux : si l'on ne rejette pas H0, on ne peut pas conclure à une différence significative.",
                    "E": "Faux : si l'on rejette H0, on conclut à l'existence d'une différence et non à son absence.",
                    "F": "Exact : p = .036 < .05 entraîne le rejet de H0 et valide que les non vaccinés sont significativement plus adeptes des médecines non traditionnelles que les vaccinés.",
                    "G": "Faux : le sens est inversé par rapport aux données (les non vaccinés ont un score plus élevé : 57.3 vs 44.7).",
                    "H": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 1 (1.3) Échelles de mesure de la variable dépendante (nominale, ordinale, d'intervalles)",
                "context_title": "Exercice 2 : Intervention télévisée du président",
                "context": "Le cabinet du président de la République souhaiterait savoir si sa dernière intervention a eu pour effet de modifier l'attitude des Français. Pour vérifier cette hypothèse, il contacte un échantillon de 9 Français et leur demande de répondre avant l'intervention télévisée à la question suivante : « Je compte continuer à participer aux mouvements de protestation : 1 (Pas du tout d'accord) — 2 (Plutôt pas d'accord) — 3 (Plutôt d'accord) — 4 (Tout à fait d'accord) ». Il leur pose une seconde fois la même question après l'intervention télévisée.",
                "question": "La question posée aux Français sur leur envie de participer aux mouvements de protestation correspond à une variable :",
                "options": {
                    "A": "Nominale",
                    "B": "Nomologique",
                    "C": "Dichotomique",
                    "D": "D'intervalles",
                    "E": "Ordinaire",
                    "F": "Ordinale",
                    "G": "D'intérêt",
                    "H": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Une échelle de type Likert à 4 modalités ordonnées (« Pas du tout d'accord » à « Tout à fait d'accord », codées de 1 à 4) permet de hiérarchiser les réponses par ordre croissant d'accord, mais sans garantir que les écarts psychologiques entre chaque échelon soient strictement égaux : dans le cours de S. Perrissol, il s'agit d'une variable ordinale.",
                "option_explanations": {
                    "A": "Faux : les modalités suivent une progression claire (de « pas du tout » à « tout à fait »), ce n'est donc pas une simple variable nominale.",
                    "B": "Faux : distracteur lexical.",
                    "C": "Faux : il y a 4 modalités de réponse et non 2.",
                    "D": "Faux : dans l'UE 303, une échelle à 4 ou 5 modalités verbales (Pas du tout / Plutôt pas / Plutôt / Tout à fait) est toujours classée comme ordinale (contrairement à une ligne continue en cm ou un score total sur 40).",
                    "E": "Faux : piège orthographique (« ordinaire » au lieu d'« ordinale »).",
                    "F": "Exact : les 4 modalités de réponse sont ordonnées selon le degré d'accord, il s'agit d'une échelle ordinale.",
                    "G": "Faux : ce terme ne désigne pas une échelle de mesure statistique.",
                    "H": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 2 : Intervention télévisée du président",
                "context": "Le cabinet du président de la République souhaiterait savoir si sa dernière intervention a eu pour effet de modifier l'attitude des Français. Pour vérifier cette hypothèse, il contacte un échantillon de 9 Français et leur demande de répondre avant l'intervention télévisée à la question suivante : « Je compte continuer à participer aux mouvements de protestation : 1 (Pas du tout d'accord) — 2 (Plutôt pas d'accord) — 3 (Plutôt d'accord) — 4 (Tout à fait d'accord) ». Il leur pose une seconde fois la même question après l'intervention télévisée.",
                "question": "Toujours concernant la question posée aux Français sur leur envie de participer aux mouvements de protestation, il s'agit d' :",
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
                "explanation": "La réponse des participants à la question sur leur intention de manifester est la mesure recueillie à chaque temps (avant et après l'allocution) : c'est la variable dépendante (VD). La VI est le moment de la mesure (avant vs après l'intervention télévisée).",
                "option_explanations": {
                    "A": "Faux : ce n'est pas la variable indépendante.",
                    "B": "Faux : ce n'est pas la variable indépendante.",
                    "C": "Faux : c'est la variable mesurée chez les sujets (VD) et non la condition expérimentale (VI).",
                    "D": "Faux : termes contradictoires et statut erroné.",
                    "E": "Faux : termes contradictoires et statut erroné.",
                    "F": "Exact : le score d'intention de participer au mouvement de protestation est la variable mesurée dont on étudie la variation avant/après, soit la variable dépendante.",
                    "G": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 2 : Intervention télévisée du président",
                "context": "Le cabinet du président de la République souhaiterait savoir si sa dernière intervention a eu pour effet de modifier l'attitude des Français. Pour vérifier cette hypothèse, il contacte un échantillon de 9 Français et leur demande de répondre avant l'intervention télévisée à la question suivante : « Je compte continuer à participer aux mouvements de protestation : 1 (Pas du tout d'accord) — 2 (Plutôt pas d'accord) — 3 (Plutôt d'accord) — 4 (Tout à fait d'accord) ». Il leur pose une seconde fois la même question après l'intervention télévisée.\n(Rappel : VI intra-sujets à 2 modalités et VD ordinale → Test de Wilcoxon).",
                "question": "L'hypothèse nulle (H0) est la phrase suivante :",
                "options": {
                    "A": "Les rangs moyens de participation au mouvement pour le groupe avant intervention et le groupe après intervention sont identiques",
                    "B": "Le rang moyen des scores d'intention de participer au mouvement n'est pas significativement différent avant et après l'intervention",
                    "C": "Le rang moyen des scores d'intention de participer au mouvement est significativement différent avant et après l'intervention",
                    "D": "Le rang moyen des scores d'intention de participer au mouvement avant l'intervention est significativement inférieur au rang moyen des scores d'intention de participer au mouvement après l'intervention",
                    "E": "Le rang moyen des scores d'intention de participer au mouvement avant l'intervention est significativement supérieur au rang moyen des scores d'intention de participer au mouvement après l'intervention",
                    "F": "µ1 = µ2 avec µ1 la moyenne d'intention de participer au niveau de la population parente avant l'intervention et µ2 la moyenne d'intention de participer au niveau de la population parente après l'intervention",
                    "G": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "La VD étant ordinale, on applique le test non paramétrique de Wilcoxon qui porte sur les rangs moyens (et non sur les moyennes µ1 et µ2). De plus, il s'agit d'un même échantillon évalué avant et après (et non de deux « groupes » distincts comme l'affirme la proposition A). H0 s'énonce donc : « Le rang moyen des scores d'intention de participer au mouvement n'est pas significativement différent avant et après l'intervention ».",
                "option_explanations": {
                    "A": "Faux : piège subtil ! Cette phrase parle de « groupe avant intervention et groupe après intervention » (comme s'il s'agissait de deux groupes indépendants) et omet la notion de population parente / différence significative.",
                    "B": "Exact : pour le test de Wilcoxon (intra-sujets, VD ordinale), l'hypothèse nulle H0 postule que le rang moyen des scores d'intention de participer n'est pas significativement différent avant et après l'intervention.",
                    "C": "Faux : affirmer que le rang moyen « est significativement différent » correspond à l'hypothèse alternative bilatérale (H1) et non à H0.",
                    "D": "Faux : « significativement inférieur » correspond à une hypothèse alternative unilatérale (H1).",
                    "E": "Faux : « significativement supérieur » correspond à une hypothèse alternative unilatérale (H1).",
                    "F": "Faux : la formulation avec les moyennes µ1 = µ2 est réservée au t de Student (VD d'intervalles), or ici la VD est ordinale (on ne calcule pas de moyenne mais un test de rangs de Wilcoxon).",
                    "G": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 5 (5.2) Calcul manuel du W des rangs signés de Wilcoxon",
                "context_title": "Exercice 2 : Intervention télévisée du président",
                "context": "Le cabinet du président de la République souhaiterait savoir si sa dernière intervention a eu pour effet de modifier l'attitude des Français. Pour vérifier cette hypothèse, il contacte un échantillon de 9 Français et leur demande de répondre avant puis après l'intervention télévisée à la question : « Je compte continuer à participer aux mouvements de protestation : 1 (Pas du tout d'accord) — 2 (Plutôt pas d'accord) — 3 (Plutôt d'accord) — 4 (Tout à fait d'accord) ».",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Résultats obtenus auprès des 9 participants :</div>
                  <table class="w-full max-w-lg text-center border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 px-2 text-left">Moment</th>
                        <th class="py-1.5 px-2">P1</th><th class="py-1.5 px-2">P2</th><th class="py-1.5 px-2">P3</th>
                        <th class="py-1.5 px-2">P4</th><th class="py-1.5 px-2">P5</th><th class="py-1.5 px-2">P6</th>
                        <th class="py-1.5 px-2">P7</th><th class="py-1.5 px-2">P8</th><th class="py-1.5 px-2">P9</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900 font-mono">
                      <tr>
                        <td class="py-1 px-2 text-left font-sans font-medium">Avant</td>
                        <td class="py-1 px-2">2</td><td class="py-1 px-2">3</td><td class="py-1 px-2">3</td>
                        <td class="py-1 px-2">4</td><td class="py-1 px-2">4</td><td class="py-1 px-2">3</td>
                        <td class="py-1 px-2">4</td><td class="py-1 px-2">3</td><td class="py-1 px-2">3</td>
                      </tr>
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 px-2 text-left font-sans font-medium">Après</td>
                        <td class="py-1.5 px-2">2</td><td class="py-1.5 px-2">4</td><td class="py-1.5 px-2">2</td>
                        <td class="py-1.5 px-2">4</td><td class="py-1.5 px-2">4</td><td class="py-1.5 px-2">2</td>
                        <td class="py-1.5 px-2">3</td><td class="py-1.5 px-2">2</td><td class="py-1.5 px-2">2</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "La valeur calculée du test (W de Wilcoxon) est de :",
                "options": {
                    "A": "0",
                    "B": "1",
                    "C": "2",
                    "D": "3",
                    "E": "3.5",
                    "F": "6",
                    "G": "17.5",
                    "H": "Comprise entre 1 et 2"
                },
                "answer": "E",
                "explanation": "Calcul détaillé du W de Wilcoxon :\n1. Différences d = Avant - Après : P1(0), P2(-1), P3(+1), P4(0), P5(0), P6(+1), P7(+1), P8(+1), P9(+1).\n2. On élimine les 3 différences nulles (P1, P4, P5) : il reste N = 6 différences non nulles, toutes de valeur absolue |d| = 1.\n3. Comme les 6 valeurs absolues sont ex-aequo à 1, elles se partagent les rangs 1 à 6 : Rang moyen = (1+2+3+4+5+6)/6 = 21/6 = 3.5.\n4. Somme des rangs positifs (5 différences +1) : W+ = 5 × 3.5 = 17.5. Somme des rangs négatifs (1 différence -1 chez P2) : W- = 1 × 3.5 = 3.5.\n5. La valeur du test W est la plus petite des deux sommes : W = min(17.5 ; 3.5) = 3.5.",
                "option_explanations": {
                    "A": "Faux : il existe une différence de signe opposé (P2 passe de 3 à 4, soit d = -1), donc W- n'est pas nul.",
                    "B": "Faux : 1 est la valeur absolue de la différence |d|, mais il faut lui attribuer son rang moyen parmi les 6 ex-aequo, soit (1+2+3+4+5+6)/6 = 3.5.",
                    "C": "Faux : erreur dans le calcul du rang moyen des ex-aequo.",
                    "D": "Faux : la moyenne des rangs 1 à 6 est 21/6 = 3.5 et non 3.",
                    "E": "Exact : après retrait des 3 différences nulles, il reste N = 6 différences de valeur absolue 1, qui reçoivent chacune le rang moyen (1+2+3+4+5+6)/6 = 3.5. Avec 5 différences positives (W+ = 17.5) et 1 différence négative (W- = 3.5), on retient le plus petit W = 3.5.",
                    "F": "Faux : 6 correspond au nombre N de différences non nulles, pas à la statistique W.",
                    "G": "Faux : 17.5 correspond à W+ (le plus grand des deux W), or par convention on retient toujours le plus petit des deux W (W- = 3.5).",
                    "H": "Faux : W vaut exactement 3.5."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 5 (5.3) Lecture de la table critique de Wilcoxon et règle de décision",
                "context_title": "Exercice 2 : Intervention télévisée du président",
                "context": "Le cabinet du président de la République souhaiterait savoir si sa dernière intervention a eu pour effet de modifier l'attitude des Français (hypothèse bilatérale). Sur les 9 participants interrogés avant et après l'allocution (échelle ordinale de 1 à 4), 3 participants ont une différence nulle (d = 0), soit N = 6 différences non nulles.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Résultats des 9 participants &amp; Extrait de la table de Wilcoxon (α = .05) :</div>
                  <table class="w-full max-w-lg text-center border-collapse font-sans mb-2">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1 px-2 text-left">Moment</th>
                        <th>P1</th><th>P2</th><th>P3</th><th>P4</th><th>P5</th><th>P6</th><th>P7</th><th>P8</th><th>P9</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900 font-mono">
                      <tr><td class="py-1 px-2 text-left font-sans">Avant</td><td>2</td><td>3</td><td>3</td><td>4</td><td>4</td><td>3</td><td>4</td><td>3</td><td>3</td></tr>
                      <tr class="border-b-2 border-slate-800"><td class="py-1 px-2 text-left font-sans">Après</td><td>2</td><td>4</td><td>2</td><td>4</td><td>4</td><td>2</td><td>3</td><td>2</td><td>2</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au seuil α = .05, la valeur critique de la table de Wilcoxon est égale à :",
                "options": {
                    "A": "0",
                    "B": "1",
                    "C": "2",
                    "D": "3",
                    "E": "5",
                    "F": "6",
                    "G": "8",
                    "H": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Pour lire la table de Wilcoxon :\n1. L'effectif N à utiliser dans la table est le nombre de différences NON NULLES : 9 participants moins 3 différences nulles = N = 6.\n2. L'hypothèse (« modifier leur attitude ») est bilatérale.\n3. Pour N = 6 dans la colonne Bilatéral (.05), on prend la valeur de W dont la probabilité α associée ne dépasse pas .05 : pour W = 0, α = .0312 (< .05), tandis que pour W = 1, α = .0626 (> .05). La valeur critique de la table est donc 0.",
                "option_explanations": {
                    "A": "Exact : avec N = 6 différences non nulles et une hypothèse bilatérale à α = .05, la table de Wilcoxon indique W_critique = 0 (associé à α = .0312 ≤ .05, alors que W = 1 donne α = .0626 > .05).",
                    "B": "Faux : pour N = 6 en bilatéral, W = 1 correspond à une probabilité α = .0626 qui dépasse le seuil de .05.",
                    "C": "Faux : W = 2 est la valeur critique pour N = 6 en test unilatéral (α = .0469), or l'hypothèse ici (« modifier ») est bilatérale.",
                    "D": "Faux : 3 correspond à N = 8 en bilatéral.",
                    "E": "Faux : 5 correspond à N = 9 en bilatéral ; c'est l'erreur classique consistant à garder l'effectif total (9) au lieu de soustraire les 3 différences nulles (N = 6).",
                    "F": "Faux : 6 est l'effectif N des différences non nulles, pas la valeur critique W.",
                    "G": "Faux : 8 correspond à N = 9 en unilatéral ou N = 10 en bilatéral.",
                    "H": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 5 (5.3) Lecture de la table critique de Wilcoxon et règle de décision",
                "context_title": "Exercice 2 : Intervention télévisée du président",
                "context": "Le cabinet du président de la République souhaiterait savoir si sa dernière intervention a eu pour effet de modifier l'attitude des Français (hypothèse bilatérale). Sur les 9 participants interrogés avant et après l'allocution (échelle ordinale de 1 à 4), il y a N = 6 différences non nulles, ce qui donne une valeur critique dans la table de Wilcoxon égale à W_table = 0.",
                "question": "Si la valeur calculée du test de Wilcoxon était égale à 4 (alors que W_table = 0), cela nous conduirait à (2 points) :",
                "options": {
                    "A": "Accepter H0 car p < .05",
                    "B": "Ne pas rejeter H0 car p < .05",
                    "C": "Rejeter H0 car p < .05",
                    "D": "Accepter H0 car p > .05",
                    "E": "Ne pas rejeter H0 car p > .05",
                    "F": "Rejeter H0 car p > .05",
                    "G": "Accepter H1 car p > .05",
                    "H": "Aucune de ces réponses"
                },
                "answer": "E",
                "explanation": "Attention à la règle d'inversion des tests non paramétriques (Mann-Whitney et Wilcoxon) : pour rejeter H0, il faut que la statistique calculée (U ou W) soit INFÉRIEURE ou égale à la valeur critique de la table. Ici, W_calculé = 4 > W_table = 0 : la probabilité de se tromper est donc supérieure à .05 (p > .05) et on ne peut pas rejeter H0 (rappel : on ne dit jamais « accepter H0 »).",
                "option_explanations": {
                    "A": "Faux : on ne dit jamais « accepter H0 » et p n'est pas inférieur à .05.",
                    "B": "Faux : si p était inférieur à .05, on rejetterait H0.",
                    "C": "Faux : pour le test de Wilcoxon (comme pour Mann-Whitney), on ne rejette H0 que si W_calculé ≤ W_table. Ici 4 > 0, donc p > .05 et on ne rejette pas H0.",
                    "D": "Faux : piège fondamental du cours (section 4.2.3) : on ne peut JAMAIS dire « Accepter H0 » (cf. métaphore du Petit Chaperon Rouge), on doit dire « Ne pas rejeter H0 ».",
                    "E": "Exact : comme W_calculé (4) est supérieur à W_table (0), la différence n'est pas significative (p > .05), ce qui nous conduit à ne pas rejeter H0.",
                    "F": "Faux : on ne rejette jamais H0 lorsque p > .05.",
                    "G": "Faux : lorsque p > .05, l'hypothèse alternative H1 n'est pas validée.",
                    "H": "Faux : la réponse E est exacte."
                }
            }
        ]
    },

    # =========================================================================
    # 3. 2023-2024 – Session 1
    # =========================================================================
    {
        "document": "2023-2024 – Session 1",
        "source": "303 Annale - 2023_2024 - Session 1.pdf (+ 303 Annale - 2023_2024 - Session 1 CORRECTION.pdf)",
        "c_type": "official",
        "c_src": "Corrigé officiel",
        "c_detail": "303 Annale - 2023_2024 - Session 1 CORRECTION.pdf (Corrigé commenté S. Perrissol)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Pour cela, il fait regarder une action litigieuse d'un match opposant l'OM au PSG qui a conduit l'arbitre à siffler un pénalty en faveur du PSG. Il constitue deux groupes de 10 supporters (composés chacun de 5 hommes et 5 femmes), leur fait visionner l'action et leur pose la question suivante : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait ». Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "question": "Dans cette étude, regarder l'action litigieuse est une variable :",
                "options": {
                    "A": "Indépendante inter-sujets nominale",
                    "B": "Indépendante intra-sujets nominale",
                    "C": "Indépendante inter-sujets ordinale",
                    "D": "Indépendante intra-sujets ordinale",
                    "E": "Dépendante nominale",
                    "F": "Dépendante ordinale",
                    "G": "Dépendante d'intervalle",
                    "H": "Aucune de ces réponses"
                },
                "answer": "H",
                "explanation": "Tous les participants des deux groupes regardent exactement la même action litigieuse : il n'y a aucune variation de cette condition (ce n'est ni la VI qui est l'équipe supportée, ni la VD qui est le degré d'accord avec la décision). Il s'agit d'une constante du protocole expérimental (variable contrôlée), donc « Aucune de ces réponses ».",
                "option_explanations": {
                    "A": "Faux : tous les sujets regardent la même action litigieuse ; la VI inter-sujets nominale est l'équipe supportée (OM vs PSG).",
                    "B": "Faux : regarder l'action ne varie pas, ce n'est pas une variable indépendante.",
                    "C": "Faux : ce n'est pas une variable indépendante.",
                    "D": "Faux : ce n'est pas une variable indépendante.",
                    "E": "Faux : ce n'est pas ce qui est mesuré (VD).",
                    "F": "Faux : la VD ordinale est le score d'accord avec la décision de l'arbitre, pas le fait de regarder l'action.",
                    "G": "Faux : ce n'est pas la variable dépendante.",
                    "H": "Exact : le visionnage de l'action litigieuse est commun à tous les participants (constante expérimentale), ce n'est ni la VI ni la VD."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Pour cela, il fait regarder une action litigieuse d'un match opposant l'OM au PSG qui a conduit l'arbitre à siffler un pénalty en faveur du PSG. Il constitue deux groupes de 10 supporters (composés chacun de 5 hommes et 5 femmes), leur fait visionner l'action et leur pose la question suivante : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait ». Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "question": "La variable indépendante de cette étude est :",
                "options": {
                    "A": "Le sexe des participants",
                    "B": "Le score d'accord avec la décision de l'arbitre",
                    "C": "Le moment de la mesure avant et après l'action litigieuse",
                    "D": "L'équipe de foot supportée",
                    "E": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Comme l'indique le commentaire du corrigé officiel : « C'est le fait d'être supporter qui cause la perception ». L'équipe de football supportée (modalités : supporter de l'OM vs supporter du PSG) est donc la variable indépendante (VI).",
                "option_explanations": {
                    "A": "Faux : le sexe des participants est une variable contrôlée (5 hommes et 5 femmes dans chaque groupe).",
                    "B": "Faux : le score d'accord avec la décision de l'arbitre est la variable dépendante (VD).",
                    "C": "Faux : il n'y a qu'une seule mesure après le visionnage de l'action litigieuse.",
                    "D": "Exact : l'équipe de foot supportée (OM vs PSG) est le facteur explicatif dont on étudie l'impact sur la perception de l'arbitrage.",
                    "E": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Pour cela, il fait regarder une action litigieuse d'un match opposant l'OM au PSG qui a conduit l'arbitre à siffler un pénalty en faveur du PSG. Il constitue deux groupes de 10 supporters (composés chacun de 5 hommes et 5 femmes), leur fait visionner l'action et leur pose la question suivante : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait ». Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "question": "La variable indépendante est une variable :",
                "options": {
                    "A": "Repérée (= provoquée) inter",
                    "B": "Repérée (= invoquée) inter",
                    "C": "Manipulée (= provoquée) inter",
                    "D": "Manipulée (= invoquée) inter",
                    "E": "Manipulée (= repérée) inter",
                    "F": "Repérée (= invoquée) intra",
                    "G": "Manipulée (= provoquée) intra",
                    "H": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Commentaire du corrigé officiel : « On ne peut pas choisir qui sera supporter de l'OM ou qui sera supporter du PSG ». Il s'agit donc d'une caractéristique préexistante des sujets (variable repérée = invoquée), et les deux groupes de 10 supporters sont constitués de personnes différentes (plan inter-sujets).",
                "option_explanations": {
                    "A": "Faux : « repérée » est synonyme d'« invoquée » et non de « provoquée ».",
                    "B": "Exact : le fait de supporter l'OM ou le PSG est une caractéristique préexistante (repérée = invoquée) qui oppose deux groupes de participants distincts (inter-sujets).",
                    "C": "Faux : le chercheur ne peut pas imposer aléatoirement à quelqu'un d'être supporter de l'OM ou du PSG.",
                    "D": "Faux : « manipulée » et « invoquée » sont des antonymes.",
                    "E": "Faux : « manipulée » et « repérée » sont des antonymes.",
                    "F": "Faux : les supporters de l'OM et ceux du PSG forment deux groupes indépendants (inter), ce ne sont pas les mêmes individus (intra).",
                    "G": "Faux : ce n'est ni manipulé ni intra-sujets.",
                    "H": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Pour cela, il fait regarder une action litigieuse d'un match opposant l'OM au PSG qui a conduit l'arbitre à siffler un pénalty en faveur du PSG. Il constitue deux groupes de 10 supporters (composés chacun de 5 hommes et 5 femmes), leur fait visionner l'action et leur pose la question suivante : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait ». Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "question": "La variable dépendante de cette étude est :",
                "options": {
                    "A": "Le sexe des participants",
                    "B": "Le score d'accord avec la décision de l'arbitre",
                    "C": "Le moment de la mesure avant et après l'action litigieuse",
                    "D": "L'équipe de foot supportée",
                    "E": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Le score d'accord avec la décision de l'arbitre de siffler pénalty est la réponse mesurée chez les participants en fonction de leur équipe supportée : c'est la variable dépendante (VD).",
                "option_explanations": {
                    "A": "Faux : le sexe est une variable contrôlée.",
                    "B": "Exact : le score d'accord avec la décision de l'arbitre est la variable mesurée (l'effet étudié), soit la VD.",
                    "C": "Faux : il n'y a pas de mesure avant/après.",
                    "D": "Faux : l'équipe de foot supportée est la variable indépendante (VI).",
                    "E": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 1 (1.3) Échelles de mesure de la variable dépendante (nominale, ordinale, d'intervalles)",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Pour cela, il fait regarder une action litigieuse d'un match opposant l'OM au PSG qui a conduit l'arbitre à siffler un pénalty en faveur du PSG. Il constitue deux groupes de 10 supporters (composés chacun de 5 hommes et 5 femmes), leur fait visionner l'action et leur pose la question suivante : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait ». Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "question": "La variable dépendante renvoie à une variable :",
                "options": {
                    "A": "Ordinale",
                    "B": "Nominale",
                    "C": "Catégorique",
                    "D": "Dichotomique",
                    "E": "D'intervalles",
                    "F": "Ordinaire",
                    "G": "Inter-sujets",
                    "H": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Commentaire du corrigé officiel : « On peut classer les modalités par ordre croissant mais les écarts n'ont pas de sens numérique ». Une échelle de Likert en 5 modalités verbales d'accord est une variable ordinale.",
                "option_explanations": {
                    "A": "Exact : les 5 modalités d'accord peuvent être ordonnées de la plus faible à la plus forte sans que les intervalles entre modalités soient numériquement constants ; c'est une variable ordinale.",
                    "B": "Faux : les modalités sont hiérarchisées selon le degré d'accord, ce n'est pas purement nominal.",
                    "C": "Faux : terme générique non précis ici face à « ordinale ».",
                    "D": "Faux : l'échelle comporte 5 échelons et non 2.",
                    "E": "Faux : les écarts entre « Pas du tout », « Plutôt pas » et « Moyennement d'accord » n'ont pas de valeur métrique constante.",
                    "F": "Faux : piège orthographique (« ordinaire » au lieu d'« ordinale »).",
                    "G": "Faux : « inter-sujets » qualifie le plan de la VI, jamais l'échelle de la VD.",
                    "H": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 2 (2.1) Nature de l'hypothèse : unilatérale vs bilatérale",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Pour cela, il fait regarder une action litigieuse d'un match opposant l'OM au PSG qui a conduit l'arbitre à siffler un pénalty en faveur du PSG. Il constitue deux groupes de 10 supporters (composés chacun de 5 hommes et 5 femmes), leur fait visionner l'action et leur pose la question suivante : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait ». Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "question": "L'hypothèse que le chercheur émet est une hypothèse :",
                "options": {
                    "A": "Bilatérale",
                    "B": "Unilatérale",
                    "C": "Universelle",
                    "D": "Nulle",
                    "E": "Biaisée",
                    "F": "Contrôlée",
                    "G": "Controversée",
                    "H": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Commentaire du corrigé officiel : « Au regard de l'hypothèse du chercheur, on sait qui aura le score le plus élevé ». Le sens de la différence étant précisé (« plus en accord... que »), il s'agit d'une hypothèse unilatérale.",
                "option_explanations": {
                    "A": "Faux : une hypothèse bilatérale prédirait une différence d'accord entre les supporters des deux clubs sans préciser lesquels seraient les plus d'accord.",
                    "B": "Exact : le sens de l'effet est spécifié (score PSG > score OM), l'hypothèse est donc unilatérale.",
                    "C": "Faux : distracteur lexical.",
                    "D": "Faux : l'hypothèse du chercheur postule une différence (c'est l'hypothèse alternative H1), à l'opposé de l'hypothèse nulle H0.",
                    "E": "Faux : prédire un sens théorique n'est pas un biais statistique.",
                    "F": "Faux : ce sont les variables parasites qui sont contrôlées, pas l'hypothèse.",
                    "G": "Faux : distracteur.",
                    "H": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Pour cela, il fait regarder une action litigieuse d'un match opposant l'OM au PSG qui a conduit l'arbitre à siffler un pénalty en faveur du PSG. Il constitue deux groupes de 10 supporters (composés chacun de 5 hommes et 5 femmes), leur fait visionner l'action et leur pose la question suivante : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait ». Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "question": "L'hypothèse nulle (H0) de l'étude est :",
                "options": {
                    "A": "Regarder l'action du match n'a pas d'effet sur la perception de la décision de l'arbitre",
                    "B": "Soit µ1 la moyenne liée au score d'accord avec la décision de l'arbitre de la population parente des supporters de l'OM et µ2 la moyenne liée au score d'accord avec la décision de l'arbitre de la population parente des supporters du PSG : H0 : µ1 = µ2",
                    "C": "Soit µ1 la moyenne liée au score d'accord avec la décision de l'arbitre de la population parente des supporters de l'OM et µ2 la moyenne liée au score d'accord avec la décision de l'arbitre de la population parente des supporters du PSG : H0 : µ1 < µ2",
                    "D": "Le rang moyen des scores d'accord avec la décision de l'arbitre des supporters de l'OM ne diffère pas significativement du rang moyen des scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "E": "Le rang moyen des scores d'accord avec la décision de l'arbitre des supporters de l'OM diffère significativement du rang moyen des scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "F": "Le rang moyen des scores d'accord avec la décision de l'arbitre des supporters de l'OM est significativement moins élevé que le rang moyen des scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "G": "Les scores d'accord avec la décision de l'arbitre des supporters de l'OM sont significativement moins élevés que les scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "H": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Commentaire du corrigé officiel : « La VI est dichotomique et la VD est ordinale, on doit donc utiliser un test de Mann-Whitney. Pour ce test, l'hypothèse se formule sous forme de rangs moyens et l'hypothèse nulle correspond à l'idée d'égalité au niveau des populations ». H0 s'énonce donc : le rang moyen des scores d'accord des supporters de l'OM ne diffère pas significativement de celui des supporters du PSG.",
                "option_explanations": {
                    "A": "Faux : la VI est l'équipe supportée et non le fait de regarder l'action ; en outre H0 doit être formulée avec l'indicateur du test (les rangs moyens).",
                    "B": "Faux : piège majeur ! La formulation avec les moyennes µ1 = µ2 s'applique au t de Student (VD d'intervalles). Ici la VD est ordinale, on utilise Mann-Whitney qui compare des rangs moyens et non des moyennes.",
                    "C": "Faux : ni une hypothèse sur les moyennes µ, ni une inégalité (<) qui relève de H1.",
                    "D": "Exact : pour le test de Mann-Whitney (VI inter-sujets dichotomique + VD ordinale), l'hypothèse nulle H0 postule que le rang moyen des scores d'accord des supporters de l'OM ne diffère pas significativement de celui des supporters du PSG.",
                    "E": "Faux : « diffère significativement » correspond à une hypothèse alternative bilatérale (H1), pas à H0.",
                    "F": "Faux : « est significativement moins élevé » correspond à l'hypothèse alternative unilatérale (H1).",
                    "G": "Faux : parle des scores bruts au lieu des rangs moyens et formule H1 au lieu de H0.",
                    "H": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Pour cela, il fait regarder une action litigieuse d'un match opposant l'OM au PSG qui a conduit l'arbitre à siffler un pénalty en faveur du PSG. Il constitue deux groupes de 10 supporters (composés chacun de 5 hommes et 5 femmes), leur fait visionner l'action et leur pose la question suivante : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait ». Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "question": "L'hypothèse alternative (H1) de l'étude est :",
                "options": {
                    "A": "Soit µ1 la moyenne liée au score d'accord avec la décision de l'arbitre de la population parente des supporters de l'OM et µ2 la moyenne liée au score d'accord avec la décision de l'arbitre de la population parente des supporters du PSG : H0 : µ1 < µ2",
                    "B": "Le rang moyen des scores d'accord avec la décision de l'arbitre des supporters de l'OM ne diffère pas significativement du rang moyen des scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "C": "Le rang moyen des scores d'accord avec la décision de l'arbitre des supporters de l'OM diffère significativement du rang moyen des scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "D": "Le rang moyen des scores d'accord avec la décision de l'arbitre des supporters de l'OM est significativement plus élevé que le rang moyen des scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "E": "Le rang moyen des scores d'accord avec la décision de l'arbitre des supporters de l'OM est significativement moins élevé que le rang moyen des scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "F": "Le rang moyen des scores d'accord avec la décision de l'arbitre des supporters de l'OM est moins élevé que le rang moyen des scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "G": "Les scores d'accord avec la décision de l'arbitre des supporters de l'OM sont significativement moins élevés que les scores d'accord avec la décision de l'arbitre des supporters du PSG",
                    "H": "Aucune de ces réponses"
                },
                "answer": "E",
                "explanation": "Commentaire du corrigé officiel : « Ceux qui devraient avoir les plus gros scores sont les supporters du PSG... Leur rang moyen devrait donc être plus élevé que celui des supporters de l'OM ». Autrement dit, le rang moyen des supporters de l'OM est significativement moins élevé que le rang moyen des supporters du PSG.",
                "option_explanations": {
                    "A": "Faux : la VD étant ordinale, on ne formule pas H1 avec les moyennes µ1 et µ2 (et la proposition contient en plus la coquille « H0 : »).",
                    "B": "Faux : c'est l'hypothèse nulle H0.",
                    "C": "Faux : c'est une formulation bilatérale (« diffère significativement »), alors que l'hypothèse du chercheur est unilatérale.",
                    "D": "Faux : le sens est inversé ! Le pénalty étant sifflé en faveur du PSG, ce sont les supporters du PSG qui sont plus d'accord (et ceux de l'OM moins d'accord).",
                    "E": "Exact : pour le test de Mann-Whitney, H1 unilatérale postule que le rang moyen des scores d'accord des supporters de l'OM est significativement moins élevé que celui des supporters du PSG (avec le terme « significativement » qui renvoie à l'inférence sur les populations).",
                    "F": "Faux : il manque le terme « significativement » (ou la mention des populations parentes), ce qui réduirait l'énoncé à un simple constat descriptif sur l'échantillon.",
                    "G": "Faux : il manque la notion de « rang moyen » indispensable pour le test de Mann-Whitney.",
                    "H": "Faux : la réponse E est exacte."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 4 (4.3) Lecture des sorties Jamovi : sélection de la bonne ligne (Student, Welch ou Mann-Whitney)",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Il constitue deux groupes de 10 supporters (OM vs PSG), leur fait visionner l'action litigieuse et leur pose la question : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait » (VD ordinale). Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Descriptives</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3">Equipe supportée</th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Moyenne</th>
                          <th class="py-1.5 px-3 text-right">Médiane</th>
                          <th class="py-1.5 pl-3 text-right">Écart-type</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Degré d'accord</td><td class="py-1 px-3">Supporter de l'OM</td><td class="py-1 px-3 text-right">10</td><td class="py-1 px-3 text-right">2.10</td><td class="py-1 px-3 text-right">2.00</td><td class="py-1 pl-3 text-right">1.29</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">Supporter du PSG</td><td class="py-1.5 px-3 text-right">10</td><td class="py-1.5 px-3 text-right">3.60</td><td class="py-1.5 px-3 text-right">4.00</td><td class="py-1.5 pl-3 text-right">1.35</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Test t pour échantillons indépendants</div>
                    <table class="w-full max-w-2xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-3"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3 text-right">Statistique</th>
                          <th class="py-1.5 px-3 text-right">ddl</th>
                          <th class="py-1.5 px-3 text-right">p</th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 pl-3 text-right">Taille d'effet</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-3 font-medium">Degré d'accord</td><td class="py-1 px-3">t de Student</td><td class="py-1 px-3 text-right">-2.54</td><td class="py-1 px-3 text-right">18.0</td><td class="py-1 px-3 text-right">0.010</td><td class="py-1 px-3">d de Cohen</td><td class="py-1 pl-3 text-right">-1.14</td></tr>
                        <tr><td class="py-1 pr-3"></td><td class="py-1 px-3">t de Welch</td><td class="py-1 px-3 text-right">-2.52</td><td class="py-1 px-3 text-right">18.0</td><td class="py-1 px-3 text-right">0.020</td><td class="py-1 px-3">d de Cohen</td><td class="py-1 pl-3 text-right">-1.14</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-3"></td><td class="py-1.5 px-3">U de Mann-Whitney</td><td class="py-1.5 px-3 text-right">21.0</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 px-3 text-right">0.014</td><td class="py-1.5 px-3">Corrélation entre rangs bisériés</td><td class="py-1.5 pl-3 text-right">0.580</td></tr>
                      </tbody>
                    </table>
                    <div class="text-[11px] text-slate-700 mt-1">Note. H<sub>a</sub> μ<sub>Supporter de l'OM</sub> &lt; μ<sub>Supporter du PSG</sub></div>
                  </div>
                </div>
                """,
                "question": "Au regard des tableaux on peut en conclure que (2 points) :",
                "options": {
                    "A": "L'hypothèse du chercheur est validée car Statistique = -2.54",
                    "B": "L'hypothèse du chercheur est validée car Statistique = 21",
                    "C": "L'hypothèse du chercheur n'est pas validée car Statistique = 21",
                    "D": "L'hypothèse du chercheur est validée car p = .010",
                    "E": "L'hypothèse du chercheur est validée car p = .020",
                    "F": "L'hypothèse du chercheur est validée car p = .014",
                    "G": "L'hypothèse du chercheur n'est pas validée car p = .014",
                    "H": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "La VD étant ordinale (Q5), seul le test U de Mann-Whitney est pertinent parmi les trois lignes affichées par Jamovi. La valeur p associée au U de Mann-Whitney est p = .014. Comme p = .014 < .05 (et que la médiane du PSG 4.00 est supérieure à celle de l'OM 2.00), l'hypothèse du chercheur est validée car p = .014.",
                "option_explanations": {
                    "A": "Faux : le t de Student (-2.54) est inapproprié pour une VD ordinale et on conclut avec p.",
                    "B": "Faux : la décision sur sortie Jamovi se justifie par la valeur p = .014 (< .05) et non par la valeur brute U = 21 sans référence à la table.",
                    "C": "Faux : l'hypothèse est validée.",
                    "D": "Faux : p = .010 est la probabilité du t de Student, inapplicable ici car la VD est ordinale !",
                    "E": "Faux : p = .020 est la probabilité du t de Welch, inapplicable ici car la VD est ordinale !",
                    "F": "Exact : pour une VD ordinale en inter-sujets, on lit la ligne du U de Mann-Whitney où p = .014 (< .05), ce qui valide l'hypothèse du chercheur.",
                    "G": "Faux : puisque p = .014 < .05, on rejette H0 et l'hypothèse du chercheur est validée.",
                    "H": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 2 (2.3) Interprétation concrète de la décision statistique",
                "context_title": "Exercice 1 : Supporters OM vs PSG et décision de l'arbitre",
                "context": "Un chercheur voudrait savoir si le fait d'être supporter d'une équipe de football a un impact sur la perception des décisions de l'arbitre. Il constitue deux groupes de 10 supporters (OM vs PSG), leur fait visionner l'action litigieuse et leur pose la question : « L'arbitre a bien fait de siffler un pénalty : Pas du tout / Plutôt pas / Moyennement d'accord / Plutôt / Tout à fait » (VD ordinale). Il fait l'hypothèse que les supporters du PSG seront plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                "tables_html": """
                <div class="space-y-4 text-xs">
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Descriptives</div>
                    <table class="w-full max-w-lg text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-4"></th>
                          <th class="py-1.5 px-3">Equipe supportée</th>
                          <th class="py-1.5 px-3 text-right">N</th>
                          <th class="py-1.5 px-3 text-right">Moyenne</th>
                          <th class="py-1.5 px-3 text-right">Médiane</th>
                          <th class="py-1.5 pl-3 text-right">Écart-type</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-4 font-medium">Degré d'accord</td><td class="py-1 px-3">Supporter de l'OM</td><td class="py-1 px-3 text-right">10</td><td class="py-1 px-3 text-right">2.10</td><td class="py-1 px-3 text-right">2.00</td><td class="py-1 pl-3 text-right">1.29</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4"></td><td class="py-1.5 px-3">Supporter du PSG</td><td class="py-1.5 px-3 text-right">10</td><td class="py-1.5 px-3 text-right">3.60</td><td class="py-1.5 px-3 text-right">4.00</td><td class="py-1.5 pl-3 text-right">1.35</td></tr>
                      </tbody>
                    </table>
                  </div>
                  <div>
                    <div class="font-semibold text-slate-800 mb-1">Test t pour échantillons indépendants</div>
                    <table class="w-full max-w-2xl text-left border-collapse font-sans">
                      <thead>
                        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                          <th class="py-1.5 pr-3"></th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 px-3 text-right">Statistique</th>
                          <th class="py-1.5 px-3 text-right">ddl</th>
                          <th class="py-1.5 px-3 text-right">p</th>
                          <th class="py-1.5 px-3"></th>
                          <th class="py-1.5 pl-3 text-right">Taille d'effet</th>
                        </tr>
                      </thead>
                      <tbody class="text-slate-900">
                        <tr><td class="py-1 pr-3 font-medium">Degré d'accord</td><td class="py-1 px-3">t de Student</td><td class="py-1 px-3 text-right">-2.54</td><td class="py-1 px-3 text-right">18.0</td><td class="py-1 px-3 text-right">0.010</td><td class="py-1 px-3">d de Cohen</td><td class="py-1 pl-3 text-right">-1.14</td></tr>
                        <tr><td class="py-1 pr-3"></td><td class="py-1 px-3">t de Welch</td><td class="py-1 px-3 text-right">-2.52</td><td class="py-1 px-3 text-right">18.0</td><td class="py-1 px-3 text-right">0.020</td><td class="py-1 px-3">d de Cohen</td><td class="py-1 pl-3 text-right">-1.14</td></tr>
                        <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-3"></td><td class="py-1.5 px-3">U de Mann-Whitney</td><td class="py-1.5 px-3 text-right">21.0</td><td class="py-1.5 px-3 text-right"></td><td class="py-1.5 px-3 text-right">0.014</td><td class="py-1.5 px-3">Corrélation entre rangs bisériés</td><td class="py-1.5 pl-3 text-right">0.580</td></tr>
                      </tbody>
                    </table>
                    <div class="text-[11px] text-slate-700 mt-1">Note. H<sub>a</sub> μ<sub>Supporter de l'OM</sub> &lt; μ<sub>Supporter du PSG</sub></div>
                  </div>
                </div>
                """,
                "question": "Au regard des tableaux ci-dessus, cela signifie (2 points) :",
                "options": {
                    "A": "Que l'on accepte H0 : il n'y a pas de différence de perception de l'action entre les supporters de l'OM et ceux du PSG",
                    "B": "Que l'on accepte H0 : les supporters du PSG sont plus en accord avec la décision de l'arbitre que les supporters de l'OM",
                    "C": "Que l'on rejette H0 : il n'y a pas de différence de perception de l'action entre les supporters de l'OM et ceux du PSG",
                    "D": "Que l'on rejette H0 : il y a une différence de la perception de l'action entre les supporters de l'OM et ceux du PSG",
                    "E": "Que l'on rejette H0 : les supporters du PSG sont plus en accord avec la décision de l'arbitre que les supporters de l'OM",
                    "F": "Que l'on rejette H0 : les supporters du PSG sont moins en accord avec la décision de l'arbitre que les supporters de l'OM",
                    "G": "Que l'on ne peut pas rejeter H0 : il n'y a pas de différence de perception de l'action entre les supporters de l'OM et ceux du PSG",
                    "H": "Aucune de ces réponses"
                },
                "answer": "E",
                "explanation": "Commentaire du corrigé officiel : « Quand p < .05 on rejette H0 ; quand p > .05 on ne peut pas rejeter H0 ». Ici p = .014 < .05, donc on rejette H0 et on valide l'hypothèse unilatérale précise du chercheur : les supporters du PSG (Mdn = 4.00) sont significativement plus en accord avec la décision de l'arbitre que les supporters de l'OM (Mdn = 2.00).",
                "option_explanations": {
                    "A": "Faux : on ne dit jamais « on accepte H0 » et ici p < .05.",
                    "B": "Faux : rejeter H0 (et non accepter H0) permet de conclure à cet effet.",
                    "C": "Faux : rejeter H0 signifie au contraire qu'il existe une différence significative.",
                    "D": "Faux : cette conclusion reste bilatérale (« il y a une différence ») au lieu de conclure sur l'hypothèse unilatérale précise testée par le chercheur.",
                    "E": "Exact : p = .014 < .05 entraîne le rejet de H0 au profit de H1 : les supporters du PSG sont plus en accord avec la décision de l'arbitre que les supporters de l'OM.",
                    "F": "Faux : sens inversé par rapport aux résultats descriptifs (PSG : Mdn = 4.00 vs OM : Mdn = 2.00).",
                    "G": "Faux : avec p = .014 < .05, on rejette bien H0.",
                    "H": "Faux : la réponse E est exacte."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 2 : Réalité virtuelle et immersion dans un jeu vidéo",
                "context": "Un chercheur se demande si la réalité virtuelle a une influence sur l'immersion dans un jeu vidéo. Il crée deux groupes de 8 participants en les répartissant de façon à contrôler le genre et l'âge. Il les fait jouer pendant 30 minutes : un groupe joue avec un casque de réalité virtuelle (VR) tandis que l'autre joue sur un écran de télévision (TV). Chaque groupe est composé de 4 personnes habituées à jouer aux jeux vidéo et de 4 personnes non habituées. Après la session, il mesure leur immersion sur une échelle d'intervalle (plus le score augmente, plus ils se sentent immergés) et fait l'hypothèse que jouer en réalité virtuelle augmente l'immersion.",
                "question": "Dans cette étude, le fait de jouer en réalité virtuelle ou sur une télévision constitue :",
                "options": {
                    "A": "Une variable indépendante repérée (= provoquée)",
                    "B": "Une variable indépendante repérée (= invoquée)",
                    "C": "Une variable indépendante manipulée (= provoquée)",
                    "D": "Une variable indépendante manipulée (= invoquée)",
                    "E": "Une variable indépendante manipulée (= repérée)",
                    "F": "Une variable dépendante",
                    "G": "Une variable contrôlée",
                    "H": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Commentaire du corrigé officiel : « C'est le chercheur qui pour les besoins de l'étude impose les conditions de jeu ». La modalité de jeu (VR vs TV) est donc une variable indépendante manipulée, synonyme de provoquée.",
                "option_explanations": {
                    "A": "Faux : « repérée » signifie « invoquée » et non « provoquée ».",
                    "B": "Faux : le support de jeu (VR vs TV) n'est pas une caractéristique préexistante des sujets, c'est le chercheur qui leur assigne le casque VR ou l'écran TV.",
                    "C": "Exact : le support de jeu (VR vs TV) est la condition expérimentale assignée par le chercheur aux participants ; c'est une VI manipulée (= provoquée).",
                    "D": "Faux : « manipulée » et « invoquée » sont antonymes.",
                    "E": "Faux : « manipulée » et « repérée » sont antonymes.",
                    "F": "Faux : la variable dépendante est le degré d'immersion ressenti.",
                    "G": "Faux : c'est le facteur principal étudié (VI) et non une variable contrôlée.",
                    "H": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 2 : Réalité virtuelle et immersion dans un jeu vidéo",
                "context": "Un chercheur se demande si la réalité virtuelle a une influence sur l'immersion dans un jeu vidéo. Il crée deux groupes de 8 participants en les répartissant de façon à contrôler le genre et l'âge. Il les fait jouer pendant 30 minutes : un groupe joue avec un casque de réalité virtuelle (VR) tandis que l'autre joue sur un écran de télévision (TV). Chaque groupe est composé de 4 personnes habituées à jouer aux jeux vidéo et de 4 personnes non habituées. Après la session, il mesure leur immersion sur une échelle d'intervalle (plus le score augmente, plus ils se sentent immergés) et fait l'hypothèse que jouer en réalité virtuelle augmente l'immersion.",
                "question": "Dans cette étude, le fait d'être habitué à jouer ou non au jeu vidéo constitue :",
                "options": {
                    "A": "Une variable indépendante repérée (= provoquée)",
                    "B": "Une variable indépendante repérée (= invoquée)",
                    "C": "Une variable indépendante manipulée (= provoquée)",
                    "D": "Une variable indépendante manipulée (= invoquée)",
                    "E": "Une variable indépendante manipulée (= repérée)",
                    "F": "Une variable dépendante",
                    "G": "Une variable contrôlée",
                    "H": "Aucune de ces réponses"
                },
                "answer": "G",
                "explanation": "Commentaire du corrigé officiel : « Le chercheur ne fait pas d'hypothèse sur l'impact de cette variable. Il cherche juste à contrôler son effet en la maintenant constante dans les deux conditions » (4 habitués et 4 non-habitués dans chaque groupe). C'est donc une variable contrôlée (tout comme le genre et l'âge).",
                "option_explanations": {
                    "A": "Faux : ce n'est pas une VI et la terminologie est contradictoire.",
                    "B": "Faux : bien que l'habitude de jeu soit une caractéristique préexistante, le chercheur ne teste pas son effet : il l'équilibre dans chaque groupe (4 et 4) pour neutraliser son influence.",
                    "C": "Faux : ce n'est ni manipulé ni une VI.",
                    "D": "Faux : terminologie contradictoire.",
                    "E": "Faux : terminologie contradictoire.",
                    "F": "Faux : la VD est le score d'immersion.",
                    "G": "Exact : en répartissant équitablement 4 joueurs habitués et 4 non-habitués dans chaque condition, le chercheur neutralise ce facteur parasite : c'est une variable contrôlée.",
                    "H": "Faux : la réponse G est exacte."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 3 (3.2) Interprétation du test de normalité de Shapiro-Wilk",
                "context_title": "Exercice 2 : Réalité virtuelle et immersion dans un jeu vidéo",
                "context": "Un chercheur se demande si la réalité virtuelle a une influence sur l'immersion dans un jeu vidéo. Il crée deux groupes de 8 participants (casque VR vs écran TV). Après 30 minutes de jeu, il mesure leur immersion sur une échelle d'intervalle (plus le score augmente, plus ils se sentent immergés) et fait l'hypothèse que jouer en réalité virtuelle augmente l'immersion.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Descriptives (Degré d'immersion)</div>
                  <table class="w-full max-w-md text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3">Modalité</th>
                        <th class="py-1.5 px-3 text-right">VR</th>
                        <th class="py-1.5 pl-3 text-right">TV</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr><td class="py-1 pr-4 font-medium">N</td><td class="py-1 px-3">Degré d'immersion</td><td class="py-1 px-3 text-right">8</td><td class="py-1 pl-3 text-right">8</td></tr>
                      <tr><td class="py-1 pr-4 font-medium">Moyenne</td><td class="py-1 px-3">Degré d'immersion</td><td class="py-1 px-3 text-right">3.88</td><td class="py-1 pl-3 text-right">2.63</td></tr>
                      <tr><td class="py-1 pr-4 font-medium">Médiane</td><td class="py-1 px-3">Degré d'immersion</td><td class="py-1 px-3 text-right">4.00</td><td class="py-1 pl-3 text-right">3.00</td></tr>
                      <tr><td class="py-1 pr-4 font-medium">Écart-type</td><td class="py-1 px-3">Degré d'immersion</td><td class="py-1 px-3 text-right">1.13</td><td class="py-1 pl-3 text-right">1.19</td></tr>
                      <tr><td class="py-1 pr-4 font-medium">W de Shapiro-Wilk</td><td class="py-1 px-3">Degré d'immersion</td><td class="py-1 px-3 text-right">0.882</td><td class="py-1 pl-3 text-right">0.875</td></tr>
                      <tr class="border-b-2 border-slate-800"><td class="py-1.5 pr-4 font-medium">Valeur p de Shapiro-Wilk</td><td class="py-1.5 px-3">Degré d'immersion</td><td class="py-1.5 px-3 text-right">0.197</td><td class="py-1.5 pl-3 text-right">0.168</td></tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard du tableau ci-dessus, on peut conclure que :",
                "options": {
                    "A": "Les variances sont homogènes car W = .88 et W = .875",
                    "B": "Les variances ne sont pas homogènes car W = .88 et W = .875",
                    "C": "Les variances sont homogènes car p = .197 et p = .168",
                    "D": "Les variances ne sont pas homogènes car p = .197 et p = .168",
                    "E": "La normalité des distributions est vérifiée car W = .88 et W = .875",
                    "F": "La normalité des distributions est vérifiée car p = .197 et p = .168",
                    "G": "La normalité des distributions n'est pas vérifiée car W = .88 et W = .875",
                    "H": "La normalité des distributions n'est pas vérifiée car p = .197 et p = .168"
                },
                "answer": "F",
                "explanation": "Commentaire du corrigé officiel : « Quand p > .05 la distribution est normale ». Les valeurs p du test de Shapiro-Wilk pour les conditions VR (p = .197) et TV (p = .168) étant toutes deux supérieures à .05, la normalité des distributions est vérifiée.",
                "option_explanations": {
                    "A": "Faux : Shapiro-Wilk teste la normalité des distributions et non l'homogénéité des variances.",
                    "B": "Faux : Shapiro-Wilk ne teste pas l'homogénéité des variances.",
                    "C": "Faux : p = .197 et p = .168 sont les p-values de Shapiro-Wilk (normalité), pas du test de Levene.",
                    "D": "Faux : confusion entre normalité et homogénéité des variances.",
                    "E": "Faux : la conclusion est juste, mais ce sont les valeurs p (.197 et .168 > .05) et non les statistiques W qui justifient que la condition est vérifiée.",
                    "F": "Exact : les deux valeurs p de Shapiro-Wilk (p = .197 et p = .168) sont supérieures à .05, ce qui valide la normalité des deux distributions.",
                    "G": "Faux : la normalité est vérifiée.",
                    "H": "Faux : c'est lorsque p < .05 que la normalité n'est pas vérifiée ; ici .197 et .168 sont supérieurs à .05."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 3 (3.2) Interprétation du test d'homogénéité des variances de Levene",
                "context_title": "Exercice 2 : Réalité virtuelle et immersion dans un jeu vidéo",
                "context": "Un chercheur se demande si la réalité virtuelle a une influence sur l'immersion dans un jeu vidéo. Il crée deux groupes de 8 participants (casque VR vs écran TV). Après 30 minutes de jeu, il mesure leur immersion sur une échelle d'intervalle et fait l'hypothèse que jouer en réalité virtuelle augmente l'immersion.",
                "tables_html": """
                <div class="space-y-2 text-xs">
                  <div class="font-semibold text-slate-800">Homogeneity of Variances Tests</div>
                  <table class="w-full max-w-lg text-left border-collapse font-sans">
                    <thead>
                      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
                        <th class="py-1.5 pr-4"></th>
                        <th class="py-1.5 px-3"></th>
                        <th class="py-1.5 px-3 text-right">F</th>
                        <th class="py-1.5 px-3 text-right">df</th>
                        <th class="py-1.5 px-3 text-right">df2</th>
                        <th class="py-1.5 pl-3 text-right">p</th>
                      </tr>
                    </thead>
                    <tbody class="text-slate-900">
                      <tr class="border-b-2 border-slate-800">
                        <td class="py-1.5 pr-4 font-medium">Degré d'immersion</td>
                        <td class="py-1.5 px-3">Levene's</td>
                        <td class="py-1.5 px-3 text-right">0.0468</td>
                        <td class="py-1.5 px-3 text-right">1</td>
                        <td class="py-1.5 px-3 text-right">14</td>
                        <td class="py-1.5 pl-3 text-right">0.832</td>
                      </tr>
                    </tbody>
                  </table>
                </div>
                """,
                "question": "Au regard du tableau ci-dessus, on peut conclure que :",
                "options": {
                    "A": "Les variances sont homogènes car F = 0.0468",
                    "B": "Les variances sont homogènes car p = .832",
                    "C": "Les variances ne sont pas homogènes car F = 0.0468",
                    "D": "Les variances ne sont pas homogènes car p = .832",
                    "E": "La normalité des distributions est vérifiée car F = 0.0468",
                    "F": "La normalité des distributions est vérifiée car p = .832",
                    "G": "La normalité des distributions n'est pas vérifiée car F = 0.0468",
                    "H": "La normalité des distributions n'est pas vérifiée car p = .832"
                },
                "answer": "B",
                "explanation": "Commentaire du corrigé officiel : « Quand p > .05 les variances sont homogènes (c'est-à-dire égales au niveau des populations parentes) ». Au test de Levene, p = .832 > .05, donc les variances sont homogènes.",
                "option_explanations": {
                    "A": "Faux : on justifie l'homogénéité des variances par la valeur p (.832 > .05) et non par la statistique F.",
                    "B": "Exact : la valeur p associée au test de Levene est p = .832 (> .05), ce qui permet de conclure que les variances des deux groupes sont homogènes.",
                    "C": "Faux : les variances sont homogènes.",
                    "D": "Faux : p = .832 étant supérieur à .05, l'homogénéité des variances est respectée (elles ne sont hétérogènes que si p < .05).",
                    "E": "Faux : le test de Levene évalue l'homogénéité des variances, pas la normalité des distributions.",
                    "F": "Faux : confusion entre test de Levene et test de Shapiro-Wilk.",
                    "G": "Faux : confusion entre Levene et Shapiro-Wilk.",
                    "H": "Faux : confusion entre Levene et Shapiro-Wilk."
                }
            },
            {
                "q_num": 15,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique approprié",
                "context_title": "Exercice 2 : Réalité virtuelle et immersion dans un jeu vidéo",
                "context": "Un chercheur se demande si la réalité virtuelle a une influence sur l'immersion dans un jeu vidéo. Il crée deux groupes indépendants de 8 participants (casque VR vs écran TV) et mesure leur immersion sur une échelle d'intervalle. Il fait l'hypothèse que jouer en réalité virtuelle augmente l'immersion.\n(Rappel des vérifications : Shapiro-Wilk p = .197 et p = .168 → normalité vérifiée ; Levene p = .832 → homogénéité des variances vérifiée).",
                "question": "Pour vérifier l'hypothèse du chercheur, il convient de calculer :",
                "options": {
                    "A": "Le t de Student pour échantillons indépendants",
                    "B": "Le t de Student pour échantillons appariés",
                    "C": "Le t de Student pour échantillon unique",
                    "D": "Le test de Levene",
                    "E": "Le test de Shapiro-Wilk",
                    "F": "Le test de Wilcoxon pour échantillons indépendants",
                    "G": "Le test de Mann-Whitney",
                    "H": "Le d de Cohen"
                },
                "answer": "A",
                "explanation": "Commentaire du corrigé officiel : « Tous les critères sont vérifiés : la normalité et l'homogénéité des variances, la VI est inter dichotomique et la VD d'intervalles ». Le test approprié est donc le t de Student pour échantillons indépendants.",
                "option_explanations": {
                    "A": "Exact : VI dichotomique inter-sujets (2 groupes de 8) + VD d'intervalles + normalité vérifiée (Shapiro-Wilk p > .05) + variances homogènes (Levene p > .05) = t de Student pour échantillons indépendants.",
                    "B": "Faux : les deux groupes (VR et TV) sont composés de participants différents (échantillons indépendants et non appariés).",
                    "C": "Faux : on compare deux groupes expérimentaux entre eux, et non un groupe unique à une norme.",
                    "D": "Faux : le test de Levene sert uniquement à vérifier l'homogénéité des variances, pas l'hypothèse du chercheur.",
                    "E": "Faux : le test de Shapiro-Wilk sert uniquement à vérifier la normalité des distributions.",
                    "F": "Faux : le test de Wilcoxon s'applique à des échantillons appariés (et ici les conditions paramétriques sont réunies).",
                    "G": "Faux : les conditions d'application du test paramétrique (normalité et homogénéité) étant vérifiées sur une VD d'intervalles, on utilise le t de Student et non le test non paramétrique de Mann-Whitney.",
                    "H": "Faux : le d de Cohen mesure la taille de l'effet en complément du test t, il ne teste pas la significativité de l'hypothèse."
                }
            },
            {
                "q_num": 16,
                "theme": "Ch. 4 (4.2) Lecture de la table critique du t de Student et prise de décision",
                "context_title": "Exercice 2 : Réalité virtuelle et immersion dans un jeu vidéo",
                "context": "Un chercheur compare l'immersion (échelle d'intervalle) de deux groupes indépendants de 8 participants (n₁ = 8 en VR et n₂ = 8 sur TV) et fait l'hypothèse unilatérale que jouer en réalité virtuelle augmente l'immersion. Les conditions d'application du t de Student pour échantillons indépendants sont vérifiées.",
                "question": "La valeur calculée du test est comprise entre 2 et 2.5 (t ≈ 2.15). Au seuil α = .05, la valeur de la table du t de Student est égale à :",
                "options": {
                    "A": "1.761",
                    "B": "1.753",
                    "C": "1.746",
                    "D": "2.145",
                    "E": "2.131",
                    "F": "2.120",
                    "G": "15",
                    "H": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Commentaire du corrigé officiel : « Prendre la table du t de Student et la valeur à l'intersection du .05 en unilatéral et du degré de liberté de 14 car ddl = n1 + n2 - 2 soit 8 + 8 - 2 = 14 ». Pour ddl = 14 et α = .05 en unilatéral, la table du t de Student donne t_table = 1.761.",
                "option_explanations": {
                    "A": "Exact : ddl = n1 + n2 - 2 = 8 + 8 - 2 = 14. L'hypothèse étant unilatérale (« augmente l'immersion »), on lit à ddl = 14 et α = .05 unilatéral la valeur critique 1.761.",
                    "B": "Faux : 1.753 correspond à ddl = 15 en unilatéral (erreur de calcul du ddl : n1 + n2 - 1 au lieu de n1 + n2 - 2).",
                    "C": "Faux : 1.746 correspond à ddl = 16 en unilatéral (erreur consistant à prendre N = 8 + 8 = 16 sans soustraire 2).",
                    "D": "Faux : 2.145 correspond à ddl = 14 en test bilatéral, or ici l'hypothèse (« augmente l'immersion ») est unilatérale !",
                    "E": "Faux : 2.131 correspond à ddl = 15 en bilatéral.",
                    "F": "Faux : 2.120 correspond à ddl = 16 en bilatéral.",
                    "G": "Faux : valeur issue d'une table non paramétrique (Mann-Whitney / Wilcoxon).",
                    "H": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 17,
                "theme": "Ch. 4 (4.2) Lecture de la table critique du t de Student et prise de décision",
                "context_title": "Exercice 2 : Réalité virtuelle et immersion dans un jeu vidéo",
                "context": "Un chercheur compare l'immersion (échelle d'intervalle) de deux groupes indépendants de 8 participants (n₁ = 8 en VR et n₂ = 8 sur TV) et fait l'hypothèse unilatérale que jouer en réalité virtuelle augmente l'immersion. Pour ce t de Student à échantillons indépendants (ddl = 14), la valeur calculée du test est comprise entre 2 et 2.5 et la valeur critique de la table à α = .05 est t_table = 1.761.",
                "question": "On peut donc en conclure que (2 points) :",
                "options": {
                    "A": "On ne rejette pas H0 avec une « probabilité de se tromper » inférieure à α = .05",
                    "B": "On ne rejette pas H0 avec une « probabilité de se tromper » supérieure à α = .05",
                    "C": "On accepte H0 avec une « probabilité de se tromper » inférieure à α = .05",
                    "D": "On accepte H0 avec une « probabilité de se tromper » supérieure à α = .05",
                    "E": "On rejette H0 avec une « probabilité de se tromper » supérieure à α = .05",
                    "F": "On rejette H0 avec une « probabilité de se tromper » inférieure à α = .05",
                    "G": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Commentaire du corrigé officiel : « t calculé > t table donc on rejette H0 et quand on rejette H0 on est toujours avec une probabilité inférieure à .05 ». En effet, comme t_calculé (entre 2 et 2.5) > t_table (1.761), la probabilité p d'obtenir une telle différence par hasard sous H0 est inférieure au seuil α = .05 : on rejette H0.",
                "option_explanations": {
                    "A": "Faux : puisque t_calculé > t_table, on rejette H0.",
                    "B": "Faux : t_calculé (entre 2 et 2.5) dépasse la valeur critique (1.761), donc la différence est significative et on rejette H0.",
                    "C": "Faux : on ne dit jamais « on accepte H0 » et ici on rejette H0.",
                    "D": "Faux : on ne dit jamais « on accepte H0 ».",
                    "E": "Faux : on ne rejette H0 que lorsque la probabilité de se tromper (p) est inférieure à α = .05, jamais lorsqu'elle est supérieure.",
                    "F": "Exact : |t_calculé| (> 2) étant supérieur à t_table (1.761), on rejette H0 avec une probabilité de se tromper inférieure à α = .05.",
                    "G": "Faux : la réponse F est exacte."
                }
            }
        ]
    }
]
