#!/usr/bin/env python3
"""Align all 20 questions of '2023-2024 – Session 1' (IDs 112..131) in
301/data/questions_database.json word-for-word with the official exam paper
'Annale 301 - 2023_2024 - Session 1.pdf' and official OMR key
'Annale 301 - 2023_2024 - Session 1 CORRECTION.pdf'.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_PATH = os.path.join(ROOT, "301", "data", "questions_database.json")

CTX_Q4_6 = (
    "Face à une situation donnée, l’enfant d’un certain niveau de développement psychologique se parle seul "
    "lorsqu’il résout une tâche, ne prend en compte qu’un point de vue pour décrire l’objet et donc utilise "
    "le langage sans visée communicative. Comment appelle-t-on cette caractéristique de la pensée de l’enfant ?"
)
CTX_Q7_8 = (
    "Vous montrez à un enfant âgé d’environ 3 ans une boîte de chocolat et vous lui demandez ce qu’il pense y "
    "trouver à l’intérieur. Il répond « Des chocolats ! ». L’enfant ouvre la boîte et constate qu’elle contient "
    "une paire de ciseaux. Vous lui demandez alors : « Que va penser ta maman du contenu de cette boîte si elle "
    "n’a pas regardé à l’intérieur ? »."
)
CTX_Q10_11 = (
    "Un chercheur a décrit le développement de l’activité graphique de l’enfant en plusieurs stades. L’un d’entre "
    "eux est appelé « réalisme intellectuel ». Quelle est la conduite enfantine caractéristique de ce stade ?"
)

UPDATES = {
    "3": {
        "question": "Des chercheurs ont décidé d’étudier le développement de l’humour chez des enfants de 3 ans. Pour ce faire, ils ont suivi 8 enfants âgés de 3 ans (+ ou – un mois) pendant 6 mois en faisant l’observation par mois lors de la lecture d’ouvrages humoristiques par les maîtresses dans une école maternelle. Comment s’appelle ce type de méthode en psychologie du développement ?",
        "correct": ["C"],
    },
    "4": {
        "context": CTX_Q4_6,
        "context_title": "Énoncé commun aux questions 4, 5 et 6",
        "question": "Face à une situation donnée, l’enfant d’un certain niveau de développement psychologique se parle seul lorsqu’il résout une tâche, ne prend en compte qu’un point de vue pour décrire l’objet et donc utilise le langage sans visée communicative. Comment appelle-t-on cette caractéristique de la pensée de l’enfant ?",
        "options": [
            {"letter": "A", "text": "La décentration", "explanation": "Faux : la décentration est précisément le dépassement de cette centration sur un seul point de vue."},
            {"letter": "B", "text": "L’habituation", "explanation": "Faux : l'habituation désigne la diminution progressive de la réponse d'attention face à un stimulus répété."},
            {"letter": "C", "text": "L’égocentrisme", "explanation": "Exact : chez Piaget, l'égocentrisme intellectuel se traduit par la centration sur un seul point de vue et par un langage égocentrique sans visée communicative."},
            {"letter": "D", "text": "L’artificialisme", "explanation": "Faux : l'artificialisme consiste à croire que les éléments naturels (montagnes, lacs) ont été fabriqués par l'être humain."},
            {"letter": "E", "text": "L’équilibration", "explanation": "Faux : l'équilibration désigne le mécanisme d'autorégulation entre assimilation et accommodation."}
        ],
        "correct": ["C"],
    },
    "5": {
        "context": CTX_Q4_6,
        "context_title": "Énoncé commun aux questions 4, 5 et 6",
        "question": "Quel est l’auteur qui a décrit et étudié précisément cette caractéristique de la pensée ?",
        "options": [
            {"letter": "A", "text": "Renée Baillargeon", "explanation": "Faux : Renée Baillargeon est connue pour ses travaux post-piagétiens sur la permanence précoce de l'objet chez le nourrisson."},
            {"letter": "B", "text": "Jérôme Bruner", "explanation": "Faux : Jérôme Bruner a théorisé l'étayage (tutelle) et les formats d'interaction."},
            {"letter": "C", "text": "Jean Piaget", "explanation": "Exact : c'est Jean Piaget (dès 1923 dans Le langage et la pensée chez l'enfant) qui a défini et étudié l'égocentrisme enfantin."},
            {"letter": "D", "text": "Lev Vygotski", "explanation": "Faux : Lev Vygotski a critiqué l'interprétation piagétienne du langage égocentrique pour y voir l'origine du langage intérieur."},
            {"letter": "E", "text": "John Bowlby", "explanation": "Faux : John Bowlby est le fondateur de la théorie de l'attachement."}
        ],
        "correct": ["C"],
    },
    "6": {
        "context": CTX_Q4_6,
        "context_title": "Énoncé commun aux questions 4, 5 et 6",
        "question": "Un autre auteur a désigné le même phénomène par l’expression « syncrétisme intellectuel ». De qui s’agit-il ?",
        "options": [
            {"letter": "A", "text": "Roger Lécuyer", "explanation": "Faux : Roger Lécuyer est un spécialiste contemporain de la perception et de la cognition du nourrisson."},
            {"letter": "B", "text": "Jean Piaget", "explanation": "Faux : Jean Piaget est l'auteur déjà cité à la question précédente pour la notion d'égocentrisme."},
            {"letter": "C", "text": "Mary Ainsworth", "explanation": "Faux : Mary Ainsworth a conçu le dispositif de la Situation Étrange évaluant l'attachement."},
            {"letter": "D", "text": "Henri Wallon", "explanation": "Exact : Henri Wallon décrit la pensée globale, confuse et indifférenciée du jeune enfant sous le terme de « syncrétisme »."},
            {"letter": "E", "text": "Lev Vygotski", "explanation": "Faux : Vygotski parle de pensée par complexes puis par concepts, et non de syncrétisme wallonien."}
        ],
        "correct": ["D"],
    },
    "7": {
        "context": CTX_Q7_8,
        "context_title": "Énoncé commun aux questions 7 et 8",
        "question": "Quelle réponse va certainement donner cet enfant ?",
        "options": [
            {"letter": "A", "text": "Cet enfant va répondre : « je ne sais pas »", "explanation": "Faux : à 3 ans, l'enfant répond avec assurance en attribuant à autrui sa propre connaissance actuelle du contenu réel."},
            {"letter": "B", "text": "Cet enfant va répondre : « Ma maman va penser qu’il y a des chocolats »", "explanation": "Faux : c'est la réponse réussie (attribution d'une fausse croyance), qui ne devient majoritaire que vers 4-5 ans."},
            {"letter": "C", "text": "Cet enfant va répondre : « Ma maman va penser qu’il y a des ciseaux »", "explanation": "Exact : à 3 ans, dans la tâche du contenu inattendu (Gopnik & Astington, 1988), l'enfant échoue à inhiber la réalité qu'il vient de découvrir et prédit que sa mère pensera qu'il y a des ciseaux."},
            {"letter": "D", "text": "Cet enfant va répondre : « Ma maman va penser que cette boîte est vide »", "explanation": "Faux : l'enfant projette le contenu réel constaté (la paire de ciseaux) et non l'absence de contenu."}
        ],
        "correct": ["C"],
        "explanation": "Dans le paradigme du contenu inattendu (boîte de chocolats contenant une paire de ciseaux, inspiré de Gopnik & Astington, 1988), l'enfant de 3 ans échoue encore aux fausses croyances et répond que sa maman pensera qu'il y a des ciseaux (réponse C)."
    },
    "8": {
        "context": CTX_Q7_8,
        "context_title": "Énoncé commun aux questions 7 et 8",
        "question": "Qu’allez-vous conclure ?",
        "options": [
            {"letter": "A", "text": "Vous allez conclure que cet enfant se situe au stade sensorimoteur du point de vue cognitif", "explanation": "Faux : à 3 ans, l'enfant a dépassé le stade sensori-moteur (0-2 ans) et se situe à la période préopératoire."},
            {"letter": "B", "text": "Vous allez conclure que cet enfant ne comprend pas que les représentations mentales peuvent différer de la réalité", "explanation": "Exact : à 3 ans, l'enfant ne maîtrise pas encore la théorie représentationnelle de l'esprit (fausses croyances) et ne dissocie pas la croyance subjective d'autrui de l'état réel du monde."},
            {"letter": "C", "text": "Vous allez conclure que cet enfant semble concevoir que lui-même ou les autres puissent avoir de fausses croyances", "explanation": "Faux : au contraire, son erreur prouve qu'il ne conçoit pas encore la fausse croyance (capacité acquise vers 4-5 ans)."},
            {"letter": "D", "text": "Vous allez conclure que cet enfant a construit une pensée catégorielle", "explanation": "Faux : le stade catégoriel (Wallon) n'apparaît que vers 6-7 ans."}
        ],
        "correct": ["B"],
    },
    "9": {
        "theme": "Ch. 4 (4.3) [CM5] Discontinuité intelligence pratique / intelligence discursive (Wallon)",
        "question": "L’intelligence est d’abord concrète, pratique puis elle devient verbale. Ces deux formes d’intelligence témoignent d’une période développementale :",
        "options": [
            {"letter": "A", "text": "Étudiée par Jean Piaget comme deux formes intellectuelles qui se complètent l’une après l’autre", "explanation": "Faux : Piaget défend une continuité fonctionnelle directe entre l'intelligence sensori-motrice en actes et la pensée représentative intériorisée."},
            {"letter": "B", "text": "Proposée par Henri Wallon pour mettre en évidence une discontinuité entre ces deux formes de compréhension du monde", "explanation": "Exact : dans De l'acte à la pensée (1942), Henri Wallon oppose l'« intelligence des situations » (pratique, spatiale) et l'« intelligence discursive » (verbale, symbolique), en soulignant une rupture qualitative entre les deux grâce à l'accès au langage et à la culture."},
            {"letter": "C", "text": "Proposée par Jérôme Bruner pour défendre la spécificité de la psychologie culturelle", "explanation": "Faux : Bruner distingue trois modes de représentation (énactif, iconique, symbolique) mais cette thèse de la discontinuité pratique/verbale caractérise spécifiquement Wallon dans le cours."},
            {"letter": "D", "text": "Remise en question dans les travaux post-piagétiens", "explanation": "Faux : cette distinction renvoie directement à la théorie wallonienne de l'intelligence des situations vs intelligence discursive."}
        ],
        "correct": ["B"],
        "explanation": "Contrairement au continuisme piagétien, Henri Wallon (De l'acte à la pensée, 1942) met en évidence une discontinuité (rupture qualitative) entre l'intelligence concrète/pratique (« intelligence des situations ») et l'intelligence verbale (« intelligence discursive »), rendue possible par l'appropriation sociale du langage."
    },
    "10": {
        "context": CTX_Q10_11,
        "context_title": "Énoncé commun aux questions 10 et 11",
        "question": "Un chercheur a décrit le développement de l’activité graphique de l’enfant en plusieurs stades. L’un d’entre eux est appelé « réalisme intellectuel ». Quelle est la conduite enfantine caractéristique de ce stade ?",
        "options": [
            {"letter": "A", "text": "L’enfant dessine ce qu’il voit et non ce qu’il sait de l’objet", "explanation": "Faux : dessiner uniquement ce qui est visible d'un point de vue optique unique définit le « réalisme visuel » (à partir de 8-9 ans)."},
            {"letter": "B", "text": "L’enfant dessine ce qu’il sait et non ce qu’il voit de l’objet", "explanation": "Exact : au stade du « réalisme intellectuel » (5-8 ans selon Luquet), l'enfant représente tous les éléments qu'il sait exister dans l'objet (procédés de transparence, rabattement, mélange des points de vue)."},
            {"letter": "C", "text": "L’enfant ne parvient pas à dessiner le thème qu’il a annoncé avant de dessiner", "explanation": "Faux : cette difficulté liée à l'incapacité synthétique relève du « réalisme manqué » (3-5 ans)."}
        ],
        "correct": ["B"],
    },
    "11": {
        "context": CTX_Q10_11,
        "context_title": "Énoncé commun aux questions 10 et 11",
        "question": "Quel est le chercheur en question ?",
        "options": [
            {"letter": "A", "text": "Le chercheur est Élisabeth Spelke", "explanation": "Faux : Elizabeth Spelke est connue pour ses travaux néo-innéistes sur les connaissances physiques précoces du nourrisson."},
            {"letter": "B", "text": "Le chercheur est Florence Laura Goodenough", "explanation": "Faux : Florence Goodenough (1926) a créé le Test du bonhomme évaluant la maturité intellectuelle."},
            {"letter": "C", "text": "Le chercheur est Georges-Henri Luquet", "explanation": "Exact : c'est Georges-Henri Luquet (Le dessin enfantin, 1927) qui a décrit les quatre stades du réalisme graphique (fortuit, manqué, intellectuel, visuel)."},
            {"letter": "D", "text": "Le chercheur est Henri Wallon", "explanation": "Faux : Henri Wallon a théorisé les stades du développement de la personnalité (impulsif, émotionnel, sensori-moteur, personnalisme, catégoriel)."}
        ],
        "correct": ["C"],
    },
    "12": {
        "question": "Des chercheurs ont mis en évidence l’origine sociale de la pensée opératoire concrète en comparant les performances des enfants qui résolvaient soit seul soit en dyades une épreuve de conservation des liquides. Comment s’appelle le processus qu’ils ont inféré à partir du dispositif expérimental pré-test/phase d’interaction/post-test ?",
        "options": [
            {"letter": "A", "text": "Le conflit sociocognitif", "explanation": "Exact : Doise, Mugny et Perret-Clermont (École de Genève de psychologie sociale génétique) ont mis en évidence le « conflit sociocognitif » grâce au paradigme pré-test / interaction en dyade / post-test."},
            {"letter": "B", "text": "L’imitation", "explanation": "Faux : les progrès observés ne s'expliquent pas par une simple imitation passive, car deux enfants non-conservants confrontant deux centrations opposées peuvent tous deux progresser."},
            {"letter": "C", "text": "L’intériorisation du conflit", "explanation": "Faux : le concept scientifique précis forgé par Doise et Mugny est le « conflit sociocognitif »."},
            {"letter": "D", "text": "Le marquage social", "explanation": "Faux : le marquage social désigne la correspondance entre les relations cognitives d'une tâche et des normes ou règles sociales régissant l'interaction."},
            {"letter": "E", "text": "Le schéma pragmatique de raisonnement", "explanation": "Faux : proposé par Cheng et Holyoak (1985), ce concept relève de la psychologie cognitive du raisonnement déductif (règles de permission/obligation)."}
        ],
        "correct": ["A"],
    },
    "14": {
        "question": "Certains chercheurs considèrent que « ce qui donne forme aux conduites humaines, ce sont principalement les contraintes d’origine sociale, contraintes qui résultent des conventions exprimant elles-mêmes l’organisation sociale et qui sont nécessaires à la formation de la conduite » (Deleau, 1999, pp. 36-37). Dans la liste de noms de chercheurs proposée ci-dessous, cocher tous les noms de ceux dont les théorisations du développement humain s’opposent à cette conception :",
        "options": [
            {"letter": "A", "text": "Jean Piaget", "explanation": "Exact : bien qu'interactionniste, Jean Piaget explique prioritairement la genèse des structures logiques par l'action du sujet sur les objets physiques et par l'équilibration interne, et non par le primat formateur des conventions sociales."},
            {"letter": "B", "text": "Lev Vygotski", "explanation": "Faux : Lev Vygotski est au contraire le représentant emblématique de cette thèse historico-culturelle (les fonctions psychiques supérieures résultent de l'intériorisation des médiations et conventions sociales)."},
            {"letter": "C", "text": "Henri Wallon", "explanation": "Faux : pour Henri Wallon, l'être humain est « génétiquement social » et le milieu social/culturel est constitutif de la personne et de l'intelligence discursive."},
            {"letter": "D", "text": "Arnold Gesell", "explanation": "Exact : Arnold Gesell défend une théorie maturationniste endogène selon laquelle le développement est réglé par une horloge biologique interne plutôt que modelé par les conventions sociales."}
        ],
        "correct": ["A", "D"],
        "explanation": "La citation de Deleau (1999) résume la perspective socio-historique et culturelle (illustrée par Vygotski et partagée par Wallon). S'y opposent dans cette liste le maturationnisme biologique d'Arnold Gesell (D) et le constructivisme épistémique de Jean Piaget (A), centré sur l'équilibration endogène des coordinations d'actions."
    },
    "15": {
        "question": "Qu’appelle-t-on les « réflexes archaïques » du nouveau-né ? Cochez toutes les propositions correctes :",
        "options": [
            {"letter": "A", "text": "Il s’agit de réactions physiques involontaires en réponse à certains stimuli spécifiques témoignant, pour certaines d’entre elles, d’un état de développement du cerveau incomplètement achevé à la naissance", "explanation": "Exact : les réflexes néonataux sont des réponses motrices involontaires déclenchées par des stimuli spécifiques, dont certains reflètent l'immaturité du contrôle cortical à la naissance."},
            {"letter": "B", "text": "Ces réflexes sont appelés « archaïques » car ils vont disparaître au cours du développement", "explanation": "Exact : ils sont dits « archaïques » (ou primaires/transitoires) parce qu'ils disparaissent normalement au cours des premiers mois de vie."},
            {"letter": "C", "text": "La persistance de ces réflexes au-delà de l’âge de 6 mois peut indiquer des problèmes neurologiques", "explanation": "Exact : le maintien de réflexes archaïques (Moro, Babinski, marche automatique) au-delà de 6 mois constitue un signe d'alerte neurologique."},
            {"letter": "D", "text": "Le réflexe rotulien est un exemple de réflexe archaïque", "explanation": "Faux : le réflexe rotulien n'est pas un réflexe archaïque transitoire du nouveau-né, mais un réflexe ostéotendineux permanent présent toute la vie."},
            {"letter": "E", "text": "Le réflexe palpébral reste présent tout au long de la vie", "explanation": "Faux au regard de la question posée (et non cochée dans le corrigé officiel 2023-2024 Session 1) : bien que le réflexe palpébral persiste effectivement toute la vie, il ne définit justement pas ce qu'on appelle les « réflexes archaïques » du nouveau-né."}
        ],
        "correct": ["A", "B", "C"],
    },
    "17": {
        "question": "Cochez toutes les propositions correctes qui caractérisent le langage égocentrique :",
        "options": [
            {"letter": "A", "text": "La répétition de syllabes ou de mots pour le plaisir et sans s’adresser à quelqu’un est une forme de langage égocentrique", "explanation": "Exact : la répétition ludique de syllabes ou de mots sans visée communicative (écholalie) est la première des trois catégories de langage égocentrique décrites par Piaget (1923)."},
            {"letter": "B", "text": "Dans le langage égocentrique, il n’y a pas de fonction sociale des mots", "explanation": "Exact : selon la définition piagétienne, dans le langage égocentrique l'enfant parle pour lui-même sans chercher à agir sur un interlocuteur ni à échanger socialement."},
            {"letter": "C", "text": "Quand l’enfant parle tout haut pour soi devant les autres mais sans s’adresser à eux, ce n’est pas du langage égocentrique", "explanation": "Faux : parler tout haut pour soi en présence d'autrui sans chercher à communiquer avec lui correspond précisément au monologue et au monologue collectif, qui sont des formes typiques de langage égocentrique."},
            {"letter": "D", "text": "Pour Vygotski, le langage égocentrique s’intériorise et devient une sorte d’intermédiaire entre le langage social et le langage intérieur", "explanation": "Exact : pour Lev Vygotski (1934), le langage égocentrique ne s'éteint pas mais constitue la forme transitoire intermédiaire issue du langage social qui s'intériorise progressivement en langage intérieur."},
            {"letter": "E", "text": "Pour Piaget, le langage égocentrique disparaît au cours du développement psychologique", "explanation": "Exact : pour Jean Piaget, le langage égocentrique traduit l'indifférenciation cognitive initiale et régresse jusqu'à disparaître vers 7 ans au profit du langage socialisé."}
        ],
        "correct": ["A", "B", "D", "E"],
        "explanation": "Cette question articule les deux lectures classiques du langage égocentrique (CM5, § 4.2.3) : Piaget (1923) y regroupe l'écholalie (A), le monologue et le monologue collectif (ce qui rend C fausse), dépourvus de fonction communicative sociale (B) et voués à disparaître vers 7 ans (E), tandis que Vygotski (1934) montre qu'il s'agit d'un maillon intermédiaire d'autorégulation qui s'intériorise en langage intérieur (D)."
    },
    "19": {
        "question": "Dans un contexte expérimental, que peut traduire une modification du rythme cardiaque du fœtus ?",
        "options": [
            {"letter": "A", "text": "Des capacités d’apprentissage", "explanation": "Exact : l'habituation et la réaction à la nouveauté mesurées par le rythme cardiaque fœtal attestent de capacités prénatales de mémorisation et d'apprentissage (ex. reconnaissance d'une comptine entendue in utero, DeCasper & Spence)."},
            {"letter": "B", "text": "Un seuil perceptif, par exemple sa perception auditive", "explanation": "Exact : une variation de la fréquence cardiaque lors de l'émission d'un son permet de déterminer les seuils de détection et de discrimination sensorielle du fœtus."},
            {"letter": "C", "text": "Une variation de son niveau attentionnel", "explanation": "Exact : une décélération ou accélération cardiaque traduit typiquement une réaction d'orientation et de mobilisation attentionnelle du fœtus face à une stimulation."},
            {"letter": "D", "text": "Des biais dans le recueil de données perçus grâce au progrès des outils de mesure", "explanation": "Faux : la variation du rythme cardiaque fœtal est un indicateur psychophysiologique valide et non un simple artefact ou biais de mesure."}
        ],
        "correct": ["A", "B", "C"],
    },
    "20": {
        "question": "Cochez toutes les propositions correctes relatives à la « psychologie du développement » :",
        "options": [
            {"letter": "A", "text": "C’est une sous-discipline de la psychologie qui permet de prescrire des règles éducatives aux parents et aux professionnels de l’éducation et de la formation", "explanation": "Faux : la psychologie du développement est une démarche scientifique descriptive et explicative, et non une discipline normative ou prescriptive dictant des règles éducatives."},
            {"letter": "B", "text": "La psychologie du développement est essentiellement une psychologie comparative", "explanation": "Exact : étudier le changement développemental suppose toujours de comparer des conduites ou des organisations psychologiques à travers le temps, les âges, les contextes ou les espèces (CM1)."},
            {"letter": "C", "text": "La psychologie du développement est uniquement expert du développement psychologique des enfants et/ou des adolescents", "explanation": "Faux : le développement psychologique ne s'arrête pas à l'adolescence mais s'étudie tout au long de la vie entière (perspective « Vie Entière » / Life-span, de la période fœtale au vieillissement)."},
            {"letter": "D", "text": "Elle est l’étude de l’ensemble des processus de transformation qui affectent soit les organismes vivants, soit les institutions humaines, soit leurs différentes propriétés", "explanation": "Exact : cette définition générale du concept de « développement » présentée dès le CM1 englobe l'ensemble des processus de transformation au cours du temps."},
            {"letter": "E", "text": "Les changements étudiés par le psychologue du développement relèvent de différentes échelles de temps", "explanation": "Exact : le CM1 distingue quatre grandes échelles temporelles articulées (phylogenèse, anthropogenèse socio-historique, ontogenèse et microgenèse)."}
        ],
        "correct": ["B", "D", "E"],
        "explanation": "Conformément au CM1, la psychologie du développement n'est ni normative/prescriptive (A faux) ni restreinte à l'enfance et l'adolescence (C faux) : c'est une science fondamentalement comparative (B vrai) qui étudie les processus de transformation (D vrai) inscrits dans plusieurs échelles de temps complémentaires (E vrai)."
    },
}


def main():
    with open(DB_PATH, "r", encoding="utf-8") as f:
        db = json.load(f)

    updated_count = 0
    for q in db:
        if q.get("document") == "2023-2024 – Session 1":
            qn = str(q.get("q_num"))
            q["correction_source_type"] = "official"
            q["correction_source"] = "Corrigé officiel"
            q["correction_source_detail"] = "Annale 301 - 2023_2024 - Session 1 CORRECTION.pdf (Grille officielle UT2J)"
            if qn in UPDATES:
                for k, v in UPDATES[qn].items():
                    q[k] = v
                updated_count += 1

    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Aligned {updated_count} questions in '2023-2024 – Session 1' with official PDF & OMR key.")


if __name__ == "__main__":
    main()
