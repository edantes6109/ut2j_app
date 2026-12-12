# -*- coding: utf-8 -*-
"""
UE 303 - Statistiques en Psychologie
Examen Blanc 2026-2027 (14 QCM)
Source: examen blanc 303 2026-2027.pdf (Stéphane Perrissol)
Correction key verified against official corrigé (S. Perrissol).
"""

EB2627_EX1_CONTEXT = (
    "Un jeune chercheur espagnol tente de comprendre si la perception des catastrophes naturelles des Espagnols a un effet sur leur représentation du réchauffement climatique. "
    "Il part dans différentes régions espagnoles pour recueillir ses données. Il interroge notamment en Septembre 2024 des habitants de la région de Valence.\n"
    "Parmi son questionnaire, il développe l'échelle de représentation du réchauffement climatique (échelle = 10 cm) :\n"
    "« Je pense que le réchauffement climatique est une invention ________________________ Je pense que le réchauffement climatique est une réalité »\n"
    "Alors qu'il visait initialement la réalisation d'une étude comparative nationale, un évènement va perturber sa recherche : les inondations du 29 Octobre 2024 survenues dans la région de Valence.\n"
    "Avant les inondations, il avait interrogé 28 habitants de la région de Valence (14 de sexe masculin et 14 de sexe féminin). "
    "Il décide, en Novembre 2024, d'interroger à nouveau ces mêmes habitants pour comprendre si cette catastrophe naturelle (les inondations du 29 Octobre) a changé leur représentation du réchauffement climatique en repassant, notamment, l'échelle précédemment notée.\n"
    "Le chercheur suppose que ces habitants qui viennent d'expérimenter une catastrophe naturelle se représenteront davantage le réchauffement climatique comme une réalité qu'avant la catastrophe."
)

EB2627_EX1_SUITE_CONTEXT = (
    "Le chercheur poursuit sa recherche. Il cherche cette fois à comparer les représentations du réchauffement climatique des habitants de Séville (n = 17) et les représentations des habitants de Madrid (n = 15) [sur la même échelle de 10 cm]. "
    "Les données avaient été recueillies avant les inondations.\n"
    "Le chercheur fait l'hypothèse qu'il y aura une différence entre les représentations du réchauffement climatique entre les habitants de Madrid et les habitants de Séville. "
    "Les conditions d'application ont été vérifiées."
)

EB2627_DESCRIPTIVES_SHAPIRO_HTML = """<div class="space-y-1 text-xs">
  <div class="font-bold text-slate-800">Statistiques descriptives</div>
  <table class="w-full max-w-lg text-left border-collapse font-sans">
    <thead>
      <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
        <th class="py-1.5 pr-4"></th>
        <th class="py-1.5 px-3 text-right">Avant les inondations</th>
        <th class="py-1.5 pl-3 text-right">Après les inondations</th>
      </tr>
    </thead>
    <tbody class="text-slate-900">
      <tr><td class="py-0.5 pr-4">N</td><td class="py-0.5 px-3 text-right">28</td><td class="py-0.5 pl-3 text-right">28</td></tr>
      <tr><td class="py-0.5 pr-4">Manquants</td><td class="py-0.5 px-3 text-right">0</td><td class="py-0.5 pl-3 text-right">0</td></tr>
      <tr><td class="py-0.5 pr-4">Moyenne</td><td class="py-0.5 px-3 text-right">5.09</td><td class="py-0.5 pl-3 text-right">5.90</td></tr>
      <tr><td class="py-0.5 pr-4">Médiane</td><td class="py-0.5 px-3 text-right">4.95</td><td class="py-0.5 pl-3 text-right">6.20</td></tr>
      <tr><td class="py-0.5 pr-4">Ecart-type</td><td class="py-0.5 px-3 text-right">2.58</td><td class="py-0.5 pl-3 text-right">2.52</td></tr>
      <tr><td class="py-0.5 pr-4">Minimum</td><td class="py-0.5 px-3 text-right">1.00</td><td class="py-0.5 pl-3 text-right">1.00</td></tr>
      <tr><td class="py-0.5 pr-4">Maximum</td><td class="py-0.5 px-3 text-right">10.0</td><td class="py-0.5 pl-3 text-right">10.0</td></tr>
      <tr class="bg-indigo-50/50 font-semibold"><td class="py-0.5 pr-4">W de Shapiro-Wilk</td><td class="py-0.5 px-3 text-right">0.961</td><td class="py-0.5 pl-3 text-right">0.962</td></tr>
      <tr class="border-b-2 border-slate-800 bg-indigo-50/50 font-semibold"><td class="py-1 pr-4">Valeur p de Shapiro-Wilk</td><td class="py-1 px-3 text-right">0.363</td><td class="py-1 pl-3 text-right">0.390</td></tr>
    </tbody>
  </table>
</div>"""

