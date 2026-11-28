# -*- coding: utf-8 -*-
"""
UE 303 - Statistiques en Psychologie
Exams Data Part 3:
7. Entraînement Intensif – Cas Similaires aux Annales (S. Perrissol) (20 QCM)
"""

EXAMS_PART3 = [
    # =========================================================================
    # 7. Entraînement Intensif – Cas Similaires aux Annales (S. Perrissol)
    # =========================================================================
    {
        "document": "Entraînement Intensif – Cas Similaires aux Annales (S. Perrissol)",
        "source": "PY00303T-SI_26-27-R-IRIS.pdf (Cas inédits type examen)",
        "c_type": "syllabus",
        "c_src": "PDF du cours",
        "c_detail": "PY00303T-SI_26-27-R-IRIS.pdf (Polycopié officiel S. Perrissol)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "question": "[Cas 1 : Clips vidéo et appréciation musicale — Cours section 5.1] Un chercheur s'intéresse à l'impact des clips vidéo chez les hommes dans leur appréciation des chansons. Il crée deux conditions expérimentales : dans la première, il demande à 14 hommes de donner leur attitude sur une échelle d'intervalle à l'égard de la chanson « Can't remember to forget you » après une écoute sur un lecteur audio. Dans la seconde condition, il mesure de la même manière l'attitude d'un autre groupe de 15 hommes à qui il a fait regarder le clip vidéo. Le chercheur voudrait vérifier que lorsqu'ils ont vu le clip, les hommes évaluent la chanson plus favorablement que lorsqu'ils ont seulement entendu la chanson. Dans cette étude, la condition de découverte de la chanson (audio vs clip vidéo) constitue :",
                "options": {
                    "A": "Une variable indépendante repérée (= provoquée) inter-sujets",
                    "B": "Une variable indépendante repérée (= invoquée) inter-sujets",
                    "C": "Une variable indépendante manipulée (= provoquée) inter-sujets",
                    "D": "Une variable indépendante manipulée (= invoquée) inter-sujets",
                    "E": "Une variable indépendante manipulée (= provoquée) intra-sujets",
                    "F": "Une variable dépendante d'intervalles",
                    "G": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Comme l'explique l'encadré de correction de la page 5 du cours : « La variable indépendante est la condition d'écoute du clip. Cette variable nominale est dichotomique (= 2 modalités). Les échantillons sont indépendants (inter-sujets) puisque les participants ne sont que dans une seule condition expérimentale. La variable indépendante est manipulée (= provoquée) car on attribue aux participants la condition expérimentale dans laquelle ils se trouvent ».",
                "option_explanations": {
                    "A": "Faux : « repérée » signifie « invoquée » et non « provoquée », et ici la condition est manipulée par le chercheur.",
                    "B": "Faux : le chercheur assigne lui-même les participants à la condition audio ou clip vidéo ; la variable est donc manipulée (= provoquée) et non repérée (= invoquée).",
                    "C": "Exact : le chercheur impose la condition audio ou vidéo (VI manipulée = provoquée) à deux groupes d'hommes distincts (plan inter-sujets = échantillons indépendants).",
                    "D": "Faux : « manipulée » et « invoquée » sont des antonymes.",
                    "E": "Faux : les participants ne passent qu'une seule condition (14 hommes en audio, 15 autres hommes en vidéo), il s'agit donc d'un plan inter-sujets et non intra-sujets.",
                    "F": "Faux : la variable dépendante d'intervalles est le score d'attitude envers la chanson.",
                    "G": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "question": "[Cas 1 : Clips vidéo et appréciation musicale] Dans cette même expérience où le chercheur recrute uniquement des participants de sexe masculin (14 hommes dans la condition audio et 15 hommes dans la condition clip vidéo), le sexe des participants constitue :",
                "options": {
                    "A": "Une variable indépendante repérée (= invoquée)",
                    "B": "Une variable indépendante manipulée (= provoquée)",
                    "C": "Une variable dépendante nominale",
                    "D": "Une variable contrôlée",
                    "E": "Une variable parasite aléatoire",
                    "F": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "En ne sélectionnant que des hommes dans les deux groupes expérimentaux, le chercheur maintient la variable sexe constante afin de neutraliser son influence éventuelle sur l'appréciation du clip : il s'agit d'une variable contrôlée.",
                "option_explanations": {
                    "A": "Faux : le sexe ne varie pas dans l'étude (il n'y a que des hommes) et le chercheur ne teste aucune hypothèse comparative entre hommes et femmes.",
                    "B": "Faux : le sexe n'est ni manipulé ni une VI de l'étude.",
                    "C": "Faux : la VD est l'appréciation de la chanson.",
                    "D": "Exact : maintenir une caractéristique constante (ici recruter uniquement des hommes) dans toutes les conditions expérimentales fait de cette caractéristique une variable contrôlée.",
                    "E": "Faux : puisqu'elle est maintenue constante, elle est contrôlée et non laissée aléatoire.",
                    "F": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 4 (4.3) Lecture des sorties Jamovi : sélection de la bonne ligne (Student, Welch ou Mann-Whitney)",
                "question": "[Cas 2 : Sommeil et vigilance cognitive — Cas du t de Welch] Un chercheur compare le score de vigilance cognitive (échelle d'intervalles de 0 à 100) entre un groupe de 20 étudiants ayant dormi 8 heures (M = 74.2, SD = 6.1) et un groupe de 20 étudiants privés de sommeil (M = 61.5, SD = 14.8). Il fait l'hypothèse que la privation de sommeil diminue la vigilance. Les sorties Jamovi indiquent :\n- Shapiro-Wilk : groupe 8h (W = 0.96, p = .540) ; groupe privé de sommeil (W = 0.94, p = .245)\n- Homogeneity of Variances Test (Levene's) : F = 11.42, df = 1, df2 = 38, p = 0.002\n- Independent Samples T-Test :\n  • Student's t : Statistic = 3.56, df = 38.0, p < .001, d = 1.13\n  • Welch's t : Statistic = 3.56, df = 25.2, p = 0.001, d = 1.13\n  • Mann-Whitney U : Statistic = 88.0, p = 0.002, rrb = 0.56\nPour tester l'hypothèse du chercheur et rapporter le résultat, quel test doit-on retenir ?",
                "options": {
                    "A": "Le t de Student classique car la normalité des distributions est vérifiée (p = .540 et p = .245)",
                    "B": "Le t de Welch car la normalité est vérifiée mais les variances ne sont pas homogènes (p = .002 au test de Levene)",
                    "C": "Le U de Mann-Whitney car le test de Levene est significatif (p = .002 < .05)",
                    "D": "Le t de Welch car la normalité des distributions n'est pas vérifiée (p = .002)",
                    "E": "Le test de rang de Wilcoxon car les variances sont hétérogènes",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Comme l'explique la page 26 du cours (« Que faire dans le cas où les variances ne seraient pas homogènes ? ») : la VD est d'intervalles et la normalité est vérifiée dans les deux groupes (Shapiro-Wilk p = .540 > .05 et p = .245 > .05). En revanche, au test de Levene, p = .002 < .05, ce qui signifie que les variances ne sont PAS homogènes (elles sont hétérogènes). Dans ce cas précis, on applique la formule corrigée du t de Student : le t de Welch (deuxième ligne du tableau Jamovi, avec df = 25.2).",
                "option_explanations": {
                    "A": "Faux : le t de Student classique exige à la fois la normalité ET l'homogénéité des variances. Or ici le test de Levene donne p = .002 < .05 (variances hétérogènes).",
                    "B": "Exact : lorsque la VD est d'intervalles et normale (Shapiro-Wilk p > .05) mais que l'homogénéité des variances est violée (Levene p = .002 < .05), on utilise le t de Welch.",
                    "C": "Faux : lorsque seule l'homogénéité des variances est violée (et que la normalité est respectée), le cours préconise de lire la ligne du t de Welch et non de passer au Mann-Whitney.",
                    "D": "Faux : p = .002 est le résultat du test de Levene (homogénéité des variances) et non de Shapiro-Wilk (la normalité est bien vérifiée avec p = .540 et .245).",
                    "E": "Faux : Wilcoxon s'applique à des échantillons appariés.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 4 (4.4) Rédaction des conclusions aux normes APA",
                "question": "[Cas 2 : Sommeil et vigilance cognitive — Rédaction APA avec t de Welch] À partir des données de la question précédente (Groupe 8h : M = 74.2, SD = 6.1 ; Groupe privé de sommeil : M = 61.5, SD = 14.8 ; Welch's t : Statistic = 3.56, df = 25.2, p = 0.001, d de Cohen = 1.13), quelle est la conclusion rédigée conformément aux normes APA ?",
                "options": {
                    "A": "Les étudiants ayant dormi 8h ont un niveau moyen de vigilance significativement supérieur (M = 74.2, SD = 6.1) à celui des étudiants privés de sommeil (M = 61.5, SD = 14.8), t(38) = 3.56, p < .001, d = 1.13",
                    "B": "Les étudiants ayant dormi 8h ont un niveau moyen de vigilance significativement supérieur (M = 74.2, SD = 6.1) à celui des étudiants privés de sommeil (M = 61.5, SD = 14.8), t(25.2) = 3.56, p = .001, d = 1.13",
                    "C": "Les étudiants ayant dormi 8h ont un niveau moyen de vigilance significativement supérieur (M = 74.2, SD = 6.1) à celui des étudiants privés de sommeil (M = 61.5, SD = 14.8), t(25.2) = 3.56, p = 0.001, d = 1.13",
                    "D": "Les étudiants ayant dormi 8h ne se différencient pas significativement (M = 74.2, SD = 6.1) des étudiants privés de sommeil (M = 61.5, SD = 14.8), t(25.2) = 3.56, p = .001, d = 1.13",
                    "E": "Les étudiants ayant dormi 8h ont un niveau médian de vigilance significativement supérieur à celui des étudiants privés de sommeil, U = 88.0, p = .002, rrb = .56",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Avec le t de Welch, on rapporte le degré de liberté décimal fourni par la ligne Welch's t de Jamovi : t(25.2) = 3.56. Aux normes APA (cours page 25), comme la valeur p ne peut jamais dépasser 1, on l'écrit sans le zéro avant le point : p = .001 (et non p = 0.001), contrairement au d de Cohen qui peut dépasser 1 et s'écrit d = 1.13.",
                "option_explanations": {
                    "A": "Faux : rapporte le degré de liberté du t de Student classique (38) au lieu de celui du t de Welch (25.2) alors que les variances sont hétérogènes.",
                    "B": "Exact : rapporte les moyennes et écarts-types des deux groupes, le degré de liberté corrigé de Welch t(25.2) = 3.56, la probabilité sans zéro initial p = .001 et la taille d'effet d = 1.13.",
                    "C": "Faux : selon les normes APA rappelées p. 25 du cours, pour toute statistique bornée entre 0 et 1 (comme p ou r), on ne met pas de 0 devant le point décimal (il faut écrire p = .001 et non p = 0.001).",
                    "D": "Faux : conclut à une absence de différence alors que p = .001 < .05.",
                    "E": "Faux : utilise Mann-Whitney au lieu du t de Welch.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 4 (4.4) Calcul et interprétation de la taille d'effet (d de Cohen et rrb)",
                "context_title": "📧 Info officielle de l'enseignant (S. Perrissol) — Tailles d'effet",
                "context": "Note officielle : Les éléments relatifs au CALCUL des tailles d'effet (les 3 d de Cohen et les 2 rrb) sont retirés du programme. Il faut en revanche être capable de les présenter aux normes APA à partir des tableaux de Jamovi (penser à enlever le signe négatif) et de les analyser (taille d'effet petite, moyenne ou grande).",
                "question": "[Taille de l'effet : d de Cohen pour échantillons indépendants — Cours section 5.1.8] Un chercheur compare l'estime de soi (VD d'intervalles) de deux groupes indépendants de même effectif (n1 = 20 et n2 = 20). Le groupe 1 obtient une moyenne M1 = 30.0 (SD1 = 4.0) et le groupe 2 obtient une moyenne M2 = 36.0 (SD2 = 6.0). La différence est significative (p = .001) et Jamovi affiche Cohen's d = -1.20. Aux normes APA, quelle est la valeur à rapporter pour le d de Cohen et comment qualifie-t-on cette taille d'effet ?",
                "options": {
                    "A": "d = -1.20 ; taille d'effet petite",
                    "B": "d = 0.60 ; taille d'effet moyenne",
                    "C": "d = 1.20 ; taille d'effet grande (importante)",
                    "D": "d = 0.30 ; taille d'effet petite",
                    "E": "d = 6.00 ; taille d'effet grande",
                    "F": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Lorsque n1 = n2 (cours page 26), la formule du d de Cohen est : d = |M1 - M2| / [(SD1 + SD2) / 2].\nIci : |30.0 - 36.0| = |-6.0| = 6.0 (en valeur absolue positive), et (4.0 + 6.0) / 2 = 5.0.\nD'où d = 6.0 / 5.0 = 1.20.\nSelon les seuils de Cohen (cours p. 27 : petit [0.20 ; 0.50[, moyen [0.50 ; 0.80[, grand ≥ 0.80), d = 1.20 correspond à une taille d'effet grande (importante).",
                "option_explanations": {
                    "A": "Faux : le d de Cohen s'exprime toujours en valeur absolue positive (|M1 - M2|), donc d = +1.20 et l'effet est grand.",
                    "B": "Faux : erreur de calcul consistant à diviser par la somme des écarts-types (10) sans la diviser par 2.",
                    "C": "Exact : d = |30 - 36| / [(4 + 6)/2] = 6 / 5 = 1.20. Comme d ≥ 0.80, il s'agit d'une taille d'effet grande (importante).",
                    "D": "Faux : erreur de calcul.",
                    "E": "Faux : 6.00 est la différence brute entre les moyennes |M1 - M2| avant division par l'écart-type moyen (5.0).",
                    "F": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 5 (5.1) t de Student pour échantillons appariés et rédaction aux normes APA",
                "context_title": "📧 Info officielle de l'enseignant (S. Perrissol) — Tailles d'effet",
                "context": "Note officielle : Les éléments relatifs au CALCUL des tailles d'effet (les 3 d de Cohen et les 2 rrb) sont retirés du programme. Il faut en revanche être capable de les présenter aux normes APA à partir des tableaux de Jamovi (penser à enlever le signe négatif) et de les analyser (taille d'effet petite, moyenne ou grande).",
                "question": "[Taille de l'effet : d de Cohen pour échantillons appariés — Cours section 5.3.5] Dans une étude en mesures répétées portant sur N = 25 participants, le tableau Jamovi du test t de Student pour échantillons appariés affiche : Student's t = -2.50, df = 24.0, p = 0.010, Cohen's d = -0.50. Comment doit-on rapporter et interpréter ce d de Cohen aux normes APA ?",
                "options": {
                    "A": "d = -0.50",
                    "B": "d = 0.10",
                    "C": "d = 0.50",
                    "D": "d = 0.51",
                    "E": "d = 2.50",
                    "F": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Comme indiqué à la page 36 du cours, pour le t de Student à échantillons appariés, le d de Cohen se calcule par la formule : d = |t| / √N (avec N = nombre de participants, et en prenant toujours la valeur positive).\nIci N = 25 (donc √N = √25 = 5) et |t| = 2.50.\nOn obtient : d = 2.50 / 5 = 0.50 (taille d'effet moyenne).",
                "option_explanations": {
                    "A": "Faux : comme le rappelle la remarque p. 36 du cours, « il faut penser à prendre la valeur positive du d de Cohen », donc d = 0.50 et non -0.50.",
                    "B": "Faux : erreur consistant à diviser |t| par N (2.50 / 25 = 0.10) au lieu de diviser par √N (√25 = 5).",
                    "C": "Exact : d = |t| / √N = 2.50 / √25 = 2.50 / 5 = 0.50.",
                    "D": "Faux : erreur consistant à diviser par √ddl (√24 ≈ 4.90) au lieu de √N (√25 = 5).",
                    "E": "Faux : 2.50 est la valeur de |t| avant division par √N.",
                    "F": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 5 (5.4) Test t de Student pour échantillon unique",
                "question": "[Cas 3 : Test t à échantillon unique — Cours section 5.5] Un chercheur voudrait savoir si une classe de 15 enfants est composée de surdoués. Il fait passer un test de QI à tous les enfants de la classe (le QI de la population française est calibré pour avoir une moyenne de référence égale à 100). Les sorties Jamovi indiquent :\n- Descriptives : N = 15, Mean = 108, Median = 108, SD = 6.78, SE = 1.75\n- Tests of Normality (Shapiro-Wilk) : statistic = 0.956, p = 0.626\n- One Sample T-Test (Note : Ha µ > 100) : Student's t = 4.80, df = 14.0, p < .001, Cohen's d = 1.24\nComment s'énoncent les hypothèses nulle (H0) et alternative (H1) de cette étude ?",
                "options": {
                    "A": "Soit µ1 la moyenne de QI de la classe et µ2 la moyenne de QI de la population française : H0 : µ1 = µ2 et H1 : µ1 > µ2",
                    "B": "Soit µ la moyenne de QI de la population parente des enfants de la classe : H0 : µ = 100 et H1 : µ > 100",
                    "C": "Soit µ la moyenne de QI de la population parente des enfants de la classe : H0 : µ = 100 et H1 : µ ≠ 100",
                    "D": "Soit µ la moyenne de QI de l'échantillon des 15 enfants de la classe : H0 : µ = 108 et H1 : µ > 100",
                    "E": "Le rang moyen de QI des enfants de la classe est significativement supérieur à 100",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Comme l'explique la section 5.5.4 du cours (page 41) : dans un test t à échantillon unique, on ne compare pas deux échantillons entre eux mais la moyenne d'une seule population parente (µ) à une valeur de référence fixe (la valeur prédite = 100). Il n'y a donc qu'une seule moyenne µ : H0 : µ = 100 et, comme le chercheur veut démontrer que les enfants sont surdoués (hypothèse unilatérale), H1 : µ > 100.",
                "option_explanations": {
                    "A": "Faux : dans un test t pour échantillon unique, il n'y a qu'un seul échantillon comparé à une norme fixe (100), on n'utilise donc pas deux moyennes µ1 et µ2.",
                    "B": "Exact : soit µ la moyenne de QI de la population des enfants de la classe ; H0 : µ = 100 (égale à la valeur prédite) et H1 : µ > 100 (supérieure à la valeur prédite).",
                    "C": "Faux : H1 : µ ≠ 100 est bilatérale, or le chercheur teste spécifiquement si les enfants sont surdoués (µ > 100).",
                    "D": "Faux : les hypothèses statistiques portent toujours sur la population parente (et par rapport à la valeur de référence 100), jamais sur la moyenne observée de l'échantillon (108).",
                    "E": "Faux : le test t pour échantillon unique compare une moyenne µ à une valeur de référence, pas un rang moyen.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 5 (5.4) Test t de Student pour échantillon unique",
                "question": "[Cas 3 : Test t à échantillon unique — Cours section 5.5.6] À partir des tableaux de la question précédente (QI des 15 élèves : M = 108, SD = 6.78 ; Shapiro-Wilk p = .626 ; One Sample T-Test : t(14) = 4.80, p < .001, d = 1.24), quelle est la conclusion exacte aux normes APA ?",
                "options": {
                    "A": "On peut conclure que les élèves de la classe ont un QI (M = 108, SD = 6.78) supérieur à la moyenne, t(15) = 4.80, p < .001, d = 1.24",
                    "B": "On peut conclure que les élèves de la classe ont un QI (M = 108, SD = 6.78) supérieur à la moyenne, t(14) = 4.80, p < .001, d = 1.24",
                    "C": "On peut conclure que les élèves de la classe ont un QI (M = 108, SD = 6.78) supérieur à la moyenne, t(14) = 4.80, p = .626, d = 1.24",
                    "D": "On ne peut pas rejeter H0 : les élèves de la classe n'ont pas un QI (M = 108, SD = 6.78) supérieur à la moyenne, t(14) = 4.80, p = .626, d = 1.24",
                    "E": "On peut conclure que les élèves de la classe ont un QI (M = 108, SD = 6.78) supérieur à la moyenne, t(14) = 0.956, p < .001, d = 1.24",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Corrigé officiel de la page 44 du cours : « Tout d'abord, la valeur de probabilité associée au test de Shapiro-Wilk est supérieure à .05 (.626). Il y a donc normalité de la distribution. La valeur p associée au t échantillon unique est inférieure à .001 (donc p < .05) donc on rejette H0. On peut donc conclure que les élèves de la classe ont un QI (M = 108, SD = 6.78) supérieur à la moyenne, t(14) = 4.80, p < .001, d = 1.24 ».",
                "option_explanations": {
                    "A": "Faux : le degré de liberté d'un test t à échantillon unique est ddl = N - 1 = 15 - 1 = 14 (et non 15).",
                    "B": "Exact : reproduit mot pour mot le corrigé officiel de la page 44 du polycopié de cours.",
                    "C": "Faux : p = .626 est la p-value du test de normalité de Shapiro-Wilk, pas celle du test t (qui est p < .001) !",
                    "D": "Faux : confond la p-value de Shapiro-Wilk (.626) avec celle du test t (< .001).",
                    "E": "Faux : 0.956 est la statistique W de Shapiro-Wilk, alors que t = 4.80.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 2 (2.4) Erreurs de décision (Type 1 / première espèce vs Type 2 / seconde espèce) et p-value",
                "question": "[Erreurs de décision statistique — Cours section 4.2.5] Un chercheur teste l'efficacité d'une nouvelle méthode de remédiation cognitive sur la mémoire de travail. À l'issue de son test statistique, il obtient p = .023 (au seuil α = .05), rejette H0 et conclut que la méthode améliore significativement la mémoire de travail. Or, dans la réalité (au niveau de la population entière), cette méthode n'a strictement aucun effet et la différence observée n'était due qu'aux fluctuations d'échantillonnage. Quel type d'erreur le chercheur vient-il de commettre ?",
                "options": {
                    "A": "Une erreur de type 1 (ou de première espèce)",
                    "B": "Une erreur de type 2 (ou de seconde espèce)",
                    "C": "Une erreur d'homogénéité des variances",
                    "D": "Une erreur de non-normalité de Shapiro-Wilk",
                    "E": "Une erreur standard à la moyenne",
                    "F": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Selon la définition de la page 11 du cours : « L'erreur de type 1 (ou de première espèce) : il s'agit de rejeter l'hypothèse nulle (H0) alors que cette hypothèse est vraie. Concrètement, il s'agirait de conclure à l'existence de différences alors que ces différences n'existent pas dans la réalité ».",
                "option_explanations": {
                    "A": "Exact : rejeter H0 à tort (conclure qu'il existe un effet de la VI alors qu'en réalité il n'y en a pas) est par définition une erreur de type 1 (ou de première espèce), dont le risque maximal accepté est α = 5%.",
                    "B": "Faux : l'erreur de type 2 (seconde espèce) consiste au contraire à ne pas rejeter H0 alors qu'elle est fausse (passer à côté d'une différence qui existe réellement).",
                    "C": "Faux : ne désigne pas une erreur de décision sur H0.",
                    "D": "Faux : ne désigne pas une erreur de décision sur H0.",
                    "E": "Faux : l'erreur standard (SE) est un indicateur descriptif de variabilité d'échantillonnage.",
                    "F": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 2 (2.4) Erreurs de décision (Type 1 / première espèce vs Type 2 / seconde espèce) et p-value",
                "question": "[Erreurs de décision et seuil α — Cours section 4.2.5] Pour limiter le risque de rejeter H0 à tort, un chercheur décide d'abaisser son seuil de significativité de α = .05 (5%) à α = .01 (1%). Quelle est la conséquence directe de ce choix statistique ?",
                "options": {
                    "A": "Il réduit à la fois le risque d'erreur de type 1 et le risque d'erreur de type 2",
                    "B": "Il réduit le risque d'erreur de type 1 (première espèce), mais il augmente le risque d'erreur de type 2 (seconde espèce)",
                    "C": "Il augmente le risque d'erreur de type 1, mais il réduit le risque d'erreur de type 2",
                    "D": "Il supprime totalement tout risque d'erreur statistique",
                    "E": "Il augmente artificiellement la puissance statistique du test",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Comme l'explique la page 12 du cours : « Au lieu de prendre la valeur de .05 (5%), on pourrait prendre une valeur de .01 (1%). Dans ce cas de figure, on réduit alors le risque de première espèce. On a peu de chances de rejeter l'hypothèse nulle à tort. Cependant, non seulement il y a toujours une possibilité d'erreur mais en plus on augmente le risque d'erreur de type 2 et de passer à côté d'un phénomène intéressant ».",
                "option_explanations": {
                    "A": "Faux : à effectif constant, les risques d'erreur de type 1 et de type 2 varient en sens inverse.",
                    "B": "Exact : rendre le seuil α plus strict (.01 au lieu de .05) diminue le risque de rejeter H0 à tort (type 1), mais rend plus difficile la détection d'un effet réel, ce qui augmente le risque de ne pas rejeter H0 à tort (type 2).",
                    "C": "Faux : sens inversé ! Passer de 5% à 1% diminue le risque de type 1.",
                    "D": "Faux : comme le souligne le cours, « on ne peut jamais être totalement sûr que la décision que nous prenons est la bonne » (il reste 1% de risque).",
                    "E": "Faux : abaisser α diminue la puissance statistique (capacité à détecter un effet réel) si l'on n'augmente pas la taille de l'échantillon.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 2 (2.4) Erreurs de décision (Type 1 / première espèce vs Type 2 / seconde espèce) et p-value",
                "question": "[Interprétation de p = .06 — Cours section 2.3] Lors d'une étude expérimentale, un chercheur obtient à son test statistique une valeur de probabilité p = .06. D'après le cours de S. Perrissol, que peut-on dire de l'affirmation « p = .06, donc on a un effet tendanciel qui va dans le sens de l'hypothèse » ?",
                "options": {
                    "A": "C'est la seule formulation scientifiquement exacte lorsque p est compris entre .05 et .10",
                    "B": "Cette formulation est fausse d'un point de vue statistique : c'est un abus de langage (soit on ne prend pas le risque de généraliser au seuil .05, soit on assume un effet marginalement significatif avec un risque de 6%)",
                    "C": "Elle signifie que l'on accepte formellement H0 avec une certitude de 94%",
                    "D": "Elle oblige à refaire le calcul en divisant la valeur p par 2",
                    "E": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "La section 2.3 du cours (« Et si p = .06 ? », page 7) est très explicite : parler d'« effet tendanciel » pour p = .06 est un abus de langage statistiquement faux. Soit le seuil de tolérance à .05 est strict et on ne rejette pas H0 (la VI ne semble pas avoir d'effet), soit on accepte de prendre un risque de 6% au lieu de 5% en parlant d'effet « marginalement significatif », mais en aucun cas un résultat n'est « tendanciel ».",
                "option_explanations": {
                    "A": "Faux : le cours qualifie explicitement le terme « effet tendanciel » de formulation fausse et d'abus de langage.",
                    "B": "Exact : comme détaillé p. 7 du cours, soit on ne prend pas le risque de généraliser (règle stricte p < .05 retenue aux examens de l'UE 303), soit on parle d'effet marginalement significatif (risque de 6%), mais parler d'effet « tendanciel » est statistiquement faux.",
                    "C": "Faux : on n'accepte jamais H0.",
                    "D": "Faux : on ne modifie jamais arbitrairement la valeur p après coup.",
                    "E": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 4 (4.4) Calcul et interprétation de la taille d'effet (d de Cohen et rrb)",
                "question": "[Cas 4 : Discours politique et contre-argumentation — Cours section 5.2] Un chercheur étudie l'impact de la complexité d'un discours politique (discours simple : n1 = 11 vs discours complexe : n2 = 11) sur le degré d'accord des participants mesuré sur une échelle ordinale en 5 points (Pas du tout / Plutôt pas / Entre les 2 / Plutôt d'accord / Tout à fait). Il fait l'hypothèse que le discours complexe sera mieux accepté que le discours simple. La sortie Jamovi donne :\n- U de Mann-Whitney : Statistique = 35.5, p = 0.049, Corrélation entre rangs bisériés (rrb) = 0.413\n- Statistiques descriptives : Simple (N = 11, Moyenne = 2.09, Médiane = 2.00) ; Complexe (N = 11, Moyenne = 3.18, Médiane = 4.00)\nComment interprète-t-on la taille de l'effet rrb = 0.413 et quel indicateur descriptif doit-on privilégier ?",
                "options": {
                    "A": "Taille d'effet petite (car rrb < .50) et on rapporte les moyennes (M = 2.09 et M = 3.18)",
                    "B": "Taille d'effet moyenne (car rrb est compris dans [.30 ; .50[) et on rapporte les médianes (Mdn = 2.00 et Mdn = 4.00) car la VD est ordinale",
                    "C": "Taille d'effet grande (car rrb > .40) et on rapporte les écarts-types",
                    "D": "Taille d'effet moyenne (car rrb est compris dans [.30 ; .50[) et on rapporte obligatoirement les moyennes car Jamovi les affiche",
                    "E": "Taille d'effet négligeable et on ne rejette pas H0",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Selon la page 32 du cours : la taille d'effet associée au U de Mann-Whitney (et au W de Wilcoxon) est la corrélation entre rangs bisériés rrb (comprise entre 0 et 1). L'effet est petit dans [.01 ; .30[, moyen dans [.30 ; .50[ et grand dans [.50 ; 1]. Ici rrb = .413 se situe dans [.30 ; .50[, c'est donc un effet moyen. De plus (cours p. 31), bien que Jamovi affiche par défaut la moyenne, la VD étant ordinale, l'utilisateur vigilant ne doit considérer que la médiane (Mdn = 2.00 et Mdn = 4.00) !",
                "option_explanations": {
                    "A": "Faux : pour rrb (contrairement au d de Cohen !), le seuil d'un effet moyen commence à .30 (et non .50), et avec une VD ordinale on ne doit pas utiliser la moyenne.",
                    "B": "Exact : rrb = .413 appartient à l'intervalle [.30 ; .50[ (taille d'effet moyenne), et la nature ordinale de la VD impose d'utiliser la médiane comme indicateur de tendance centrale.",
                    "C": "Faux : un effet grand pour rrb commence à .50.",
                    "D": "Faux : piège souligné p. 31 du cours ! Jamovi affiche la moyenne par défaut même pour une VD ordinale, mais c'est une erreur méthodologique de l'utiliser : seule la médiane est pertinente.",
                    "E": "Faux : p = .049 < .05 donc on rejette H0 et l'effet (.413) est moyen.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 3 (3.4) Construction et lecture des graphiques (abscisse VI, ordonnée VD)",
                "question": "[Construction d'un graphique — Cours section 5.1.5] Un étudiant souhaite représenter graphiquement les résultats d'une expérience étudiant l'effet du type d'éclairage (Lumière chaude vs Lumière froide) sur le score de concentration (mesuré sur une échelle d'intervalles de 0 à 50). Selon les règles méthodologiques du cours, comment doit-il construire et intituler son graphique ?",
                "options": {
                    "A": "Mettre la moyenne du score de concentration en abscisse, le type d'éclairage en ordonnée, et intituler le graphique « Type d'éclairage en fonction du score de concentration »",
                    "B": "Mettre le type d'éclairage en abscisse, la moyenne du score de concentration en ordonnée, et intituler le graphique « Moyenne du score de concentration en fonction du type d'éclairage »",
                    "C": "Mettre le type d'éclairage en abscisse, l'écart-type du score de concentration en ordonnée, et intituler le graphique « Histogramme de la concentration »",
                    "D": "Mettre les 2 groupes en ordonnée et le numéro des participants en abscisse",
                    "E": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Règle du cours (page 20) : « Ce graphique doit toujours faire apparaître en abscisse (sur l'axe horizontal) ce qui correspond à la VI (ici le type d'éclairage) et en ordonnée ce qui correspond à l'indicateur de la VD (ici la moyenne du score de concentration). Au niveau du titre, le plus simple est de le formuler de la manière suivante : \"indicateur de la VD en fonction de la VI\" ».",
                "option_explanations": {
                    "A": "Faux : inverse les axes (la VI doit être en abscisse et la VD en ordonnée) ainsi que la formule du titre.",
                    "B": "Exact : la VI (type d'éclairage) est placée en abscisse, l'indicateur de la VD (moyenne du score de concentration) en ordonnée, et le titre suit la structure « [Indicateur de la VD] en fonction de [la VI] ».",
                    "C": "Faux : l'axe des ordonnées doit représenter un indicateur de tendance centrale (moyenne ou médiane) et non l'écart-type seul.",
                    "D": "Faux : un graphique synthétique compare les modalités de la VI et non chaque participant individuellement.",
                    "E": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 5 (5.1) t de Student pour échantillons appariés et rédaction aux normes APA",
                "question": "[Cas 5 : Apprentissage en ligne — Cours section 5.3] Un chercheur évalue l'acquisition des compétences de 15 étudiants (7 femmes et 8 hommes) en leur faisant passer un même test noté sur une échelle d'intervalles avant la mise en ligne des documents de cours, puis 3 mois après la mise en ligne. La normalité des distributions est vérifiée. Il fait l'hypothèse que la mise en ligne favorise l'acquisition des compétences. Sortie Jamovi :\n- Paired Samples T-Test (avant - après) : Student's t = -1.26, df = 14.0, p = 0.113, Cohen's d = -0.326\n- Descriptives : avant_mise_en_ligne (N = 15, Mean = 12.5, SD = 7.61) ; apres_mise_en_ligne (N = 15, Mean = 13.9, SD = 8.40)\nPourquoi le degré de liberté (df) est-il égal à 14.0 et quelle est la conclusion exacte ?",
                "options": {
                    "A": "df = N - 1 = 15 - 1 = 14 ; on rejette H0 car Mean passe de 12.5 à 13.9",
                    "B": "df = N - 1 = 15 - 1 = 14 ; on ne peut pas rejeter H0 car p = .113 (la mise en ligne ne semble pas avoir amélioré significativement la réussite des étudiants, t(14) = -1.26, p = .113, d = 0.326)",
                    "C": "df = n1 + n2 - 2 = 7 + 8 - 1 = 14 ; on accepte H0 car p = .113",
                    "D": "df = N - 2 = 16 - 2 = 14 ; on ne peut pas rejeter H0 car t = -1.26",
                    "E": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Dans un t de Student pour échantillons appariés, le degré de liberté est ddl = N - 1 (où N est le nombre de paires/participants = 15, soit 15 - 1 = 14). La valeur de probabilité p = .113 étant supérieure à .05, on ne peut pas rejeter H0 : comme rédigé p. 36 du cours, « le score moyen des étudiants avant la mise en ligne (M = 12.5, SD = 7.61) ne se différencie pas significativement de celui obtenu trois mois après (M = 13.9, SD = 8.40) ; la mise en ligne des documents ne semble pas avoir amélioré la réussite des étudiants, t(14) = -1.26, p = .113, d = 0.326 ».",
                "option_explanations": {
                    "A": "Faux : le calcul de df = 14 est juste, mais comme p = .113 ≥ .05, on ne peut PAS rejeter H0 malgré la légère hausse descriptive de la moyenne.",
                    "B": "Exact : pour un t apparié, ddl = N - 1 = 14, et comme p = .113 > .05, on ne rejette pas H0 (avec d rapporté en valeur positive d = 0.326).",
                    "C": "Faux : les 7 femmes et 8 hommes forment un seul groupe de 15 étudiants évalués deux fois (et on ne dit jamais « on accepte H0 »).",
                    "D": "Faux : en échantillons appariés, la formule du ddl est N - 1 (15 - 1 = 14).",
                    "E": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 15,
                "theme": "Ch. 4 (4.1) Calcul du t de Student et du U de Mann-Whitney pour échantillons indépendants",
                "question": "[Calcul manuel de Mann-Whitney] On compare le score d'anxiété (échelle ordinale de 1 à 10) entre un groupe A de n1 = 4 participants (scores : 2, 4, 5, 7) et un groupe B de n2 = 4 participants (scores : 6, 8, 9, 10). Quelle est la valeur calculée de la statistique U de Mann-Whitney ?",
                "options": {
                    "A": "U = 0",
                    "B": "U = 1",
                    "C": "U = 2",
                    "D": "U = 14",
                    "E": "U = 15",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Calculons le U de Mann-Whitney pas-à-pas :\n1. On classe l'ensemble des N = 8 scores par ordre croissant en notant leur groupe :\n   - Score 2 (A) → rang 1\n   - Score 4 (A) → rang 2\n   - Score 5 (A) → rang 3\n   - Score 6 (B) → rang 4\n   - Score 7 (A) → rang 5\n   - Score 8 (B) → rang 6\n   - Score 9 (B) → rang 7\n   - Score 10 (B) → rang 8\n2. Somme des rangs du groupe A (n1 = 4) : S1 = 1 + 2 + 3 + 5 = 11.\n   Somme des rangs du groupe B (n2 = 4) : S2 = 4 + 6 + 7 + 8 = 25.\n3. Calcul de U1 et U2 :\n   - U1 = n1×n2 + n1(n1+1)/2 - S1 = 4×4 + 4×5/2 - 11 = 16 + 10 - 11 = 15.\n   - U2 = n1×n2 - U1 = 16 - 15 = 1 (ou U2 = 16 + 10 - 25 = 1).\n4. On conserve le plus petit des deux U : U = min(15 ; 1) = 1.",
                "option_explanations": {
                    "A": "Faux : U ne vaut 0 que s'il n'y a aucun chevauchement entre les deux groupes ; ici le score 6 (groupe B) s'intercale avant le score 7 (groupe A), ce qui donne U = 1.",
                    "B": "Exact : avec S1 = 11 et S2 = 25 pour n1 = n2 = 4, on obtient U1 = 15 et U2 = 1. La statistique U de Mann-Whitney est le plus petit des deux : U = 1.",
                    "C": "Faux : erreur de comptage des inversions (un seul score de A, le 7, dépasse un seul score de B, le 6, soit 1 inversion → U = 1).",
                    "D": "Faux : erreur de calcul.",
                    "E": "Faux : 15 correspond au plus grand des deux U (U1), or par convention on retient toujours le plus petit U (U = 1).",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 16,
                "theme": "Ch. 5 (5.3) Lecture de la table critique de Wilcoxon et règle de décision",
                "question": "[Cas 6 : Téléréalité et intelligence — Cours section 5.4] Un chercheur évalue l'intelligence de 13 adolescents sur une échelle ordinale en 5 points avant puis après 4 semaines d'exposition quotidienne à des émissions de téléréalité. L'hypothèse est bilatérale. La sortie Jamovi donne :\n- Test t pour échantillons appariés (intelligence_avant - intelligence_après) :\n  • W de Wilcoxon : Statistique = 41.0 (Note : 4 paires de valeurs étaient rattachées/ex-aequo), p = 0.025, Corrélation entre rangs bisériés = 0.822\n- Statistiques descriptives : intelligence_avant (N = 13, Moyenne = 3.38, Médiane = 3) ; intelligence_après (N = 13, Moyenne = 2.62, Médiane = 3)\nAu regard de cette sortie Jamovi, quelle est la conclusion exacte et comment rédige-t-on le résultat aux normes APA ?",
                "options": {
                    "A": "On ne rejette pas H0 car les médianes avant (3) et après (3) sont égales ; W = 41, p = .025, rrb = .82",
                    "B": "On rejette H0 au seuil α = .05 car p = .025 < .05 (effet de grande taille) ; W = 41, p = .025, rrb = .82",
                    "C": "On rejette H0 au seuil α = .05 car W = 41 > .05 ; t(12) = 41, p = .025, d = .82",
                    "D": "On accepte H0 car 4 paires de valeurs étaient ex-aequo",
                    "E": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Comme expliqué à la page 40 du cours : « Dans le cas présent, W = 41 et la probabilité associée est p = .025 ; on peut donc rejeter H0 au seuil α = .05 puisque sa valeur est inférieure à .05. Autrement dit, au risque 5%, la téléréalité rend idiot. Enfin, on calcule la taille d'effet par la corrélation entre rangs bisériés (rrb = .822 ≥ .50 → grande taille d'effet). Pour être complet au niveau des normes APA, il faudrait donc noter : W = 41, p = .025, rrb = .82 ».",
                "option_explanations": {
                    "A": "Faux : même si les médianes brutes sont proches ou égales à 3, le test des rangs signés de Wilcoxon porte sur les différences intra-individuelles et sa valeur p = .025 (< .05) impose de rejeter H0.",
                    "B": "Exact : p = .025 < .05 entraîne le rejet de H0, rrb = .82 (≥ .50) indique une grande taille d'effet, et la notation APA non paramétrique est W = 41, p = .025, rrb = .82.",
                    "C": "Faux : mélange la statistique W de Wilcoxon avec la notation t(12) et d de Cohen du test de Student.",
                    "D": "Faux : on n'accepte jamais H0 et la présence d'ex-aequo n'empêche pas le test d'être significatif (p = .025).",
                    "E": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 17,
                "theme": "Ch. 3 (3.1) Conditions d'application des tests paramétriques",
                "question": "[Synthèse sur les conditions d'application — Cours section 5] Parmi les affirmations suivantes concernant les conditions d'application (assomptions) des tests étudiés dans l'UE 303, laquelle est exacte ?",
                "options": {
                    "A": "Le t de Student pour échantillons appariés exige de vérifier la normalité des distributions ET l'homogénéité des variances via le test de Levene",
                    "B": "Le t de Student pour échantillons indépendants exige une VI dichotomique inter-sujets, une VD d'intervalles, la normalité des distributions (Shapiro-Wilk p ≥ .05) et l'homogénéité des variances (Levene p ≥ .05)",
                    "C": "Le test U de Mann-Whitney exige que la distribution des scores suive une loi normale (Shapiro-Wilk p ≥ .05)",
                    "D": "Lorsque le test de Levene donne p = .012 (< .05), l'homogénéité des variances est vérifiée",
                    "E": "Lorsque le test de Shapiro-Wilk donne p = .450 (> .05), la normalité de la distribution n'est pas vérifiée",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Récapitulatif fondamental du cours (sections 5.1 à 5.4) :\n- Le t de Student pour échantillons indépendants requiert 4 conditions : VI dichotomique inter-sujets, VD d'intervalles, normalité des distributions dans chaque groupe (Shapiro-Wilk p ≥ .05) et homogénéité des variances (Levene p ≥ .05).\n- Le t de Student pour échantillons appariés ne requiert PAS l'homogénéité des variances (seulement la normalité).\n- Les tests non paramétriques (Mann-Whitney et Wilcoxon) n'exigent ni normalité ni homogénéité des variances.",
                "option_explanations": {
                    "A": "Faux : en échantillons appariés (intra-sujets), on ne vérifie JAMAIS l'homogénéité des variances (cours p. 32).",
                    "B": "Exact : énonce avec précision les 4 conditions d'application du t de Student pour échantillons indépendants.",
                    "C": "Faux : le test de Mann-Whitney est non paramétrique ; il s'utilise justement lorsque la VD est ordinale ou lorsque la normalité n'est pas respectée.",
                    "D": "Faux : au test de Levene, p < .05 (.012) signifie que les variances sont hétérogènes (condition NON vérifiée).",
                    "E": "Faux : au test de Shapiro-Wilk, p ≥ .05 (.450) signifie au contraire que la normalité EST vérifiée.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 18,
                "theme": "Ch. 3 (3.2) Interprétation du test d'homogénéité des variances de Levene",
                "question": "[Piège de lecture numérique — Cours page 22] Dans une sortie Jamovi, le test de Levene affiche p = .5 et le test de Shapiro-Wilk affiche p = .055. Au seuil conventionnel α = .05 (5%), que doit-on conclure ?",
                "options": {
                    "A": "Ni l'homogénéité des variances ni la normalité ne sont vérifiées car .5 et .055 sont inférieurs ou égaux à 5%",
                    "B": "L'homogénéité des variances est vérifiée (car .5 = .50 > .05) et la normalité est également vérifiée (car .055 > .05)",
                    "C": "L'homogénéité des variances est vérifiée (car .5 > .05) mais la normalité n'est pas vérifiée (car .055 < .05)",
                    "D": "L'homogénéité des variances n'est pas vérifiée (car .5 = 5%) mais la normalité est vérifiée",
                    "E": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "La remarque de la page 22 du cours met explicitement en garde contre cette erreur fréquente : « Remarque : attention à ne pas confondre .05 (= 5%) et .5 (= 50%) ». Ici, .5 = 0.500 (50%) > 0.05, et .055 (5,5%) > 0.050 (5%). Les deux valeurs p étant strictement supérieures à .05, l'homogénéité des variances ET la normalité sont toutes deux vérifiées.",
                "option_explanations": {
                    "A": "Faux : confond .5 (qui vaut 0.50 soit 50%) avec .05 (5%).",
                    "B": "Exact : .5 correspond à 0.500 (> 0.050) et .055 est supérieur à 0.050 ; les deux conditions d'application sont donc satisfaites.",
                    "C": "Faux : 0.055 est supérieur à 0.050, donc la normalité est vérifiée.",
                    "D": "Faux : .5 équivaut à 50% (0.50) et non à 5% (.05).",
                    "E": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 19,
                "theme": "Ch. 4 (4.4) Rédaction des conclusions aux normes APA",
                "question": "[Règles d'écriture des normes APA — Cours page 25 et page 37] Parmi les règles suivantes concernant la présentation des résultats statistiques aux normes APA dans l'UE 303, laquelle est exacte ?",
                "options": {
                    "A": "On place toujours un zéro devant le point décimal pour la valeur p (ex: p = 0.024) mais jamais pour le d de Cohen (ex: d = .45)",
                    "B": "On utilise la virgule comme séparateur décimal pour les nombres en français (ex: M = 14,52 ; p = ,03)",
                    "C": "Lorsqu'un logiciel affiche p = .000, on doit rédiger p = .000 dans la conclusion aux normes APA",
                    "D": "On ne met pas de zéro devant le point décimal lorsque la statistique ne peut pas dépasser 1 (ex: p = .003, rrb = .41), mais on met un zéro devant le point lorsque la statistique peut théoriquement dépasser 1 (ex: d = 0.326)",
                    "E": "Les lettres grecques (µ, α) doivent obligatoirement être écrites en italique tandis que M, SD, t et p s'écrivent en caractères droits",
                    "F": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Cette règle est détaillée aux pages 25 et 37 du cours :\n1. Lorsque la valeur chiffrée ne peut par définition jamais dépasser 1 (comme une probabilité p comprise entre 0 et 1, ou une corrélation r / rrb comprise entre -1 et +1), on ne met PAS de 0 devant le point (ex: p = .003, rrb = .41).\n2. En revanche, lorsque la valeur théorique peut dépasser 1 (comme le d de Cohen, la moyenne M, l'écart-type SD ou t), on met un 0 devant le point si la valeur est inférieure à 1 (ex: d = 0.326).\n3. De plus, les décimales s'écrivent avec un point (jamais une virgule), p = .000 est faux et doit s'écrire p < .001, et les lettres latines (M, SD, t, p) sont en italique alors que les lettres grecques (µ) ne le sont pas.",
                "option_explanations": {
                    "A": "Faux : c'est exactement l'inverse ! p ne pouvant dépasser 1, il s'écrit sans 0 (p = .024), tandis que d pouvant dépasser 1 s'écrit avec un 0 (d = 0.45).",
                    "B": "Faux : aux normes APA, le séparateur décimal est toujours le point (27.79 et non 27,79), la virgule servant à séparer les différents indices statistiques.",
                    "C": "Faux : comme souligné p. 25 du cours, « la probabilité n'est jamais égale à 0... Dans ce cas on notera p < .001 ».",
                    "D": "Exact : synthétise parfaitement la règle APA des pages 25 et 37 du polycopié.",
                    "E": "Faux : c'est l'inverse (les lettres latines M, SD, t, p sont en italique, les lettres grecques ne sont pas en italique).",
                    "F": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 20,
                "theme": "Ch. 4 (4.2) Lecture de la table critique du t de Student et prise de décision",
                "question": "[Comparaison des règles de décision avec les tables critiques : Student vs Mann-Whitney / Wilcoxon] Lorsqu'on effectue un test statistique « à la main » et que l'on compare la valeur calculée du test à la valeur critique lue dans la table au seuil α = .05, quelle est la règle exacte permettant de rejeter H0 ?",
                "options": {
                    "A": "On rejette H0 si la valeur calculée est supérieure à la valeur de la table, aussi bien pour le t de Student que pour le U de Mann-Whitney et le W de Wilcoxon",
                    "B": "On rejette H0 si la valeur calculée est inférieure à la valeur de la table, aussi bien pour le t de Student que pour le U de Mann-Whitney et le W de Wilcoxon",
                    "C": "Pour le t de Student, on rejette H0 si |t calculé| ≥ t table ; en revanche, pour le U de Mann-Whitney et le W de Wilcoxon, on rejette H0 si U calculé ≤ U table (ou W calculé ≤ W table)",
                    "D": "Pour le t de Student, on rejette H0 si |t calculé| ≤ t table ; en revanche, pour le U de Mann-Whitney et le W de Wilcoxon, on rejette H0 si U calculé ≥ U table",
                    "E": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Distinction capitale pour les exercices de calcul aux examens de l'UE 303 :\n- Pour le t de Student : plus l'écart entre les moyennes est grand, plus |t| est grand. On rejette donc H0 lorsque |t_calculé| est SUPÉRIEUR ou égal à t_table (ex: t = 2.15 > 1.761).\n- Pour le U de Mann-Whitney et le W de Wilcoxon : on retient le plus petit des deux U ou des deux W (plus la séparation entre les conditions est nette, plus le petit U ou W est proche de 0). On rejette donc H0 lorsque U_calculé ≤ U_table (ou W_calculé ≤ W_table) !",
                "option_explanations": {
                    "A": "Faux : cette règle est vraie pour le t de Student, mais fausse pour Mann-Whitney et Wilcoxon où la valeur calculée doit être inférieure ou égale à la valeur de la table.",
                    "B": "Faux : cette règle est vraie pour Mann-Whitney et Wilcoxon, mais fausse pour le t de Student.",
                    "C": "Exact : pour le t de Student on rejette H0 quand |t_calculé| dépasse t_table, tandis que pour Mann-Whitney (U) et Wilcoxon (W) on rejette H0 quand la statistique calculée (le plus petit U ou W) est inférieure ou égale à la valeur critique de la table.",
                    "D": "Faux : inverse les deux règles de décision.",
                    "E": "Faux : la réponse C est exacte."
                }
            }
        ]
    }
]
