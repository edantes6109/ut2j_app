#!/usr/bin/env python3
"""Sync official end-of-slide CM QCM examples from
'UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf':
- Keep existing non-duplicate / previously added CM examples (CM4 Q1, CM4 Q2, CM5-6 Q3)
- Add the 2 new/updated 2026-2027 variants from CM5 & CM6 (Q1 with option D 'La réversibilité',
  and Q2 explicitly referencing 'l'épreuve de Wimmer & Perner (1983)' with '4 ans et demi')
- Do NOT duplicate CM1 Q1, CM1 Q2, CM2 Q1, CM3 Q1 which are already present word-for-word in
  2020-2021 (IDs 70..73), while fixing ID 70's answer key from student ['A','B','C'] to
  the official teacher key ['A','B','D'] given on page 10 of the PDF.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_PATH = os.path.join(ROOT, "301", "data", "questions_database.json")
AI_PATH = os.path.join(ROOT, "301", "data", "embedded_ai_bank.json")

DOC_EXAMPLES = "Exemples de QCM présentés en CM (2026-2027)"
PDF_SOURCE = "UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf"

CTX_TOM_CM56 = (
    "Énoncé lié (CM5 & CM6 – Q1 & Q2) : « Q1. Comment s’appelle la capacité de l’enfant à attribuer "
    "à autrui des fausses croyances ? »"
)

CM4_Q1_SCHEME = {
    "document": DOC_EXAMPLES,
    "source": PDF_SOURCE,
    "q_num": "1",
    "theme": "Ch. 3 (3.4) [Exemple CM4] Schème, assimilation et accommodation (Piaget)",
    "question": "Le même terme à trouver s’applique aux conduites suivantes : Le passage du réflexe au …………. se fait par intégration au réflexe d’éléments sensorimoteurs nouveaux et jusque-là indépendants, grâce au processus d’assimilation. En s’appliquant à des objets nouveaux, le …………. tend à s’enrichir de nouvelles structures d’action. Lorsque l’enfant entre en contact avec des objets auxquels les ..…… dont ils disposent ne parviennent pas à s’appliquer, il est conduit à les modifier et les diversifier de façon plus fine, grâce au processus d’accommodation.",
    "options": [
        {
            "letter": "A",
            "text": "Comportement",
            "explanation": "Faux : le terme général de « comportement » renvoie à la réponse observable externe et non à la structure interne d'action soumise à l'assimilation et à l'accommodation chez Piaget."
        },
        {
            "letter": "B",
            "text": "Schème",
            "explanation": "Exact : c'est le « schème » (canevas généralisable d'une action) qui prolonge le réflexe par assimilation, s'enrichit au contact d'objets nouveaux et se différencie par accommodation."
        },
        {
            "letter": "C",
            "text": "Concept",
            "explanation": "Faux : le « concept » relève de la pensée représentative et catégorielle abstraite, et non de l'action sensori-motrice issue des réflexes."
        },
        {
            "letter": "D",
            "text": "Schéma",
            "explanation": "Faux : Piaget distingue le « schème » (structure opérative générale d'une action) du « schéma » (représentation figurative simplifiée)."
        },
        {
            "letter": "E",
            "text": "Format",
            "explanation": "Faux : le « format » est le concept de Jerome Bruner désignant les routines d'interaction contingentes parent-enfant."
        }
    ],
    "correct": ["B"],
    "correction_source_type": "official",
    "correction_source": "Corrigé officiel CM",
    "correction_source_detail": "UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf (CM4 Q1 : B)",
    "explanation": "Chez Jean Piaget (CM4, Ch. 3), le « schème » est la structure ou l'organisation générale d'une action qui se conserve lors de ses répétitions, se consolide par l'exercice et s'applique à des situations nouvelles par assimilation tout en se modifiant et en se diversifiant par accommodation."
}

CM4_Q2_SPEECH = {
    "document": DOC_EXAMPLES,
    "source": PDF_SOURCE,
    "q_num": "2",
    "theme": "Ch. 3 (3.3) [Exemple CM4] Perception de la parole chez le nourrisson",
    "question": "Cochez toutes les propositions correctes qui caractérisent la perception de la parole chez le nourrisson :",
    "options": [
        {
            "letter": "A",
            "text": "Le nourrisson de 1 à 2 mois est capable de discriminer des sons proches (comme « b » et « p ») des langages humains, quelles que soient les paroles qu’il entend.",
            "explanation": "Exact : dès 1 à 2 mois (Eimas et al., 1971), le nourrisson est capable de discriminer catégoriellement des phonèmes proches (comme [ba] et [pa]) de toutes les langues humaines."
        },
        {
            "letter": "B",
            "text": "Le nourrisson préfère les paroles prononcées par sa mère à celles prononcées par une autre femme.",
            "explanation": "Exact : grâce à la familiarisation auditive prénatale in utero (DeCasper & Fifer, 1980), le nourrisson reconnaît et préfère écouter la voix de sa mère plutôt que celle d'une autre femme."
        },
        {
            "letter": "C",
            "text": "La compétence à discriminer des sons proches (comme « b » et « p ») des langages humains, quelles que soient les paroles qu’il entend, augmente avec l’âge.",
            "explanation": "Faux : cette capacité universelle n'augmente pas avec l'âge ; elle diminue au contraire vers la fin de la première année (vers 8-10 mois, Werker & Desjardins, 1999) au profit d'une spécialisation perceptive sur les seuls contrastes phonémiques de la langue maternelle."
        }
    ],
    "correct": ["A", "B"],
    "correction_source_type": "official",
    "correction_source": "Corrigé officiel CM",
    "correction_source_detail": "UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf (CM4 Q2 : A, B)",
    "explanation": "Les travaux sur la perception précoce de la parole (Eimas et al., 1971 ; DeCasper & Fifer, 1980 ; Werker & Desjardins, 1999) démontrent que le nourrisson préfère d'emblée la voix maternelle et possède à 1-2 mois une capacité universelle à discriminer les phonèmes proches de toutes les langues du monde, capacité qui décline vers 8-10 mois lors de l'accordage sur la langue maternelle."
}

CM56_Q1_TOM = {
    "document": DOC_EXAMPLES,
    "source": PDF_SOURCE,
    "q_num": "3",
    "theme": "Ch. 4 (4.3) [Exemple CM5-CM6] Attribution de fausses croyances et théorie de l'esprit",
    "question": "Comment s’appelle la capacité de l’enfant à attribuer à autrui des fausses croyances ?",
    "options": [
        {
            "letter": "A",
            "text": "La psychométrie",
            "explanation": "Faux : la psychométrie désigne l'ensemble des méthodes de mesure standardisée (tests, échelles) en psychologie."
        },
        {
            "letter": "B",
            "text": "La théorie de l’esprit",
            "explanation": "Exact : attribuer des états mentaux (désirs, intentions, croyances vraies ou fausses) à soi-même et à autrui pour prédire et expliquer les conduites relève de la « théorie de l'esprit » (Premack & Woodruff, 1978 ; Wimmer & Perner, 1983)."
        },
        {
            "letter": "C",
            "text": "L’habituation/réaction à la nouveauté",
            "explanation": "Faux : il s'agit d'un paradigme expérimental d'étude des compétences perceptives et mnésiques précoces chez le nourrisson."
        },
        {
            "letter": "D",
            "text": "La réversibilité",
            "explanation": "Faux : chez Piaget, la réversibilité (par inversion ou par réciprocité) est la propriété fondamentale des opérations logiques concrètes vers 7-8 ans."
        }
    ],
    "correct": ["B"],
    "correction_source_type": "official",
    "correction_source": "Corrigé officiel CM",
    "correction_source_detail": "UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf (CM5 & CM6 Q1 : B)",
    "explanation": "La capacité à comprendre qu'autrui peut détenir une représentation mentale erronée de la réalité (« fausse croyance ») et agir en fonction de celle-ci constitue le marqueur décisif de la « théorie de l'esprit » (CM6, § 4.3.4)."
}

CM56_Q2_WIMMER = {
    "document": DOC_EXAMPLES,
    "source": PDF_SOURCE,
    "q_num": "4",
    "theme": "Ch. 4 (4.3) [Exemple CM5-CM6] Âge de réussite à l'épreuve de Wimmer & Perner (1983)",
    "context": CTX_TOM_CM56,
    "context_title": "Question liée (CM5 & CM6 – Théorie de l'esprit)",
    "question": "À partir de quel âge cette compétence est présente chez l’enfant selon l’épreuve de Wimmer & Perner (1983) ?",
    "options": [
        {
            "letter": "A",
            "text": "3 ans",
            "explanation": "Faux : à 3 ans, la majorité des enfants échouent à l'épreuve de Maxi et du chocolat (biais de réalité : ils prédisent que Maxi cherchera le chocolat là où il a été déplacé en son absence)."
        },
        {
            "letter": "B",
            "text": "4 ans et demi",
            "explanation": "Exact : selon l'épreuve princeps du transfert inattendu (Maxi et le chocolat) de Wimmer et Perner (1983), c'est autour de 4 ans / 4 ans et demi que les enfants réussissent majoritairement à attribuer une fausse croyance."
        },
        {
            "letter": "C",
            "text": "7-8 ans",
            "explanation": "Faux : 7-8 ans correspond à l'accès aux opérations concrètes piagétiennes et aux fausses croyances de second ordre, alors que la fausse croyance de premier ordre chez Wimmer & Perner (1983) est acquise dès 4 ans et demi."
        },
        {
            "letter": "D",
            "text": "11 ans",
            "explanation": "Faux : 11-12 ans correspond à l'émergence des opérations formelles hypothético-déductives chez Piaget."
        }
    ],
    "correct": ["B"],
    "correction_source_type": "official",
    "correction_source": "Corrigé officiel CM",
    "correction_source_detail": "UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf (CM5 & CM6 Q2 : B)",
    "explanation": "Dans l'épreuve classique de transfert inattendu (« Maxi et le chocolat ») de Wimmer et Perner (1983), les enfants de 3 ans échouent massivement tandis que la compréhension de la fausse croyance de premier ordre s'installe à partir d'environ 4 ans et demi (réponse B)."
}

CM56_Q3_SEMIOTIC = {
    "document": DOC_EXAMPLES,
    "source": PDF_SOURCE,
    "q_num": "5",
    "theme": "Ch. 4 (4.2) [Exemple CM5-CM6] Les cinq conduites de la fonction sémiotique (Piaget)",
    "question": "Jouer à faire semblant, parler, imiter sans le modèle, dessiner, construire des images mentales constituent des conduites qui définissent _______________ :",
    "options": [
        {
            "letter": "A",
            "text": "Un manque de décentration",
            "explanation": "Faux : le manque de décentration caractérise l'égocentrisme cognitif préopératoire, et non l'apparition de ces cinq conduites représentatives qui marquent au contraire l'accès à l'évocation symbolique d'objets ou d'événements absents."
        },
        {
            "letter": "B",
            "text": "Une étape de développement",
            "explanation": "Faux : ces cinq conduites ne désignent pas le nom d'un stade ou d'une étape de développement en soi, mais les cinq manifestations solidaires d'une même capacité représentative générale."
        },
        {
            "letter": "C",
            "text": "La fonction sémiotique",
            "explanation": "Exact : chez Jean Piaget (CM5, § 4.2.1), l'apparition quasi simultanée vers 18-24 mois de ces cinq conduites — jeu symbolique (« jouer à faire semblant »), langage (« parler »), imitation différée (« imiter sans le modèle »), dessin et image mentale — définit la « fonction sémiotique » (ou symbolique)."
        },
        {
            "letter": "D",
            "text": "La pensée intuitive",
            "explanation": "Faux : la pensée intuitive désigne la seconde sous-période du stade préopératoire (entre 4/5 et 6/7 ans), dominée par la centration perceptive et l'irréversibilité, alors que ces cinq conduites définissent la fonction sémiotique qui émerge dès 18-24 mois."
        }
    ],
    "correct": ["C"],
    "correction_source_type": "official",
    "correction_source": "Corrigé officiel CM",
    "correction_source_detail": "UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf (CM5 & CM6 Q3 : C)",
    "explanation": "Selon Jean Piaget (CM5, Ch. 4, § 4.2.1), l'émergence conjointe vers 18-24 mois de cinq conduites — l'imitation différée (« imiter sans le modèle »), le jeu symbolique (« jouer à faire semblant »), le dessin, l'image mentale et le langage (« parler ») — définit la « fonction sémiotique » (ou fonction symbolique), c'est-à-dire la capacité de représenter un signifié absent au moyen d'un signifiant différencié (symbole motivé ou signe conventionnel)."
}


def main():
    with open(DB_PATH, "r", encoding="utf-8") as f:
        db = json.load(f)

    for q in db:
        # Fix ID 70 (2020-2021 Q1 = CM1 Q1): official teacher answer key on p. 10 is A, B, D (not student A, B, C)
        if q.get("id") == 70:
            q["correct"] = ["A", "B", "D"]
            q["correction_source_type"] = "official"
            q["correction_source"] = "Corrigé officiel CM"
            q["correction_source_detail"] = "UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf (CM1 Q1 : A, B, D)"
            for opt in q["options"]:
                if opt["letter"] == "C":
                    opt["explanation"] = (
                        "Faux : le psychologue du développement n'étudie pas uniquement l'échelle de temps long ; "
                        "le CM1 distingue quatre échelles temporelles complémentaires incluant la microgenèse (temps court)."
                    )
                elif opt["letter"] == "D":
                    opt["explanation"] = (
                        "Exact : comme le confirme le corrigé officiel du CM1 (A, B, D), la psychologie du développement "
                        "est essentiellement une psychologie comparative (comparaison entre âges, temps, milieux ou espèces)."
                    )
            q["explanation"] = (
                "Conformément au corrigé officiel du CM1 (A, B, D), la psychologie du développement étudie l'ensemble des processus "
                "de transformation (A), articulant maturation endogène du SNC et appropriation/intériorisation d'instruments culturels "
                "produits par autrui (B), dans une démarche essentiellement comparative (D). Elle ne se limite pas au seul temps long (C faux) "
                "et ne prescrit pas de règles éducatives normatives (E faux)."
            )

        # Upgrade IDs 71, 72, 73, 74, 75, 78 source metadata to note official CM answer confirmation
        elif q.get("id") in (71, 72, 73, 74, 75, 78):
            q["correction_source_type"] = "official"
            q["correction_source"] = "Corrigé officiel CM"
            q["correction_source_detail"] = "UE301T–Ex QCM fin des Diapos CM_2026-2027.pdf"
            if q.get("id") == 78:
                q["options"][0]["text"] = "un manque de décentration"
                q["options"][0]["explanation"] = (
                    "Faux : le manque de décentration caractérise l'égocentrisme cognitif préopératoire, "
                    "et non l'apparition de ces cinq conduites représentatives qui marquent au contraire un saut qualitatif vers la représentation mentale."
                )

    db = [q for q in db if q.get("document") != DOC_EXAMPLES]
    max_id = max((int(q.get("id", 0)) for q in db), default=0)

    examples_list = [CM4_Q1_SCHEME, CM4_Q2_SPEECH, CM56_Q1_TOM, CM56_Q2_WIMMER, CM56_Q3_SEMIOTIC]
    for idx, item in enumerate(examples_list, start=1):
        db.append({
            "id": max_id + idx,
            "type": "qcm",
            **item,
        })

    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Updated {DB_PATH}: {len(db)} total QCMs ({len(examples_list)} in '{DOC_EXAMPLES}', ID 70 key fixed to A,B,D).")


if __name__ == "__main__":
    main()