EB2627_CHART_AND_TABLE_HTML = EB2627_DESCRIPTIVES_SHAPIRO_HTML + """
<div class="mt-3 pt-3 border-t border-slate-200 space-y-2 text-xs">
  <div class="font-semibold text-slate-800">Avec l'appui de ses analyses descriptives, le chercheur construit le graphique suivant :</div>
  <div class="bg-white border border-slate-200 rounded-lg p-3 max-w-lg">
    <svg viewBox="0 0 440 250" class="w-full h-auto font-sans" role="img" aria-label="Graphique des moyennes avant et après les inondations">
      <!-- Y-axis title -->
      <text x="16" y="120" transform="rotate(-90 16 120)" text-anchor="middle" font-size="9.5" fill="#1e293b" font-weight="600">Moyenne de représentation du réchauffement climatique</text>
      <!-- Horizontal grid lines & Y labels (0 to 7, y=200 down to y=32, 24px per unit) -->
      <line x1="65" y1="200" x2="405" y2="200" stroke="#cbd5e1" stroke-width="1"/>
      <text x="56" y="203" text-anchor="end" font-size="10" fill="#475569">0</text>
      <line x1="65" y1="176" x2="405" y2="176" stroke="#e2e8f0" stroke-width="1"/>
      <text x="56" y="179" text-anchor="end" font-size="10" fill="#475569">1</text>
      <line x1="65" y1="152" x2="405" y2="152" stroke="#e2e8f0" stroke-width="1"/>
      <text x="56" y="155" text-anchor="end" font-size="10" fill="#475569">2</text>
      <line x1="65" y1="128" x2="405" y2="128" stroke="#e2e8f0" stroke-width="1"/>
      <text x="56" y="131" text-anchor="end" font-size="10" fill="#475569">3</text>
      <line x1="65" y1="104" x2="405" y2="104" stroke="#e2e8f0" stroke-width="1"/>
      <text x="56" y="107" text-anchor="end" font-size="10" fill="#475569">4</text>
      <line x1="65" y1="80" x2="405" y2="80" stroke="#e2e8f0" stroke-width="1"/>
      <text x="56" y="83" text-anchor="end" font-size="10" fill="#475569">5</text>
      <line x1="65" y1="56" x2="405" y2="56" stroke="#e2e8f0" stroke-width="1"/>
      <text x="56" y="59" text-anchor="end" font-size="10" fill="#475569">6</text>
      <line x1="65" y1="32" x2="405" y2="32" stroke="#e2e8f0" stroke-width="1"/>
      <text x="56" y="35" text-anchor="end" font-size="10" fill="#475569">7</text>
      <!-- Bars: Avant = 5.09 -> height = 122.16, y = 77.84 ; Après = 5.90 -> height = 141.6, y = 58.4 -->
      <rect x="125" y="77.8" width="56" height="122.2" fill="#4472C4"/>
      <rect x="285" y="58.4" width="56" height="141.6" fill="#4472C4"/>
      <!-- X-axis labels -->
      <text x="153" y="218" text-anchor="middle" font-size="10.5" fill="#334155">Avant les inondations</text>
      <text x="313" y="218" text-anchor="middle" font-size="10.5" fill="#334155">Après les inondations</text>
      <text x="235" y="238" text-anchor="middle" font-size="10" fill="#0f172a" font-weight="600">Moment de la mesure</text>
    </svg>
  </div>
</div>"""

EB2627_PAIRED_RESULTS_HTML = """<div class="space-y-3 text-xs">
  <div>
    <div class="font-bold text-slate-800 mb-1">Statistiques descriptives</div>
    <table class="w-full max-w-xl text-left border-collapse font-sans">
      <thead>
        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
          <th class="py-1 pr-3"></th>
          <th class="py-1 px-2 text-center">N</th>
          <th class="py-1 px-2 text-center">Moyenne</th>
          <th class="py-1 px-2 text-center">Médiane</th>
          <th class="py-1 px-2 text-center">Ecart-type</th>
          <th class="py-1 pl-2 text-center">Erreur standard</th>
        </tr>
      </thead>
      <tbody class="text-slate-900">
        <tr>
          <td class="py-1 pr-3 font-medium">Avant les inondations</td>
          <td class="py-1 px-2 text-center">28</td>
          <td class="py-1 px-2 text-center">5.09</td>
          <td class="py-1 px-2 text-center">4.95</td>
          <td class="py-1 px-2 text-center">2.58</td>
          <td class="py-1 pl-2 text-center">0.488</td>
        </tr>
        <tr class="border-b-2 border-slate-800">
          <td class="py-1 pr-3 font-medium">Après les inondations</td>
          <td class="py-1 px-2 text-center">28</td>
          <td class="py-1 px-2 text-center">5.90</td>
          <td class="py-1 px-2 text-center">6.20</td>
          <td class="py-1 px-2 text-center">2.52</td>
          <td class="py-1 pl-2 text-center">0.476</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div>
    <div class="font-bold text-indigo-800 mb-1">Test t pour échantillons appariés</div>
    <table class="w-full max-w-2xl text-left border-collapse font-sans">
      <thead>
        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
          <th class="py-1 pr-2"></th>
          <th class="py-1 px-2"></th>
          <th class="py-1 px-2"></th>
          <th class="py-1 px-2 text-right">Statistique</th>
          <th class="py-1 px-2 text-right">ddl</th>
          <th class="py-1 px-2 text-right">p</th>
          <th class="py-1 px-2"></th>
          <th class="py-1 pl-2 text-right">Taille de l'effet</th>
        </tr>
      </thead>
      <tbody class="text-slate-900">
        <tr>
          <td class="py-1 pr-2 font-medium">Avant les inondations</td>
          <td class="py-1 px-2 font-medium">Après les inondations</td>
          <td class="py-1 px-2">t de Student</td>
          <td class="py-1 px-2 text-right">-2.68</td>
          <td class="py-1 px-2 text-right">27.0</td>
          <td class="py-1 px-2 text-right">0.006</td>
          <td class="py-1 px-2">d de Cohen</td>
          <td class="py-1 pl-2 text-right">-0.506</td>
        </tr>
        <tr class="border-b-2 border-slate-800">
          <td class="py-1 pr-2"></td>
          <td class="py-1 px-2"></td>
          <td class="py-1 px-2">W de Wilcoxon</td>
          <td class="py-1 px-2 text-right">101ᵃ</td>
          <td class="py-1 px-2 text-right"></td>
          <td class="py-1 px-2 text-right">0.029</td>
          <td class="py-1 px-2">Corrélation entre rangs bisériés</td>
          <td class="py-1 pl-2 text-right">-0.427</td>
        </tr>
      </tbody>
    </table>
    <div class="text-[11px] italic text-slate-600 mt-1">
      Note. H<sub>a</sub> &mu;<sub>Mesure 1 - Mesure 2</sub> &lt; 0<br>
      ᵃ 2 paire(s) de valeurs étaient rattachées
    </div>
  </div>
</div>"""

