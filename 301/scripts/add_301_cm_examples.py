#!/usr/bin/env python3
"""Add official in-class QCM examples ('Exemples de QCM présentés en CM (2026-2027)')
to 301/data/questions_database.json and 301/data/embedded_ai_bank.json, and fix the
student-retyping typo on 2020-2021 Q9 (ID 78: 'décentration' instead of 'concentration').
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_PATH = os.path.join(ROOT, "301", "data", "questions_database.json")
AI_PATH = os.path.join(ROOT, "301", "data", "embedded_ai_bank.json")

DOC_EXAMPLES = "Exemples de QCM présentés en CM (2026-2027)"

Q1_SCHEME = {
    "document": DOC_EXAMPLES,
    "source": "Diaporamas CM PY00301T (Exemples de QCM en séance)",
    "q_num": "1",
    "theme": "Ch. 3 (3.4) [Exemple CM] Schème, assimilation et accommodation (Piaget)",
    "question": "Le même terme à trouver s'applique aux conduites suivantes : Le passage du réflexe au ............ se fait par intégration au réflexe d'éléments sensorimoteurs nouveaux et jusque-là indépendants, grâce au processus d'assimilation. En s'appliquant à des objets nouveaux, le ............ tend à s'enrichir de nouvelles structures d'action. Lorsque l'enfant entre en contact avec des objets auxquels les ......... dont ils disposent ne parviennent pas à s'appliquer, il est conduit à les modifier et les diversifier de façon plus fine, grâce au processus d'accommodation.",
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
    "correction_source": "Exemple de QCM présenté en CM",
    "correction_source_detail": "Diaporama CM PY00301T – Exemples de QCM corrigés en séance",
    "explanation": "Chez Jean Piaget (CM4, Ch. 3), le « schème » est la structure ou l'organisation générale d'une action qui se conserve lors de ses répétitions, se consolide par l'exercice et s'applique à des situations nouvelles par assimilation tout en se modifiant et en se diversifiant par accommodation."
}

Q2_SPEECH = {
    "document": DOC_EXAMPLES,
    "source": "Diaporamas CM PY00301T (Exemples de QCM en séance)",
    "q_num": "2",
    "theme": "Ch. 3 (3.3) [Exemple CM] Perception de la parole chez le nourrisson",
    "question": "Cochez toutes les propositions correctes qui caractérisent la perception de la parole chez le nourrisson :",
    "options": [
        {
            "letter": "A",
            "text": "Le nourrisson de 1 à 2 mois est capable de discriminer des sons proches (comme « b » et « p ») des langages humains, quelles que soient les paroles qu'il entend.",
            "explanation": "Exact : dès 1 à 2 mois (Eimas et al., 1971), le nourrisson est capable de discriminer catégoriellement des phonèmes proches (comme [ba] et [pa]) de toutes les langues humaines."
        },
        {
            "letter": "B",
            "text": "Le nourrisson préfère les paroles prononcées par sa mère à celles prononcées par une autre femme.",
            "explanation": "Exact : grâce à la familiarisation auditive prénatale in utero (DeCasper & Fifer, 1980), le nourrisson reconnaît et préfère écouter la voix de sa mère plutôt que celle d'une autre femme."
        },
        {
            "letter": "C",
            "text": "La compétence à discriminer des sons proches (comme « b » et « p ») des langages humains, quelles que soient les paroles qu'il entend, augmente avec l'âge.",
            "explanation": "Faux : cette capacité universelle n'augmente pas avec l'âge ; elle diminue au contraire vers la fin de la première année (vers 8-10 mois, Werker & Desjardins, 1999) au profit d'une spécialisation perceptive sur les seuls contrastes phonémiques de la langue maternelle."
        }
    ],
    "correct": ["A", "B"],
    "correction_source_type": "official",
    "correction_source": "Exemple de QCM présenté en CM",
    "correction_source_detail": "Diaporama CM PY00301T – Exemples de QCM corrigés en séance",
    "explanation": "Les travaux sur la perception précoce de la parole (Eimas et al., 1971 ; DeCasper & Fifer, 1980 ; Werker & Desjardins, 1999) démontrent que le nourrisson préfère d'emblée la voix maternelle et possède à 1-2 mois une capacité universelle à discriminer les phonèmes proches de toutes les langues du monde, capacité qui décline vers 8-10 mois lors de l'accordage sur la langue maternelle."
}

Q3_SEMIOTIC = {
    "document": DOC_EXAMPLES,
    "source": "Diaporamas CM PY00301T (Exemples de QCM en séance)",
    "q_num": "3",
    "theme": "Ch. 4 (4.2) [Exemple CM] Les cinq conduites de la fonction sémiotique (Piaget)",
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
    "correction_source": "Exemple de QCM présenté en CM",
    "correction_source_detail": "Diaporama CM5 PY00301T – Exemple de QCM n°3",
    "explanation": "Selon Jean Piaget (CM5, Ch. 4, § 4.2.1), l'émergence conjointe vers 18-24 mois de cinq conduites — l'imitation différée (« imiter sans le modèle »), le jeu symbolique (« jouer à faire semblant »), le dessin, l'image mentale et le langage (« parler ») — définit la « fonction sémiotique » (ou fonction symbolique), c'est-à-dire la capacité de représenter un signifié absent au moyen d'un signifiant différencié (symbole motivé ou signe conventionnel)."
}


def main():
    # 1. Update questions_database.json
    with open(DB_PATH, "r", encoding="utf-8") as f:
        db = json.load(f)

    # Also update ID 78 (2020-2021 Q9) explanation/option A note while preserving fidélité
    for q in db:
        if q.get("id") == 78:
            q["options"][0]["text"] = "un manque de décentration"
            q["options"][0]["explanation"] = (
                "Faux : le manque de décentration caractérise l'égocentrisme cognitif préopératoire, "
                "et non l'apparition de ces cinq conduites représentatives qui marquent au contraire un saut qualitatif vers la représentation mentale."
            )

    db = [q for q in db if q.get("document") != DOC_EXAMPLES]
    max_id = max((int(q.get("id", 0)) for q in db), default=0)

    for idx, item in enumerate([Q1_SCHEME, Q2_SPEECH, Q3_SEMIOTIC], start=1):
        db.append({
            "id": max_id + idx,
            "type": "qcm",
            **item,
        })

    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)
        f.write("\n")

    # 2. Update embedded_ai_bank.json (add Q3 right after Q2 if not already present)
    with open(AI_PATH, "r", encoding="utf-8") as f:
        ai = json.load(f)

    ai_q3 = {
        "theme": "Ch. 4 (4.2) Fonction sémiotique (les 5 conduites chez Piaget)",
        "type": "qcm",
        "style": "theory",
        "question": Q3_SEMIOTIC["question"],
        "options": Q3_SEMIOTIC["options"],
        "correct": Q3_SEMIOTIC["correct"],
        "explanation": Q3_SEMIOTIC["explanation"],
        "correction_source_type": "official",
        "correction_source": "Exemple de QCM de cours",
        "correction_source_detail": "Diaporama CM5 PY00301T – Exemple de QCM n°3",
    }

    ai = [q for q in ai if not q.get("question", "").startswith("Jouer à faire semblant, parler, imiter sans le modèle")]
    # Insert right after Q2 (index 22)
    insert_pos = 22 if len(ai) >= 22 else len(ai)
    ai.insert(insert_pos, ai_q3)

    with open(AI_PATH, "w", encoding="utf-8") as f:
        json.dump(ai, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Updated {DB_PATH}: {len(db)} total QCMs (+3 in '{DOC_EXAMPLES}').")
    print(f"Updated {AI_PATH}: {len(ai)} total AI bank items.")


if __name__ == "__main__":
    main()
