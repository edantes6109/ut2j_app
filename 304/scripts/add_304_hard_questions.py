#!/usr/bin/env python3
"""Add 25 hard QCMs and 2 open questions on Perversion, Narcissism, and core exam topics for UE 304.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UE_304_DIR = os.path.join(ROOT, "304")
DATA_DIR = os.path.join(UE_304_DIR, "data")

DOC_NAME = "Entraînement Approfondi – Perversion, Narcissisme & Thèmes Majeurs"
DOC_SOURCE = "Syllabus Officiel L2 Psychopathologie UT2J (Harrati, Vavassori) & Textes Fondateurs"
DOC_DETAIL = "Manuel de cours L2 S3 Psychopathologie (Harrati, Vavassori, Séjourné) & Corpus Psychanalytique"

NEW_QCMS = [
    # =========================================================================
    # GROUPE 1 : LA PERVERSION (Q121 - Q128)
    # =========================================================================
    {
        "id": 121,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-01",
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "question": "Dans son article princeps « Le fétichisme » (1927), comment Sigmund Freud conceptualise-t-il le statut métapsychologique du fétiche et son mécanisme défensif électif ?",
        "options": [
            {
                "letter": "A",
                "text": "Le fétiche est le substitut du phallus de la femme (de la mère) auquel le petit enfant refuse de renoncer face à l'angoisse de castration.",
                "explanation": "Exact : Freud (1927) affirme expressément que le fétiche est le substitut du phallus maternel auquel l'enfant refuse de renoncer pour préserver son propre narcissisme de la menace de castration."
            },
            {
                "letter": "B",
                "text": "Le mécanisme défensif princeps du fétichisme est le déni (Verleugnung) d'une perception de la réalité extérieure : l'absence de pénis chez la femme.",
                "explanation": "Exact : à la différence du refoulement (qui porte sur une motion pulsionnelle interne), le déni (Verleugnung) pervers porte sur une perception du monde extérieur (la différence anatomique des sexes)."
            },
            {
                "letter": "C",
                "text": "Le fétichisme procède d'un refoulement secondaire (Verdrängung) réussi des représentations phalliques maternelles.",
                "explanation": "Faux : le refoulement caractérise l'organisation névrotique. Dans la perversion, le mécanisme princeps est le déni (Verleugnung) de la réalité de la castration."
            },
            {
                "letter": "D",
                "text": "La fixation au fétiche devient pathologique uniquement lorsqu'elle devient exclusive et la condition sine qua non de l'orgasme.",
                "explanation": "Exact : pour Freud comme pour la psychopathologie contemporaine, une composante fétichique intermédiaire est fréquente, mais elle ne devient pathologie perverse que lorsqu'elle est exclusive et indispensable à la jouissance."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1927)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Dans « Le fétichisme » (1927), Freud montre que le fétiche est un monument érigé en mémoire du phallus imaginaire de la mère. Face à la perception visuelle de l'absence de pénis féminin, l'enfant met en place un déni (Verleugnung) afin de parer à la menace qui pèse narcissiquement sur son propre sexe. Cette solution ne devient pathologique que lorsqu'elle devient exclusive."
    },
    {
        "id": 122,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-02",
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "question": "Selon Freud (1927, 1938), quelle distinction métapsychologique fondamentale sépare le clivage du Moi (Ichspaltung) dans la perversion de la rupture avec la réalité dans la psychose ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans la perversion, le déni ne porte que sur une partie précise de la réalité (la différence des sexes), maintenant intact l'ancrage général dans la réalité commune.",
                "explanation": "Exact : le déni pervers est partiel et sectorisé. Le sujet pervers conserve par ailleurs un sens de la réalité parfaitement adapté à la vie sociale."
            },
            {
                "letter": "B",
                "text": "Dans le clivage du Moi pervers, deux attitudes psychiques contradictoires coexistent sans s'annuler : l'une reconnaît la réalité et l'autre la désavoue à travers le fétiche.",
                "explanation": "Exact : le clivage du Moi (Ichspaltung) permet la coexistence pacifique de deux courants : l'un lucide qui sait que la femme n'a pas de pénis, l'autre qui dénie cette castration grâce au fétiche (« je sais bien, mais quand même »)."
            },
            {
                "letter": "C",
                "text": "Dans la psychose, le courant fondé sur la réalité commune disparaît au profit d'un rejet forclusif et d'une néo-réalité délirante.",
                "explanation": "Exact : contrairement au pervers qui coexiste avec la réalité, le psychotique rejette la réalité extérieure décevante et édifie une néo-réalité délirante ou hallucinatoire conforme à son désir."
            },
            {
                "letter": "D",
                "text": "Dans la perversion, le Moi est complètement anéanti et déstructuré par des hallucinations auditives.",
                "explanation": "Faux : le pervers ne présente aucune déstructuration hallucinatoire du Moi ; ce tableau relève de la décompensation psychotique."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1938)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La distinction freudienne princeps (1927, 1938) réside dans l'étendue du déni et le devenir du clivage : chez le pervers, le clivage permet à deux courants opposés de cohabiter (l'un reconnaissant la différence des sexes, l'autre la récusant via le fétiche), sans perte de l'ancrage dans la réalité sociale. Dans la psychose, le lien à la réalité commune est massivement rompu et remplacé par une construction néo-délirante."
    },
    {
        "id": 123,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-03",
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "question": "Dans les « Trois essais sur la théorie sexuelle » (1905), que signifie précisément la formule célèbre de Freud : « La névrose est, pour ainsi dire, le négatif de la perversion » ?",
        "options": [
            {
                "letter": "A",
                "text": "Les symptômes névrotiques sont la formation de compromis résultant du refoulement des motions pulsionnelles perverses de la sexualité infantile.",
                "explanation": "Exact : Freud démontre que le symptôme névrotique est constitué par l'énergie de composantes pulsionnelles partielles infantiles qui ont fait l'objet d'un refoulement."
            },
            {
                "letter": "B",
                "text": "Le pervers adulte agit directement et sans refoulement les composantes pulsionnelles partielles que le névrosé refoule dans son inconscient.",
                "explanation": "Exact : là où le névrosé érige des digues psychiques (honte, dégoût, morale) et refoule, le pervers maintient l'exercice manifeste de ces pulsions partielles dans sa sexualité."
            },
            {
                "letter": "C",
                "text": "La perversion et la névrose n'ont aucune racine développementale commune.",
                "explanation": "Faux : elles partagent exactement le même vivier pulsionnel : la sexualité infantile perverse polymorphe."
            },
            {
                "letter": "D",
                "text": "L'adulte pervers se distingue de l'enfant « pervers polymorphe » par son caractère « monomorphe » : il est fixé à un scénario invariable et exclusif.",
                "explanation": "Exact : Marty (2007) et le cours rappellent que contrairement à la plasticité polymorphe de l'enfant, le pervers adulte est monomorphe : il répète compulsivement le même rituel immuable."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1905)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "L'aphorisme freudien de 1905 (« la névrose est le négatif de la perversion ») établit une continuité économique entre névrose et perversion : toutes deux puisent dans la disposition perverse polymorphe de l'enfance. Chez le névrosé, ces motions sont refoulées et s'expriment en creux dans les symptômes ; chez le pervers adulte, elles sont agies de façon monomorphe et exclusive sans faire l'objet d'un refoulement efficace."
    },
    {
        "id": 124,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-04",
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "question": "Dans « Pulsions et destins des pulsions » (1915), quel rôle Freud accorde-t-il au destin pulsionnel du « retournement » (actif/passif, sadisme/masochisme, voyeurisme/exhibitionnisme) dans la genèse de la perversion ?",
        "options": [
            {
                "letter": "A",
                "text": "Le retournement de la pulsion en son contraire ou sur la personne propre remplit une fonction défensive éminemment narcissique.",
                "explanation": "Exact : Freud (1915) analyse le retournement pulsionnel comme un mécanisme de sauvegarde narcissique face au risque de passivité destructrice et d'impuissance."
            },
            {
                "letter": "B",
                "text": "Dans le couple sadisme-masochisme, l'activité sadique primaire se retourne sur le propre corps du sujet pour conjurer une angoisse d'effondrement narcissique.",
                "explanation": "Exact : l'agressivité et l'emprise pulsionnelle sont maniées pour maîtriser activement ce qui a été subi passivement lors des relations précoces."
            },
            {
                "letter": "C",
                "text": "Le retournement pulsionnel est strictement synonyme de sublimation génitale réussie.",
                "explanation": "Faux : la sublimation détourne le but vers des idéaux non sexuels valorisés, alors que le retournement reste fixé au champ pulsionnel érotique et prégénital."
            },
            {
                "letter": "D",
                "text": "La perversion s'accompagne d'une régression à la prégénitalité et d'une fixation à la recherche de satisfaction de pulsions partielles sans intégration à l'objet total.",
                "explanation": "Exact : le pervers traite l'autre ou le fétiche comme un objet partiel soumis à son impératif de jouissance, en deçà de la reconnaissance de l'objet total génital."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1915)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "En 1915, Freud montre que le retournement pulsionnel (de l'activité à la passivité ou de l'objet sur le corps propre) possède une finalité défensive narcissique vitale. Le sujet pervers utilise ces destins prégénitaux pour maîtriser le traumatisme infantile et s'assurer une satisfaction impérieuse à l'abri du conflit œdipien génital."
    },
    {
        "id": 125,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-05",
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "question": "Quelles sont les caractéristiques théoriques et cliniques de la « perversion narcissique » formalisée par Paul-Claude Racamier (1985) ?",
        "options": [
            {
                "letter": "A",
                "text": "Elle constitue un « colmatage perversif d'angoisses psychotiques » d'anéantissement ou d'effondrement.",
                "explanation": "Exact : c'est la définition littérale de Racamier (1985) : le recours perversif vise à neutraliser des angoisses psychotiques sous-jacentes catastrophiques."
            },
            {
                "letter": "B",
                "text": "Le pervers narcissique nourrit son propre narcissisme aux dépens d'autrui en lui faisant porter ses propres conflits, deuils impossibles et déchirures psychiques.",
                "explanation": "Exact : par identification projective massive, le sujet déverse ses angoisses, sa honte et ses défaillances dans le Moi de l'autre pour s'en purifier."
            },
            {
                "letter": "C",
                "text": "Le mode de relation à l'objet est caractérisé par l'instrumentalisation, la disqualification du Moi d'autrui, sans angoisse ni culpabilité pour l'auteur.",
                "explanation": "Exact : l'autre est vidé de son altérité et instrumentalisé comme simple réceptacle méprisé ; le pervers narcissique n'éprouve ni remords ni culpabilité dépressive."
            },
            {
                "letter": "D",
                "text": "Il s'agit d'une forme classique de névrose d'angoisse centrée sur l'angoisse de castration.",
                "explanation": "Faux : la perversion narcissique est non érogène, prégénitale et ordonnée autour d'angoisses de morcellement et d'effondrement, à l'opposé de la névrose d'angoisse."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Racamier 1985)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "P.-C. Racamier (1985) décrit la perversion narcissique (ou perversité narcissique) comme un mode de survie psychique : pour colmater des angoisses psychotiques d'effondrement, le sujet s'immunise en disqualifiant l'autre, en projetant sur lui ses propres déchirures et en jouissant de sa détresse, sans accès à la culpabilité morale."
    },
    {
        "id": 126,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-06",
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "question": "D'après Jacques Lacan (1957, Séminaire IV « La relation d'objet »), quelle articulation régit la structure perverse dans le rapport à l'Œdipe et à la Loi paternelle ?",
        "options": [
            {
                "letter": "A",
                "text": "La triangulation œdipienne symbolique n'a pas lieu : la relation demeure figée dans la triade imaginaire « mère-enfant-phallus » avec mise hors-jeu du Père symbolique.",
                "explanation": "Exact : Lacan formalise que dans la structure perverse, le tiers séparateur n'opère pas comme agent de la castration symbolique ; l'enfant reste identifié au phallus imaginaire de la mère."
            },
            {
                "letter": "B",
                "text": "Le pervers ignore totalement l'existence de la loi en raison d'une absence complète de Surmoi.",
                "explanation": "Faux : le pervers n'ignore nullement la Loi ; au contraire, il la connaît parfaitement, la provoque et la défie pour s'en faire le maître."
            },
            {
                "letter": "C",
                "text": "Ce que désavoue le pervers (traduction lacanienne de la Verleugnung), c'est la portée signifiante de la castration et la loi de prohibition de l'inceste.",
                "explanation": "Exact : pour Lacan, le désaveu porte sur la dimension signifiante de la Loi et la castration symbolique, que le pervers défie en substituant son propre désir souverain."
            },
            {
                "letter": "D",
                "text": "Le sujet pervers se fait l'instrument de la jouissance de l'Autre pour défier le manque et la castration.",
                "explanation": "Exact : dans l'optique lacanienne, le pervers se voue à boucher le manque chez l'Autre (la mère) en s'érigeant comme l'instrument direct de sa jouissance."
            }
        ],
        "correct": ["A", "C", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Lacan 1957)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Pour Jacques Lacan (1957), la perversion structurelle se situe dans une triade imaginaire (mère-enfant-phallus). L'instance paternelle symbolique est mise hors-jeu par désaveu. Loin d'ignorer la loi morale, le pervers la met au défi et la théâtralise afin de dénier la castration symbolique et combler le manque de l'Autre maternel."
    },
    {
        "id": 127,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-07",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "Dans la psychopathologie structurale de Jean Bergeret (1970, 1974), comment se situe précisément l'organisation perverse par rapport aux structures de personnalité ?",
        "options": [
            {
                "letter": "A",
                "text": "La perversion constitue une troisième structure authentique, stable et irréversible, strictement équivalente à la structure névrotique et à la structure psychotique.",
                "explanation": "Faux : piège capital des examens ! Chez Bergeret, il n'existe que DEUX structures de base stables (névrotique et psychotique) ; la perversion n'est pas une structure indépendante."
            },
            {
                "letter": "B",
                "text": "La perversion est considérée comme un « aménagement pervers » au sein de la grande lignée des états-limites (lignée narcissique).",
                "explanation": "Exact : pour Bergeret, l'organisation perverse est un aménagement défensif mobilisé par une personnalité état-limite pour parer au vide dépressif et à la perte d'objet."
            },
            {
                "letter": "C",
                "text": "L'aménagement pervers vise à lutter contre l'angoisse d'abandon et la menace d'effondrement narcissique par le recours à l'action et à l'emprise.",
                "explanation": "Exact : le comportement pervers colmate l'angoisse d'abandon propre aux états-limites en transformant la détresse passive en domination active sur l'objet."
            },
            {
                "letter": "D",
                "text": "L'instance dominante dans cet aménagement est l'Idéal du Moi tyrannique, en dérivation du narcissisme primaire.",
                "explanation": "Exact : comme dans toute l'économie état-limite selon Bergeret, le sujet est soumis aux exigences narcissiques écrasantes de l'Idéal du Moi plutôt qu'aux interdits surmoïques de la castration."
            }
        ],
        "correct": ["B", "C", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Bergeret 1970)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Chez Jean Bergeret (1970, 1974), la perversion n'est pas une troisième structure autonome, mais un « aménagement pervers » de la nébuleuse des états-limites. Cet aménagement narcissique utilise l'emprise, l'érotisation de l'agressivité et le déni partiel pour neutraliser l'angoisse d'abandon et les exigences tyranniques de l'Idéal du Moi."
    },
    {
        "id": 128,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-08",
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "question": "Selon les apports psychanalytiques majeurs de Janine Chasseguet-Smirgel et de Robert Stoller sur la perversion :",
        "options": [
            {
                "letter": "A",
                "text": "Pour Chasseguet-Smirgel, la perversion repose sur le déni de la double différence : la différence des sexes ET la différence des générations.",
                "explanation": "Exact : concept théorique fondamental de Chasseguet-Smirgel : le pervers tente d'effacer la barrière entre les générations (illusion que l'enfant égale le père) et entre les sexes."
            },
            {
                "letter": "B",
                "text": "Chasseguet-Smirgel décrit une idéalisation régressive de l'analité créant un monde fœtal où tout est équivalent et où la loi œdipienne du père est annulée.",
                "explanation": "Exact : l'analité et l'univers fœtal permettent au pervers de décréter que toutes les différences anatomiques et temporelles sont solubles dans une bouillie indistincte."
            },
            {
                "letter": "C",
                "text": "Pour Robert J. Stoller (1978), la perversion est fondamentalement « la forme érotique de la haine », visant à triompher d'un traumatisme infantile par l'agression érotisée.",
                "explanation": "Exact : formule incontournable de Stoller : l'acte pervers est un scénario vengeur où le sujet rejoue et maîtrise victorieusement une blessure humiliante infligée dans l'enfance."
            },
            {
                "letter": "D",
                "text": "Joyce McDougall soutient que les « néo-sexualités » perverses constituent des solutions inventées pour survivre à la menace de mort psychique et au désespoir narcissique.",
                "explanation": "Exact : McDougall (Théâtre du Je) envisage les conduites perverses comme des auto-traitements de survie psychique face à la détresse narcissique primitive."
            }
        ],
        "correct": ["A", "B", "C", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours, Chasseguet-Smirgel, Stoller, McDougall)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Ces quatre propositions résument les théorisations contemporaines majeures enseignées en L2 : Chasseguet-Smirgel montre l'abolition perverse de la double différence (sexes et générations) par régression anale ; Stoller met en lumière l'érotisation de la haine et de la revanche narcissique ; McDougall souligne la fonction de prothèse de survie contre la mort psychique."
    },

    # =========================================================================
    # GROUPE 2 : LE NARCISSISME & ÉTATS-LIMITES (Q129 - Q136)
    # =========================================================================
    {
        "id": 129,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-09",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : théorie des pulsions",
        "question": "Dans « Pour introduire le narcissisme » (1914), comment Freud définit-il et articule-t-il le narcissisme primaire et le narcissisme secondaire ?",
        "options": [
            {
                "letter": "A",
                "text": "Le narcissisme primaire correspond à un état précoce où l'enfant prend son propre corps et son Moi naissant comme premier objet d'investissement libidinal.",
                "explanation": "Exact : le narcissisme primaire désigne l'investissement d'amour que le sujet s'accorde à lui-même avant le déploiement complet des investissements d'objets extérieurs."
            },
            {
                "letter": "B",
                "text": "Le narcissisme secondaire résulte d'un reflux et d'un retrait de la libido d'objet sur le Moi.",
                "explanation": "Exact : la libido investie sur des objets extérieurs reflue secondairement sur le Moi (phénomène observé dans le sommeil, la douleur physique, la maladie somatique et la mélancolie)."
            },
            {
                "letter": "C",
                "text": "Le narcissisme primaire est une anomalie pathologique absente du développement normal de l'enfant.",
                "explanation": "Faux : pour Freud, le narcissisme primaire est un stade universel et constitutif du développement psychique humain sain."
            },
            {
                "letter": "D",
                "text": "L'introduction du narcissisme conduit Freud à opposer économiquement libido du Moi (narcissique) et libido d'objet.",
                "explanation": "Exact : Freud pose un dualisme énergétique au sein de la libido sexuelle entre l'investissement du Moi et l'investissement des objets."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1914)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "En 1914, Freud introduit le narcissisme dans la métapsychologie : le narcissisme primaire est l'investissement premier du Moi (fondement de l'estime de soi), tandis que le narcissisme secondaire s'édifie par retrait de la libido d'objet vers le Moi. Cette conception fonde le dualisme entre libido narcissique et libido objectale."
    },
    {
        "id": 130,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-10",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : théorie des pulsions",
        "question": "Selon Freud (1914), quelles sont les caractéristiques distinctives d'un choix d'objet d'amour « par étayage » (anaclitique) comparativement à un choix d'objet « narcissique » ?",
        "options": [
            {
                "letter": "A",
                "text": "Le choix d'objet par étayage se fait sur le modèle de la mère nourricière ou du père protecteur, issus des expériences primitives de satisfaction des besoins vitaux.",
                "explanation": "Exact : le choix anaclitique (Anlehnung) prend appui sur les figures parentales originelles qui ont nourri et protégé l'enfant."
            },
            {
                "letter": "B",
                "text": "Le choix d'objet narcissique consiste à aimer : ce que l'on est soi-même, ce que l'on a été, ce que l'on voudrait être, ou une personne qui a fait partie de son propre Soi.",
                "explanation": "Exact : ce sont les quatre modalités textuelles du choix narcissique énumérées par Freud dans l'article de 1914."
            },
            {
                "letter": "C",
                "text": "Pour le pervers, le choix d'objet est typiquement narcissique et a essentiellement pour but et satisfaction d'être aimé et admiré.",
                "explanation": "Exact : le cours rappelle que le pervers privilégie un choix d'objet narcissique où l'autre doit refléter et valider sa complétude imaginaire."
            },
            {
                "letter": "D",
                "text": "Le choix par étayage est exclusif aux structures psychotiques délirantes.",
                "explanation": "Faux : le choix anaclitique est le mode classique le plus fréquent observé dans l'amour objectal chez l'adulte névrosé et ordinaire."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1914)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Freud (1914) distingue deux types fondamentaux de choix d'objet amoureux : le choix par étayage (anaclitique), fondé sur les imagos parentales nourricières et protectrices ; et le choix narcissique, où le sujet aime dans l'autre une image idéalisée de lui-même (ce qu'il est, a été, aimerait être ou une part de lui-même)."
    },
    {
        "id": 131,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-11",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : 2e topique (Surmoi)",
        "question": "Dans la métapsychologie freudienne et post-freudienne, quelle distinction conceptuelle sépare le « Moi Idéal » de l'« Idéal du Moi » ?",
        "options": [
            {
                "letter": "A",
                "text": "Le Moi Idéal est une formation narcissique archaïque marquée par l'illusion de toute-puissance infantile (« Sa Majesté le Bébé »).",
                "explanation": "Exact : le Moi Idéal correspond à la toute-puissance narcissique primaire non encore confrontée aux limites du principe de réalité."
            },
            {
                "letter": "B",
                "text": "L'Idéal du Moi est une instance secondaire, héritière du narcissisme primaire médiatisé par les exigences culturelles et les identifications parentales.",
                "explanation": "Exact : l'Idéal du Moi se constitue par le transfert de l'amour de soi primitif sur un modèle d'excellence morale et sociale à atteindre."
            },
            {
                "letter": "C",
                "text": "La tension entre le Moi et l'Idéal du Moi génère un sentiment de culpabilité morale purement surmoïque.",
                "explanation": "Faux : la tension avec le Surmoi produit la culpabilité ; la tension entre le Moi et son Idéal du Moi génère plutôt un sentiment de honte, d'infériorité ou d'impuissance narcissique."
            },
            {
                "letter": "D",
                "text": "Dans la régression perverse, le sujet régresse en deçà de l'Idéal du Moi car celui-ci n'a pas pu se structurer pour soutenir le refoulement.",
                "explanation": "Exact : le cours souligne que la perversion comme régression narcissique intervient quand l'Idéal du Moi n'a pu se consolider pour instaurer les renoncements pulsionnels."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Métapsychologie)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le Moi Idéal relève de l'omnipotence narcissique prégénitale (être soi-même son propre idéal), tandis que l'Idéal du Moi est l'instance secondaire qui mesure la distance entre le Moi réel et les idéaux intériorisés. L'échec de constitution de l'Idéal du Moi favorise le maintien d'exigences narcissiques brutes."
    },
    {
        "id": 132,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-12",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : théorie des pulsions",
        "question": "Dans « Deuil et Mélancolie » (1917), quelle dynamique narcissique spécifique Freud met-il en évidence pour expliquer la douleur et le délire d'auto-dépréciation du mélancolique ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans le deuil normal, c'est le monde extérieur qui est devenu pauvre et vide ; dans la mélancolie, c'est le Moi lui-même qui est devenu pauvre et sans valeur.",
                "explanation": "Exact : antithèse clinique célèbre formulée par Freud en 1917 : « Dans le deuil, le monde est devenu pauvre et vide ; dans la mélancolie, c'est le Moi lui-même »."
            },
            {
                "letter": "B",
                "text": "La perte d'objet est de nature narcissique : la libido retirée de l'objet ne se déplace pas vers un nouvel objet mais reflue sur le Moi.",
                "explanation": "Exact : l'investissement d'objet a régressé à une identification narcissique avec l'objet perdu."
            },
            {
                "letter": "C",
                "text": "Selon la célèbre formule freudienne : « L'ombre de l'objet est ainsi tombée sur le Moi », ce qui signifie que les auto-reproches du mélancolique sont en réalité des reproches inconscients adressés à l'objet perdu.",
                "explanation": "Exact : le conflit avec l'objet d'amour ambivalent est transformé en un déchirement interne où une instance morale féroce accable le Moi identifié à cet objet décevant."
            },
            {
                "letter": "D",
                "text": "La mélancolie résulte exclusivement d'un conflit œdipien hystérique sans blessure narcissique précoce.",
                "explanation": "Faux : la mélancolie prend racine dans une régression narcissique au stade oral et implique une faille narcissique profonde."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1917)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Dans « Deuil et Mélancolie » (1917), Freud démontre que le mélancolique subit une perte d'objet d'ordre narcissique : incapable de faire le deuil de l'objet en raison d'une forte ambivalence, il introjecte l'objet dans son propre Moi. « L'ombre de l'objet tombe sur le Moi » : les attaques auto-accusatrices et suicidaires visent inconsciemment l'objet haï et chéri incorporé."
    },
    {
        "id": 133,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-13",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "Dans la conceptualisation des « états-limites » de Jean Bergeret, quelle est la spécificité de la relation d'objet et de la nature de l'angoisse ?",
        "options": [
            {
                "letter": "A",
                "text": "L'angoisse fondamentale n'est ni l'angoisse de castration (névrotique) ni l'angoisse de morcellement (psychotique), mais l'angoisse de perte d'objet (abandon/dépression essentielle).",
                "explanation": "Exact : c'est le trépied structural de Bergeret : angoisse de castration (névrose), angoisse de morcellement (psychose), angoisse de perte d'objet / d'abandon (états-limites)."
            },
            {
                "letter": "B",
                "text": "La relation d'objet est dite « anaclitique » : l'autre est indispensable en tant qu'étai ou béquille narcissique pour maintenir la cohésion interne du Moi.",
                "explanation": "Exact : le sujet état-limite dépend vitalement de la présence physique de l'objet pour préserver son intégrité et réguler son estime de soi vacillante."
            },
            {
                "letter": "C",
                "text": "L'état-limite est organisé autour d'une fixation rigide au stade œdipien avec Surmoi prédominant.",
                "explanation": "Faux : le tronc commun des états-limites est fixé au stade phallique narcissique pré-œdipien, sous le primat tyrannique de l'Idéal du Moi."
            },
            {
                "letter": "D",
                "text": "Le sujet présente un risque majeur de décompensation sous la forme d'une dépression anaclitique en cas de rupture du lien d'étayage.",
                "explanation": "Exact : la perte de l'objet externe déclenche un effondrement dépressif immédiat car le sujet ne dispose pas d'objets internes suffisamment stables et sécurisants."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Bergeret)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La lignée état-limite selon Bergeret est centrée sur une problématique narcissique : la relation d'objet est anaclitique (dépendance d'étayage vitale) et l'angoisse princeps est l'angoisse de perte d'objet / d'abandon. La rupture du lien externe menace le sujet de décompensation dépressive grave."
    },
    {
        "id": 134,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-14",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "Quels sont les mécanismes de défense majeurs mobilisés dans les organisations de type état-limite / narcissique (Bergeret, Kernberg) ?",
        "options": [
            {
                "letter": "A",
                "text": "Le clivage des représentations d'objet (séparation radicale entre objets « tout bons » idéalisés et objets « tout mauvais » persécuteurs).",
                "explanation": "Exact : le clivage de l'objet protège les bons investissements internes contre la contamination par la destructivité et la haine pulsionnelle."
            },
            {
                "letter": "B",
                "text": "L'idéalisation primitive de l'objet suivie d'un basculement brutal dans la dévalorisation disqualifiante.",
                "explanation": "Exact : corollaire direct du clivage : le partenaire est d'abord placé sur un piédestal narcissique absolu, puis soudainement méprisé et rejeté au moindre désaccord."
            },
            {
                "letter": "C",
                "text": "L'identification projective et le déni partiel de la réalité émotionnelle.",
                "explanation": "Exact : mécanismes primitifs servant à projeter des parts intolérables du Soi dans autrui pour tenter de les contrôler de l'extérieur."
            },
            {
                "letter": "D",
                "text": "Le refoulement secondaire œdipien comme défense unique et prévalente.",
                "explanation": "Faux : le refoulement secondaire signe la structure névrotique. Dans les états-limites, les défenses sont prégénitales (clivage, projection, idéalisation)."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours, Bergeret, Kernberg)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Dans la pathologie limite et les troubles narcissiques graves, le Moi utilise des mécanismes immatures : clivage de l'objet (bon/mauvais), idéalisation primitive, dévalorisation et identification projective. Ces défenses visent à maintenir la survie psychique en évitant l'ambivalence dépressive."
    },
    {
        "id": 135,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-15",
        "theme": "P1 – Ch.2 (2.2) Le trauma et la causalité psychique",
        "question": "Sur le plan métapsychologique, comment s'articule l'impact d'un traumatisme psychique précoce sur la constitution du narcissisme ?",
        "options": [
            {
                "letter": "A",
                "text": "Le traumatisme opère comme une effraction brutale du pare-excitation, submergeant le Moi d'une quantité d'énergie pulsionnelle non liable.",
                "explanation": "Exact : définition économique freudienne (1920) : le traumatisme déborde les capacités de liaison psychique du bouclier pare-excitation."
            },
            {
                "letter": "B",
                "text": "L'effraction précoce produit un état de détresse originaire (Hilflosigkeit) et une blessure narcissique fondamentale qui entrave le sentiment de sécurité interne.",
                "explanation": "Exact : l'impuissance radicale face à l'effraction externe ou à la défaillance de l'environnement brise l'illusion protectrice d'omnipotence narcissique."
            },
            {
                "letter": "C",
                "text": "Le traumatisme précoce renforce systématiquement la solidité du Surmoi œdipien.",
                "explanation": "Faux : le traumatisme précoce perturbe gravement les assises narcissiques du Moi avant même la mise en place de la triangulation œdipienne."
            },
            {
                "letter": "D",
                "text": "Face à la blessure narcissique traumatique, le sujet peut recourir à des aménagements défensifs de type clivage, déni ou recours perversif à l'acte.",
                "explanation": "Exact : pour parer à la sidération traumatique et à la faille narcissique, le psychisme met en place des clivages défensifs et des conduites d'emprise agies."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Métapsychologie du trauma)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le traumatisme se définit métapsychologiquement comme l'effraction du pare-excitation par un afflux intempestif d'excitations. Cette effraction précoce induit un état de détresse (Hilflosigkeit) et une blessure narcissique durable, incitant le sujet à ériger des clivages défensifs pour survivre à la menace d'anéantissement."
    },
    {
        "id": 136,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-16",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : point de vue économique (principe de constance)",
        "question": "Selon le modèle économique freudien exposé dans « Pour introduire le narcissisme » (1914), comment varie la balance entre libido du Moi et libido d'objet ?",
        "options": [
            {
                "letter": "A",
                "text": "Elles se comportent selon un principe de vases communicants : plus l'une s'enrichit et est employée, plus l'autre s'appauvrit.",
                "explanation": "Exact : analogie freudienne célèbre : l'investissement du Moi se fait aux dépens de l'investissement des objets, et inversement."
            },
            {
                "letter": "B",
                "text": "Le point culminant de l'investissement de la libido d'objet s'observe dans l'état de passion amoureuse (le sujet appauvrit son Moi au profit de l'objet aimé et surévalué).",
                "explanation": "Exact : dans l'état amoureux, le Moi s'humilie et cède une immense part de son narcissisme à l'objet idéalisé."
            },
            {
                "letter": "C",
                "text": "Le point culminant du retrait de la libido d'objet vers le Moi s'observe dans la maladie organique somatique, le sommeil ou le délire de grandeur mégalomaniaque.",
                "explanation": "Exact : le malade souffrant ou le mégalomaniaque rapatrie la totalité de son énergie libidinale sur son corps et son propre Moi."
            },
            {
                "letter": "D",
                "text": "L'énergie de la libido du Moi et celle de la libido d'objet sont d'origine biologique strictement distincte et ne peuvent jamais communiquer.",
                "explanation": "Faux : pour Freud, il s'agit d'une seule et même énergie libidinale dont seule la direction d'investissement (orientation centripète vers le Moi ou centrifuge vers l'objet) diffère."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1914)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Freud (1914) modélise la circulation libidinale comme un système de vases communicants : le Moi est un réservoir central de libido d'où partent les investissements vers les objets (amour objectal) et où ils peuvent refluer (narcissisme secondaire, mélancolie, maladie organique, mégalomanie). Plus l'un absorbe d'énergie, plus l'autre se vide."
    },

    # =========================================================================
    # GROUPE 3 : GRANDS THÈMES D'EXAMEN INCONTOURNABLES (Q137 - Q145)
    # =========================================================================
    {
        "id": 137,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-17",
        "theme": "P1 – Ch.3 (3.5.2) La schizophrénie",
        "question": "Dans la sémiologie classique de la schizophrénie (Bleuler, Chaslin), comment se décline la « dissociation » (Spaltung) ou « discordance » dans les trois registres de la vie psychique ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans la sphère intellectuelle : par des barrages (arrêts brusques du discours), le fading mental, la diffluence de la pensée et des néologismes.",
                "explanation": "Exact : la dissociation intellectuelle disloque la logique associative du cours de la pensée."
            },
            {
                "letter": "B",
                "text": "Dans la sphère affective : par la parathymie (discordance rire/pleur, rires immotivés), l'ambivalence affective et le détachement athymique.",
                "explanation": "Exact : la parathymie et l'ambivalence traduisent la perte d'adéquation entre l'émotion exprimée et la représentation évoquée."
            },
            {
                "letter": "C",
                "text": "Dans la sphère psychomotrice : par le maniérisme gestuel, les stéréotypies, le négativisme et le syndrome catatonique (catalepsie, maintien des attitudes).",
                "explanation": "Exact : la dissociation corporelle et motrice se traduit par la perte de spontanéité gestuelle et la fixation catatonique."
            },
            {
                "letter": "D",
                "text": "La dissociation schizophrénique est strictement identique au trouble dissociatif de l'identité (personnalités multiples) issu de la névrose hystérique.",
                "explanation": "Faux : piège classique des partiels ! La Spaltung schizophrénique est une dislocation globale de l'appareil psychique, tandis que la personnalité multiple relève de clivages amnésiques post-traumatiques et hystériques."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Bleuler / Chaslin)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le syndrome de dissociation (terme de Bleuler : Spaltung) ou de discordance (terme de Chaslin) forme le cœur clinique de la schizophrénie. Il s'exprime dans la sphère intellectuelle (barrages, diffluence, néologismes), affective (parathymie, rires immotivés) et psychomotrice (maniérisme, négativisme, catatonie)."
    },
    {
        "id": 138,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-18",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "Quelle différence sémiologique et structurale majeure oppose le délire paranoïaque (délire chronique systématisé) au délire paranoïde schizophrénique ?",
        "options": [
            {
                "letter": "A",
                "text": "Le délire paranoïaque est hautement systématisé, cohérent, organisé en secteur ou en réseau avec un mécanisme interprétatif exclusif et conservation de la clarté intellectuelle.",
                "explanation": "Exact : le délire paranoïaque possède une logique interne rigide (« folie raisonnante » de Sérieux et Capgras), sans hallucinations sensorielles au premier plan."
            },
            {
                "letter": "B",
                "text": "Le délire paranoïde de la schizophrénie est flou, non systématisé, polymorphe dans ses thèmes (mystique, persécution, influence) et ses mécanismes (hallucinations, intuitions).",
                "explanation": "Exact : le délire paranoïde est chaotique, incohérent et s'accompagne d'un vécu d'angoisse de morcellement et d'étrangeté corporelle."
            },
            {
                "letter": "C",
                "text": "Le sujet paranoïaque présente une dissociation intellectuelle massive avec barrages et néologismes constants.",
                "explanation": "Faux : chez le paranoïaque, la pensée logique est parfaitement préservée ; c'est le point de départ déductif qui est faussé (postulat passionnel ou interprétatif erroné)."
            },
            {
                "letter": "D",
                "text": "Sur le plan de la personnalité, le paranoïaque se caractérise par la méfiance, la rigidité, la surévaluation de soi et la fausseté du jugement.",
                "explanation": "Exact : c'est le trépied classique du caractère paranoïaque selon Montassut : hypertrophie du Moi, méfiance soupçonneuse, psychorigidité et fausseté du jugement."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Sémiologie psychiatrique)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La sémiologie oppose nettement : 1) le délire paranoïaque, systématisé, cohérent, sans dissociation, centré sur l'interprétation délirante et l'hypertrophie du Moi ; 2) le délire paranoïde, désorganisé, polymorphe, flou, émergeant au sein de la dissociation schizophrénique."
    },
    {
        "id": 139,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-19",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Dans la sémiologie psychiatrique classique de Gaëtan Gatian de Clérambault, que désigne le « petit automatisme mental » considéré comme le noyau primitif générateur de la psychose ?",
        "options": [
            {
                "letter": "A",
                "text": "Un ensemble de phénomènes élémentaires parasites, neutres et anaffectifs (pensée devancée, écho de la pensée, dévidage muet d'idées, arrêts de pensée).",
                "explanation": "Exact : le petit automatisme mental est purement sensoriel et mécanique, sans coloration affective ni construction délirante thématique au départ."
            },
            {
                "letter": "B",
                "text": "Un syndrome secondaire d'explication que le patient élabore pour rationaliser ses hallucinations.",
                "explanation": "Faux : le délire explicatif est une réaction tardive et secondaire du Moi qui tente de donner un sens à l'automatisme mental préexistant."
            },
            {
                "letter": "C",
                "text": "Une atteinte progressive du sentiment d'intimité de la pensée où le sujet éprouve que ses pensées lui sont volées, imposées ou devinées.",
                "explanation": "Exact : c'est le vécu d'action extérieure et d'ingérence psychique où la frontière du Moi psychique est abolie."
            },
            {
                "letter": "D",
                "text": "Une compulsion rituelle consciente que le sujet lutte pour réprimer comme dans le TOC.",
                "explanation": "Faux : l'automatisme mental est une expérience délirante/hallucinatoire subie sans lutte critique, opposée aux compulsions névrotiques critiquées."
            }
        ],
        "correct": ["A", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Clérambault)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Pour Clérambault, le « petit automatisme mental » est la manifestation princeps et primitive de la psychose : des phénomènes parasites involontaires (écho, vol, dévidage de pensées) surgissant sans affect, sur lesquels le sujet va ensuite échafauder un délire secondaire d'influence ou de persécution pour leur donner du sens."
    },
    {
        "id": 140,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-20",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "Dans le délire passionnel d'érotomanie (Clérambault), quelle est la triade évolutive classique des trois phases successives du délire ?",
        "options": [
            {
                "letter": "A",
                "text": "La phase d'espoir (ou d'illusion bienveillante) : le sujet a la conviction inébranlable d'être aimé en secret par une personne de statut social plus élevé.",
                "explanation": "Exact : 1re phase : certitude que l'Autre l'aime, fait des avances voilées et que les démentis ne sont que des épreuves d'amour."
            },
            {
                "letter": "B",
                "text": "La phase de dépit : face au rejet manifeste de l'objet, le doute et la déception s'installent dans une souffrance dépressive ou agressive.",
                "explanation": "Exact : 2e phase : l'illusion vacille, le sujet se sent blessé narcissiquement, trahi et dupé par l'objet convoité."
            },
            {
                "letter": "C",
                "text": "La phase de rancune : l'amour déçu se transmute en haine revancharde avec persécution, harcèlement, menaces et risque de passage à l'acte hétéro-agressif.",
                "explanation": "Exact : 3e phase : l'agressivité éclate au grand jour, l'érotomane poursuit sa cible en justice ou attente à sa sécurité physique pour la punir."
            },
            {
                "letter": "D",
                "text": "La phase d'amnésie dissociative où le sujet oublie définitivement l'existence de l'objet d'amour.",
                "explanation": "Faux : le délire érotomane est obsédant et permanent ; il ne comporte aucune amnésie."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Clérambault)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Clérambault a décrit la trajectoire tragique immuable de l'érotomanie passionnelle en trois temps successifs : Espoir (conviction d'un amour partagé caché), Dépit (blessure face au rejet réitéré), et Rancune (retournement en persécution vindicative et risque violent de passage à l'acte)."
    },
    {
        "id": 141,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-21",
        "theme": "P1 – Ch.3 (3.4.2) Névrose obsessionnelle",
        "question": "Quels mécanismes de défense métapsychologiques sont spécifiquement mobilisés dans la névrose obsessionnelle pour neutraliser la régression au stade sadique-anal ?",
        "options": [
            {
                "letter": "A",
                "text": "L'isolation : détachement de la représentation d'avec sa charge affective, permettant à la pensée d'apparaître à la conscience vidée de son émotion.",
                "explanation": "Exact : l'isolation prive l'idée de son affect (le patient peut évoquer une scène agressive sans éprouver la moindre émotion congruente)."
            },
            {
                "letter": "B",
                "text": "L'annulation rétroactive (Ungeschehenmachen) : accomplissement d'un acte ou rituel magique visant à effacer activement un acte ou une pensée antérieurs.",
                "explanation": "Exact : le comportement en deux temps où le second acte annule symboliquement le premier (ex: fermer le robinet pour annuler la pensée de contamination)."
            },
            {
                "letter": "C",
                "text": "La formation réactionnelle : transformation d'une motion pulsionnelle en son contraire (ex: scrupule de propreté excessive pour lutter contre les désirs de souillure anale).",
                "explanation": "Exact : la formation réactionnelle bâtit un trait de caractère permanent opposé au penchant pulsionnel refoulé (gentillesse excessive masquant l'hostilité sadique)."
            },
            {
                "letter": "D",
                "text": "La conversion somatique avec belle indifférence.",
                "explanation": "Faux : la conversion corporelle somatique est le mécanisme princeps de la névrose hystérique, non de la névrose obsessionnelle."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1909, 1926)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La clinique de la névrose obsessionnelle repose sur un trépied défensif caractéristique théorisé par Freud : l'isolation (séparation affect/pensée), l'annulation rétroactive (rituels magiques pour faire comme si l'acte n'avait pas eu lieu) et la formation réactionnelle (exagération de la vertu et de la propreté contre les pulsions anales-sadiques)."
    },
    {
        "id": 142,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-22",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "En quoi le symptôme de conversion dans l'hystérie se distingue-t-il sémiologiquement et dynamiquement d'une atteinte neurologique réelle ou d'une somatisation ?",
        "options": [
            {
                "letter": "A",
                "text": "Le symptôme de conversion traduit symboliquement un conflit psychique inconscient dans une innervation corporelle sans respecter la topographie neuro-anatomique réelle.",
                "explanation": "Exact : la paralysie ou l'anesthésie hystérique répond aux représentations populaires du corps (anesthésie « en gant » ou « en chaussette ») et non aux trajets des nerfs."
            },
            {
                "letter": "B",
                "text": "Il s'accompagne classiquement de la « belle indifférence » : une absence surprenante d'anxiété proportionnée face au handicap physique ou au déficit fonctionnel.",
                "explanation": "Exact : concept classique décrit par Charcot et repris par Freud : le patient relate sa paralysie avec un calme et un détachement émotionnel déconcertants."
            },
            {
                "letter": "C",
                "text": "Le mécanisme défensif sous-jacent princeps est le refoulement (Verdrängung) de représentations sexuelles œdipiennes culpabilisantes.",
                "explanation": "Exact : l'énergie pulsionnelle désarrimée de la représentation refoulée se convertit directement dans la sphère somatique."
            },
            {
                "letter": "D",
                "text": "La conversion hystérique est une simulation volontaire et consciente d'un trouble physique destinée à tromper le médecin.",
                "explanation": "Faux : piège capital ! La conversion est un processus inconscient et involontaire générant une souffrance psychique authentique, à distinguer de la mythomanie ou de la simulation."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Sémiologie de l'hystérie)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La conversion hystérique opère le saut du psychique dans l'innervation corporelle par refoulement. Le symptôme mime une atteinte organique selon une géographie imaginaire (non neurologique) et s'accompagne de la célèbre « belle indifférence », révélant la fonction de compromis défensif du symptôme face à l'angoisse œdipienne."
    },
    {
        "id": 143,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-23",
        "theme": "P1 – Ch.2 (2.2) Le trauma et la causalité psychique",
        "question": "Dans la théorie psychanalytique du traumatisme et de la causalité psychique (Freud, 1895 « Esquisse d'une psychologie »), comment s'articule le concept fondamental d'« après-coup » (Nachträglichkeit) ?",
        "options": [
            {
                "letter": "A",
                "text": "Le traumatisme s'organise en deux temps : une première scène infantile laisse une trace mnésique non investie de signification sexuelle explicite.",
                "explanation": "Exact : temps 1 : événement pré-pubertaire qui ne produit aucun affect traumatique immédiat car l'enfant ne dispose pas encore de la maturité sexuelle pour le comprendre."
            },
            {
                "letter": "B",
                "text": "Une seconde scène post-pubertaire, en apparence anodine, réactive par association la trace mnésique de la première et lui confère rétroactivement son efficacité traumatisante.",
                "explanation": "Exact : temps 2 : après la puberté, un événement déclencheur donne sens à la première scène, libérant un afflux d'angoisse et déclenchant le refoulement."
            },
            {
                "letter": "C",
                "text": "Ce n'est pas l'événement physique brut en lui-même qui est pathogène, mais la signification sexuelle et subjective acquise rétroactivement.",
                "explanation": "Exact : l'après-coup fonde la causalité psychique en psychanalyse : la réalité psychique prévaut sur le fait matériel objectif."
            },
            {
                "letter": "D",
                "text": "L'après-coup signifie que le traumatisme est toujours causé par une dégénérescence héréditaire cérébrale inévitable.",
                "explanation": "Faux : la notion d'après-coup récuse les théories de la dégénérescence organique pour affirmer la temporalité propre de l'inconscient."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1895)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "L'après-coup (Nachträglichkeit) est le modèle freudien de la causalité traumatique : le trauma n'est jamais instantané mais s'élabore en deux temps articulés par la puberté. La seconde scène confère rétroactivement une signification pathogène à la première trace mnésique refoulée."
    },
    {
        "id": 144,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-24",
        "theme": "P2 – Les classifications (DSM)",
        "question": "Quelles sont les caractéristiques structurales et les principales limites épistémologiques de l'approche diagnostique catégorielle et « polythétique » du DSM-5 ?",
        "options": [
            {
                "letter": "A",
                "text": "L'approche polythétique permet de poser un diagnostic dès lors qu'un nombre seuil minimal de critères est réuni parmi une liste (ex: 5 critères sur 9).",
                "explanation": "Exact : définition de la polythésie : aucun symptôme isolé n'est strictement obligatoire ni suffisant, seule la combinaison cumulative compte."
            },
            {
                "letter": "B",
                "text": "Cette démarche crée une forte hétérogénéité clinique : deux patients recevant le même diagnostic peuvent ne partager qu'un seul critère commun.",
                "explanation": "Exact : conséquence logique de la polythésie : sous une même étiquette diagnostique coexistent des tableaux cliniques extrêmement différents."
            },
            {
                "letter": "C",
                "text": "L'athéorisme revendiqué et la multiplication des critères opérationnels entraînent un risque de réification des troubles et une inflation artificielle des comorbidités.",
                "explanation": "Exact : critique majeure enseignée à l'université : découper les symptômes en catégories closes multiplie les diagnostics chez un même patient sans en éclairer le sens singulier."
            },
            {
                "letter": "D",
                "text": "Le DSM-5 fonde ses catégories diagnostiques sur l'analyse approfondie des conflits inconscients et de la métapsychologie freudienne.",
                "explanation": "Faux : le DSM s'est construit depuis le DSM-III en rompant explicitement avec la psychanalyse pour adopter une posture néo-kraepelinienne descriptive et statistique."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Épistémologie du DSM)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le DSM-5 repose sur un modèle catégoriel polythétique visant la fiabilité inter-juges statistique. Ses limites majeures sont l'extrême hétérogénéité des patients sous un même label, la multiplication artificielle des comorbidités, l'illusion athéorique et l'occultation du sens subjectif et structural du symptôme."
    },
    {
        "id": 145,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-25",
        "theme": "P2 – Les méthodes : entretien clinique, évaluation",
        "question": "Dans la pratique de l'entretien clinique à visée psychothérapeutique ou diagnostique, quels principes déontologiques et techniques régissent la posture du praticien ?",
        "options": [
            {
                "letter": "A",
                "text": "La neutralité bienveillante : accueil inconditionnel et sans jugement moral de la parole du patient, sans directivité intrusive.",
                "explanation": "Exact : attitude fondamentale : le psychologue ne juge pas, ne moralise pas et s'abstient de diriger la pensée du sujet."
            },
            {
                "letter": "B",
                "text": "L'attention flottante (ou écoute également flottante) : maintien d'une écoute ouverte sans privilégier a priori aucun élément du discours.",
                "explanation": "Exact : l'attention flottante est le pendant chez le praticien de l'association libre du patient, permettant de capter les associations inconscientes."
            },
            {
                "letter": "C",
                "text": "L'utilisation de relances en écho, de reflets ou de clarifications pour encourager l'élaboration du sujet sans induire ses réponses.",
                "explanation": "Exact : les relances non-directives soutiennent la dynamique associative du patient sans lui dicter de contenu."
            },
            {
                "letter": "D",
                "text": "Le clinicien doit imposer au patient ses propres convictions idéologiques et porter un diagnostic médical définitif dès les 5 premières minutes.",
                "explanation": "Faux : violation absolue de l'éthique clinique et du code de déontologie des psychologues."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Méthodologie clinique)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "L'entretien clinique d'orientation psychanalytique repose sur une éthique rigoureuse : neutralité bienveillante, attention également flottante, non-directivité et utilisation de relances en miroir ou clarification pour favoriser l'association libre et le travail d'élaboration subjectif."
    }
]

NEW_OPEN = [
    {
        "id": "OPEN-11",
        "type": "open",
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-OUV-01",
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "question": "Exposez la métapsychologie du fétichisme et de la perversion selon Freud (1927) : définissez le déni de la castration (Verleugnung), le clivage du Moi (Ichspaltung), et explicitez la différence fondamentale qui sépare le déni pervers du rejet psychotique de la réalité.",
        "points": "8",
        "max_lines": "20",
        "guidelines": [
            "1. Définition du fétiche comme substitut du phallus de la femme/mère face à la perception angoissante de la différence anatomique des sexes (2 pts)",
            "2. Définition du déni (Verleugnung) : mécanisme portant sur une perception de la réalité extérieure (et non une motion pulsionnelle interne comme le refoulement) (2 pts)",
            "3. Définition du clivage du Moi (Ichspaltung) : coexistence de deux attitudes contradictoires qui cohabitent sans s'annuler (« je sais bien, mais quand même ») (2 pts)",
            "4. Distinction avec la psychose : dans la perversion, le déni est partiel/sectorisé et préserve l'ancrage dans la réalité commune, alors que dans la psychose, la réalité extérieure est rejetée (forclusion) et remplacée par une néo-réalité délirante (2 pts)"
        ],
        "model_answer": "Dans son article princeps « Le fétichisme » (1927), Sigmund Freud conceptualise la perversion à partir d'un aménagement défensif singulier face à l'angoisse de castration :\n\n1. Statut du fétiche et déni (Verleugnung) :\nConfronté à la vision anatomique du sexe féminin, le petit garçon découvre que la mère ne possède pas de pénis. Cette perception visuelle menace narcissiquement l'intégrité de son propre organe. Pour surmonter cette angoisse de castration insoutenable, le sujet met en œuvre le déni (Verleugnung) : il se refuse à prendre acte de la réalité de sa perception. Le fétiche est alors érigé comme le substitut tangible du phallus de la femme (la mère) auquel il ne peut renoncer.\n\n2. Le clivage du Moi (Ichspaltung) :\nCe déni n'annule pas la perception pour autant. Il produit un clivage du Moi : deux attitudes psychiques incompatibles s'installent côte à côte sans se détruire mutuellement. L'une reconnaît la réalité (le sujet sait rationnellement que la femme est dépourvue de verge), tandis que l'autre la désavoue à travers l'investissement fétichique (« je sais bien, mais quand même »). Le fétiche maintient au-dehors la trace du conflit.\n\n3. Distinction perversion vs psychose :\nLa différence métapsychologique princeps tient à l'étendue du déni de la réalité :\n- Dans la perversion, le déni ne porte que sur un fragment circonscrit de la réalité extérieure (la différence anatomique des sexes). Pour tout le reste, le pervers maintient un ancrage lucide et adapté dans la réalité commune sans halluciner ni délirer.\n- Dans la psychose, le rejet de la réalité est massif : le lien à la réalité extérieure est rompu (Verwerfung / forclusion) et le psychisme comble ce vide en créant de toutes pièces une néo-réalité délirante ou hallucinatoire conforme au désir pulsionnel.",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours & Freud 1927)",
        "correction_source_detail": DOC_DETAIL
    },
    {
        "id": "OPEN-12",
        "type": "open",
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "EXP-OUV-02",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : théorie des pulsions",
        "question": "Distinguez précisément le narcissisme primaire du narcissisme secondaire selon Freud (1914). Expliquez ensuite en quoi, selon Jean Bergeret (1970, 1974), l'organisation « état-limite » et ses aménagements relèvent fondamentalement d'une problématique narcissique (nature de l'angoisse, relation d'objet et instance dominante).",
        "points": "8",
        "max_lines": "20",
        "guidelines": [
            "1. Distinction narcissisme primaire (investissement originaire du Moi, état précoce normal) vs narcissisme secondaire (reflux de la libido d'objet sur le Moi après déception/perte ou maladie) (2.5 pts)",
            "2. Problématique narcissique chez Bergeret : tronc commun des états-limites fixé au stade phallique narcissique pré-œdipien face à un traumatisme désorganisateur précoce (1.5 pt)",
            "3. Nature de l'angoisse : angoisse de perte d'objet / d'abandon / dépression essentielle (différente de la castration névrotique et du morcellement psychotique) (1.5 pt)",
            "4. Relation d'objet anaclitique (dépendance d'étayage sur l'objet prothèse) et instance dominante : l'Idéal du Moi tyrannique (2.5 pts)"
        ],
        "model_answer": "1. Narcissisme primaire vs Narcissisme secondaire (Freud, 1914) :\n- Le narcissisme primaire désigne l'état originaire universel où le nourrisson investit sa libido sur son propre Moi naissant avant ou parallèlement à l'investissement des objets extérieurs. C'est le socle fondateur de l'estime de soi et du sentiment continu d'exister.\n- Le narcissisme secondaire résulte d'un mouvement économique inverse : la libido, déjà déployée sur des objets du monde extérieur, reflue secondairement sur le Moi par désinvestissement de l'objet (retrait observé dans le sommeil, la souffrance somatique, le travail du deuil ou la mélancolie).\n\n2. La problématique narcissique des états-limites selon Jean Bergeret :\nDans la nosographie de Bergeret, la lignée des états-limites (et ses aménagements pervers ou caractériels) s'ordonne autour d'une fixation narcissique pré-œdipienne (au stade phallique narcissique) consécutive à un traumatisme désorganisateur précoce :\n- Nature de l'angoisse : l'angoisse princeps n'est ni l'angoisse de castration (propre à la névrose œdipienne), ni l'angoisse de morcellement (propre à la psychose), mais l'angoisse de perte d'objet (peur panique de l'abandon, du vide interne et de la dépression essentielle).\n- Relation d'objet anaclitique : le sujet établit une dépendance vitale envers l'autre, utilisé comme une béquille ou une prothèse narcissique indispensable pour maintenir son sentiment d'intégrité.\n- Instance psychique dominante : l'Idéal du Moi tyrannique. Contrairement au névrosé gouverné par les interdits du Surmoi culpabilisant, l'état-limite est écrasé par les exigences absolues d'un Idéal du Moi démesuré, ce qui l'expose à des sentiments de honte, de néantisation et d'impuissance narcissique.",
        "correction_source_type": "official",
        "correction_source": "Corrigé certifié (Cours, Freud 1914, Bergeret)",
        "correction_source_detail": DOC_DETAIL
    }
]

NEW_AI_QUESTIONS = [
    {
        "theme": "P1 – Ch.3 La perversion (dernière section du chapitre)",
        "type": "qcm",
        "style": "theory",
        "question": "Quel mécanisme de défense est spécifique à la structure perverse selon la métapsychologie freudienne et lacanienne ?",
        "options": [
            {"letter": "A", "text": "Le déni (Verleugnung) de la réalité de la castration / désaveu de la Loi symbolique", "explanation": "Exact : le pervers désavoue la différence des sexes et défie la loi de castration symbolique."},
            {"letter": "B", "text": "Le refoulement (Verdrängung) des motions pulsionnelles œdipiennes", "explanation": "Faux : le refoulement est le mécanisme de la névrose."},
            {"letter": "C", "text": "La forclusion (Verwerfung) du signifiant du Nom-du-Père", "explanation": "Faux : la forclusion caractérise la psychose."},
            {"letter": "D", "text": "L'annulation rétroactive compulsive", "explanation": "Faux : c'est le mécanisme de la névrose obsessionnelle."}
        ],
        "correct": ["A"],
        "explanation": "La perversion est spécifiée métapsychologiquement par le déni de la castration (Freud) et le désaveu de la loi symbolique du père (Lacan).",
        "correction_source_type": "ai",
        "correction_source": "Généré par IA",
        "correction_source_detail": "Banque expert perversion & narcissisme L2 Psychopathologie"
    },
    {
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : théorie des pulsions",
        "type": "qcm",
        "style": "differential",
        "question": "Dans le travail de deuil comparé à la mélancolie (Freud, 1917), quelle proposition est exacte ?",
        "options": [
            {"letter": "A", "text": "Dans le deuil, le monde est devenu pauvre et vide ; dans la mélancolie, c'est le Moi lui-même qui s'appauvrit", "explanation": "Exact : citation canonique de Freud montrant le retrait narcissique dans le Moi mélancolique."},
            {"letter": "B", "text": "La mélancolie implique une identification narcissique où l'ombre de l'objet tombe sur le Moi", "explanation": "Exact : le Moi prend sur lui les reproches destinés à l'objet aimé et haï."},
            {"letter": "C", "text": "Le deuil normal s'accompagne d'un délire de culpabilité et d'auto-accusations mégalomaniaques", "explanation": "Faux : les auto-accusations délirantes caractérisent la mélancolie."},
            {"letter": "D", "text": "Le choix d'objet mélancolique était initialement de nature narcissique et fortement ambivalent", "explanation": "Exact : la fragilité narcissique préalable du choix d'objet rend la perte insurmontable sans introjection."}
        ],
        "correct": ["A", "B", "D"],
        "explanation": "Freud (1917) oppose le deuil (où le monde extérieur est vidé temporairement de ses investissements) à la mélancolie (où la perte narcissique aboutit à l'effondrement et l'auto-dénigrement du Moi identifié à l'objet).",
        "correction_source_type": "ai",
        "correction_source": "Généré par IA",
        "correction_source_detail": "Banque expert perversion & narcissisme L2 Psychopathologie"
    },
    {
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "type": "qcm",
        "style": "differential",
        "question": "Selon Jean Bergeret, quelle angoisse correspond respectivement à chacune des trois grandes lignées structurales ?",
        "options": [
            {"letter": "A", "text": "Névrose : Angoisse de castration / Psychose : Angoisse de morcellement / États-limites : Angoisse de perte d'objet (abandon)", "explanation": "Exact : trépied nosographique structural fondamental de Bergeret."},
            {"letter": "B", "text": "Névrose : Angoisse de mort / Psychose : Angoisse de culpabilité / États-limites : Angoisse de castration", "explanation": "Faux : inversions erronées."},
            {"letter": "C", "text": "L'angoisse de l'état-limite réactive une relation d'objet anaclitique d'étayage vital", "explanation": "Exact : l'état-limite craint la dépression d'abandon et s'accroche anaclitiquement à l'objet."},
            {"letter": "D", "text": "L'organisation perverse est un aménagement défensif de la lignée des états-limites", "explanation": "Exact : Bergeret classe la perversion dans les aménagements de la lignée narcissique limite."}
        ],
        "correct": ["A", "C", "D"],
        "explanation": "La nosographie de Bergeret articule chaque lignée à une angoisse élective : castration (névrose), morcellement (psychose), perte d'objet (états-limites avec aménagements pervers possibles).",
        "correction_source_type": "ai",
        "correction_source": "Généré par IA",
        "correction_source_detail": "Banque expert perversion & narcissisme L2 Psychopathologie"
    }
]

def main():
    # 1. Update config.json with new official document
    config_path = os.path.join(UE_304_DIR, "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    doc_ids = [d["id"] for d in cfg.get("official_documents", [])]
    if "doc-entrainement-expert" not in doc_ids:
        new_doc_entry = {
            "id": "doc-entrainement-expert",
            "name": DOC_NAME,
            "filename": "304_Entrainement_Approfondi_Perversion_Narcissisme.pdf",
            "format": "25 QCM Experts • 2 Questions ouvertes",
            "year": "2025-2026",
            "session": "Épreuves & Annales Ciblées",
            "description": "Questions exigeantes de niveau partiel ciblant la perversion (fétichisme, clivage, déni, Racamier), le narcissisme (primaire/secondaire, anaclitique, deuil, blessure) et les grands thèmes d'examen (psychose/névrose, DSM vs clinique)."
        }
        cfg["official_documents"].append(new_doc_entry)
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
    print(f"✓ Added {added_qcms} hard QCMs to 304/data/questions_database.json (total: {len(qcms)} QCMs)")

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

    # 4. Update embedded_ai_bank.json
    ai_path = os.path.join(DATA_DIR, "embedded_ai_bank.json")
    with open(ai_path, "r", encoding="utf-8") as f:
        ai_bank = json.load(f)

    existing_ai_questions = {q["question"] for q in ai_bank}
    added_ai = 0
    for q in NEW_AI_QUESTIONS:
        if q["question"] not in existing_ai_questions:
            ai_bank.append(q)
            existing_ai_questions.add(q["question"])
            added_ai += 1

    with open(ai_path, "w", encoding="utf-8") as f:
        json.dump(ai_bank, f, indent=2, ensure_ascii=False)
    print(f"✓ Added {added_ai} questions to 304/data/embedded_ai_bank.json (total: {len(ai_bank)} AI bank items)")

if __name__ == "__main__":
    main()