EB2627_MADRID_SEVILLE_HTML = """<div class="space-y-3 text-xs">
  <div>
    <div class="font-bold text-slate-800 mb-1">Résultats bruts recueillis (N = 32) :</div>
    <table class="w-full max-w-2xl text-left border border-slate-300 border-collapse font-sans">
      <thead class="bg-slate-100">
        <tr class="border-b border-slate-400 text-slate-800 font-bold">
          <th class="py-1 px-2 border-r border-slate-300">Ville</th>
          <th class="py-1 px-2 border-r border-slate-300 text-center">N</th>
          <th class="py-1 px-2">Perception_réchauffement (scores individuels)</th>
        </tr>
      </thead>
      <tbody class="text-slate-900">
        <tr class="border-b border-slate-300">
          <td class="py-1 px-2 font-semibold border-r border-slate-300">Madrid (sujets 1 à 15)</td>
          <td class="py-1 px-2 text-center border-r border-slate-300">15</td>
          <td class="py-1 px-2 font-mono">2 ; 3 ; 4 ; 5 ; 5 ; 5 ; 4 ; 8 ; 9 ; 5 ; 6 ; 5 ; 8 ; 3 ; 2</td>
        </tr>
        <tr>
          <td class="py-1 px-2 font-semibold border-r border-slate-300">Séville (sujets 16 à 32)</td>
          <td class="py-1 px-2 text-center border-r border-slate-300">17</td>
          <td class="py-1 px-2 font-mono">5 ; 4 ; 8 ; 9 ; 7 ; 6 ; 4 ; 8 ; 7 ; 5 ; 6 ; 5 ; 4 ; 6 ; 4 ; 5 ; 7</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div>
    <div class="font-bold text-indigo-800 mb-1">Statistiques descriptives des groupes</div>
    <table class="w-full max-w-xl text-left border-collapse font-sans">
      <thead>
        <tr class="border-t-2 border-b border-slate-800 text-slate-800 font-bold">
          <th class="py-1 pr-3"></th>
          <th class="py-1 px-2">Groupe</th>
          <th class="py-1 px-2 text-center">N</th>
          <th class="py-1 px-2 text-center">Moyenne</th>
          <th class="py-1 px-2 text-center">Médiane</th>
          <th class="py-1 pl-2 text-center">Ecart-type</th>
        </tr>
      </thead>
      <tbody class="text-slate-900">
        <tr>
          <td class="py-1 pr-3 font-medium" rowspan="2">Perception_réchauffement</td>
          <td class="py-1 px-2">Madrid</td>
          <td class="py-1 px-2 text-center">15</td>
          <td class="py-1 px-2 text-center">4.93</td>
          <td class="py-1 px-2 text-center">5.00</td>
          <td class="py-1 pl-2 text-center">2.12</td>
        </tr>
        <tr class="border-b-2 border-slate-800">
          <td class="py-1 px-2">Séville</td>
          <td class="py-1 px-2 text-center">17</td>
          <td class="py-1 px-2 text-center">5.88</td>
          <td class="py-1 px-2 text-center">6.00</td>
          <td class="py-1 pl-2 text-center">1.58</td>
        </tr>
      </tbody>
    </table>
  </div>
</div>"""


EXAMS_BLANC_2026 = [
    {
        "document": "2026-2027 – Examen Blanc",
        "source": "examen blanc 303 2026-2027.pdf",
        "c_type": "official",
        "c_src": "Corrigé officiel",
        "c_detail": "Grille officielle S. Perrissol (examen blanc 303 2026-2027.pdf)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "question": "1- La variable genre des participants avec pour modalités masculin et féminin constitue (1 point) :",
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
                "explanation": "Le genre des participants (14 de sexe masculin et 14 de sexe féminin) ne fait l'objet d'aucune hypothèse du chercheur : il est maintenu équilibré pour neutraliser son effet éventuel. Il s'agit donc d'une variable contrôlée (absente de la liste), d'où « Aucune de ces réponses ».",
                "option_explanations": {
                    "A": "Faux : le genre est ici une variable contrôlée, et « repérée » équivaut à « invoquée » (non à « provoquée »).",
                    "B": "Faux : le chercheur ne teste aucune hypothèse sur le genre ; c'est une variable contrôlée maintenue équilibrée (14H / 14F) et non une VI.",
                    "C": "Faux : le genre n'est ni manipulé ni la variable indépendante de l'étude.",
                    "D": "Faux : « manipulée » et « invoquée » sont contradictoires.",
                    "E": "Faux : « manipulée » et « repérée » sont contradictoires.",
                    "F": "Faux : la variable dépendante est le score sur l'échelle de représentation du réchauffement climatique.",
                    "G": "Exact : le genre est une variable contrôlée ; comme cette proposition n'apparaît pas dans la liste, il faut cocher « Aucune de ces réponses »."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.3) Échelles de mesure des variables (nominale/dichotomique, ordinale, d'intervalles)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "question": "2- Dans cette étude, le score obtenu à partir de l'échelle de représentation du réchauffement climatique (échelle = 10 cm) est une variable (1 point) :",
                "options": {
                    "A": "Dépendante nominale",
                    "B": "Dépendante nomologique",
                    "C": "Dépendante ordinale",
                    "D": "Dépendante d'intervalles",
                    "E": "Indépendante nominale",
                    "F": "Indépendante ordinale",
                    "G": "Indépendante d'intervalles",
                    "H": "Contrôlée nominale",
                    "I": "Contrôlée d'intervalles",
                    "J": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Le score mesuré en centimètres sur une ligne continue de 10 cm (échelle visuelle analogique allant de « est une invention » à « est une réalité ») est la réponse mesurée chez les participants : c'est une variable dépendante (VD) mesurée sur une échelle d'intervalles.",
                "option_explanations": {
                    "A": "Faux : c'est bien la variable dépendante, mais une mesure continue sur 10 cm n'est pas nominale.",
                    "B": "Faux : distracteur inventé.",
                    "C": "Faux : une ligne continue de 10 cm (échelle visuelle analogique) fournit un score métrique continu d'intervalles et non de simples rangs ordonnés.",
                    "D": "Exact : il s'agit du comportement/représentation mesuré (variable dépendante) sur un segment continu de 10 cm (variable d'intervalles).",
                    "E": "Faux : la VI est le moment de la mesure (avant vs après les inondations), pas le score obtenu sur l'échelle.",
                    "F": "Faux : ce n'est ni la VI ni une échelle ordinale.",
                    "G": "Faux : c'est la variable dépendante mesurée et non la variable indépendante.",
                    "H": "Faux : ce n'est ni une variable contrôlée ni une échelle nominale.",
                    "I": "Faux : la variable contrôlée de l'étude est le genre (14H / 14F), pas le score sur l'échelle.",
                    "J": "Faux : la réponse D (« Dépendante d'intervalles ») est exacte."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "question": "3- La variable indépendante renvoie à (1 point) :",
                "options": {
                    "A": "Des groupes indépendants = variable intrasujets",
                    "B": "Des groupes indépendants = variable intersujets",
                    "C": "Des groupes appariés = variable intrasujets",
                    "D": "Des groupes appariés = variable intersujets",
                    "E": "Des groupes appariés = des groupes indépendants",
                    "F": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Les mêmes 28 habitants de la région de Valence sont interrogés en septembre 2024 (avant les inondations) puis à nouveau en novembre 2024 (après les inondations) : il s'agit de groupes (échantillons) appariés, ce qui correspond à une variable intra-sujets (à mesures répétées).",
                "option_explanations": {
                    "A": "Faux : des groupes indépendants correspondent à une variable inter-sujets et non intra-sujets.",
                    "B": "Faux : dans cette étude, ce sont les mêmes 28 habitants qui sont réinterrogés après les inondations (groupes appariés).",
                    "C": "Exact : réinterroger les mêmes 28 participants avant et après la catastrophe définit des groupes appariés (= variable intra-sujets).",
                    "D": "Faux : des groupes appariés correspondent toujours à une variable intra-sujets.",
                    "E": "Faux : groupes appariés et groupes indépendants sont opposés.",
                    "F": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 2 (2.2) Hypothèse alternative (H1) : formulation bilatérale vs unilatérale",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "question": "4- L'hypothèse posée par le chercheur est (1 point) :",
                "options": {
                    "A": "Latérale",
                    "B": "Trilatérale",
                    "C": "Unilatérale",
                    "D": "Universelle",
                    "E": "Unisérielle",
                    "F": "Bilatérale",
                    "G": "Bisérielle",
                    "H": "Uninter",
                    "I": "Unintra",
                    "J": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Le chercheur prédit le sens précis de l'évolution (« se représenteront DAVANTAGE le réchauffement climatique comme une réalité qu'avant la catastrophe » : Après > Avant). L'hypothèse est donc unilatérale.",
                "option_explanations": {
                    "A": "Faux : terme inexistant.",
                    "B": "Faux : distracteur inventé.",
                    "C": "Exact : une hypothèse qui spécifie une direction (« davantage... qu'avant ») est une hypothèse unilatérale.",
                    "D": "Faux : distracteur inventé.",
                    "E": "Faux : distracteur inventé.",
                    "F": "Faux : une hypothèse bilatérale prédirait un changement sans en préciser le sens.",
                    "G": "Faux : « bisérielle » renvoie à la corrélation de rangs bisériés (taille d'effet) et non à une hypothèse.",
                    "H": "Faux : distracteur inventé.",
                    "I": "Faux : distracteur inventé.",
                    "J": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 3 (3.4) Construction et lecture des graphiques (abscisse VI, ordonnée VD)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "tables_html": EB2627_CHART_AND_TABLE_HTML,
                "question": "5- Au regard du graphique ci-dessus, hormis le titre qui est manquant, on peut dire que : (1 point)",
                "options": {
                    "A": "Le graphique n'est pas correct : le chercheur a inversé les données sur l'axe des abscisses et l'axe des ordonnées",
                    "B": "Le graphique n'est pas correct, le chercheur aurait dû prendre, au vu des caractéristiques de sa VD, la médiane comme référence et non la moyenne",
                    "C": "Le graphique n'est pas correct : il devrait être basé sur des écart-types et non sur des moyennes",
                    "D": "Le graphique n'est pas correct à cause de l'intitulé de l'axe des ordonnées",
                    "E": "Le graphique n'est pas correct à cause de l'intitulé de l'axe des abscisses",
                    "F": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Conformément aux règles du cours, la variable indépendante (« Moment de la mesure » : Avant les inondations / Après les inondations) est bien placée en abscisse, et la moyenne de la variable dépendante d'intervalles (« Moyenne de représentation du réchauffement climatique » : 5.09 et 5.90) est bien placée en ordonnée. Hormis le titre manquant, le graphique est parfaitement correct → « Aucune de ces réponses ».",
                "option_explanations": {
                    "A": "Faux : la VI est bien sur l'axe des abscisses (horizontal) et la VD sur l'axe des ordonnées (vertical).",
                    "B": "Faux : la VD étant mesurée sur une échelle continue de 10 cm (d'intervalles), l'indicateur de référence à représenter est bien la moyenne (et non la médiane).",
                    "C": "Faux : on représente toujours un indicateur de tendance centrale (moyenne ou médiane) en ordonnée, jamais les écarts-types seuls.",
                    "D": "Faux : l'intitulé « Moyenne de représentation du réchauffement climatique » est tout à fait exact.",
                    "E": "Faux : l'intitulé « Moment de la mesure » est tout à fait exact.",
                    "F": "Exact : le graphique respecte toutes les conventions méthodologiques du cours."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 3 (3.1) Vérification des conditions d'application : Shapiro-Wilk (normalité) et Levene (homogénéité des variances)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "tables_html": EB2627_DESCRIPTIVES_SHAPIRO_HTML,
                "question": "6- Le chercheur a vérifié les modalités de sa VI et les caractéristiques de sa VD. Avec le tableau, il lui reste à vérifier pour choisir le test adapté : (1 point)",
                "options": {
                    "A": "La taille de l'effet",
                    "B": "L'homogénéité des variances",
                    "C": "La normalité des variances",
                    "D": "L'homogénéité des distributions",
                    "E": "Comment se calcule le U de Mann Whitney",
                    "F": "L'homogénéité des moyennes",
                    "G": "La normalité des distributions",
                    "H": "Rien, il a déjà tout vérifié",
                    "I": "L'homogénéité des variances et la normalité des distributions",
                    "J": "Aucune de ces réponses"
                },
                "answer": "G",
                "explanation": "La VI étant intra-sujets (échantillons appariés) et la VD étant d'intervalles, il reste uniquement à vérifier la NORMALITÉ DES DISTRIBUTIONS à l'aide des lignes Shapiro-Wilk du tableau (afin de choisir entre le t de Student à mesures répétées et le W de Wilcoxon). Attention au piège : en échantillons appariés, on ne vérifie jamais l'homogénéité des variances (Levene) !",
                "option_explanations": {
                    "A": "Faux : la taille d'effet s'analyse après le test, elle ne sert pas à choisir le test.",
                    "B": "Faux : l'homogénéité des variances ne se vérifie qu'en échantillons indépendants (inter-sujets).",
                    "C": "Faux : expression dépourvue de sens statistique.",
                    "D": "Faux : on vérifie la normalité des distributions et non leur homogénéité.",
                    "E": "Faux : hors sujet (et Mann-Whitney concerne les échantillons indépendants).",
                    "F": "Faux : expression dépourvue de sens statistique.",
                    "G": "Exact : avec un plan à mesures répétées et une VD d'intervalles, il lui reste à vérifier dans le tableau la normalité des distributions (test de Shapiro-Wilk).",
                    "H": "Faux : tant qu'il n'a pas lu le test de normalité de Shapiro-Wilk dans le tableau, il ne peut pas trancher entre le t de Student apparié et le W de Wilcoxon.",
                    "I": "Faux : piège classique ! En intra-sujets (groupes appariés), on ne vérifie pas l'homogénéité des variances.",
                    "J": "Faux : la réponse G est exacte."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 3 (3.1) Vérification des conditions d'application : Shapiro-Wilk (normalité) et Levene (homogénéité des variances)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "tables_html": EB2627_DESCRIPTIVES_SHAPIRO_HTML,
                "question": "7- Au regard du tableau de données, on peut dire que (2 points) :",
                "options": {
                    "A": "La distribution de la modalité « avant les inondations » ne suit pas la loi normale car p = 0.363 mais la distribution de la modalité « après les inondations » suit la loi normale car p = 0.390",
                    "B": "Les distributions des deux modalités ne suivent pas la loi normale car p = 0.363 (modalité « avant les inondations ») et p = 0.390 (modalité « après les inondations »)",
                    "C": "Les distributions des deux modalités ne suivent pas la loi normale car W = .961 (modalité « avant les inondations ») et W = .962 (modalité « après les inondations »)",
                    "D": "La distribution de la modalité « après les inondations » ne suit pas la loi normale car p = 0.390 mais la distribution de la modalité « avant les inondations » suit la loi normale car p = 0.363",
                    "E": "Les distributions des deux modalités suivent la loi normale car p = 0.363 (modalité « avant les inondations ») et p = 0.390 (modalité « après les inondations »)",
                    "F": "Les distributions des deux modalités suivent la loi normale car w = .961 (modalité « avant les inondations ») et w = .962 (modalité « après les inondations »)",
                    "G": "Nous n'avons pas besoin de vérifier la normalité des distributions pour choisir le test",
                    "H": "L'hypothèse du chercheur n'est pas validée car p = .363 et p = .390",
                    "I": "Il ne faut pas faire un test de Shapiro-Wilk mais un test de Levene",
                    "J": "Aucune de ces réponses"
                },
                "answer": "E",
                "explanation": "Le test de Shapiro-Wilk évalue la normalité des distributions et s'interprète grâce à sa valeur p (et non W) : lorsque p ≥ .05, la distribution suit la loi normale. Ici, p = 0.363 (> .05) avant les inondations et p = 0.390 (> .05) après les inondations : les distributions des deux modalités suivent donc la loi normale.",
                "option_explanations": {
                    "A": "Faux : p = 0.363 est supérieur à .05, donc la distribution « avant les inondations » suit elle aussi la loi normale.",
                    "B": "Faux : c'est lorsque p < .05 que la normalité est rejetée ; ici les deux valeurs p sont supérieures à .05.",
                    "C": "Faux : les distributions sont normales et on conclut à partir de p et non de W.",
                    "D": "Faux : p = 0.390 > .05 indique que la distribution « après les inondations » est normale.",
                    "E": "Exact : les deux valeurs p de Shapiro-Wilk (p = 0.363 et p = 0.390) étant supérieures à .05, la normalité est vérifiée pour les deux modalités.",
                    "F": "Faux : la conclusion est vraie mais la justification par la statistique w au lieu de la valeur p est fausse.",
                    "G": "Faux : la VD étant d'intervalles, la vérification de la normalité est indispensable.",
                    "H": "Faux : Shapiro-Wilk teste uniquement la normalité des distributions, jamais l'hypothèse de recherche du chercheur.",
                    "I": "Faux : en échantillons appariés, on fait bien Shapiro-Wilk et jamais Levene.",
                    "J": "Faux : la réponse E est exacte."
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique adapté (paramétrique vs non-paramétrique)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "tables_html": EB2627_DESCRIPTIVES_SHAPIRO_HTML,
                "question": "8- Quel test est approprié pour répondre à l'hypothèse ? (1 point)",
                "options": {
                    "A": "Le t de student pour échantillons indépendants",
                    "B": "Le t de Welch pour échantillons indépendants",
                    "C": "Le t de Welch pour échantillons appariés",
                    "D": "Le U de Mann Whitney pour échantillons indépendants",
                    "E": "Le t de student à mesures répétées (= pour échantillons indépendants)",
                    "F": "Le t de student à mesures répétées (= pour échantillons appariés)",
                    "G": "Le test de rang de Wilcoxon pour échantillons indépendants",
                    "H": "Le test de rang de Wilcoxon pour échantillons appariés",
                    "I": "Le test t pour échantillon unique",
                    "J": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Plan à échantillons appariés (les mêmes 28 habitants interrogés avant et après) + VD d'intervalles + normalité des distributions vérifiée (Shapiro-Wilk p = .363 et p = .390 > .05) → on choisit le t de Student à mesures répétées (= pour échantillons appariés).",
                "option_explanations": {
                    "A": "Faux : les mêmes 28 habitants passent les deux mesures, les échantillons sont donc appariés et non indépendants.",
                    "B": "Faux : le t de Welch concerne les échantillons indépendants à variances inégales.",
                    "C": "Faux : le t de Welch n'existe pas pour échantillons appariés.",
                    "D": "Faux : Mann-Whitney concerne les échantillons indépendants.",
                    "E": "Faux : piège terminologique ! Des mesures répétées correspondent à des échantillons appariés et non indépendants.",
                    "F": "Exact : VI dichotomique à mesures répétées (= échantillons appariés) + VD d'intervalles + normalité respectée → t de Student à mesures répétées (= pour échantillons appariés).",
                    "G": "Faux : Wilcoxon s'applique aux échantillons appariés (et seulement si la VD est ordinale ou non normale).",
                    "H": "Faux : la VD étant d'intervalles et normale, le test paramétrique (t de Student apparié) doit être privilégié.",
                    "I": "Faux : il y a deux mesures par sujet (avant et après) et non une comparaison à une norme fixe.",
                    "J": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 2 (2.2) Formulation de l'hypothèse nulle (H0) et alternative (H1)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "question": "9- Si vous deviez formuler l'hypothèse nulle (H0) (2 points) :",
                "options": {
                    "A": "Soit µ1 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 = µ2",
                    "B": "Soit µ1 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 > µ2",
                    "C": "Soit µ1 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 < µ2",
                    "D": "Soit µ1 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 la moyenne de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 ≠ µ2",
                    "E": "Soit µ1 le score de la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 le score de la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 = µ2",
                    "F": "Soit µ1 la représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) et µ2 la représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue H0 : µ1 = µ2",
                    "G": "Le rang moyen du score de représentation du réchauffement climatique dans la population parente des personnes ayant vécu la catastrophe (inondation) ne diffère pas significativement du rang moyen du score de représentation du réchauffement climatique dans la population parente des personnes qui ne l'ont pas vécue",
                    "H": "Aucune de ces réponses (également acceptée au barème officiel en raison de l'imprécision « personnes qui ne l'ont pas vécue » au lieu de « avant la catastrophe »)"
                },
                "answer": "A",
                "explanation": "Pour un test t de Student, l'hypothèse nulle H0 définit obligatoirement µ1 et µ2 comme les MOYENNES dans les populations parentes et pose leur égalité : H0 : µ1 = µ2 (proposition A en gras dans le corrigé officiel). Note de l'enseignant figurant sur le sujet : « Aucune de ces réponses » a également été considérée comme bonne au barème car la formulation parlait des « personnes qui ne l'ont pas vécue » au lieu des personnes évaluées « avant la catastrophe » en plan intra-sujets.",
                "option_explanations": {
                    "A": "Exact : définit rigoureusement µ1 et µ2 comme les moyennes dans la population parente et pose l'égalité H0 : µ1 = µ2.",
                    "B": "Faux : µ1 > µ2 correspond à l'hypothèse alternative unilatérale H1 et jamais à l'hypothèse nulle H0.",
                    "C": "Faux : µ1 < µ2 est une hypothèse alternative unilatérale, pas H0.",
                    "D": "Faux : µ1 ≠ µ2 est une hypothèse alternative bilatérale, jamais H0.",
                    "E": "Faux : µ désigne la moyenne de la population parente, et non « le score ».",
                    "F": "Faux : oublie de préciser que µ1 et µ2 représentent la « moyenne ».",
                    "G": "Faux : la formulation par les « rangs moyens » relève d'un test non paramétrique (Wilcoxon), alors qu'ici on effectue un t de Student.",
                    "H": "Remarque officielle : bien que A soit la formulation canonique en gras de la grille pour le t de Student, S. Perrissol indique sur le sujet que « Aucune de ces réponses » est aussi tolérée en raison de la maladresse « personnes qui ne l'ont pas vécue » pour un plan à mesures répétées."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 2 (2.4) Règle de décision statistique : rejet de H0 vs non-rejet de H0 (et pourquoi on n'accepte jamais H0)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "tables_html": EB2627_PAIRED_RESULTS_HTML,
                "question": "10- Au regard des résultats, je peux conclure que (2 points) :",
                "options": {
                    "A": "On ne rejette pas H0 avec une « probabilité de se tromper » inférieure à α car p = .006",
                    "B": "On ne rejette pas H0 avec une « probabilité de se tromper » supérieure à α car p = .006",
                    "C": "On accepte H0 avec une « probabilité de se tromper » inférieure à α car p = .006",
                    "D": "On rejette H0 avec une « probabilité de se tromper » inférieure à α car t = -2.68",
                    "E": "On rejette H0 avec une « probabilité de se tromper » inférieure à α car W = 101",
                    "F": "On rejette H0 avec une « probabilité de se tromper » inférieure à α car p = .006",
                    "G": "On rejette H0 avec une « probabilité de se tromper » inférieure à α car p = .029",
                    "H": "On rejette H0 avec une « probabilité de se tromper » inférieure à α car d = 0.506",
                    "I": "On rejette H0 avec une « probabilité de se tromper » supérieure à α car p = .006",
                    "J": "Aucune de ces réponses"
                },
                "answer": "F",
                "explanation": "Le test retenu à la Q8 est le t de Student pour échantillons appariés (première ligne du tableau). Sa probabilité associée est p = .006. Comme p = .006 < α (.05), on rejette H0 avec une « probabilité de se tromper » inférieure à α car p = .006.",
                "option_explanations": {
                    "A": "Faux : puisque p = .006 < .05, on rejette H0.",
                    "B": "Faux : p = .006 est inférieur à α (.05), on rejette donc H0.",
                    "C": "Faux : on ne dit jamais « on accepte H0 », et ici on rejette H0.",
                    "D": "Faux : à partir d'un tableau Jamovi (sans comparaison à une valeur critique de la table), c'est la valeur p = .006 (< .05) qui justifie que la probabilité de se tromper est inférieure à α, pas la statistique t seule.",
                    "E": "Faux : W = 101 est la statistique de Wilcoxon et non une probabilité p.",
                    "F": "Exact : sur la ligne du t de Student apparié, p = .006 < .05 permet de rejeter H0 avec une probabilité de se tromper inférieure à α.",
                    "G": "Faux : p = .029 est la p-value du test non paramétrique W de Wilcoxon, alors que la normalité étant vérifiée, il faut lire la ligne du t de Student (p = .006).",
                    "H": "Faux : d = 0.506 est la taille de l'effet (d de Cohen), elle ne permet pas de décider du rejet de H0.",
                    "I": "Faux : on rejette H0 lorsque la probabilité de se tromper est INFÉRIEURE (et non supérieure) à α.",
                    "J": "Faux : la réponse F est exacte."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 5 (5.3) Lecture des sorties Jamovi et normes APA en échantillons appariés (t apparié et W de Wilcoxon)",
                "context_title": "Exercice 1 : Perception des catastrophes naturelles en Espagne (Inondations de Valence)",
                "context": EB2627_EX1_CONTEXT,
                "tables_html": EB2627_PAIRED_RESULTS_HTML,
                "question": "11- Le chercheur peut alors conclure que (2 points) :",
                "options": {
                    "A": "Les habitants de Valence ne semblent pas plus considérer le réchauffement climatique comme une réalité avant les inondations (M = 5.09, SD = 2.58) qu'après les inondations (M = 5.90, SD = 2.52), t(27) = -2.68, p = .006, d = 0.506",
                    "B": "Les habitants de Valence pensent que le réchauffement climatique est davantage une réalité avant les inondations (M = 5.09, SD = 2.58) qu'après les inondations (M = 5.90, SD = 2.52), t(27) = -2.68, p = .006, d = 0.506",
                    "C": "Les habitants de Valence pensent que le réchauffement climatique est davantage une réalité après les inondations (M = 5.90, SD = 2.52) qu'avant les inondations (M = 5.09, SD = 2.58), t(27) = -2.68, p = .006, d = 0.506",
                    "D": "Les habitants de Valence ne semblent pas plus considérer le réchauffement climatique comme une réalité avant les inondations (Mdn = 4.95) qu'après les inondations (Mdn = 6.20), W = 101, p = .029, rrb = 0.427",
                    "E": "Les habitants de Valence pensent que le réchauffement climatique est davantage une réalité avant les inondations (Mdn = 6.20) qu'après les inondations (M = 5.90, SD = 2.52), W = 101, p = .029, rrb = 0.427",
                    "F": "Les habitants de Valence pensent que le réchauffement climatique est davantage une réalité après les inondations (Mdn = 6.20) qu'avant les inondations (Mdn = 4.95), W = 101, p = .029, rrb = 0.427",
                    "G": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "H0 ayant été rejetée au t de Student apparié (p = .006 < .05) avec une moyenne plus élevée après les inondations (M = 5.90, SD = 2.52) qu'avant (M = 5.09, SD = 2.58), l'hypothèse du chercheur est validée. Aux normes APA, on rapporte les moyennes et écarts-types, t(27) = -2.68, p = .006 (sans zéro initial), et le d de Cohen en enlevant le signe négatif : d = 0.506 (taille d'effet moyenne).",
                "option_explanations": {
                    "A": "Faux : conclut à une absence d'effet alors que p = .006 < .05.",
                    "B": "Faux : inverse le sens de la différence (5.09 est inférieur à 5.90, donc le score était plus faible avant qu'après).",
                    "C": "Exact : interprète correctement le sens de l'effet (Après M = 5.90 > Avant M = 5.09) et présente parfaitement le t de Student apparié aux normes APA avec d = 0.506 positif.",
                    "D": "Faux : conclut à une absence d'effet et utilise Wilcoxon.",
                    "E": "Faux : mélange médiane et moyenne, inverse le sens et utilise Wilcoxon.",
                    "F": "Faux : rapporte le test non paramétrique de Wilcoxon au lieu du t de Student alors que la VD est d'intervalles et normale.",
                    "G": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Exercice 1 (suite) : Comparaison Séville vs Madrid",
                "context": EB2627_EX1_SUITE_CONTEXT,
                "question": "12- La variable indépendante de cette nouvelle étude (ville d'habitation : Séville n = 17 vs Madrid n = 15) renvoie à une variable (1 point) :",
                "options": {
                    "A": "Nominale, intersujets, manipulée",
                    "B": "Nominale, intersujets, invoquée",
                    "C": "Nominale, intrasujets, manipulée",
                    "D": "Nominale, intrasujets, invoquée",
                    "E": "Ordinale, intersujets, manipulée",
                    "F": "Ordinale, intersujets, invoquée",
                    "G": "Ordinale, intrasujets, invoquée",
                    "H": "D'intervalle, intersujets, manipulée",
                    "I": "D'intervalle, intersujets, invoquée",
                    "J": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "La VI « Ville » oppose deux catégories géographiques sans ordre hiérarchique (Madrid vs Séville → échelle nominale), mesurées sur deux groupes distincts d'habitants (n = 15 et n = 17 → variable inter-sujets), dont le lieu de résidence préexiste à l'étude et n'est pas assigné aléatoirement par le chercheur (→ variable invoquée = repérée).",
                "option_explanations": {
                    "A": "Faux : le chercheur n'assigne pas aléatoirement les participants à habiter Madrid ou Séville ; la VI est invoquée (repérée) et non manipulée.",
                    "B": "Exact : Ville (Madrid vs Séville) = variable nominale, comparant deux échantillons indépendants (intersujets), repérée dans la réalité (invoquée).",
                    "C": "Faux : les habitants de Madrid et de Séville sont deux groupes différents (intersujets) et la ville est invoquée.",
                    "D": "Faux : il s'agit de deux groupes indépendants d'habitants (intersujets) et non des mêmes personnes (intrasujets).",
                    "E": "Faux : il n'y a aucune relation d'ordre entre Madrid et Séville (nominale et non ordinale).",
                    "F": "Faux : Madrid et Séville sont des modalités nominales, pas ordinales.",
                    "G": "Faux : ni ordinale, ni intrasujets.",
                    "H": "Faux : la ville d'habitation est une variable qualitative nominale.",
                    "I": "Faux : la ville n'est pas une variable d'intervalle.",
                    "J": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 4 (4.1) Calcul du t de Student et du U de Mann-Whitney pour échantillons indépendants",
                "context_title": "Exercice 1 (suite) : Comparaison Séville vs Madrid",
                "context": EB2627_EX1_SUITE_CONTEXT,
                "tables_html": EB2627_MADRID_SEVILLE_HTML,
                "question": "13- La valeur du test qui permettra la comparaison à la valeur de la table (2 points) :",
                "options": {
                    "A": "est comprise entre 0 et 0.49",
                    "B": "est comprise entre 0.5 et 0.99",
                    "C": "est comprise entre 1 et 1.49",
                    "D": "est comprise entre 1.5 et 1.99",
                    "E": "est comprise entre 2 et 2.49",
                    "F": "est comprise entre 2.5 et 2.99",
                    "G": "est comprise entre 3 et 3.49",
                    "H": "est comprise entre 8 et 15",
                    "I": "est supérieure à 15",
                    "J": "ne correspond à aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Les conditions d'application étant vérifiées sur cette VD d'intervalles avec 2 groupes indépendants (Madrid n1 = 15, M1 = 4.93, SD1 = 2.12 ; Séville n2 = 17, M2 = 5.88, SD2 = 1.58), on calcule le t de Student pour échantillons indépendants (formule du livret p. 31) :\n- Variance combinée : sp² = [(15 - 1)×2.12² + (17 - 1)×1.58²] / (15 + 17 - 2) = [14×4.4944 + 16×2.4964] / 30 = (62.9216 + 39.9424) / 30 = 102.864 / 30 = 3.4288.\n- Dénominateur : √[3.4288 × (1/15 + 1/17)] = √[3.4288 × 0.12549] = √0.4303 = 0.656.\n- Valeur de |t| : |4.93 - 5.88| / 0.656 = 0.95 / 0.656 = 1.45 (et même avec la formule approchée ES = √(2.12²/15 + 1.58²/17) = 0.668, |t| = 0.95 / 0.668 = 1.42).\nDans tous les cas, la valeur absolue |t| ≈ 1.45 est comprise entre 1 et 1.49 !",
                "option_explanations": {
                    "A": "Faux : |t| ≈ 1.45 est supérieur à 0.49.",
                    "B": "Faux : 0.95 correspond uniquement au numérateur |M1 - M2| = |4.93 - 5.88| avant division par l'erreur standard (0.656).",
                    "C": "Exact : le calcul du t de Student indépendant donne |t| = 0.95 / 0.656 ≈ 1.45, valeur comprise entre 1 et 1.49.",
                    "D": "Faux : |t| ≈ 1.45 est strictement inférieur à 1.50.",
                    "E": "Faux : |t| ≈ 1.45 est inférieur à 2.",
                    "F": "Faux : |t| ≈ 1.45.",
                    "G": "Faux : 3.43 correspond à la variance combinée sp², pas à la statistique t.",
                    "H": "Faux : |t| ≈ 1.45.",
                    "I": "Faux dans la grille principale du t de Student (cette tranche correspondait à U = 90.5 > 15 uniquement dans la grille de secours ordinale).",
                    "J": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 4 (4.2) Lecture de la table critique du t de Student et prise de décision",
                "context_title": "Exercice 1 (suite) : Comparaison Séville vs Madrid",
                "context": EB2627_EX1_SUITE_CONTEXT,
                "tables_html": EB2627_MADRID_SEVILLE_HTML,
                "question": "14- Si la valeur du test avait été égale à 4 alors, au seuil α = .05, on (2 points) :",
                "options": {
                    "A": "Rejetterait H0 car tcalculé > 1.697",
                    "B": "Rejetterait H0 car tcalculé > 2.042",
                    "C": "Ne rejetterait pas H0 car tcalculé > 1.697",
                    "D": "Ne rejetterait pas H0 car tcalculé > 2.042",
                    "E": "Accepterait H0 car tcalculé > 1.697",
                    "F": "Accepterait H0 car tcalculé > 2.042",
                    "G": "Rejetterait H0 car Ucalculé < 83",
                    "H": "Rejetterait H0 car Ucalculé < 75",
                    "I": "Ne rejetterait pas H0 car Ucalculé < 75",
                    "J": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Pour un t de Student à échantillons indépendants avec n1 = 15 (Madrid) et n2 = 17 (Séville), le degré de liberté vaut ddl = n1 + n2 - 2 = 15 + 17 - 2 = 30. L'hypothèse du chercheur étant BILATÉRALE (« il y aura une différence entre les représentations... entre Madrid et Séville »), on lit dans la table du t de Student pour ddl = 30 au seuil bilatéral α = .05 la valeur critique t_table = 2.042 (1.697 étant la valeur unilatérale). Comme t_calculé (4) > 2.042, on rejetterait H0.",
                "option_explanations": {
                    "A": "Faux : 1.697 est la valeur critique pour ddl = 30 en test UNILATÉRAL, alors que l'hypothèse ici (« il y aura une différence ») est BILATÉRALE (valeur critique = 2.042).",
                    "B": "Exact : ddl = 15 + 17 - 2 = 30 et hypothèse bilatérale à α = .05 → t_table = 2.042. Comme t_calculé (4) > 2.042, on rejette H0.",
                    "C": "Faux : lorsque t_calculé > t_table, on rejette H0 (et le test est bilatéral).",
                    "D": "Faux : lorsque t_calculé dépasse la valeur critique (4 > 2.042), on rejette H0.",
                    "E": "Faux : on n'accepte jamais H0, et ici on la rejette.",
                    "F": "Faux : on n'accepte jamais H0, et ici on la rejette.",
                    "G": "Faux : le test approprié est le t de Student (et 83 est la valeur critique unilatérale de Mann-Whitney).",
                    "H": "Faux : le test approprié est le t de Student car la VD est d'intervalles et les conditions d'application sont vérifiées.",
                    "I": "Faux : le test approprié est le t de Student (et pour Mann-Whitney, si U < U_table, on rejetterait H0).",
                    "J": "Faux : la réponse B est exacte."
                }
            }
        ]
    }
]
