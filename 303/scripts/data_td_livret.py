# -*- coding: utf-8 -*-
"""
UE 303 - Statistiques en Psychologie
Livret d'exercices TD UE303 (Stéphane Perrissol) - 36 pages
Intègre l'ensemble des QCM et des 12 exercices complets corrigés du Livret de TD.
"""

TD_EX1_OBAMA_CONTEXT = (
    "Un chercheur s'intéresse à l'effet du changement de présidence aux Etats-Unis sur la perception du rôle de la première dame aux Etats Unis. "
    "Dans cette optique, le chercheur avait interrogé un groupe de 15 Démocrates et 15 Républicains sur l'utilité politique de la première dame lorsqu'il s'agissait de Michelle Obama. "
    "Il interroge un autre groupe de 15 Démocrates et 15 Républicains concernant cette utilité politique de la première dame alors que Melania Trump était devenue première dame. "
    "Le chercheur fait l'hypothèse que l'on percevait le rôle de la première dame comme plus utile lorsqu'il s'agissait de Michelle Obama que lorsqu'il s'agissait de Melania Trump. "
    "Le score d'utilité est une variable d'intervalle.\n"
    "Note : plus le score augmente, plus la première dame est perçue comme utile."
)

TD_EX1_OBAMA_DESCRIPTIVES_HTML = """<div class="space-y-1">
  <div class="font-bold text-slate-900 text-xs">Statistiques descriptives des groupes</div>
  <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
    <thead>
      <tr class="border-b border-slate-400">
        <th class="py-1 px-2 text-left"></th>
        <th class="py-1 px-2 text-left font-bold">Groupe</th>
        <th class="py-1 px-2 text-center font-bold">N</th>
        <th class="py-1 px-2 text-center font-bold">Moyenne</th>
        <th class="py-1 px-2 text-center font-bold">Médiane</th>
        <th class="py-1 px-2 text-center font-bold">Ecart-type</th>
        <th class="py-1 px-2 text-center font-bold">Erreur standard</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="py-1 px-2 font-medium" rowspan="2">score</td>
        <td class="py-1 px-2">Obama</td>
        <td class="py-1 px-2 text-center">30</td>
        <td class="py-1 px-2 text-center">31.0</td>
        <td class="py-1 px-2 text-center">30.0</td>
        <td class="py-1 px-2 text-center">8.54</td>
        <td class="py-1 px-2 text-center">1.56</td>
      </tr>
      <tr>
        <td class="py-1 px-2">Trump</td>
        <td class="py-1 px-2 text-center">30</td>
        <td class="py-1 px-2 text-center">23.1</td>
        <td class="py-1 px-2 text-center">24.0</td>
        <td class="py-1 px-2 text-center">7.74</td>
        <td class="py-1 px-2 text-center">1.41</td>
      </tr>
    </tbody>
  </table>
</div>"""

TD_EX1_OBAMA_SHAPIRO_HTML = """<div class="space-y-1">
  <div class="font-bold text-indigo-800 text-xs">Statistiques descriptives</div>
  <table class="w-full max-w-md text-xs border-t-2 border-b-2 border-slate-800">
    <thead>
      <tr class="border-b border-slate-400">
        <th class="py-1 px-2 text-left"></th>
        <th class="py-1 px-2 text-left font-bold">premiere dame</th>
        <th class="py-1 px-2 text-right font-bold">score</th>
      </tr>
    </thead>
    <tbody>
      <tr><td class="py-0.5 px-2" rowspan="2">N</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">30</td></tr>
      <tr><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">30</td></tr>
      <tr><td class="py-0.5 px-2" rowspan="2">Manquants</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">0</td></tr>
      <tr><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">0</td></tr>
      <tr><td class="py-0.5 px-2" rowspan="2">Moyenne</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">31.0</td></tr>
      <tr><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">23.1</td></tr>
      <tr><td class="py-0.5 px-2" rowspan="2">Médiane</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">30.0</td></tr>
      <tr><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">24.0</td></tr>
      <tr><td class="py-0.5 px-2" rowspan="2">Déviation standard</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">8.54</td></tr>
      <tr><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">7.74</td></tr>
      <tr><td class="py-0.5 px-2" rowspan="2">Minimum</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">15</td></tr>
      <tr><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">12</td></tr>
      <tr><td class="py-0.5 px-2" rowspan="2">Maximum</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">47</td></tr>
      <tr><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">44</td></tr>
      <tr class="bg-indigo-50/60 font-semibold"><td class="py-0.5 px-2" rowspan="2">W de Shapiro-Wilk</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">0.944</td></tr>
      <tr class="bg-indigo-50/60 font-semibold"><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">0.943</td></tr>
      <tr class="bg-indigo-50/60 font-semibold"><td class="py-0.5 px-2" rowspan="2">Valeur p de Shapiro-Wilk</td><td class="py-0.5 px-2">Obama</td><td class="py-0.5 px-2 text-right">0.120</td></tr>
      <tr class="bg-indigo-50/60 font-semibold"><td class="py-0.5 px-2">Trump</td><td class="py-0.5 px-2 text-right">0.108</td></tr>
    </tbody>
  </table>
</div>"""

TD_EX1_OBAMA_LEVENE_HTML = """<div class="space-y-1">
  <div class="font-bold text-indigo-800 text-xs">Hypothèses — Test d'homogénéité des variances (test de Levene)</div>
  <table class="w-full max-w-md text-xs border-t-2 border-b-2 border-slate-800">
    <thead>
      <tr class="border-b border-slate-400">
        <th class="py-1 px-2 text-left"></th>
        <th class="py-1 px-2 text-center font-bold">F</th>
        <th class="py-1 px-2 text-center font-bold">ddl</th>
        <th class="py-1 px-2 text-center font-bold">ddl2</th>
        <th class="py-1 px-2 text-center font-bold">p</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="py-1 px-2 font-medium">score</td>
        <td class="py-1 px-2 text-center">0.506</td>
        <td class="py-1 px-2 text-center">1</td>
        <td class="py-1 px-2 text-center">58</td>
        <td class="py-1 px-2 text-center font-semibold">0.480</td>
      </tr>
    </tbody>
  </table>
</div>"""

TD_EX1_OBAMA_TTEST_HTML = """<div class="space-y-1">
  <div class="font-bold text-indigo-800 text-xs">Test t pour échantillons indépendants</div>
  <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
    <thead>
      <tr class="border-b border-slate-400">
        <th class="py-1 px-2 text-left"></th>
        <th class="py-1 px-2 text-left"></th>
        <th class="py-1 px-2 text-center font-bold">Statistique</th>
        <th class="py-1 px-2 text-center font-bold">ddl</th>
        <th class="py-1 px-2 text-center font-bold">p</th>
        <th class="py-1 px-2 text-left"></th>
        <th class="py-1 px-2 text-center font-bold">Taille de l'effet</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="py-1 px-2 font-medium" rowspan="3">score</td>
        <td class="py-1 px-2">t de Student</td>
        <td class="py-1 px-2 text-center">3.75</td>
        <td class="py-1 px-2 text-center">58.0</td>
        <td class="py-1 px-2 text-center">&lt; .001</td>
        <td class="py-1 px-2">d de Cohen</td>
        <td class="py-1 px-2 text-center">0.969</td>
      </tr>
      <tr>
        <td class="py-1 px-2">t de Welch</td>
        <td class="py-1 px-2 text-center">3.75</td>
        <td class="py-1 px-2 text-center">57.4</td>
        <td class="py-1 px-2 text-center">&lt; .001</td>
        <td class="py-1 px-2">d de Cohen</td>
        <td class="py-1 px-2 text-center">0.969</td>
      </tr>
      <tr>
        <td class="py-1 px-2">U de Mann-Whitney</td>
        <td class="py-1 px-2 text-center">234</td>
        <td class="py-1 px-2 text-center"></td>
        <td class="py-1 px-2 text-center">&lt; .001</td>
        <td class="py-1 px-2">Corrélation entre rangs bisériés</td>
        <td class="py-1 px-2 text-center">-0.480</td>
      </tr>
    </tbody>
  </table>
  <div class="text-[11px] italic text-slate-600">Note. H<sub>a</sub> &mu;<sub>Obama</sub> &gt; &mu;<sub>Trump</sub></div>
</div>"""

TD_MW_EX1_CASH_CONTEXT = (
    "Un chercheur s'intéresse à l'exposition des téléspectateurs de l'émission Cash Investigation. "
    "Cette émission réalise des enquêtes journalistiques sur des sujets tels que les Paradise papers, les conditions de travail dans certaines entreprises françaises, la production du coton en Ouzbekistan etc. "
    "Le chercheur fait l'hypothèse que la tendance politique a un effet sur l'envie de s'exposer à cette émission. "
    "Dans cette optique, il interroge deux groupes de participants composés chacun de 8 personnes : un groupe vote plutôt à gauche alors que l'autre vote plutôt à droite.\n"
    "Il leur pose la question suivante : « De manière générale, j'ai envie de regarder l'émission Cash Investigation » :\n"
    "1 (Pas du tout d'accord) — 2 (plutôt pas d'accord) — 3 (moyennement d'accord) — 4 (plutôt d'accord) — 5 (tout à fait d'accord).\n"
    "Le chercheur fait l'hypothèse que les personnes qui sont plutôt de gauche ont plus envie de s'exposer à l'émission que les personnes qui sont plutôt de droite."
)

TD_MW_EX1_CASH_TABLE_HTML = """<div class="grid grid-cols-1 md:grid-cols-2 gap-3 items-start">
  <div>
    <div class="font-bold text-slate-900 text-xs mb-1">Résultats des participants (N = 16)</div>
    <table class="w-full text-xs border border-slate-400">
      <thead class="bg-slate-100">
        <tr class="border-b border-slate-400">
          <th class="py-1 px-2 text-center border-r border-slate-400">Vote</th>
          <th class="py-1 px-2 text-center">Envie de regarder Cash Investigation</th>
        </tr>
      </thead>
      <tbody>
        <tr class="border-b border-slate-300"><td class="py-0.5 px-2 text-center border-r border-slate-300">vote à Gauche (n<sub>1</sub> = 8)</td><td class="py-0.5 px-2 text-center font-mono">5 ; 4 ; 3 ; 3 ; 4 ; 2 ; 1 ; 3</td></tr>
        <tr><td class="py-0.5 px-2 text-center border-r border-slate-300">vote à droite (n<sub>2</sub> = 8)</td><td class="py-0.5 px-2 text-center font-mono">3 ; 5 ; 1 ; 2 ; 4 ; 2 ; 1 ; 3</td></tr>
      </tbody>
    </table>
  </div>
  <div class="space-y-2">
    <div class="font-bold text-indigo-800 text-xs">Sortie Jamovi — Test t pour échantillons indépendants</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead>
        <tr class="border-b border-slate-400">
          <th class="py-1 px-1.5 text-left">Test</th>
          <th class="py-1 px-1.5 text-center font-bold">Statistique</th>
          <th class="py-1 px-1.5 text-center font-bold">p</th>
          <th class="py-1 px-1.5 text-center font-bold">Taille de l'effet (r<sub>rb</sub>)</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="py-1 px-1.5">U de Mann-Whitney</td>
          <td class="py-1 px-1.5 text-center">24.5</td>
          <td class="py-1 px-1.5 text-center">0.226</td>
          <td class="py-1 px-1.5 text-center">0.234</td>
        </tr>
      </tbody>
    </table>
    <div class="text-[11px] italic text-slate-600">Note. H<sub>a</sub> &mu;<sub>vote à Gauche</sub> &gt; &mu;<sub>vote à droite</sub> | Médianes : Gauche Mdn = 3.00 (M = 3.13, SD = 1.25) ; Droite Mdn = 2.50 (M = 2.63, SD = 1.41).</div>
  </div>
</div>"""

TD_MW_EX3_SATISFACTION_CONTEXT = (
    "Un chercheur voudrait vérifier l'effet du format de cours sur la satisfaction des étudiants. "
    "Pour cela, il compare le degré de satisfaction des étudiants de L2 quant aux cours de stats proposés en 2019 en présentiel (n = 15) "
    "et de celui des étudiants de la promotion de L2 qui ont suivi ce même cours de stats en 2020 au format distanciel (n = 14).\n"
    "Tous les étudiants ont répondu à la question suivante : « Quel est votre degré de satisfaction à l'égard de ce cours ? » :\n"
    "Pas du tout satisfait — Plutôt pas satisfait — Moyennement satisfait — Plutôt satisfait — Totalement satisfait."
)

TD_MW_EX3_SATISFACTION_TABLES_HTML = """<div class="space-y-3">
  <div>
    <div class="font-bold text-slate-900 text-xs mb-1">Statistiques descriptives des groupes</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead>
        <tr class="border-b border-slate-400">
          <th class="py-1 px-2 text-left"></th>
          <th class="py-1 px-2 text-left font-bold">Groupe</th>
          <th class="py-1 px-2 text-center font-bold">N</th>
          <th class="py-1 px-2 text-center font-bold">Moyenne</th>
          <th class="py-1 px-2 text-center font-bold">Médiane</th>
          <th class="py-1 px-2 text-center font-bold">Ecart-type</th>
          <th class="py-1 px-2 text-center font-bold">Erreur standard</th>
          <th class="py-1 px-2 text-center font-bold">Mean Rank</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="py-1 px-2 font-medium" rowspan="2">satisfaction</td>
          <td class="py-1 px-2">2019 (présentiel)</td>
          <td class="py-1 px-2 text-center">15</td>
          <td class="py-1 px-2 text-center">2.80</td>
          <td class="py-1 px-2 text-center">3.00</td>
          <td class="py-1 px-2 text-center">1.32</td>
          <td class="py-1 px-2 text-center">0.341</td>
          <td class="py-1 px-2 text-center">12.9</td>
        </tr>
        <tr>
          <td class="py-1 px-2">2020 (distanciel)</td>
          <td class="py-1 px-2 text-center">14</td>
          <td class="py-1 px-2 text-center">3.50</td>
          <td class="py-1 px-2 text-center">4.00</td>
          <td class="py-1 px-2 text-center">1.40</td>
          <td class="py-1 px-2 text-center">0.374</td>
          <td class="py-1 px-2 text-center">17.3</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="grid grid-cols-1 md:grid-cols-3 gap-2">
    <div class="p-2 border border-slate-300 rounded-lg bg-slate-50/50">
      <div class="font-bold text-slate-800 text-[11px] mb-1">Tableau A — Note. H<sub>a</sub> &mu;<sub>présentiel</sub> &gt; &mu;<sub>distanciel</sub></div>
      <table class="w-full text-[11px] border-t border-b border-slate-700">
        <thead><tr class="border-b border-slate-400"><th class="text-left py-0.5">Test</th><th class="text-center">Stat</th><th class="text-center">ddl</th><th class="text-center">p</th><th class="text-center">Effet</th></tr></thead>
        <tbody>
          <tr><td>t de Student</td><td class="text-center">-1.39</td><td class="text-center">27.0</td><td class="text-center">0.911</td><td class="text-center">d = -0.515</td></tr>
          <tr><td>t de Welch</td><td class="text-center">-1.38</td><td class="text-center">26.5</td><td class="text-center">0.911</td><td class="text-center">d = -0.514</td></tr>
          <tr><td>U de Mann-Whitney</td><td class="text-center">73.0</td><td class="text-center"></td><td class="text-center">0.927</td><td class="text-center">r<sub>rb</sub> = 0.305</td></tr>
        </tbody>
      </table>
    </div>
    <div class="p-2 border border-slate-300 rounded-lg bg-slate-50/50">
      <div class="font-bold text-slate-800 text-[11px] mb-1">Tableau B — Note. H<sub>a</sub> &mu;<sub>présentiel</sub> &lt; &mu;<sub>distanciel</sub></div>
      <table class="w-full text-[11px] border-t border-b border-slate-700">
        <thead><tr class="border-b border-slate-400"><th class="text-left py-0.5">Test</th><th class="text-center">Stat</th><th class="text-center">ddl</th><th class="text-center">p</th><th class="text-center">Effet</th></tr></thead>
        <tbody>
          <tr><td>t de Student</td><td class="text-center">-1.39</td><td class="text-center">27.0</td><td class="text-center">0.089</td><td class="text-center">d = -0.515</td></tr>
          <tr><td>t de Welch</td><td class="text-center">-1.38</td><td class="text-center">26.5</td><td class="text-center">0.089</td><td class="text-center">d = -0.514</td></tr>
          <tr><td>U de Mann-Whitney</td><td class="text-center">73.0</td><td class="text-center"></td><td class="text-center">0.080</td><td class="text-center">r<sub>rb</sub> = 0.305</td></tr>
        </tbody>
      </table>
    </div>
    <div class="p-2 border border-indigo-300 rounded-lg bg-indigo-50/40">
      <div class="font-bold text-indigo-950 text-[11px] mb-1">Tableau C — Note. H<sub>a</sub> &mu;<sub>présentiel</sub> &ne; &mu;<sub>distanciel</sub></div>
      <table class="w-full text-[11px] border-t border-b border-slate-700">
        <thead><tr class="border-b border-slate-400"><th class="text-left py-0.5">Test</th><th class="text-center">Stat</th><th class="text-center">ddl</th><th class="text-center">p</th><th class="text-center">Effet</th></tr></thead>
        <tbody>
          <tr><td>t de Student</td><td class="text-center">-1.39</td><td class="text-center">27.0</td><td class="text-center">0.177</td><td class="text-center">d = -0.515</td></tr>
          <tr><td>t de Welch</td><td class="text-center">-1.38</td><td class="text-center">26.5</td><td class="text-center">0.178</td><td class="text-center">d = -0.514</td></tr>
          <tr class="font-bold text-indigo-900"><td>U de Mann-Whitney</td><td class="text-center">73.0</td><td class="text-center"></td><td class="text-center">0.159</td><td class="text-center">r<sub>rb</sub> = 0.305</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>"""

TD_APP_EX1_SOUTIEN_CONTEXT = (
    "Un psychologue veut tester l'effet du soutien scolaire sur l'estime de soi à l'école. "
    "Il fait tout d'abord remplir une échelle d'intervalle mesurant l'estime de soi à 25 adolescents. "
    "Puis, ces derniers reçoivent un soutien scolaire sur une période de trois mois. "
    "Une fois cette période terminée, les adolescents complètent à nouveau l'échelle d'intervalle qui mesure leur estime de soi à l'école. "
    "Le psychologue s'attend à ce que le niveau d'estime de soi après les séances de soutien scolaire soit supérieur à celui obtenu avant les séances de soutien. "
    "Le niveau moyen d'estime de soi avant le soutien scolaire est égal à M = 10.52 (SD = 3.44) ; "
    "le niveau moyen d'estime de soi après le soutien scolaire est égal à M = 12.20 (SD = 3.52). Les conditions d'application ont été vérifiées."
)

TD_APP_EX1_SOUTIEN_TABLE_HTML = """<div class="space-y-2">
  <div class="font-bold text-indigo-800 text-xs">Test t pour échantillons appariés (N = 25 adolescents)</div>
  <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
    <thead>
      <tr class="border-b border-slate-400">
        <th class="py-1 px-2 text-left">Mesure 1</th>
        <th class="py-1 px-2 text-left">Mesure 2</th>
        <th class="py-1 px-2 text-left">Test</th>
        <th class="py-1 px-2 text-center font-bold">statistique</th>
        <th class="py-1 px-2 text-center font-bold">ddl</th>
        <th class="py-1 px-2 text-center font-bold">p</th>
        <th class="py-1 px-2 text-center font-bold">Taille de l'effet (d de Cohen)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="py-1 px-2">Avant (M = 10.52, SD = 3.44)</td>
        <td class="py-1 px-2">Après (M = 12.20, SD = 3.52)</td>
        <td class="py-1 px-2">t de Student</td>
        <td class="py-1 px-2 text-center font-semibold">-3.28</td>
        <td class="py-1 px-2 text-center">24.0</td>
        <td class="py-1 px-2 text-center font-semibold">0.002</td>
        <td class="py-1 px-2 text-center">-0.656</td>
      </tr>
    </tbody>
  </table>
  <div class="text-[11px] italic text-slate-600">Note. H<sub>a</sub> &mu;<sub>Mesure 1 - Mesure 2</sub> &lt; 0 (Calcul manuel : &Sigma;D = -42, &Sigma;D² = 234, t = -3.28, valeur critique t<sub>table</sub>(24 ; .05 unilatéral) = 1.711).</div>
</div>"""

TD_APP_EX2_DOULEUR_CONTEXT = (
    "Le psychologue s'intéressant à l'auto-évaluation de la douleur formule l'hypothèse selon laquelle l'auto-évaluation de la douleur du patient lors de l'entrée dans un service des urgences "
    "est supérieure à celle mesurée juste après la visite du psychologue auprès du lit des patients. "
    "La variable « niveau perçu d'intensité de la douleur auto-évaluée » par le patient est considérée comme une variable d'intervalle et est continue (échelle de 0 à 20, N = 31 patients). "
    "Un score élevé indique un niveau élevé d'intensité de la douleur perçue par le patient. La normalité des distributions a été vérifiée.\n"
    "Niveau moyen de douleur perçue avant visite du psy : M = 13.16, SD = 2.85 (Mdn = 13)\n"
    "Niveau moyen de douleur perçue après visite du psy : M = 7.29, SD = 1.95 (Mdn = 7)"
)

TD_APP_EX2_DOULEUR_TABLE_HTML = """<div class="space-y-2">
  <div class="font-bold text-indigo-800 text-xs">Test t pour échantillons appariés (N = 31 patients)</div>
  <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
    <thead>
      <tr class="border-b border-slate-400">
        <th class="py-1 px-2 text-left">Mesure 1</th>
        <th class="py-1 px-2 text-left">Mesure 2</th>
        <th class="py-1 px-2 text-left">Test</th>
        <th class="py-1 px-2 text-center font-bold">statistique</th>
        <th class="py-1 px-2 text-center font-bold">ddl</th>
        <th class="py-1 px-2 text-center font-bold">p</th>
        <th class="py-1 px-2 text-center font-bold">Taille de l'effet (d de Cohen)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="py-1 px-2">Avant (M = 13.16, SD = 2.85)</td>
        <td class="py-1 px-2">Après (M = 7.29, SD = 1.95)</td>
        <td class="py-1 px-2">t de Student</td>
        <td class="py-1 px-2 text-center font-semibold">11.9</td>
        <td class="py-1 px-2 text-center">30.0</td>
        <td class="py-1 px-2 text-center font-semibold">&lt; .001</td>
        <td class="py-1 px-2 text-center">2.13</td>
      </tr>
    </tbody>
  </table>
  <div class="text-[11px] italic text-slate-600">Note. H<sub>a</sub> &mu;<sub>Mesure 1 - Mesure 2</sub> &gt; 0 (Calcul manuel : &Sigma;D = 182, &Sigma;D² = 1296, t = 11.86 &approx; 11.9, valeur critique t<sub>table</sub>(30 ; .05 unilatéral) = 1.697).</div>
</div>"""

TD_APP_EX4_TAICHI_CONTEXT = (
    "Un groupe de chercheurs s'intéresse à l'impact de l'activité physique sur la qualité du sommeil au cours du vieillissement. "
    "Les chercheurs considèrent que la pratique régulière d'une activité physique permet de diminuer les troubles observés au cours de l'âge et améliore ainsi la qualité de vie des personnes âgées. "
    "Ils proposent à un groupe de 13 participants trois séances de Tai-Chi par semaine pendant 12 mois. "
    "Les chercheurs mesurent la qualité du sommeil à l'aide d'une échelle en 20 points (avant : M = 11.4, Mdn = 12, SD = 1.12, SE = 0.311 ; après : M = 12.6, Mdn = 12, SD = 1.19, SE = 0.331) ; "
    "plus le score est élevé et plus leur qualité de sommeil est meilleure. Les prérequis à l'utilisation du test statistique ont été contrôlés."
)

TD_APP_EX4_TAICHI_TABLE_HTML = """<div class="space-y-1">
  <div class="font-bold text-slate-900 text-xs">Données individuelles des 13 participants (Avant vs Après 12 mois de Tai-Chi)</div>
  <table class="w-full text-xs border border-slate-400">
    <thead class="bg-slate-100">
      <tr class="border-b border-slate-400">
        <th class="py-1 px-1.5 text-center">Sujet</th>
        <th class="py-1 px-1 text-center">1</th><th class="py-1 px-1 text-center">2</th><th class="py-1 px-1 text-center">3</th><th class="py-1 px-1 text-center">4</th><th class="py-1 px-1 text-center">5</th><th class="py-1 px-1 text-center">6</th><th class="py-1 px-1 text-center">7</th><th class="py-1 px-1 text-center">8</th><th class="py-1 px-1 text-center">9</th><th class="py-1 px-1 text-center">10</th><th class="py-1 px-1 text-center">11</th><th class="py-1 px-1 text-center">12</th><th class="py-1 px-1 text-center">13</th>
      </tr>
    </thead>
    <tbody>
      <tr class="border-b border-slate-300"><td class="py-0.5 px-1.5 font-semibold">Avant (A)</td><td class="text-center">12</td><td class="text-center">12</td><td class="text-center">13</td><td class="text-center">12</td><td class="text-center">13</td><td class="text-center">10</td><td class="text-center">10</td><td class="text-center">12</td><td class="text-center">11</td><td class="text-center">10</td><td class="text-center">11</td><td class="text-center">12</td><td class="text-center">10</td></tr>
      <tr class="border-b border-slate-300"><td class="py-0.5 px-1.5 font-semibold">Après (B)</td><td class="text-center">13</td><td class="text-center">13</td><td class="text-center">12</td><td class="text-center">13</td><td class="text-center">11</td><td class="text-center">14</td><td class="text-center">12</td><td class="text-center">12</td><td class="text-center">12</td><td class="text-center">11</td><td class="text-center">14</td><td class="text-center">12</td><td class="text-center">15</td></tr>
      <tr class="bg-indigo-50/50 font-mono text-[11px]"><td class="py-0.5 px-1.5 font-semibold">D = Av - Ap</td><td class="text-center">-1</td><td class="text-center">-1</td><td class="text-center">+1</td><td class="text-center">-1</td><td class="text-center">+2</td><td class="text-center">-4</td><td class="text-center">-2</td><td class="text-center">0</td><td class="text-center">-1</td><td class="text-center">-1</td><td class="text-center">-3</td><td class="text-center">0</td><td class="text-center">-5</td></tr>
    </tbody>
  </table>
  <div class="text-[11px] italic text-slate-600">Calcul : &Sigma;D = -16, &Sigma;D² = 64, N = 13 (ddl = 12), |t| = 2.265, valeur critique t<sub>table</sub>(12 ; .05 unilatéral) = 1.782 (p = .021 &lt; .05, d = 0.628).</div>
</div>"""

TD_WILCOX_EX3_COP26_CONTEXT = (
    "Un chercheur fait l'hypothèse que les écologistes ont été globalement déçus par le sommet de la COP 26 destiné à endiguer le réchauffement climatique. "
    "Il avait posé la question suivante à un groupe de 24 écologistes juste avant le sommet :\n"
    "« Le sommet de la cop26 va permettre d'endiguer le réchauffement climatique » : "
    "Pas du tout d'accord (1) — Plutôt pas d'accord (2) — plutôt d'accord (3) — tout à fait d'accord (4).\n"
    "Il pose la même question à ce même groupe de personnes juste après le sommet de la COP 26."
)

TD_WILCOX_EX3_COP26_TABLE_HTML = """<div class="space-y-2">
  <div class="font-bold text-indigo-800 text-xs">Test t pour échantillons appariés (Sortie Jamovi — N = 24 écologistes)</div>
  <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
    <thead>
      <tr class="border-b border-slate-400">
        <th class="py-1 px-2 text-left">Mesure 1</th>
        <th class="py-1 px-2 text-left">Mesure 2</th>
        <th class="py-1 px-2 text-left">Test</th>
        <th class="py-1 px-2 text-center font-bold">Statistique</th>
        <th class="py-1 px-2 text-center font-bold">ddl</th>
        <th class="py-1 px-2 text-center font-bold">p</th>
        <th class="py-1 px-2 text-left"></th>
        <th class="py-1 px-2 text-center font-bold">Taille de l'effet</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="py-1 px-2" rowspan="2">Avant_cop26<br><span class="text-[11px] text-slate-500">(M = 2.71, Mdn = 3.00, SD = 0.999)</span></td>
        <td class="py-1 px-2" rowspan="2">Après_cop26<br><span class="text-[11px] text-slate-500">(M = 1.88, Mdn = 2.00, SD = 0.900)</span></td>
        <td class="py-1 px-2">t de Student</td>
        <td class="py-1 px-2 text-center">2.91</td>
        <td class="py-1 px-2 text-center">23.0</td>
        <td class="py-1 px-2 text-center">0.004</td>
        <td class="py-1 px-2">d de Cohen</td>
        <td class="py-1 px-2 text-center">0.594</td>
      </tr>
      <tr class="bg-indigo-50/50 font-semibold">
        <td class="py-1 px-2">W de Wilcoxon</td>
        <td class="py-1 px-2 text-center">172ᵃ</td>
        <td class="py-1 px-2 text-center"></td>
        <td class="py-1 px-2 text-center">0.006</td>
        <td class="py-1 px-2">Corrélation entre rangs bisériés</td>
        <td class="py-1 px-2 text-center">0.633</td>
      </tr>
    </tbody>
  </table>
  <div class="text-[11px] italic text-slate-600">Note. H<sub>a</sub> &mu;<sub>Mesure 1 - Mesure 2</sub> &gt; 0 | ᵃ 4 paire(s) de valeurs étaient rattachées (ex-aequo).</div>
</div>"""


EXAMS_TD_LIVRET = [
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 (TD Officiels S. Perrissol)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 + Polycopié PY00303T (S. Perrissol)",
        "questions": [
            {
                "q_num": 1,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Livret TD — t de Student indépendant — Exercice 1 : Première dame (Obama vs Trump)",
                "context": TD_EX1_OBAMA_CONTEXT,
                "tables_html": TD_EX1_OBAMA_DESCRIPTIVES_HTML,
                "question": "[t de Student indépendant — Exercice 1, Question 1] Dans cette étude (où chaque groupe de 30 participants est composé exactement de 15 Démocrates et 15 Républicains), l'orientation politique des participants constitue :",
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
                "explanation": "L'orientation politique (15 Démocrates et 15 Républicains dans chaque groupe) est maintenue équilibrée/constante par le chercheur dans les deux conditions (Obama et Trump) et ne fait l'objet d'aucune hypothèse : il s'agit d'une VARIABLE CONTRÔLÉE. Comme « Une variable contrôlée » ne figure pas parmi les propositions A à F, il faut cocher « Aucune de ces réponses » (G).",
                "option_explanations": {
                    "A": "Faux : l'orientation politique est neutralisée (15 Démocrates et 15 Républicains dans chaque groupe) ; c'est une variable contrôlée.",
                    "B": "Faux : le chercheur ne compare pas les Démocrates aux Républicains (aucune hypothèse sur l'orientation politique) ; c'est une variable contrôlée et non une VI.",
                    "C": "Faux : la VI de l'étude est l'identité de la première dame évaluée (Michelle Obama vs Melania Trump).",
                    "D": "Faux : « manipulée » et « invoquée » sont contradictoires.",
                    "E": "Faux : « manipulée » et « repérée » sont contradictoires.",
                    "F": "Faux : la variable dépendante est le score d'utilité politique perçue.",
                    "G": "Exact : l'orientation politique est une variable contrôlée (absente de la liste)."
                }
            },
            {
                "q_num": 2,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Livret TD — t de Student indépendant — Exercice 1 : Première dame (Obama vs Trump)",
                "context": TD_EX1_OBAMA_CONTEXT,
                "tables_html": TD_EX1_OBAMA_DESCRIPTIVES_HTML,
                "question": "[t de Student indépendant — Exercice 1, Question 2] La variable indépendante de l'expérience (Première dame évaluée : Michelle Obama vs Melania Trump) renvoie à des :",
                "options": {
                    "A": "Groupes Indépendants = variable intrasujets",
                    "B": "Groupes Indépendants = variable intersujets",
                    "C": "Groupes Appariés = variable intrasujets",
                    "D": "Groupes Appariés = groupes indépendants",
                    "E": "Variable intersujets = variable intrasujets",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Le chercheur interroge un premier groupe de 30 personnes sur Michelle Obama, puis « un autre groupe » de 30 personnes sur Melania Trump. Les participants des deux groupes étant différents, il s'agit de Groupes Indépendants (= variable inter-sujets).",
                "option_explanations": {
                    "A": "Faux : des groupes indépendants correspondent à une variable inter-sujets et non intra-sujets.",
                    "B": "Exact : deux groupes distincts de 30 participants sont interrogés ; il s'agit donc de groupes indépendants (= variable inter-sujets).",
                    "C": "Faux : les participants ne sont pas les mêmes entre les deux passations.",
                    "D": "Faux : groupes appariés et groupes indépendants sont opposés.",
                    "E": "Faux : inter-sujets et intra-sujets sont opposés.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 3,
                "theme": "Ch. 3 (3.1) Vérification des conditions d'application : Shapiro-Wilk (normalité) et Levene (homogénéité des variances)",
                "context_title": "Livret TD — t de Student indépendant — Exercice 1 : Première dame (Obama vs Trump)",
                "context": TD_EX1_OBAMA_CONTEXT,
                "tables_html": TD_EX1_OBAMA_SHAPIRO_HTML,
                "question": "[t de Student indépendant — Exercice 1, Question 5] Au regard du tableau « Statistiques descriptives » précédent (W de Shapiro-Wilk : Obama = 0.944, Trump = 0.943 ; Valeur p de Shapiro-Wilk : Obama = 0.120, Trump = 0.108), je peux dire que :",
                "options": {
                    "A": "Les variances sont homogènes (= égales) car p = .120 et p = .108",
                    "B": "Les variances ne sont pas homogènes (= inégales) car p = .120 et p = .108",
                    "C": "Les variables sont homogènes (= égales) car p = .120 et p = .108",
                    "D": "La normalité des distributions est vérifiée car p = .120 et p = .108",
                    "E": "La normalité des distributions n'est pas vérifiée car p = .120 et p = .108",
                    "F": "Les variances sont homogènes (= égales) car W = 0.944 et W = 0.943",
                    "G": "La normalité des distributions est vérifiée car W = 0.944 et W = 0.943",
                    "H": "La normalité des distributions n'est pas vérifiée car W = 0.944 et W = 0.943",
                    "I": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Le test de Shapiro-Wilk permet de vérifier la NORMALITÉ des distributions (et non l'homogénéité des variances). Pour conclure, on regarde la valeur p de Shapiro-Wilk dans chaque groupe : comme p = .120 > .05 et p = .108 > .05, la normalité des distributions est vérifiée.",
                "option_explanations": {
                    "A": "Faux : Shapiro-Wilk teste la normalité des distributions, pas l'homogénéité des variances (qui est testée par Levene).",
                    "B": "Faux : Shapiro-Wilk ne teste pas les variances.",
                    "C": "Faux : l'expression « variables homogènes » n'a aucun sens statistique.",
                    "D": "Exact : le test de Shapiro-Wilk évalue la normalité des distributions et ses deux valeurs p (.120 et .108) sont supérieures au seuil .05.",
                    "E": "Faux : lorsque p ≥ .05 au test de Shapiro-Wilk, la normalité EST vérifiée.",
                    "F": "Faux : W est la statistique de Shapiro-Wilk (normalité) et non un test de variance.",
                    "G": "Faux : la décision se prend à partir des valeurs p (p = .120 et p = .108 > .05) et non de la statistique W.",
                    "H": "Faux : la normalité est vérifiée et se lit grâce à p.",
                    "I": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 4,
                "theme": "Ch. 3 (3.1) Vérification des conditions d'application : Shapiro-Wilk (normalité) et Levene (homogénéité des variances)",
                "context_title": "Livret TD — t de Student indépendant — Exercice 1 : Première dame (Obama vs Trump)",
                "context": TD_EX1_OBAMA_CONTEXT,
                "tables_html": TD_EX1_OBAMA_LEVENE_HTML,
                "question": "[t de Student indépendant — Exercice 1, Question 6] Au regard du tableau « Test d'homogénéité des variances (test de Levene) » précédent (F = 0.506, ddl = 1, ddl2 = 58, p = 0.480), je peux cocher :",
                "options": {
                    "A": "Les variances sont homogènes (= égales) car p = .480",
                    "B": "Les variances ne sont pas homogènes (= égales) car p = .480",
                    "C": "Les variances sont homogènes (= inégales) car p = .480",
                    "D": "Les variances ne sont pas homogènes (= inégales) car p = .480",
                    "E": "Les variables sont homogènes (= égales) car p = .480",
                    "F": "La normalité des distributions est vérifiée car F = 0.506",
                    "G": "Les variances sont homogènes (= égales) car F = 0.506",
                    "H": "Les variances ne sont pas homogènes (= inégales) car F = 0.506",
                    "I": "Aucune de ces réponses"
                },
                "answer": "A",
                "explanation": "Le test de Levene vérifie l'homogénéité (= l'égalité) des variances entre les deux groupes. La décision se prend sur la valeur p : comme p = .480 est supérieure à .05, on ne rejette pas l'hypothèse d'égalité des variances → les variances sont homogènes (= égales) car p = .480.",
                "option_explanations": {
                    "A": "Exact : au test de Levene, p = .480 > .05 indique que les variances sont homogènes (= égales).",
                    "B": "Faux : contradictoire (« ne sont pas homogènes (= égales) ») et p > .05 indique qu'elles sont homogènes.",
                    "C": "Faux : « homogènes » signifie « égales » et non « inégales ».",
                    "D": "Faux : les variances seraient inégales si p < .05 ; or ici p = .480 > .05.",
                    "E": "Faux : ce sont les variances (et non les « variables ») qui sont homogènes.",
                    "F": "Faux : Levene teste l'homogénéité des variances et non la normalité.",
                    "G": "Faux : c'est la valeur p = .480 (> .05) et non la statistique F = 0.506 qui permet de conclure directement sans table.",
                    "H": "Faux : les variances sont homogènes et on conclut grâce à p = .480.",
                    "I": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 5,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Livret TD — U de Mann-Whitney — Exercice 1 : Émission Cash Investigation",
                "context": TD_MW_EX1_CASH_CONTEXT,
                "tables_html": TD_MW_EX1_CASH_TABLE_HTML,
                "question": "[U de Mann-Whitney — Exercice 1, Question 1] Dans cette étude portant sur l'effet de la tendance politique (vote plutôt à gauche vs vote plutôt à droite) sur l'envie de regarder Cash Investigation :",
                "options": {
                    "A": "La variable indépendante est repérée (= provoquée)",
                    "B": "La variable indépendante est repérée (= invoquée)",
                    "C": "La variable indépendante est manipulée (= provoquée)",
                    "D": "La variable indépendante est manipulée (= invoquée)",
                    "E": "La variable indépendante est manipulée (= repérée)",
                    "F": "Aucune des réponses précédentes n'est correcte"
                },
                "answer": "B",
                "explanation": "La tendance politique (voter à gauche ou à droite) est une caractéristique préexistante chez les participants que le chercheur ne fait que constater/observer sans l'assigner aléatoirement : la variable indépendante est donc repérée (= invoquée).",
                "option_explanations": {
                    "A": "Faux : « repérée » est synonyme de « invoquée » et non de « provoquée ».",
                    "B": "Exact : le chercheur sélectionne des électeurs selon leur orientation politique préexistante ; la VI est donc repérée (= invoquée).",
                    "C": "Faux : le chercheur n'impose pas aux participants de voter à gauche ou à droite.",
                    "D": "Faux : « manipulée » et « invoquée » sont des antonymes.",
                    "E": "Faux : « manipulée » et « repérée » sont des antonymes.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 6,
                "theme": "Ch. 1 (1.1) Nature et statut de la variable indépendante (manipulée vs invoquée, inter vs intra)",
                "context_title": "Livret TD — U de Mann-Whitney — Exercice 1 : Émission Cash Investigation",
                "context": TD_MW_EX1_CASH_CONTEXT,
                "tables_html": TD_MW_EX1_CASH_TABLE_HTML,
                "question": "[U de Mann-Whitney — Exercice 1, Question 2] La variable indépendante de l'expérience (vote à gauche vs vote à droite) renvoie à :",
                "options": {
                    "A": "Des groupes Indépendants = variable intrasujets",
                    "B": "Des groupes Indépendants = variable intersujets",
                    "C": "Des groupes Appariés = variable intrasujets",
                    "D": "Des groupes Appariés = groupes indépendants",
                    "E": "Une variable intersujets = variable intrasujets",
                    "F": "Aucune de ces réponses"
                },
                "answer": "B",
                "explanation": "Les 8 électeurs de gauche et les 8 électeurs de droite forment deux groupes distincts de participants : il s'agit de groupes indépendants (= variable inter-sujets).",
                "option_explanations": {
                    "A": "Faux : des groupes indépendants correspondent à une variable inter-sujets.",
                    "B": "Exact : chaque participant n'appartient qu'à un seul groupe politique (groupes indépendants = variable inter-sujets).",
                    "C": "Faux : les participants des deux groupes ne sont pas les mêmes.",
                    "D": "Faux : appariés et indépendants s'opposent.",
                    "E": "Faux : inter-sujets et intra-sujets s'opposent.",
                    "F": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 7,
                "theme": "Ch. 1 (1.3) Échelles de mesure des variables (nominale/dichotomique, ordinale, d'intervalles)",
                "context_title": "Livret TD — U de Mann-Whitney — Exercice 1 : Émission Cash Investigation",
                "context": TD_MW_EX1_CASH_CONTEXT,
                "tables_html": TD_MW_EX1_CASH_TABLE_HTML,
                "question": "[U de Mann-Whitney — Exercice 1, Question 3] La variable indépendante (tendance politique : vote à gauche vs vote à droite) est une variable :",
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
                "explanation": "La variable indépendante « tendance politique » comporte deux catégories qualitatives sans relation d'ordre mathématique entre elles (vote à gauche vs vote à droite) : c'est une variable nominale (dichotomique).",
                "option_explanations": {
                    "A": "Exact : les deux modalités (gauche / droite) sont des catégories qualitatives sans hiérarchie numérique → échelle nominale.",
                    "B": "Faux : distracteur inventé.",
                    "C": "Faux : il n'y a pas de relation d'ordre supérieure/inférieure entre voter à gauche et voter à droite.",
                    "D": "Faux : distracteur inventé.",
                    "E": "Faux : la tendance politique n'est pas une mesure numérique d'intervalles.",
                    "F": "Faux : distracteur inventé.",
                    "G": "Faux : distracteur inventé.",
                    "H": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 8,
                "theme": "Ch. 1 (1.3) Échelles de mesure des variables (nominale/dichotomique, ordinale, d'intervalles)",
                "context_title": "Livret TD — U de Mann-Whitney — Exercice 1 : Émission Cash Investigation",
                "context": TD_MW_EX1_CASH_CONTEXT,
                "tables_html": TD_MW_EX1_CASH_TABLE_HTML,
                "question": "[U de Mann-Whitney — Exercice 1, Question 4] La variable dépendante (envie de regarder Cash Investigation mesurée sur une échelle de Likert à 5 modalités : 1 Pas du tout d'accord à 5 Tout à fait d'accord) est une variable :",
                "options": {
                    "A": "Nominale",
                    "B": "Nomologique",
                    "C": "Ordinale",
                    "D": "Ordinaire",
                    "E": "D'intervalles",
                    "F": "D'intérêt",
                    "G": "Intermittente",
                    "H": "Il n'y a pas de variable dépendante",
                    "I": "Aucune de ces réponses"
                },
                "answer": "C",
                "explanation": "Comme expliqué dans le Chapitre 1 du cours de S. Perrissol, une question unique accompagnée d'échelons gradués (« Pas du tout d'accord », « plutôt pas d'accord », « moyennement d'accord », « plutôt d'accord », « tout à fait d'accord ») permet d'ordonner les réponses mais ne garantit pas l'égalité psychologique des intervalles entre deux échelons consécutifs : il s'agit d'une variable ORDINALE.",
                "option_explanations": {
                    "A": "Faux : les 5 modalités sont clairement ordonnées de l'accord le plus faible au plus fort.",
                    "B": "Faux : distracteur.",
                    "C": "Exact : une échelle de Likert à 5 échelons verbaux ordonnés constitue une échelle ordinale.",
                    "D": "Faux : distracteur.",
                    "E": "Faux : l'écart psychologique entre « pas du tout » et « plutôt pas » n'est pas nécessairement égal à celui entre « moyennement » et « plutôt ».",
                    "F": "Faux : distracteur.",
                    "G": "Faux : distracteur.",
                    "H": "Faux : il y a bien une VD (l'envie de regarder l'émission).",
                    "I": "Faux : la réponse C est exacte."
                }
            },
            {
                "q_num": 9,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique adapté (paramétrique vs non-paramétrique)",
                "context_title": "Livret TD — U de Mann-Whitney — Exercice 1 : Émission Cash Investigation",
                "context": TD_MW_EX1_CASH_CONTEXT,
                "tables_html": TD_MW_EX1_CASH_TABLE_HTML,
                "question": "[U de Mann-Whitney — Exercice 1, Question 5] Pour vérifier l'hypothèse du chercheur dans cette étude (VI dichotomique à groupes indépendants et VD ordinale), il convient de calculer :",
                "options": {
                    "A": "Le T de Student pour échantillons indépendants",
                    "B": "Le T de Student pour échantillons appariés",
                    "C": "Le test de Levene",
                    "D": "Le test de Wilcoxon pour échantillons indépendants",
                    "E": "Le test de Mann Whitney",
                    "F": "Le d de Cohen",
                    "G": "Le test de Mann Whitney pour échantillons appariés",
                    "H": "Aucune de ces réponses"
                },
                "answer": "E",
                "explanation": "La VI comporte 2 groupes indépendants (inter-sujets) et la VD est ordinale (échelle en 5 échelons). Un test paramétrique (t de Student) est exclu car on ne calcule pas de moyenne sur une variable ordinale : on choisit donc le test non paramétrique U de Mann-Whitney.",
                "option_explanations": {
                    "A": "Faux : le t de Student exige une variable dépendante d'intervalles.",
                    "B": "Faux : les groupes sont indépendants et la VD est ordinale.",
                    "C": "Faux : Levene teste uniquement l'homogénéité des variances pour une VD d'intervalles.",
                    "D": "Faux : le test de Wilcoxon s'applique à des échantillons appariés (intra-sujets), pas indépendants.",
                    "E": "Exact : le test U de Mann-Whitney est le test non paramétrique adapté pour comparer 2 échantillons indépendants sur une VD ordinale.",
                    "F": "Faux : le d de Cohen est un indice de taille d'effet pour le t de Student.",
                    "G": "Faux : le test de Mann-Whitney porte toujours sur des échantillons indépendants.",
                    "H": "Faux : la réponse E est exacte."
                }
            },
            {
                "q_num": 10,
                "theme": "Ch. 2 (2.2) Hypothèse alternative (H1) : formulation bilatérale vs unilatérale",
                "context_title": "Livret TD — U de Mann-Whitney — Exercice 1 : Émission Cash Investigation",
                "context": TD_MW_EX1_CASH_CONTEXT,
                "tables_html": TD_MW_EX1_CASH_TABLE_HTML,
                "question": "[U de Mann-Whitney — Exercice 1, Question 8] L'hypothèse posée par le chercheur (« les personnes qui sont plutôt de gauche ont PLUS envie de s'exposer à l'émission que les personnes qui sont plutôt de droite ») est :",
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
                "explanation": "Le chercheur prédit le sens précis de la différence (« ont PLUS envie de s'exposer... que » : Gauche > Droite). L'hypothèse alternative spécifiant une direction unique, elle est unilatérale.",
                "option_explanations": {
                    "A": "Exact : le chercheur prédit une direction précise (Gauche > Droite), ce qui définit une hypothèse unilatérale.",
                    "B": "Faux : distracteur.",
                    "C": "Faux : distracteur.",
                    "D": "Faux : une hypothèse bilatérale prédirait une simple différence sans préciser quel groupe a le plus envie de regarder l'émission.",
                    "E": "Faux : distracteur.",
                    "F": "Faux : « bisérielle » désigne la corrélation de rangs bisériés (taille d'effet) et non un type d'hypothèse.",
                    "G": "Faux : distracteur.",
                    "H": "Faux : distracteur.",
                    "I": "Faux : distracteur.",
                    "J": "Faux : la réponse A est exacte."
                }
            },
            {
                "q_num": 11,
                "theme": "Ch. 3 (3.1) Vérification des conditions d'application : Shapiro-Wilk (normalité) et Levene (homogénéité des variances)",
                "context_title": "Livret TD — U de Mann-Whitney — Exercice 3 : Format de cours (2019 présentiel vs 2020 distanciel)",
                "context": TD_MW_EX3_SATISFACTION_CONTEXT,
                "tables_html": TD_MW_EX3_SATISFACTION_TABLES_HTML,
                "question": "[U de Mann-Whitney — Exercice 3, Question 2] Cocher les réponses correctes : dans cette expérience (où la VD « degré de satisfaction » est mesurée sur une échelle ordinale à 5 échelons), pour effectuer le test inférentiel adapté il faut que :",
                "options": {
                    "A": "La distribution des scores de satisfaction suive une loi normale",
                    "B": "La distribution des scores du format de présentation du cours suive une loi normale",
                    "C": "Les variances de la variable format de cours soient homogènes",
                    "D": "Les variances du degré de satisfaction soient homogènes",
                    "E": "Le test de Levene soit significatif",
                    "F": "Le test de Levene ne soit pas significatif",
                    "G": "Aucune de ces réponses"
                },
                "answer": "G",
                "explanation": "C'est un piège classique des TD et examens de S. Perrissol ! La variable dépendante (« degré de satisfaction : Pas du tout / Plutôt pas / Moyennement / Plutôt / Totalement satisfait ») est une variable ORDINALE. Dès lors que la VD est ordinale, on utilise directement un test non paramétrique (le U de Mann-Whitney) qui NE NÉCESSITE AUCUNE condition de normalité (Shapiro-Wilk) ni d'homogénéité des variances (Levene). Il faut donc cocher « Aucune de ces réponses » (G).",
                "option_explanations": {
                    "A": "Faux : la VD étant ordinale, on applique le test non paramétrique U de Mann-Whitney qui n'exige pas la normalité de la distribution.",
                    "B": "Faux : la VI (format de cours) est nominale dichotomique, on ne teste jamais la normalité d'une VI.",
                    "C": "Faux : on ne calcule jamais la variance d'une VI nominale.",
                    "D": "Faux : on ne calcule pas de variance sur une VD ordinale et le test de Mann-Whitney n'exige pas l'homogénéité des variances.",
                    "E": "Faux : le test de Levene ne s'applique qu'aux VD d'intervalles pour le t de Student.",
                    "F": "Faux : la VD étant ordinale, le test de Levene est inutile.",
                    "G": "Exact : pour le U de Mann-Whitney sur VD ordinale, ni la normalité ni l'homogénéité des variances ne sont requises."
                }
            },
            {
                "q_num": 12,
                "theme": "Ch. 4 (4.3) Lecture des sorties Jamovi : sélection de la bonne ligne (Student, Welch ou Mann-Whitney)",
                "context_title": "Livret TD — U de Mann-Whitney — Exercice 3 : Format de cours (2019 présentiel vs 2020 distanciel)",
                "context": TD_MW_EX3_SATISFACTION_CONTEXT,
                "tables_html": TD_MW_EX3_SATISFACTION_TABLES_HTML,
                "question": "[U de Mann-Whitney — Exercice 3, Question 4] Le chercheur « voudrait vérifier l'effet du format de cours sur la satisfaction des étudiants » (hypothèse bilatérale, VD ordinale). Au regard des trois tableaux de résultats Jamovi ci-dessus, choisissez la bonne réponse :",
                "options": {
                    "A": "Au regard de ces tableaux on peut dire que l'on rejette H0 car p = .177",
                    "B": "Au regard de ces tableaux on peut dire que l'on rejette H0 car p = .159",
                    "C": "Au regard de ces tableaux on peut dire que l'on rejette H0 car p = .080",
                    "D": "Au regard de ces tableaux on peut dire que l'on accepte H0 car p = .177",
                    "E": "Au regard de ces tableaux on peut dire que l'on accepte H0 car p = .159",
                    "F": "Au regard de ces tableaux on peut dire que l'on accepte H0 car p = .080",
                    "G": "Au regard de ces tableaux on peut dire que l'on ne peut pas rejeter H0 car p = .159",
                    "H": "Au regard de ces tableaux on peut dire que l'on ne peut pas rejeter H0 car p = .089",
                    "I": "Au regard de ces tableaux on peut dire que l'on ne peut pas rejeter H0 car p = .080",
                    "J": "Aucune de ces réponses"
                },
                "answer": "G",
                "explanation": "Démarche en 3 étapes :\n1. L'énoncé dit « vérifier l'effet du format de cours sur la satisfaction » sans prédire de direction → hypothèse BILATÉRALE : on sélectionne donc le 3e tableau (Note. Ha µ_présentiel ≠ µ_distanciel).\n2. La VD étant ordinale, on lit la ligne du test non paramétrique « U de Mann-Whitney » dans ce 3e tableau, qui donne U = 73.0 et p = .159.\n3. Comme p = .159 > .05, et qu'on ne dit jamais « on accepte H0 », la seule formulation exacte est : « on ne peut pas rejeter H0 car p = .159 » (proposition u du livret, ici G).",
                "option_explanations": {
                    "A": "Faux : p = .177 est le t de Student et de plus p > .05 ne permet pas de rejeter H0.",
                    "B": "Faux : p = .159 est supérieur à .05, on ne rejette donc pas H0.",
                    "C": "Faux : p = .080 correspond au tableau unilatéral et p > .05.",
                    "D": "Faux : on ne dit jamais « on accepte H0 » et p = .177 correspond au t de Student.",
                    "E": "Faux : en statistiques inférentielles, on ne peut jamais dire « on accepte H0 ».",
                    "F": "Faux : on n'accepte jamais H0 et l'hypothèse est bilatérale.",
                    "G": "Exact (réponse u du livret) : hypothèse bilatérale (Tableau C) + VD ordinale (U de Mann-Whitney) → p = .159 > .05 → on ne peut pas rejeter H0 car p = .159.",
                    "H": "Faux : p = .089 est le t de Student en unilatéral.",
                    "I": "Faux : p = .080 correspond à l'hypothèse unilatérale (Tableau B), or l'hypothèse du chercheur est bilatérale.",
                    "J": "Faux : la réponse G est exacte."
                }
            },
            {
                "q_num": 13,
                "theme": "Ch. 2 (2.4) Règle de décision statistique : rejet de H0 vs non-rejet de H0 (et pourquoi on n'accepte jamais H0)",
                "context_title": "Livret TD — t de Student mesures répétées — Exercice 1 : Soutien scolaire et estime de soi",
                "context": TD_APP_EX1_SOUTIEN_CONTEXT,
                "tables_html": TD_APP_EX1_SOUTIEN_TABLE_HTML,
                "question": "[t de Student mesures répétées — Exercice 1, Question 6] Sachant que |t calculé| = 3.28, que la valeur de référence dans la table pour ddl = 24 en unilatéral à α = .05 est t_table = 1.711 (et que Jamovi donne p = .002), quelle est la décision correcte au seuil α = .05 ?",
                "options": {
                    "A": "On ne rejette pas H0 avec une « probabilité de se tromper » inférieure à α.",
                    "B": "On ne rejette pas H0 avec une « probabilité de se tromper » supérieure à α.",
                    "C": "On accepte H0 avec une « probabilité de se tromper » inférieure à α.",
                    "D": "On accepte H0 avec une « probabilité de se tromper » supérieure à α.",
                    "E": "On rejette H0 avec une « probabilité de se tromper » supérieure à α.",
                    "F": "On rejette H0 avec une « probabilité de se tromper » inférieure à α."
                },
                "answer": "F",
                "explanation": "La valeur absolue du t calculé (|t| = 3.28) est supérieure à la valeur critique de la table (t_table = 1.711 pour ddl = 24 en unilatéral à α = .05), ce qui correspond à p = .002 < α (.05). On rejette donc H0 avec une probabilité de se tromper (p) inférieure à α.",
                "option_explanations": {
                    "A": "Faux : comme |t| > t_table et p = .002 < .05, on rejette H0.",
                    "B": "Faux : on rejette H0 car le test est significatif.",
                    "C": "Faux : on n'accepte jamais H0.",
                    "D": "Faux : on n'accepte jamais H0.",
                    "E": "Faux : on ne rejette H0 que lorsque la probabilité de se tromper p est INFÉRIEURE au seuil α (.05).",
                    "F": "Exact : |t| = 3.28 > 1.711 (et p = .002 < .05), donc on rejette H0 avec une « probabilité de se tromper » inférieure à α."
                }
            },
            {
                "q_num": 14,
                "theme": "Ch. 2 (2.4) Règle de décision statistique : rejet de H0 vs non-rejet de H0 (et pourquoi on n'accepte jamais H0)",
                "context_title": "Livret TD — t de Student mesures répétées — Exercice 2 : Auto-évaluation de la douleur aux urgences",
                "context": TD_APP_EX2_DOULEUR_CONTEXT,
                "tables_html": TD_APP_EX2_DOULEUR_TABLE_HTML,
                "question": "[t de Student mesures répétées — Exercice 2, Question 6] Sachant que t calculé = 11.86 (11.9 dans Jamovi), que la valeur de référence dans la table pour ddl = 30 en unilatéral à α = .05 est t_table = 1.697 (et p < .001), quelle est la décision correcte au seuil α = .05 ?",
                "options": {
                    "A": "On ne rejette pas H0 avec une « probabilité de se tromper » inférieure à α.",
                    "B": "On ne rejette pas H0 avec une « probabilité de se tromper » supérieure à α.",
                    "C": "On accepte H0 avec une « probabilité de se tromper » inférieure à α.",
                    "D": "On rejette H0 avec une « probabilité de se tromper » supérieure à α.",
                    "E": "On rejette H0 avec une « probabilité de se tromper » inférieure à α."
                },
                "answer": "E",
                "explanation": "Le t calculé (11.86) dépasse largement la valeur critique de la table (1.697 pour ddl = 30 en unilatéral à α = .05) et p < .001 < α. On rejette donc H0 avec une « probabilité de se tromper » inférieure à α.",
                "option_explanations": {
                    "A": "Faux : la différence est hautement significative, on rejette H0.",
                    "B": "Faux : on rejette H0.",
                    "C": "Faux : on n'accepte jamais H0.",
                    "D": "Faux : la probabilité de se tromper p (< .001) est inférieure à α (.05).",
                    "E": "Exact : t = 11.86 > 1.697 (p < .001 < α), donc on rejette H0 avec une « probabilité de se tromper » inférieure à α."
                }
            },
            {
                "q_num": 15,
                "theme": "Ch. 2 (2.4) Règle de décision statistique : rejet de H0 vs non-rejet de H0 (et pourquoi on n'accepte jamais H0)",
                "context_title": "Livret TD — t de Student mesures répétées — Exercice 4 : Tai-Chi et qualité du sommeil",
                "context": TD_APP_EX4_TAICHI_CONTEXT,
                "tables_html": TD_APP_EX4_TAICHI_TABLE_HTML,
                "question": "[t de Student mesures répétées — Exercice 4, Question 4] Après calcul sur les 13 participants (ΣD = -16, ΣD² = 64, ddl = 12), on obtient |t| = 2.265 alors que la valeur critique de la table en unilatéral à α = .05 pour ddl = 12 est t_table = 1.782. Quelle est la décision correcte au seuil α = .05 ?",
                "options": {
                    "A": "On ne rejette pas H0",
                    "B": "On accepte H0",
                    "C": "On rejette H0 avec une « probabilité de se tromper » inférieure à α",
                    "D": "On rejette H0 avec une « probabilité de se tromper » supérieure à α"
                },
                "answer": "C",
                "explanation": "La valeur calculée du test (|t| = 2.265) est supérieure à la valeur critique de la table (t_table = 1.782 pour ddl = 12 en unilatéral à α = .05), ce qui correspond à p = .021 < .05. On rejette donc H0 avec une « probabilité de se tromper » inférieure à α.",
                "option_explanations": {
                    "A": "Faux : comme |t| (2.265) > t_table (1.782), la différence est significative et on rejette H0.",
                    "B": "Faux : on n'accepte jamais H0.",
                    "C": "Exact : |t| = 2.265 > 1.782, donc on rejette H0 avec une probabilité de se tromper inférieure à α (.05).",
                    "D": "Faux : on rejette H0 uniquement lorsque la probabilité de se tromper est inférieure à α."
                }
            },
            {
                "q_num": 16,
                "theme": "Ch. 1 (1.2) Variables indépendantes, dépendantes et variables contrôlées",
                "context_title": "Livret TD — Test de Wilcoxon — Exercice 3 : Sommet de la COP 26",
                "context": TD_WILCOX_EX3_COP26_CONTEXT,
                "tables_html": TD_WILCOX_EX3_COP26_TABLE_HTML,
                "question": "[Test des rangs signés de Wilcoxon — Exercice 3, Question 1] La réponse des écologistes à la question sur la COP 26 (« Le sommet de la cop26 va permettre d'endiguer le réchauffement climatique : Pas du tout / Plutôt pas / plutôt / tout à fait d'accord ») correspond à la variable :",
                "options": {
                    "A": "Indépendante",
                    "B": "Dépendante",
                    "C": "Contrôlée",
                    "D": "Aucune des trois"
                },
                "answer": "B",
                "explanation": "La réponse des participants au questionnaire (leur opinion/croyance sur l'efficacité de la COP 26) est le comportement mesuré par le chercheur avant et après le sommet : c'est la variable dépendante (VD). La variable indépendante est le moment de la mesure (Avant vs Après la COP 26), et le fait que les 24 participants soient tous écologistes est une variable contrôlée.",
                "option_explanations": {
                    "A": "Faux : la variable indépendante est le moment de passation (avant le sommet vs après le sommet de la COP 26).",
                    "B": "Exact : le degré d'accord mesuré chez les participants constitue la variable dépendante (VD).",
                    "C": "Faux : la variable contrôlée est le statut d'écologiste des 24 participants.",
                    "D": "Faux : la réponse B est exacte."
                }
            },
            {
                "q_num": 17,
                "theme": "Ch. 1 (1.3) Échelles de mesure des variables (nominale/dichotomique, ordinale, d'intervalles)",
                "context_title": "Livret TD — Test de Wilcoxon — Exercice 3 : Sommet de la COP 26",
                "context": TD_WILCOX_EX3_COP26_CONTEXT,
                "tables_html": TD_WILCOX_EX3_COP26_TABLE_HTML,
                "question": "[Test des rangs signés de Wilcoxon — Exercice 3, Question 2] Cette variable dépendante (Pas du tout d'accord / Plutôt pas d'accord / plutôt d'accord / tout à fait d'accord) correspond à une échelle :",
                "options": {
                    "A": "Nominale",
                    "B": "Nomologique",
                    "C": "Dichotomique",
                    "D": "Ordinale",
                    "E": "Ordinaire",
                    "F": "D'intervalles",
                    "G": "D'intérêt",
                    "H": "Intermittente",
                    "I": "Aucune de ces réponses"
                },
                "answer": "D",
                "explanation": "Les 4 modalités de réponse (« Pas du tout d'accord », « Plutôt pas d'accord », « plutôt d'accord », « tout à fait d'accord ») sont ordonnées selon un degré croissant d'accord, sans garantie d'équidistance entre les échelons : il s'agit d'une échelle ordinale.",
                "option_explanations": {
                    "A": "Faux : il existe une hiérarchie claire entre les 4 niveaux d'accord.",
                    "B": "Faux : distracteur.",
                    "C": "Faux : il y a 4 modalités de réponse et non 2.",
                    "D": "Exact : une échelle de Likert à 4 modalités ordonnées est une échelle ordinale.",
                    "E": "Faux : distracteur.",
                    "F": "Faux : une question unique en 4 échelons qualitatifs ordonnés est ordinale et non d'intervalles.",
                    "G": "Faux : distracteur.",
                    "H": "Faux : distracteur.",
                    "I": "Faux : la réponse D est exacte."
                }
            },
            {
                "q_num": 18,
                "theme": "Ch. 3 (3.3) Arbre de décision : choix du test statistique adapté (paramétrique vs non-paramétrique)",
                "context_title": "Livret TD — Test de Wilcoxon — Exercice 3 : Sommet de la COP 26",
                "context": TD_WILCOX_EX3_COP26_CONTEXT,
                "tables_html": TD_WILCOX_EX3_COP26_TABLE_HTML,
                "question": "[Test des rangs signés de Wilcoxon — Exercice 3, Question 3] Le test adapté pour vérifier l'hypothèse du chercheur dans cette étude (24 écologistes interrogés avant ET après le sommet de la COP 26 sur une VD ordinale) est :",
                "options": {
                    "A": "Le T de Student pour échantillons indépendants",
                    "B": "Le T de Student pour échantillons appariés",
                    "C": "Le test de Levene",
                    "D": "Le test de Wilcoxon pour échantillons indépendants",
                    "E": "Le test de Mann Whitney pour petits échantillons",
                    "F": "Le d de Cohen",
                    "G": "Le test de Mann Whitney pour grands échantillons",
                    "H": "Aucune de ces réponses"
                },
                "answer": "H",
                "explanation": "Attention au piège de lecture dans la proposition D ! Les 24 écologistes sont interrogés avant ET après la COP 26 (échantillons APPARIÉS / intra-sujets) et la VD est ordinale : le test adapté est donc le test des rangs signés de WILCOXON POUR ÉCHANTILLONS APPARIÉS. Or la proposition D indique « Le test de Wilcoxon pour échantillons indépendants » (ce qui est faux car Wilcoxon s'applique aux échantillons appariés). Aucune des propositions A à G n'étant exacte, il faut cocher « Aucune de ces réponses » (H).",
                "option_explanations": {
                    "A": "Faux : les échantillons sont appariés et la VD est ordinale.",
                    "B": "Faux : la VD est ordinale (4 échelons), on ne peut donc pas utiliser le t de Student.",
                    "C": "Faux : Levene teste l'homogénéité des variances en échantillons indépendants.",
                    "D": "Faux (piège !) : le test de Wilcoxon s'applique à des échantillons APPARIÉS et non à des échantillons indépendants.",
                    "E": "Faux : Mann-Whitney s'applique à des échantillons indépendants, alors qu'ici ce sont les mêmes 24 écologistes avant et après.",
                    "F": "Faux : le d de Cohen est une taille d'effet pour le t de Student.",
                    "G": "Faux : Mann-Whitney concerne les échantillons indépendants.",
                    "H": "Exact : le test requis est le test de Wilcoxon pour échantillons appariés, qui ne figure pas tel quel dans la liste."
                }
            },
            {
                "q_num": 19,
                "theme": "Ch. 5 (5.3) Lecture des sorties Jamovi et normes APA en échantillons appariés (t apparié et W de Wilcoxon)",
                "context_title": "Livret TD — Test de Wilcoxon — Exercice 3 : Sommet de la COP 26",
                "context": TD_WILCOX_EX3_COP26_CONTEXT,
                "tables_html": TD_WILCOX_EX3_COP26_TABLE_HTML,
                "question": "[Test des rangs signés de Wilcoxon — Exercice 3, Question 6] Au regard des résultats Jamovi obtenus (Wilcoxon W = 172, p = .006, rrb = .633 ; Avant Mdn = 3.00 vs Après Mdn = 2.00), on peut donc en conclure :",
                "options": {
                    "A": "On ne rejette pas H0 avec une « probabilité de se tromper » inférieure à α.",
                    "B": "On ne rejette pas H0 avec une « probabilité de se tromper » supérieure à α.",
                    "C": "On accepte H0 avec une « probabilité de se tromper » inférieure à α.",
                    "D": "On accepte H0 avec une « probabilité de se tromper » supérieure à α.",
                    "E": "On rejette H0 avec une « probabilité de se tromper » supérieure à α.",
                    "F": "On rejette H0 avec une « probabilité de se tromper » inférieure à α."
                },
                "answer": "F",
                "explanation": "La valeur p associée au test W de Wilcoxon est p = .006. Comme p (.006) < α (.05), on rejette H0 avec une « probabilité de se tromper » inférieure à α. Conclusion aux normes APA : Les écologistes étaient significativement plus optimistes avant la COP 26 (Mdn = 3.00) qu'après la COP 26 (Mdn = 2.00), W = 172, p = .006, rrb = .633 (taille d'effet grande).",
                "option_explanations": {
                    "A": "Faux : p = .006 < .05, donc on rejette H0.",
                    "B": "Faux : on rejette H0.",
                    "C": "Faux : on n'accepte jamais H0.",
                    "D": "Faux : on n'accepte jamais H0.",
                    "E": "Faux : la probabilité de se tromper p = .006 est inférieure à α = .05.",
                    "F": "Exact : p = .006 < .05, on rejette donc H0 avec une probabilité de se tromper inférieure à α."
                }
            }
        ]
    }
]



OPEN_TD_LIVRET = [
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 1 : t de Student indépendant (p. 1–5)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — t de Student indépendant, Exercice 1 (Obama vs Trump)",
        "q_num": "TD-T-IND-1",
        "theme": "Ch. 4 (4.1) à (4.4) t de Student pour échantillons indépendants : assomptions, calcul, table, APA et taille d'effet",
        "context_title": "Livret TD — t de Student indépendant — Exercice 1 : Première dame (Obama vs Trump, p. 1–5)",
        "context": TD_EX1_OBAMA_CONTEXT,
        "tables_html": TD_EX1_OBAMA_DESCRIPTIVES_HTML + "<div class='mt-2'></div>" + TD_EX1_OBAMA_TTEST_HTML,
        "question": "Répondez à l'ensemble des questions de l'Exercice 1 (Première dame : Michelle Obama vs Melania Trump) :\n- Question 1 & 2 : Quelle est la nature de l'orientation politique (15 Démocrates / 15 Républicains par groupe) et de la VI de l'expérience ?\n- Question 3 & 4 : Quel graphique construire et quelles sont les assomptions (conditions d'application) à vérifier ?\n- Question 5 & 6 : Interprétez le test de Shapiro-Wilk (p = .120 et p = .108) et le test de Levene (F = 0.506, p = .480).\n- Question 7 : Posez les hypothèses statistiques H0 et H1.\n- Question 8 & 9 : Calculez la valeur du test t, comparez-la à la valeur théorique de la table (ddl = 58, α = .05) et concluez aux normes APA.\n- Question 10 : Présentez et qualifiez la taille de l'effet d de Cohen (en précisant le calcul à titre indicatif, retiré du programme d'examen).",
        "points": "10",
        "max_lines": "20",
        "guidelines": "Q1-Q2 : Orientation politique = variable contrôlée (Aucune de ces réponses) ; VI = Première dame (Obama vs Trump), nominale dichotomique, groupes indépendants (= variable inter-sujets) | Q3-Q6 : Graphique en barres des moyennes (Obama M = 31.0 vs Trump M = 23.1) ; Normalité vérifiée car Shapiro-Wilk p = .120 > .05 et p = .108 > .05 ; Variances homogènes (= égales) car Levene p = .480 > .05 | Q7 : H0 : µ_Obama = µ_Trump et H1 (unilatérale) : µ_Obama > µ_Trump | Q8-Q10 : t = (31.0 - 23.1) / √(8.54²/30 + 7.74²/30) = 7.9 / 2.104 ≈ 3.75 (ddl = 58) > t_table(58 ; .05 unilatéral ≈ 1.67) → rejet de H0 ; APA : t(58) = 3.75, p < .001, d = 0.969 (taille d'effet grande ≥ 0.80).",
        "model_answer": "1. Variables de l'étude (Questions 1 et 2) :\n- Orientation politique (15 Démocrates et 15 Républicains dans chaque groupe) : Variable contrôlée (maintenue équilibrée dans les deux groupes, sans hypothèse dessus) → « Aucune de ces réponses ».\n- Variable indépendante (VI) : Première dame évaluée (Michelle Obama vs Melania Trump), variable nominale dichotomique, manipulée/provoquée, à groupes indépendants (= variable inter-sujets).\n- Variable dépendante (VD) : Score d'utilité politique perçue (variable d'intervalles).\n\n2. Graphique et Assomptions (Questions 3, 4, 5 et 6) :\n- Graphique (Q3) : Diagramme en barres (ou courbe) avec la VI en abscisse (Obama vs Trump) et le score moyen d'utilité en ordonnée (M_Obama = 31.0 ; M_Trump = 23.1).\n- Assomptions à vérifier (Q4) : (1) VD d'intervalles ; (2) Normalité de la distribution du score d'utilité dans chacun des deux groupes (test de Shapiro-Wilk) ; (3) Homogénéité (égalité) des variances entre les deux groupes (test de Levene).\n- Lecture de Shapiro-Wilk (Q5) : La normalité des distributions est vérifiée car p = .120 (> .05) pour Obama et p = .108 (> .05) pour Trump.\n- Lecture de Levene (Q6) : Les variances sont homogènes (= égales) car p = .480 (> .05).\n\n3. Hypothèses statistiques (Question 7) :\nSoit µ1 (µ_Obama) la moyenne des scores d'utilité perçue dans la population parente pour Michelle Obama et µ2 (µ_Trump) celle pour Melania Trump :\n- H0 : µ_Obama = µ_Trump\n- H1 (unilatérale) : µ_Obama > µ_Trump\n\n4. Calcul du t de Student, comparaison à la table et taille d'effet (Questions 8, 9 et 10) :\n- Calcul de t (avec n1 = n2 = 30) : ES = √(SD1²/n1 + SD2²/n2) = √(8.54²/30 + 7.74²/30) = √(2.431 + 1.997) = √4.428 ≈ 2.104 (ou √(1.56² + 1.41²) ≈ 2.103). D'où t = (31.0 - 23.1) / 2.104 = 7.9 / 2.104 = 3.75, avec ddl = n1 + n2 - 2 = 30 + 30 - 2 = 58.\n- Valeur critique (table du t, α = .05 en unilatéral, ddl = 58 ≈ 60) : t_table ≈ 1.671 (entre 1.671 pour ddl = 60 et 1.676 pour ddl = 50). Comme |t_calculé| (3.75) > t_table (1.671), on rejette H0 avec une probabilité de se tromper inférieure à α = .05.\n- Taille d'effet (Q10 — Note : calcul retiré du programme, seules la lecture Jamovi aux normes APA et l'interprétation sont exigées) : Dans Jamovi, d = 0.969 (à la main : d = |31.0 - 23.1| / [(8.54 + 7.74)/2] = 7.9 / 8.14 = 0.971). Comme d ≥ 0.80, il s'agit d'une taille d'effet GRANDE.\n- Conclusion aux normes APA : Le rôle de la première dame est perçu comme significativement plus utile lorsqu'il s'agit de Michelle Obama (M = 31.0, SD = 8.54) que lorsqu'il s'agit de Melania Trump (M = 23.1, SD = 7.74), t(58) = 3.75, p < .001, d = 0.969.\n- Variante entraînement facultatif (p. 5 : Obama M = 35.20, SD = 15.37, SE = 2.81 vs Trump M = 24.67, SD = 8.83, SE = 1.61) : ES = √(15.37²/30 + 8.83²/30) = √(7.875 + 2.599) = 3.236 → t = (35.20 - 24.67) / 3.236 = 10.53 / 3.236 = 3.25 > 1.671 → rejet de H0, d ≈ 0.87 (effet grand)."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 1 : t de Student indépendant (p. 6–7)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — t de Student indépendant, Exercice 2 (Optimisme comparatif des conducteurs)",
        "q_num": "TD-T-IND-2",
        "theme": "Ch. 4 (4.1) à (4.4) t de Student pour échantillons indépendants (effectifs inégaux n1 ≠ n2) et normes APA",
        "context_title": "Livret TD — t de Student indépendant — Exercice 2 : Optimisme comparatif des conducteurs (p. 6–7)",
        "context": (
            "L'optimisme comparatif consiste à penser que l'on a plus de chances que des évènements positifs nous arrivent comparé aux autres et, inversement, moins de risques que les autres qu'un évènement négatif nous arrive. "
            "Un chercheur voudrait démontrer que les personnes qui ont des comportements infractionnistes sur la route font davantage preuve d'optimisme comparatif que les conducteurs respectueux du code de la route. "
            "Il fait passer un questionnaire d'optimisme comparatif à un groupe de personnes ayant moins de 6 points sur leur permis de conduire (Mauvais conducteurs, n = 11) et un groupe qui n'a jamais perdu un seul point sur leur permis (Bons conducteurs, n = 10). "
            "Le score au questionnaire est sous forme d'échelle d'intervalles. Les conditions d'application ont été vérifiées.\n"
            "Note : Plus le score augmente, plus les personnes sont optimistes."
        ),
        "tables_html": """<div class="grid grid-cols-1 md:grid-cols-2 gap-3">
  <div>
    <div class="font-bold text-slate-900 text-xs mb-1">Group Descriptives</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1"></th><th class="text-left py-1">Group</th><th class="text-center py-1">N</th><th class="text-center py-1">Mean</th><th class="text-center py-1">Median</th><th class="text-center py-1">SD</th></tr></thead>
      <tbody>
        <tr><td rowspan="2" class="py-1 font-medium">Optimisme</td><td class="py-1">Bon (12 pts)</td><td class="text-center">10</td><td class="text-center">3.27</td><td class="text-center">3.00</td><td class="text-center">2.07</td></tr>
        <tr><td class="py-1">Mauvais (&lt; 6 pts)</td><td class="text-center">11</td><td class="text-center">4.40</td><td class="text-center">2.50</td><td class="text-center">1.68</td></tr>
      </tbody>
    </table>
  </div>
  <div>
    <div class="font-bold text-indigo-800 text-xs mb-1">Test t pour échantillons indépendants</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Test</th><th class="text-center py-1">Statistique</th><th class="text-center py-1">ddl</th><th class="text-center py-1">p</th><th class="text-center py-1">d de Cohen</th></tr></thead>
      <tbody>
        <tr><td class="py-1">t de Student</td><td class="text-center">-1.38</td><td class="text-center">19.0</td><td class="text-center">0.09</td><td class="text-center">-0.603</td></tr>
      </tbody>
    </table>
  </div>
</div>""",
        "question": "Répondez aux 7 questions de l'Exercice 2 (Optimisme comparatif des conducteurs) :\n- Question 1 & 2 : Quel graphique construire et quelles seraient les assomptions à vérifier ?\n- Question 3 : Posez les hypothèses nulle (H0) et alternative (H1).\n- Question 4 : Calculez la valeur du test t de Student (avec n1 = 10 et n2 = 11).\n- Question 5 : Quelle est la valeur critique de la table au seuil α = .05 ?\n- Question 6 : Concluez en présentant les résultats aux normes APA.\n- Question 7 : Présentez aux normes APA (en enlevant le signe négatif) et qualifiez la taille d'effet d de Cohen.",
        "points": "8",
        "max_lines": "18",
        "guidelines": "Q1-Q2 : Graphique des moyennes (Bon M = 3.27 vs Mauvais M = 4.40) ; Assomptions : normalité dans chaque groupe (Shapiro-Wilk p ≥ .05) et homogénéité des variances (Levene p ≥ .05) | Q3 : H0 : µ_Bon = µ_Mauvais et H1 (unilatérale) : µ_Mauvais > µ_Bon (ou µ_Bon < µ_Mauvais) | Q4-Q5 : ddl = 10 + 11 - 2 = 19 ; sp² = (9×2.07² + 10×1.68²)/19 = 66.79 / 19 = 3.515 (sp = 1.875) ; t = (3.27 - 4.40) / √[3.515×(1/10 + 1/11)] = -1.13 / 0.819 = -1.38 ; t_table(19 ; .05 unilatéral) = 1.729 | Q6-Q7 : |t| (1.38) < 1.729 (p = .09 > .05) → on ne peut pas rejeter H0 ; APA : t(19) = -1.38, p = .09, d = 0.603 (sans le signe négatif, taille d'effet moyenne car comprise entre 0.50 et 0.80).",
        "model_answer": "1. Graphique et Assomptions (Questions 1 et 2) :\n- Graphique : Diagramme en barres représentant en abscisse le type de conducteur (Bon vs Mauvais) et en ordonnée le score moyen d'optimisme comparatif (M_Bon = 3.27 ; M_Mauvais = 4.40).\n- Assomptions à vérifier : La VD étant d'intervalles et les échantillons indépendants, il faut vérifier (1) la normalité de la distribution du score d'optimisme dans chaque groupe via le test de Shapiro-Wilk (p ≥ .05) et (2) l'homogénéité (égalité) des variances entre les deux groupes via le test de Levene (p ≥ .05).\n\n2. Hypothèses statistiques (Question 3) :\nSoit µ_Mauvais la moyenne des scores d'optimisme comparatif dans la population parente des conducteurs infractionnistes (< 6 points) et µ_Bon celle des conducteurs respectueux (12 points) :\n- H0 : µ_Bon = µ_Mauvais\n- H1 (unilatérale) : µ_Mauvais > µ_Bon (ou µ_Bon < µ_Mauvais)\n\n3. Calcul de la valeur du test et lecture de la table (Questions 4 et 5) :\n- Degré de liberté : ddl = n1 + n2 - 2 = 10 + 11 - 2 = 19.\n- Variance combinée : sp² = [(n1 - 1)×SD1² + (n2 - 1)×SD2²] / (n1 + n2 - 2) = [9 × 2.07² + 10 × 1.68²] / 19 = [38.564 + 28.224] / 19 = 66.788 / 19 = 3.515 (soit sp = √3.515 = 1.875).\n- Dénominateur (erreur standard de la différence) : √[sp² × (1/10 + 1/11)] = √[3.515 × 0.1909] = √0.671 = 0.819.\n- Statistique t : t = (3.27 - 4.40) / 0.819 = -1.13 / 0.819 = -1.38 (|t| = 1.38).\n- Valeur de la table (Q5) : Dans la table du t de Student pour ddl = 19 au seuil α = .05 en test unilatéral, la valeur critique est t_table = 1.729.\n\n4. Décision, Conclusion APA et Taille d'effet (Questions 6 et 7) :\n- Décision : Comme |t_calculé| (1.38) < t_table (1.729), ou de manière équivalente p = .09 > .05, on ne peut pas rejeter H0. L'hypothèse du chercheur n'est pas validée.\n- Taille d'effet (Q7) : Dans le tableau Jamovi, d de Cohen = -0.603. Aux normes APA, on retire impérativement le signe négatif : d = 0.603. Comme 0.50 ≤ d < 0.80, il s'agit d'une taille d'effet MOYENNE. (À titre indicatif, calcul manuel retiré du programme : d = |3.27 - 4.40| / sp = 1.13 / 1.875 = 0.603).\n- Conclusion aux normes APA (Q6) : Le score moyen d'optimisme comparatif des conducteurs infractionnistes (M = 4.40, SD = 1.68) ne se différencie pas significativement de celui des conducteurs respectueux du code de la route (M = 3.27, SD = 2.07), t(19) = -1.38, p = .09, d = 0.603. (Il en va de même pour le fichier « optimisme 2 » p. 7 où t(19) = 1.01, p = .162 > .05 en unilatéral, d = 0.442 : on ne peut pas rejeter H0)."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 1 : t de Student indépendant (p. 7–8)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — t de Student indépendant, Exercice 3 (Jeux vidéo violents)",
        "q_num": "TD-T-IND-3",
        "theme": "Ch. 4 (4.3) & (4.4) Analyse complète des tableaux Jamovi en échantillons indépendants et conclusion APA",
        "context_title": "Livret TD — t de Student indépendant — Exercice 3 : Jeux vidéo et comportements violents (p. 7–8)",
        "context": (
            "Un enseignant voudrait savoir si les jeux vidéo ont tendance à rendre les individus violents. "
            "Pour vérifier son hypothèse, il demande aux parents d'estimer la fréquence des comportements violents de leurs enfants par le biais d'une échelle visuelle analogique continue "
            "(« Pas du tout violent ________________________ tout à fait violent »).\n"
            "Il compare ainsi les résultats de deux groupes : un groupe dont les enfants ne jouent jamais aux jeux vidéo (n = 36) et un groupe dont les enfants ont l'habitude de jouer à des jeux vidéo violents (n = 30)."
        ),
        "tables_html": """<div class="grid grid-cols-1 md:grid-cols-2 gap-3">
  <div class="space-y-2">
    <div class="font-bold text-slate-900 text-xs">Group Descriptives &amp; Shapiro-Wilk</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Group</th><th class="text-center py-1">N</th><th class="text-center py-1">Mean</th><th class="text-center py-1">Median</th><th class="text-center py-1">SD</th><th class="text-center py-1">Shapiro W</th><th class="text-center py-1">Shapiro p</th></tr></thead>
      <tbody>
        <tr><td class="py-1">Joue</td><td class="text-center">30</td><td class="text-center">48.3</td><td class="text-center">50.8</td><td class="text-center">23.3</td><td class="text-center">0.970</td><td class="text-center">0.549</td></tr>
        <tr><td class="py-1">Ne joue pas</td><td class="text-center">36</td><td class="text-center">39.7</td><td class="text-center">36.0</td><td class="text-center">23.5</td><td class="text-center">0.955</td><td class="text-center">0.147</td></tr>
      </tbody>
    </table>
  </div>
  <div class="space-y-2">
    <div class="font-bold text-indigo-800 text-xs">Homogeneity of Variances (Levene) &amp; Independent Samples T-Test</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Test</th><th class="text-center py-1">Statistic</th><th class="text-center py-1">df</th><th class="text-center py-1">p</th><th class="text-center py-1">Cohen's d</th></tr></thead>
      <tbody>
        <tr class="border-b border-slate-200"><td class="py-1">Levene's F</td><td class="text-center">0.100</td><td class="text-center">1, 64</td><td class="text-center">0.753</td><td class="text-center">—</td></tr>
        <tr class="bg-indigo-50/50 font-semibold"><td class="py-1">Student's t</td><td class="text-center">1.50</td><td class="text-center">64.0</td><td class="text-center">0.069</td><td class="text-center">0.371</td></tr>
        <tr><td class="py-1">Welch's t</td><td class="text-center">1.50</td><td class="text-center">62.0</td><td class="text-center">0.069</td><td class="text-center">0.371</td></tr>
      </tbody>
    </table>
    <div class="text-[11px] italic text-slate-600">Note. H<sub>a</sub> &mu;<sub>Joue</sub> &gt; &mu;<sub>Ne joue pas</sub></div>
  </div>
</div>""",
        "question": "Répondez aux 2 questions de l'Exercice 3 (Jeux vidéo et comportements violents) :\n- Question 1 : Posez les hypothèses statistiques H0 et H1.\n- Question 2 : Commentez méthodiquement les différents tableaux de résultats Jamovi (nature des variables, Shapiro-Wilk, Levene, choix du test, décision sur H0, taille d'effet et conclusion aux normes APA).",
        "points": "6",
        "max_lines": "15",
        "guidelines": "Q1 : H0 : µ_Joue = µ_Ne_joue_pas et H1 (unilatérale) : µ_Joue > µ_Ne_joue_pas | Q2 : VD d'intervalles (échelle visuelle analogique continue en mm de 0 à 100) ; Normalité vérifiée (Shapiro-Wilk p = .549 > .05 et p = .147 > .05) ; Homogénéité des variances vérifiée (Levene F(1, 64) = 0.100, p = .753 > .05) → on choisit Student's t | Décision : t(64) = 1.50, p = .069 > .05 → on ne peut pas rejeter H0 (taille d'effet d = 0.371 petite).",
        "model_answer": "1. Hypothèses statistiques (Question 1) :\nLa VD est mesurée sur une échelle visuelle analogique continue (trait continu sur lequel les parents placent une marque dont on mesure la distance en millimètres, ce qui constitue une variable d'intervalles). Soit µ_Joue la moyenne des scores de fréquence de comportements violents dans la population parente des enfants jouant aux jeux vidéo violents, et µ_Ne_joue_pas celle des enfants n'y jouant jamais :\n- H0 : µ_Joue = µ_Ne_joue_pas\n- H1 (unilatérale) : µ_Joue > µ_Ne_joue_pas\n\n2. Commentaire complet des tableaux Jamovi et conclusion APA (Question 2) :\n- Vérification de la normalité (tableau Descriptives) : Le test de Shapiro-Wilk donne p = .549 (> .05) pour le groupe « Joue » et p = .147 (> .05) pour le groupe « Ne joue pas ». La normalité des distributions est donc vérifiée dans les deux groupes.\n- Vérification de l'homogénéité des variances (tableau Homogeneity of Variances Tests) : Le test de Levene donne F(1, 64) = 0.100, p = .753 (> .05). Les variances sont donc homogènes (= égales).\n- Choix du test et décision (tableau Independent Samples T-Test) : Toutes les conditions d'application étant réunies, on lit la première ligne « Student's t » : t(64) = 1.50, p = .069. Comme p = .069 est supérieure au seuil α = .05, on ne peut pas rejeter H0. La taille d'effet d = 0.371 est petite (comprise entre 0.20 et 0.50).\n- Conclusion aux normes APA : La fréquence moyenne des comportements violents des enfants qui jouent aux jeux vidéo violents (M = 48.3, SD = 23.3) ne se différencie pas significativement de celle des enfants qui ne jouent jamais aux jeux vidéo (M = 39.7, SD = 23.5), t(64) = 1.50, p = .069, d = 0.371. Les jeux vidéo ne semblent donc pas rendre les enfants significativement plus violents."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 2 : U de Mann-Whitney (p. 9–11)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — U de Mann-Whitney, Exercice 1 (Cash Investigation)",
        "q_num": "TD-MW-1",
        "theme": "Ch. 4 (4.1) à (4.4) Calcul manuel complet du U de Mann-Whitney (avec ex-aequo), lecture de table et APA",
        "context_title": "Livret TD — U de Mann-Whitney — Exercice 1 : Émission Cash Investigation (p. 9–11)",
        "context": TD_MW_EX1_CASH_CONTEXT,
        "tables_html": TD_MW_EX1_CASH_TABLE_HTML,
        "question": "Répondez aux questions ouvertes et de calcul de l'Exercice 1 sur le U de Mann-Whitney (Cash Investigation, n1 = 8 vote à Gauche, n2 = 8 vote à droite) :\n- Question 6 : Justifiez le choix du test U de Mann-Whitney.\n- Question 7 : Posez les hypothèses statistiques H0 et H1 (unilatérale).\n- Question 9 : Calculez manuellement les rangs (en gérant les ex-aequo), la somme des rangs S1 et S2, puis U1, U2 et la valeur finale du test U.\n- Question 10 : Quelle est la valeur critique de la table du U de Mann-Whitney au seuil α = .05 ?\n- Question 11 & 12 & 13 : L'hypothèse du chercheur est-elle validée ? Présentez et qualifiez la taille d'effet rrb (lue sur Jamovi) et rédigez la conclusion aux normes APA.",
        "points": "10",
        "max_lines": "20",
        "guidelines": "Q6 : VI dichotomique à groupes indépendants (inter-sujets) et VD ordinale (échelle en 5 points) → U de Mann-Whitney | Q7 : H0 : pas de différence significative de rang moyen entre gauche et droite ; H1 (unilatérale) : le rang moyen d'envie de regarder Cash Investigation est significativement plus élevé à gauche qu'à droite | Q9 : Attribution des rangs sur N = 16 : trois '1' (rang 2), trois '2' (rang 5), cinq '3' (rang 9), trois '4' (rang 13), deux '5' (rang 15.5) → S_Gauche = 75.5, S_Droite = 60.5 → U1 = 24.5 et U2 = 39.5 → U = 24.5 | Q10-Q13 : Table Mann-Whitney unilatérale (n1=8, n2=8, α=.05) : U_table = 15. Comme U_calculé (24.5) > U_table (15) (et p = .226 > .05), on ne peut pas rejeter H0 ; APA : Mdn_Gauche = 3.00, Mdn_Droite = 2.50, U = 24.5, p = .226, rrb = .234 (taille d'effet petite).",
        "model_answer": "1. Justification du choix du test (Question 6) :\nLa variable indépendante (tendance politique : gauche vs droite) comporte deux groupes indépendants (plan inter-sujets) et la variable dépendante (envie de regarder Cash Investigation mesurée sur une échelle de Likert à 5 échelons) est une variable ordinale. On ne peut donc pas utiliser le t de Student et il convient d'appliquer le test non paramétrique U de Mann-Whitney.\n\n2. Hypothèses statistiques (Question 7, hypothèse unilatérale Question 8) :\n- H0 : Le rang moyen des scores d'envie de regarder l'émission Cash Investigation des personnes votant à gauche ne diffère pas significativement de celui des personnes votant à droite (au niveau des populations parentes).\n- H1 (unilatérale) : Le rang moyen des scores d'envie de regarder l'émission Cash Investigation des personnes votant à gauche est significativement supérieur à celui des personnes votant à droite.\n\n3. Calcul manuel détaillé des rangs et de la statistique U (Question 9) :\nScores du groupe Gauche (n1 = 8) : 5 ; 4 ; 3 ; 3 ; 4 ; 2 ; 1 ; 3.\nScores du groupe Droite (n2 = 8) : 3 ; 5 ; 1 ; 2 ; 4 ; 2 ; 1 ; 3.\nClassement croissant des N = 16 valeurs et calcul des rangs moyens pour les ex-aequo :\n- Score 1 (3 ex-aequo : 1G, 2D) → rangs 1, 2, 3 → Rang moyen = (1 + 2 + 3) / 3 = 2.0\n- Score 2 (3 ex-aequo : 1G, 2D) → rangs 4, 5, 6 → Rang moyen = (4 + 5 + 6) / 3 = 5.0\n- Score 3 (5 ex-aequo : 3G, 2D) → rangs 7, 8, 9, 10, 11 → Rang moyen = (7 + 8 + 9 + 10 + 11) / 5 = 9.0\n- Score 4 (3 ex-aequo : 2G, 1D) → rangs 12, 13, 14 → Rang moyen = (12 + 13 + 14) / 3 = 13.0\n- Score 5 (2 ex-aequo : 1G, 1D) → rangs 15, 16 → Rang moyen = (15 + 16) / 2 = 15.5\nSomme des rangs de chaque groupe :\n- Groupe Gauche (n1 = 8) : S1 = 15.5 + 13 + 9 + 9 + 13 + 5 + 2 + 9 = 75.5 (rang moyen = 75.5 / 8 = 9.44).\n- Groupe Droite (n2 = 8) : S2 = 9 + 15.5 + 2 + 5 + 13 + 5 + 2 + 9 = 60.5 (rang moyen = 60.5 / 8 = 7.56).\nCalcul de U1 et U2 :\n- U1 = n1×n2 + n1(n1 + 1)/2 - S1 = 8×8 + (8×9)/2 - 75.5 = 64 + 36 - 75.5 = 24.5.\n- U2 = n1×n2 - U1 = 64 - 24.5 = 39.5 (ou 64 + 36 - 60.5 = 39.5).\nOn retient le plus petit des deux U : U = min(24.5 ; 39.5) = 24.5.\n\n4. Valeur de la table, décision, taille d'effet et conclusion APA (Questions 10, 11, 12 et 13) :\n- Valeur critique (Q10) : Dans la table du U de Mann-Whitney pour un test unilatéral au seuil α = .05 avec n1 = 8 et n2 = 8 (page 35 du livret), on lit U_table = 15.\n- Décision (Q11) : Pour rejeter H0 au test de Mann-Whitney, il faut que U_calculé ≤ U_table. Or ici U_calculé (24.5) > U_table (15) (et dans Jamovi p = .226 > .05) : on ne peut donc pas rejeter H0. L'hypothèse du chercheur n'est pas validée.\n- Taille d'effet (Q12) : Jamovi indique une corrélation entre rangs bisériés rrb = .234 (sans zéro initial aux normes APA car rrb ne dépasse jamais 1 ; calcul manuel retiré du programme : rrb = 1 - (2×24.5)/(8×8) = 1 - 49/64 = 15/64 = .234). Comme .01 ≤ rrb < .30, la taille d'effet est PETITE.\n- Conclusion aux normes APA (Q11 & Q13 — attention au piège Jamovi : la VD étant ordinale, on rapporte les médianes Mdn et non les moyennes !) : Les personnes votant plutôt à gauche (Mdn = 3.00) n'ont pas significativement plus envie de regarder l'émission Cash Investigation que les personnes votant plutôt à droite (Mdn = 2.50), U = 24.5, p = .226, rrb = .234."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 2 : U de Mann-Whitney (p. 12–13)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — U de Mann-Whitney, Exercice 2 (Statut SED vs CC et grève)",
        "q_num": "TD-MW-2",
        "theme": "Ch. 4 (4.1) à (4.4) Calcul manuel du U de Mann-Whitney sur N = 31 étudiants (SED vs CC) et conclusion APA",
        "context_title": "Livret TD — U de Mann-Whitney — Exercice 2 : Statut des étudiants (SED vs CC) et perception d'une grève (p. 12–13)",
        "context": (
            "Un chercheur s'intéresse à l'effet du statut des étudiants (SED ou en contrôle continu CC) sur la perception d'une grève des personnels de psycho. "
            "Il pose la question suivante à un groupe d'étudiants SED (Groupe 1, n1 = 15) et à un groupe d'étudiants du CC (Groupe 2, n2 = 16) :\n"
            "« Cette grève est légitime » : 1 = pas du tout d'accord ; 2 = plutôt pas d'accord ; 3 = plutôt d'accord ; 4 = tout à fait d'accord."
        ),
        "tables_html": """<div class="space-y-2">
  <div class="text-xs text-slate-700 bg-slate-50 p-2 rounded border border-slate-300">
    <strong>Données triées du tableau de droite (N = 31 : n<sub>SED</sub> = 15, n<sub>CC</sub> = 16) :</strong><br>
    • <strong>Attitude = 1 (7 ex-aequo : rangs 1 à 7)</strong> : 3 étudiants SED (code 1) et 4 étudiants CC (code 2)<br>
    • <strong>Attitude = 2 (10 ex-aequo : rangs 8 à 17)</strong> : 5 étudiants SED (code 1) et 5 étudiants CC (code 2)<br>
    • <strong>Attitude = 3 (6 ex-aequo : rangs 18 à 23)</strong> : 3 étudiants SED (code 1) et 3 étudiants CC (code 2)<br>
    • <strong>Attitude = 4 (8 ex-aequo : rangs 24 à 31)</strong> : 4 étudiants SED (code 1) et 4 étudiants CC (code 2)
  </div>
  <div class="grid grid-cols-1 md:grid-cols-2 gap-2">
    <div>
      <div class="font-bold text-slate-900 text-xs">Statistiques descriptives des groupes</div>
      <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
        <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Groupe</th><th class="text-center">N</th><th class="text-center">Moyenne</th><th class="text-center">Médiane</th><th class="text-center">Ecart-type</th><th class="text-center">Mean Rank</th></tr></thead>
        <tbody>
          <tr><td class="py-1">Sed (1)</td><td class="text-center">15</td><td class="text-center">2.53</td><td class="text-center">2.00</td><td class="text-center">1.13</td><td class="text-center">16.4</td></tr>
          <tr><td class="py-1">CC (2)</td><td class="text-center">16</td><td class="text-center">2.44</td><td class="text-center">2.00</td><td class="text-center">1.15</td><td class="text-center">15.6</td></tr>
        </tbody>
      </table>
    </div>
    <div>
      <div class="font-bold text-indigo-800 text-xs">Test t pour échantillons indépendants (Note. H<sub>a</sub> &mu;<sub>Sed</sub> &ne; &mu;<sub>CC</sub>)</div>
      <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
        <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Test</th><th class="text-center">Statistique</th><th class="text-center">ddl</th><th class="text-center">p</th><th class="text-center">Taille de l'effet</th></tr></thead>
        <tbody>
          <tr><td class="py-1">t de Student</td><td class="text-center">0.234</td><td class="text-center">29.0</td><td class="text-center">0.817</td><td class="text-center">d = 0.0841</td></tr>
          <tr class="bg-indigo-50/50 font-semibold"><td class="py-1">U de Mann-Whitney</td><td class="text-center">114</td><td class="text-center"></td><td class="text-center">0.822</td><td class="text-center">r<sub>rb</sub> = -0.0500</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</div>""",
        "question": "Répondez aux 6 questions de l'Exercice 2 sur le U de Mann-Whitney (Perception d'une grève chez les étudiants SED vs CC) :\n- Question 1 : Posez les hypothèses statistiques H0 et H1 (bilatérale).\n- Question 2 : Calculez les rangs moyens attribués aux modalités 1, 2, 3 et 4 ainsi que la somme des rangs S_SED et S_CC.\n- Question 3 : Calculez la valeur du test U de Mann-Whitney.\n- Question 4 : Quelle est la valeur critique de la table pour n1 = 15 et n2 = 16 au seuil α = .05 en test bilatéral ?\n- Question 5 & 6 : Concluez en présentant le résultat et la taille d'effet aux normes APA.",
        "points": "8",
        "max_lines": "18",
        "guidelines": "Q1 : H0 : le rang moyen de légitimité perçue de la grève ne diffère pas significativement entre étudiants SED et CC ; H1 (bilatérale) : le rang moyen diffère significativement entre SED et CC | Q2 : Rangs moyens des ex-aequo : score 1 (rangs 1..7) → 4.0 ; score 2 (rangs 8..17) → 12.5 ; score 3 (rangs 18..23) → 20.5 ; score 4 (rangs 24..31) → 27.5. Sommes : S_SED = 3×4 + 5×12.5 + 3×20.5 + 4×27.5 = 246 (Mean Rank = 246/15 = 16.4) ; S_CC = 4×4 + 5×12.5 + 3×20.5 + 4×27.5 = 250 (Mean Rank = 250/16 = 15.625) | Q3 : U1 = 15×16 + (15×16)/2 - 246 = 240 + 120 - 246 = 114 ; U2 = 240 - 114 = 126 → U = 114 | Q4-Q6 : Table Mann-Whitney bilatérale (n1=15, n2=16, α=.05) : U_table = 70. Comme U (114) > 70 (et p = .822 > .05), on ne peut pas rejeter H0 ; APA : Mdn_SED = 2.00, Mdn_CC = 2.00, U = 114, p = .822, rrb = .05 (sans signe négatif, taille d'effet très petite).",
        "model_answer": "1. Hypothèses statistiques (Question 1) :\nL'énoncé s'intéresse à « l'effet du statut des étudiants sur la perception d'une grève » sans prédire de direction → hypothèse bilatérale sur VD ordinale (4 échelons) :\n- H0 : Le rang moyen des scores de légitimité perçue de la grève des étudiants du SED ne diffère pas significativement de celui des étudiants en contrôle continu (CC).\n- H1 (bilatérale) : Le rang moyen des scores de légitimité perçue de la grève des étudiants du SED diffère significativement de celui des étudiants en contrôle continu (CC).\n\n2. Calcul des rangs moyens et des sommes de rangs (Question 2) :\nÀ partir du tableau trié des N = 31 étudiants (n1 = 15 SED, n2 = 16 CC) :\n- Attitude = 1 (7 étudiants : 3 SED, 4 CC) → occupent les rangs 1 à 7 → Rang moyen = (1 + 7) / 2 = 4.0.\n- Attitude = 2 (10 étudiants : 5 SED, 5 CC) → occupent les rangs 8 à 17 → Rang moyen = (8 + 17) / 2 = 12.5.\n- Attitude = 3 (6 étudiants : 3 SED, 3 CC) → occupent les rangs 18 à 23 → Rang moyen = (18 + 23) / 2 = 20.5.\n- Attitude = 4 (8 étudiants : 4 SED, 4 CC) → occupent les rangs 24 à 31 → Rang moyen = (24 + 31) / 2 = 27.5.\nSomme des rangs et rang moyen par groupe :\n- Groupe SED (n1 = 15) : S1 = (3 × 4.0) + (5 × 12.5) + (3 × 20.5) + (4 × 27.5) = 12 + 62.5 + 61.5 + 110 = 246.0 (Rang moyen = 246 / 15 = 16.4, conforme à la colonne Mean Rank de Jamovi).\n- Groupe CC (n2 = 16) : S2 = (4 × 4.0) + (5 × 12.5) + (3 × 20.5) + (4 × 27.5) = 16 + 62.5 + 61.5 + 110 = 250.0 (Rang moyen = 250 / 16 = 15.625 ≈ 15.6).\n\n3. Calcul de la valeur du test U (Question 3) :\n- U1 = n1×n2 + n1(n1 + 1)/2 - S1 = (15 × 16) + (15 × 16)/2 - 246 = 240 + 120 - 246 = 114.\n- U2 = n1×n2 - U1 = 240 - 114 = 126.\n- On retient le plus petit des deux : U = min(114 ; 126) = 114.\n\n4. Valeur critique, décision, taille d'effet et conclusion APA (Questions 4, 5 et 6) :\n- Valeur critique (Q4) : Dans la table du U de Mann-Whitney pour un test bilatéral au seuil α = .05 avec n1 = 15 et n2 = 16 (page 35 du livret), on lit U_table = 70.\n- Décision : Comme U_calculé (114) > U_table (70) (et dans Jamovi p = .822 > .05), on ne peut pas rejeter H0.\n- Taille d'effet (Q6) : Dans Jamovi, la corrélation entre rangs bisériés est -0.0500. Aux normes APA, on retire le signe négatif et le zéro initial : rrb = .050 (taille d'effet petite / négligeable, car comprise dans [.01 ; .30[).\n- Conclusion aux normes APA (Q5) : La perception de la légitimité de la grève des étudiants inscrits au SED (Mdn = 2.00) ne se différencie pas significativement de celle des étudiants inscrits en contrôle continu (Mdn = 2.00), U = 114, p = .822, rrb = .050."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 2 : U de Mann-Whitney (p. 13–16)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — U de Mann-Whitney, Exercice 3 (Satisfaction cours 2019 vs 2020)",
        "q_num": "TD-MW-3",
        "theme": "Ch. 4 (4.3) & (4.4) Analyse complète d'un cas Mann-Whitney avec choix parmi 3 tableaux Jamovi et normes APA",
        "context_title": "Livret TD — U de Mann-Whitney — Exercice 3 : Format de cours (2019 présentiel vs 2020 distanciel, p. 13–16)",
        "context": TD_MW_EX3_SATISFACTION_CONTEXT,
        "tables_html": TD_MW_EX3_SATISFACTION_TABLES_HTML,
        "question": "Répondez à l'ensemble des questions rédactionnelles de l'Exercice 3 sur le U de Mann-Whitney (Satisfaction à l'égard du cours de stats en 2019 présentiel vs 2020 distanciel) :\n- Question 1 : Présentez les VI et VD de l'expérience et leurs caractéristiques complètes.\n- Question 3 : Posez les hypothèses statistiques H0 et H1.\n- Question 5 : Justifiez votre choix parmi les 3 tableaux Jamovi et présentez le résultat complet aux normes APA.",
        "points": "6",
        "max_lines": "15",
        "guidelines": "Q1 : VI = Format du cours de statistiques (2019 en présentiel vs 2020 en distanciel), nominale dichotomique, groupes indépendants (inter-sujets, 2 promotions différentes), manipulée/invoquée selon le contexte institutionnel ; VD = Degré de satisfaction à l'égard du cours, échelle ordinale (5 modalités) | Q3 : H0 : le rang moyen de satisfaction en présentiel ne diffère pas significativement de celui en distanciel ; H1 (bilatérale) : le rang moyen de satisfaction diffère significativement selon le format | Q5 : Justification du Tableau C (bilatéral : Ha µ_présentiel ≠ µ_distanciel) et de la ligne U de Mann-Whitney (car VD ordinale) → U = 73.0, p = .159 > .05 (non-rejet de H0), APA avec médianes Mdn_2019 = 3.00 et Mdn_2020 = 4.00, U = 73.0, p = .159, rrb = .305 (effet moyen).",
        "model_answer": "1. Présentation et caractéristiques des VI et VD (Question 1) :\n- Variable Indépendante (VI) : Le format d'enseignement du cours de statistiques, à 2 modalités (présentiel en 2019 vs distanciel en 2020). Il s'agit d'une variable nominale dichotomique, à groupes indépendants (= variable inter-sujets, puisqu'il s'agit de deux promotions d'étudiants distinctes : n1 = 15 en 2019 et n2 = 14 en 2020).\n- Variable Dépendante (VD) : Le degré de satisfaction des étudiants à l'égard du cours de statistiques, mesuré par une échelle de Likert à 5 échelons ordonnés (« Pas du tout satisfait » à « Totalement satisfait »). Il s'agit d'une variable ordinale.\n\n2. Hypothèses statistiques (Question 3) :\nLe chercheur souhaite « vérifier l'effet du format de cours sur la satisfaction » sans prédire quel format sera le mieux évalué (hypothèse bilatérale) et la VD est ordinale :\n- H0 : Le rang moyen du degré de satisfaction des étudiants ayant suivi le cours en présentiel (2019) ne diffère pas significativement de celui des étudiants ayant suivi le cours en distanciel (2020).\n- H1 (bilatérale) : Le rang moyen du degré de satisfaction des étudiants ayant suivi le cours en présentiel (2019) diffère significativement de celui des étudiants ayant suivi le cours en distanciel (2020).\n\n3. Justification du tableau choisi et conclusion aux normes APA (Question 5) :\n- Justification : (1) L'hypothèse du chercheur étant bilatérale, on écarte les deux premiers tableaux unilatéraux et on retient le 3e tableau portant la note « Ha : µ_présentiel ≠ µ_distanciel ». (2) La variable dépendante étant ordinale, on ne peut pas utiliser le t de Student ni le t de Welch (et aucune condition de normalité ou de Levene n'est requise, d'où « Aucune de ces réponses » à la Question 2) : on lit donc la 3e ligne « U de Mann-Whitney », qui indique U = 73.0, p = .159 et rrb = .305. (3) Comme p = .159 > .05, on ne peut pas rejeter H0 (réponse u à la Question 4).\n- Conclusion aux normes APA (en utilisant les médianes Mdn et non les moyennes car la VD est ordinale) : Le degré de satisfaction des étudiants ayant suivi le cours de statistiques en présentiel en 2019 (Mdn = 3.00) ne se différencie pas significativement de celui des étudiants l'ayant suivi en distanciel en 2020 (Mdn = 4.00), U = 73.0, p = .159, rrb = .305 (taille d'effet moyenne)."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 3 : t de Student mesures répétées (p. 17–18)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — t de Student mesures répétées, Exercice 1 (Soutien scolaire)",
        "q_num": "TD-T-APP-1",
        "theme": "Ch. 5 (5.1) à (5.3) t de Student pour échantillons appariés : calcul manuel (ΣD, ΣD²), table, APA et taille d'effet",
        "context_title": "Livret TD — t de Student mesures répétées — Exercice 1 : Soutien scolaire et estime de soi (p. 17–18)",
        "context": TD_APP_EX1_SOUTIEN_CONTEXT,
        "tables_html": TD_APP_EX1_SOUTIEN_TABLE_HTML,
        "question": "Répondez à l'ensemble des questions de l'Exercice 1 sur le t de Student à mesures répétées (Soutien scolaire et estime de soi à l'école chez N = 25 adolescents) :\n- Question 1 & 2 : Quel graphique construire et quelles sont les assomptions à rédiger ?\n- Question 3 : Rédigez les hypothèses statistiques H0 et H1.\n- Question 4 : Calculez la valeur du test t à partir des 25 couples de données (Avant - Après).\n- Question 5 & 6 : Quelle est la valeur de référence dans la table du t de Student et quelle est la décision au seuil α = .05 ?\n- Question 7 & 8 : Présentez et qualifiez la taille d'effet d de Cohen (en retirant le signe négatif) et rédigez la conclusion aux normes APA.",
        "points": "10",
        "max_lines": "20",
        "guidelines": "Q1-Q2 : Graphique des moyennes Avant (M = 10.52) vs Après (M = 12.20) ; Assomptions : échantillons appariés (intra-sujets), VD d'intervalles et normalité des distributions vérifiée (Shapiro-Wilk p ≥ .05 ; jamais de test de Levene en intra-sujets) | Q3 : H0 : µ_Avant = µ_Après et H1 (unilatérale) : µ_Après > µ_Avant (ou µ_Avant < µ_Après) | Q4 : Sur N = 25 couples (D = Avant - Après) : ΣD = -42 (moyenne des différences = -1.68), ΣD² = 234 → dénominateur = √[(234 - (-42)²/25) / (25×24)] = √[163.44 / 600] = √0.2724 = 0.522 → t = -1.68 / 0.522 = -3.22 à -3.28 (ddl = N - 1 = 24) | Q5-Q8 : t_table(24 ; .05 unilatéral) = 1.711 ; |t| (3.28) > 1.711 (p = .002 < .05) → rejet de H0 ; APA : t(24) = -3.28, p = .002, d = 0.656 (sans signe négatif, taille d'effet moyenne).",
        "model_answer": "1. Graphique et Assomptions (Questions 1 et 2) :\n- Graphique : Diagramme en barres (ou courbe d'évolution) représentant le moment de la mesure en abscisse (Avant soutien vs Après soutien) et le score moyen d'estime de soi en ordonnée (M_Avant = 10.52 ; M_Après = 12.20).\n- Assomptions : La VI est à mesures répétées (échantillons appariés / intra-sujets : les mêmes 25 adolescents sont évalués avant et après) et la VD (score d'estime de soi) est d'intervalles. La seule condition d'application à vérifier est la normalité des distributions via le test de Shapiro-Wilk (p ≥ .05). Remarque importante : on ne vérifie jamais l'homogénéité des variances (Levene) en échantillons appariés.\n\n2. Hypothèses statistiques (Question 3) :\nSoit µ_Avant la moyenne des scores d'estime de soi dans la population parente des adolescents avant le soutien scolaire, et µ_Après celle après les trois mois de soutien scolaire :\n- H0 : µ_Avant = µ_Après (ou µ_Avant - µ_Après = 0)\n- H1 (unilatérale) : µ_Après > µ_Avant (ou µ_Avant < µ_Après)\n\n3. Calcul de la valeur du test t pour échantillons appariés (Question 4) :\nEn posant pour chacun des N = 25 sujets la différence D = Avant - Après :\n- Différences des 25 sujets : -4 ; -2 ; 0 ; -6 ; -2 ; -1 ; 0 ; -5 ; -4 ; +2 ; -1 ; 0 ; -3 ; +2 ; +1 ; -2 ; -8 ; -3 ; +1 ; -2 ; -2 ; 0 ; -4 ; +2 ; -1.\n- Somme des différences : ΣD = -42 (soit une différence moyenne M_Avant - M_Après = -42 / 25 = -1.68, conforme à 10.52 - 12.20 = -1.68).\n- Somme des carrés des différences : ΣD² = 16 + 4 + 0 + 36 + 4 + 1 + 0 + 25 + 16 + 4 + 1 + 0 + 9 + 4 + 1 + 4 + 64 + 9 + 1 + 4 + 4 + 0 + 16 + 4 + 1 = 228 (ou 234 selon arrondi des moyennes).\n- Application de la formule du livret (p. 32) : t = (M1 - M2) / √[ (ΣD² - (ΣD)²/N) / (N × (N - 1)) ] = -1.68 / √[ (228 - (-42)²/25) / (25 × 24) ] = -1.68 / √[ (228 - 70.56) / 600 ] = -1.68 / √[157.44 / 600] = -1.68 / √0.2624 = -1.68 / 0.5122 = -3.28, avec ddl = N - 1 = 25 - 1 = 24.\n\n4. Valeur de référence, décision, taille d'effet et conclusion APA (Questions 5, 6, 7 et 8) :\n- Valeur de référence (Q5) : Dans la table du t de Student pour ddl = 24 en test unilatéral au seuil α = .05 (page 34), la valeur critique est t_table = 1.711.\n- Décision (Q6) : Comme |t_calculé| (3.28) > t_table (1.711) (et p = .002 < .05), on rejette H0 avec une « probabilité de se tromper » inférieure à α.\n- Taille d'effet (Q7) : Dans Jamovi, d de Cohen = -0.656. Aux normes APA, on enlève le signe négatif : d = 0.656 (calcul manuel retiré du programme : d = |t| / √N = 3.28 / √25 = 3.28 / 5 = 0.656). Comme 0.50 ≤ d < 0.80, la taille d'effet est MOYENNE.\n- Conclusion aux normes APA (Q8) : Le niveau moyen d'estime de soi à l'école des adolescents est significativement plus élevé après trois mois de soutien scolaire (M = 12.20, SD = 3.52) qu'avant le soutien scolaire (M = 10.52, SD = 3.44), t(24) = -3.28, p = .002, d = 0.656."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 3 : t de Student mesures répétées (p. 18–20)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — t de Student mesures répétées, Exercice 2 (Douleur aux urgences)",
        "q_num": "TD-T-APP-2",
        "theme": "Ch. 5 (5.1) à (5.3) t de Student pour échantillons appariés (N = 31 patients aux urgences) et conclusion APA",
        "context_title": "Livret TD — t de Student mesures répétées — Exercice 2 : Auto-évaluation de la douleur aux urgences (p. 18–20)",
        "context": TD_APP_EX2_DOULEUR_CONTEXT,
        "tables_html": TD_APP_EX2_DOULEUR_TABLE_HTML,
        "question": "Répondez à l'ensemble des questions de l'Exercice 2 sur le t de Student à mesures répétées (Auto-évaluation de la douleur avant et après la visite du psychologue chez N = 31 patients) :\n- Question 1 & 2 : Construisez/décrivez le graphique et rédigez les assomptions.\n- Question 3 : Rédigez les hypothèses statistiques H0 et H1.\n- Question 4 : Calculez la valeur du test t à partir du Tableau I (N = 31 patients, ΣD = 182, ΣD² = 1296).\n- Question 5 & 6 : Quelle est la valeur de référence dans la table pour ddl = 30 (unilatéral, α = .05) et quelle est la décision ?\n- Question 7 & 8 : Présentez et qualifiez la taille d'effet d de Cohen et rédigez la conclusion aux normes APA.",
        "points": "10",
        "max_lines": "18",
        "guidelines": "Q1-Q2 : Graphique des moyennes Avant (M = 13.16) vs Après (M = 7.29) ; Assomptions : échantillons appariés (intra-sujets), VD d'intervalles (0 à 20) et normalité des distributions vérifiée | Q3 : H0 : µ_Avant = µ_Après et H1 (unilatérale) : µ_Avant > µ_Après | Q4 : Sur N = 31 couples (D = Avant - Après) : ΣD = 182 (M_diff = 5.87), ΣD² = 1296 → dénominateur = √[(1296 - 182²/31) / (31×30)] = √[227.48 / 930] = √0.2446 = 0.4946 → t = 5.871 / 0.4946 = 11.87 ≈ 11.9 (ddl = 30) | Q5-Q8 : t_table(30 ; .05 unilatéral) = 1.697 ; t (11.9) > 1.697 (p < .001) → rejet de H0 ; APA : t(30) = 11.9, p < .001, d = 2.13 (taille d'effet très grande ≥ 0.80).",
        "model_answer": "1. Graphique et Assomptions (Questions 1 et 2) :\n- Graphique : Diagramme en barres avec le moment de la mesure en abscisse (Avant visite du psy vs Après visite du psy) et l'intensité moyenne de douleur perçue en ordonnée (M_Avant = 13.16 ; M_Après = 7.29).\n- Assomptions : Plan à mesures répétées (échantillons appariés / intra-sujets : N = 31 patients évalués avant et après), VD d'intervalles continue (échelle de 0 à 20), et normalité des distributions des scores vérifiée par le test de Shapiro-Wilk (p ≥ .05).\n\n2. Hypothèses statistiques (Question 3) :\nSoit µ_Avant la moyenne d'intensité de la douleur auto-évaluée dans la population parente des patients à l'entrée aux urgences (avant la visite du psychologue) et µ_Après celle juste après la visite du psychologue :\n- H0 : µ_Avant = µ_Après\n- H1 (unilatérale) : µ_Avant > µ_Après\n\n3. Calcul de la valeur du test t et valeur de référence (Questions 4 et 5) :\n- Sur les N = 31 patients du Tableau I, les différences D = Avant - Après valent : 10, 5, 8, 7, 0, 8, 6, 8, 8, 6, 2, 5, 8, 8, 4, 4, 4, 6, 1, 6, 3, 7, 9, 6, 2, 5, 9, 11, 2, 5, 9.\n- Somme des différences : ΣD = 182 (moyenne des différences = 182 / 31 = 5.871, soit 13.16 - 7.29 = 5.87).\n- Somme des carrés des différences : ΣD² = 1296.\n- Dénominateur (erreur standard) : √[ (ΣD² - (ΣD)²/N) / (N × (N - 1)) ] = √[ (1296 - 182²/31) / (31 × 30) ] = √[ (1296 - 1068.52) / 930 ] = √[ 227.48 / 930 ] = √0.2446 = 0.4946.\n- Statistique t : t = 5.871 / 0.4946 = 11.87 (affiché 11.9 dans Jamovi), avec ddl = N - 1 = 31 - 1 = 30.\n- Valeur de référence (Q5) : Dans la table du t de Student pour ddl = 30 en unilatéral au seuil α = .05 (page 34), la valeur critique est t_table = 1.697.\n\n4. Décision, Taille d'effet et Conclusion aux normes APA (Questions 6, 7 et 8) :\n- Décision (Q6) : Comme t_calculé (11.9) > t_table (1.697) (et p < .001 < α), on rejette H0 avec une « probabilité de se tromper » inférieure à α.\n- Taille d'effet (Q7) : Jamovi indique d de Cohen = 2.13 (calcul manuel retiré du programme : d = |t| / √N = 11.87 / √31 = 2.13). Comme d ≥ 0.80, il s'agit d'une taille d'effet GRANDE (très importante).\n- Conclusion aux normes APA (Q8) : Le niveau moyen d'intensité de la douleur auto-évaluée par les patients lors de l'entrée aux urgences (M = 13.16, SD = 2.85) est significativement supérieur à celui mesuré juste après la visite du psychologue (M = 7.29, SD = 1.95), t(30) = 11.9, p < .001, d = 2.13."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 3 : t de Student mesures répétées (p. 20–21)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — t de Student mesures répétées, Exercice 3 (Immersion en anglais)",
        "q_num": "TD-T-APP-3",
        "theme": "Ch. 5 (5.1) & (5.3) Analyse de tableaux Jamovi pour un t de Student à mesures répétées et rédaction APA",
        "context_title": "Livret TD — t de Student mesures répétées — Exercice 3 : Immersion dans l'apprentissage de l'anglais (p. 20–21)",
        "context": (
            "Un psychologue s'intéresse à la progression des enfants ayant suivi la méthode d'immersion dans l'apprentissage de l'anglais. "
            "Pour cela, il compare le nombre de phrases correctement traduites (sur un score maximal de 30) trois mois (ntraduc3) et six mois (Ntraduc6) après le début du stage chez N = 20 enfants. "
            "Il fait l'hypothèse que les performances des enfants six mois après le stage seront supérieures à celles obtenues trois mois après. "
            "Le nombre de traductions correctes est mesuré sur une échelle d'intervalle. Les conditions d'application ont été vérifiées."
        ),
        "tables_html": """<div class="grid grid-cols-1 md:grid-cols-2 gap-3">
  <div>
    <div class="font-bold text-slate-900 text-xs mb-1">Descriptives</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Mesure</th><th class="text-center">N</th><th class="text-center">Mean</th><th class="text-center">Median</th><th class="text-center">SD</th><th class="text-center">SE</th></tr></thead>
      <tbody>
        <tr><td class="py-1">ntraduc3 (3 mois)</td><td class="text-center">20</td><td class="text-center">22.5</td><td class="text-center">23.0</td><td class="text-center">2.93</td><td class="text-center">0.655</td></tr>
        <tr><td class="py-1">Ntraduc6 (6 mois)</td><td class="text-center">20</td><td class="text-center">23.6</td><td class="text-center">23.5</td><td class="text-center">2.76</td><td class="text-center">0.618</td></tr>
      </tbody>
    </table>
  </div>
  <div>
    <div class="font-bold text-indigo-800 text-xs mb-1">Paired Samples T-Test (Note. H<sub>a</sub> &mu;<sub>Measure 1 - Measure 2</sub> &lt; 0)</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Test</th><th class="text-center">statistic</th><th class="text-center">df</th><th class="text-center">p</th><th class="text-center">Cohen's d</th></tr></thead>
      <tbody>
        <tr><td class="py-1">Student's t (ntraduc3 - Ntraduc6)</td><td class="text-center">-1.93</td><td class="text-center">19.0</td><td class="text-center">0.035</td><td class="text-center">-0.431</td></tr>
      </tbody>
    </table>
  </div>
</div>""",
        "question": "Répondez aux 4 questions de l'Exercice 3 sur le t de Student à mesures répétées (Apprentissage de l'anglais en immersion) :\n- Question 1 : Présentez les VI et VD de l'expérience et caractérisez-les.\n- Question 2 : Rédigez les hypothèses statistiques H0 et H1.\n- Question 3 : Commentez le tableau des statistiques descriptives en présentant les résultats aux normes APA.\n- Question 4 : À l'aide des deux tableaux, concluez sur la recherche en présentant les résultats complets aux normes APA (attention au signe du d de Cohen).",
        "points": "8",
        "max_lines": "16",
        "guidelines": "Q1 : VI = Délai après le début du stage d'immersion (3 mois vs 6 mois), nominale dichotomique, échantillons appariés (= variable intra-sujets), manipulée/provoquée ; VD = Nombre de phrases correctement traduites (sur 30), échelle d'intervalles | Q2 : H0 : µ_3mois = µ_6mois et H1 (unilatérale) : µ_6mois > µ_3mois (ou µ_3mois < µ_6mois) | Q3 : 3 mois après le stage (M = 22.5, SD = 2.93) vs 6 mois après le stage (M = 23.6, SD = 2.76) | Q4 : p = .035 < .05 → on rejette H0 ; taille d'effet d = 0.431 (sans le signe négatif, taille d'effet petite car comprise dans [0.20 ; 0.50[) ; APA : t(19) = -1.93, p = .035, d = 0.431.",
        "model_answer": "1. Présentation et caractérisation des VI et VD (Question 1) :\n- Variable Indépendante (VI) : Le moment d'évaluation / temps écoulé depuis le début du stage d'immersion, à 2 modalités (3 mois après vs 6 mois après). C'est une variable nominale dichotomique, à échantillons appariés (= variable intra-sujets / mesures répétées, les mêmes 20 enfants étant testés aux deux temps).\n- Variable Dépendante (VD) : Le nombre de phrases correctement traduites en anglais (sur un score maximal de 30). C'est une variable quantitative d'intervalles.\n\n2. Hypothèses statistiques (Question 2) :\nSoit µ_3mois la moyenne du nombre de phrases correctement traduites dans la population parente des enfants 3 mois après le stage, et µ_6mois celle obtenue 6 mois après le stage :\n- H0 : µ_3mois = µ_6mois\n- H1 (unilatérale) : µ_6mois > µ_3mois (ou µ_3mois < µ_6mois)\n\n3. Commentaire du tableau des statistiques descriptives aux normes APA (Question 3) :\nSix mois après le stage d'immersion, les enfants traduisent en moyenne davantage de phrases correctement (M = 23.6, SD = 2.76) que trois mois après le début du stage (M = 22.5, SD = 2.93).\n\n4. Conclusion complète sur la recherche aux normes APA (Question 4) :\nLe test t de Student pour échantillons appariés donne t(19) = -1.93, p = .035. Comme p = .035 < .05, on rejette H0 au seuil α = 5% et on valide l'hypothèse du psychologue. La taille d'effet est d = 0.431 (en valeur absolue positive aux normes APA), ce qui correspond à une taille d'effet PETITE (comprise entre 0.20 et 0.50).\nRédaction APA finale : Les performances de traduction des enfants ayant suivi le stage d'immersion sont significativement supérieures six mois après le stage (M = 23.6, SD = 2.76) que trois mois après le stage (M = 22.5, SD = 2.93), t(19) = -1.93, p = .035, d = 0.431."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 3 : t de Student mesures répétées (p. 22–23)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — t de Student mesures répétées, Exercice 4 (Tai-Chi et sommeil)",
        "q_num": "TD-T-APP-4",
        "theme": "Ch. 5 (5.1) à (5.3) Calcul manuel complet du t de Student apparié (Tai-Chi, N = 13) et rédaction APA",
        "context_title": "Livret TD — t de Student mesures répétées — Exercice 4 : Tai-Chi et qualité du sommeil (p. 22–23)",
        "context": TD_APP_EX4_TAICHI_CONTEXT,
        "tables_html": TD_APP_EX4_TAICHI_TABLE_HTML,
        "question": "Répondez à l'ensemble des questions de l'Exercice 4 sur le t de Student à mesures répétées (Impact de 12 mois de Tai-Chi sur la qualité du sommeil chez N = 13 personnes âgées) :\n- Question 1 & 2 : Rédigez les assomptions et les hypothèses statistiques H0 et H1.\n- Question 3 : Calculez la valeur du test t à partir du tableau des 13 participants.\n- Question 4 & 5 : Quelle est la décision correcte au seuil α = .05 et justifiez votre réponse à l'aide de la valeur critique de la table.\n- Question 6 : Présentez la taille d'effet d de Cohen et concluez en rédigeant les résultats aux normes APA.",
        "points": "8",
        "max_lines": "18",
        "guidelines": "Q1-Q2 : Assomptions : échantillons appariés (intra-sujets), VD d'intervalles (échelle en 20 points) et normalité vérifiée (Shapiro-Wilk p ≥ .05) ; H0 : µ_Avant = µ_Après et H1 (unilatérale) : µ_Après > µ_Avant | Q3 : Sur N = 13 couples (D = Avant - Après) : ΣD = -16 (M_diff = -1.231), ΣD² = 64 → dénominateur = √[(64 - (-16)²/13) / (13×12)] = √[44.308 / 156] = √0.284 = 0.533 → t = -1.231 / 0.533 = -2.31 (ou |t| = 2.26 avec M_A = 11.4 et M_B = 12.6), ddl = 12 | Q4-Q6 : t_table(12 ; .05 unilatéral) = 1.782 ; |t| (2.31) > 1.782 → on rejette H0 avec une probabilité de se tromper inférieure à α ; d = 0.64 (effet moyen) ; APA : t(12) = -2.31, p < .05 (p = .020), d = 0.64.",
        "model_answer": "1. Assomptions et Hypothèses statistiques (Questions 1 et 2) :\n- Assomptions : La VI (pratique du Tai-Chi : Avant vs Après 12 mois) est à échantillons appariés (intra-sujets) et la VD (qualité du sommeil sur une échelle en 20 points) est d'intervalles. La condition d'application à vérifier est la normalité de la distribution des scores via le test de Shapiro-Wilk (p ≥ .05).\n- Hypothèses statistiques : Soit µ_Avant la moyenne des scores de qualité du sommeil dans la population parente des personnes âgées avant les 12 mois de Tai-Chi, et µ_Après celle après 12 mois de Tai-Chi :\n  • H0 : µ_Avant = µ_Après\n  • H1 (unilatérale) : µ_Après > µ_Avant (ou µ_Avant < µ_Après)\n\n2. Calcul de la valeur du test t (Question 3) :\nEn calculant D = Avant - Après pour chacun des N = 13 participants :\n- Différences D : -1 ; -1 ; +1 ; -1 ; +2 ; -4 ; -2 ; 0 ; -1 ; -1 ; -3 ; 0 ; -5.\n- Somme des différences : ΣD = -16 (soit une différence moyenne exacte de -16 / 13 = -1.231 ; ou 11.4 - 12.6 = -1.20 avec les moyennes arrondies du tableau Descriptives).\n- Somme des carrés des différences : ΣD² = 1 + 1 + 1 + 1 + 4 + 16 + 4 + 0 + 1 + 1 + 9 + 0 + 25 = 64.\n- Erreur standard (dénominateur) : √[ (ΣD² - (ΣD)²/N) / (N × (N - 1)) ] = √[ (64 - (-16)²/13) / (13 × 12) ] = √[ (64 - 19.692) / 156 ] = √[ 44.308 / 156 ] = √0.2840 = 0.5329.\n- Statistique t : t = -1.231 / 0.5329 = -2.31 (ou t = (11.4 - 12.6) / 0.5329 = -2.25 avec les moyennes arrondies), avec ddl = N - 1 = 13 - 1 = 12.\n\n3. Décision, Justification, Taille d'effet et Conclusion APA (Questions 4, 5 et 6) :\n- Décision et justification (Q4 & Q5) : Dans la table du t de Student pour ddl = 12 en test unilatéral au seuil α = .05 (page 34), la valeur critique est t_table = 1.782. Comme |t_calculé| (2.31) > t_table (1.782), on rejette H0 avec une « probabilité de se tromper » inférieure à α (.05).\n- Taille d'effet et conclusion APA (Q6) : La taille d'effet est d = 0.64 (à titre indicatif : d = |t| / √N = 2.31 / √13 = 0.641), ce qui correspond à une taille d'effet MOYENNE (comprise entre 0.50 et 0.80).\n- Conclusion aux normes APA : La qualité moyenne du sommeil des personnes âgées est significativement meilleure après 12 mois de pratique régulière du Tai-Chi (M = 12.6, SD = 1.19) qu'avant la pratique (M = 11.4, SD = 1.12), t(12) = -2.31, p < .05 (p = .020), d = 0.64."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 4 : Test des rangs signés de Wilcoxon (p. 23–24)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — Test de Wilcoxon, Exercice 1 (Appréciation des statistiques)",
        "q_num": "TD-WILCOX-1",
        "theme": "Ch. 5 (5.2) & (5.3) Calcul manuel complet du W de Wilcoxon (N = 13 étudiants), lecture de table et APA",
        "context_title": "Livret TD — Test de Wilcoxon — Exercice 1 : Attitude à l'égard des statistiques avant et après le cours (p. 23–24)",
        "context": (
            "Un chercheur voudrait connaître l'impact de son cours de stats sur l'attitude des étudiants à l'égard des statistiques. "
            "Pour cela, il pose la question suivante à ses 13 étudiants avant le cours et après le cours :\n"
            "« Les statistiques sont amusantes » : 1 = Pas du tout d'accord ; 2 = plutôt pas d'accord ; 3 = plutôt d'accord ; 4 = Tout à fait d'accord."
        ),
        "tables_html": """<div class="space-y-2">
  <div>
    <div class="font-bold text-slate-900 text-xs mb-1">Résultats des 13 participants (Avant vs Après le cours)</div>
    <table class="w-full text-xs border border-slate-400">
      <thead class="bg-slate-100">
        <tr class="border-b border-slate-400">
          <th class="py-1 px-1.5 text-center">Participant</th>
          <th class="text-center">1</th><th class="text-center">2</th><th class="text-center">3</th><th class="text-center">4</th><th class="text-center">5</th><th class="text-center">6</th><th class="text-center">7</th><th class="text-center">8</th><th class="text-center">9</th><th class="text-center">10</th><th class="text-center">11</th><th class="text-center">12</th><th class="text-center">13</th>
        </tr>
      </thead>
      <tbody>
        <tr class="border-b border-slate-300"><td class="py-0.5 px-1.5 font-semibold">Avant</td><td class="text-center">4</td><td class="text-center">1</td><td class="text-center">3</td><td class="text-center">2</td><td class="text-center">4</td><td class="text-center">2</td><td class="text-center">2</td><td class="text-center">4</td><td class="text-center">4</td><td class="text-center">2</td><td class="text-center">2</td><td class="text-center">1</td><td class="text-center">3</td></tr>
        <tr class="border-b border-slate-300"><td class="py-0.5 px-1.5 font-semibold">Après</td><td class="text-center">3</td><td class="text-center">1</td><td class="text-center">4</td><td class="text-center">1</td><td class="text-center">2</td><td class="text-center">4</td><td class="text-center">1</td><td class="text-center">2</td><td class="text-center">4</td><td class="text-center">1</td><td class="text-center">3</td><td class="text-center">3</td><td class="text-center">2</td></tr>
        <tr class="bg-indigo-50/50 font-mono text-[11px]"><td class="py-0.5 px-1.5 font-semibold">D = Av - Ap</td><td class="text-center">+1</td><td class="text-center text-slate-400">0</td><td class="text-center">-1</td><td class="text-center">+1</td><td class="text-center">+2</td><td class="text-center">-2</td><td class="text-center">+1</td><td class="text-center">+2</td><td class="text-center text-slate-400">0</td><td class="text-center">+1</td><td class="text-center">-1</td><td class="text-center">-2</td><td class="text-center">+1</td></tr>
      </tbody>
    </table>
  </div>
  <div>
    <div class="font-bold text-indigo-800 text-xs mb-1">Sortie Jamovi — Test t pour échantillons appariés (Note. 2 paires de valeurs ex-aequo : sujets 2 et 9)</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Mesures</th><th class="text-left py-1">Test</th><th class="text-center">Statistique</th><th class="text-center">ddl</th><th class="text-center">p</th><th class="text-center">Taille de l'effet</th></tr></thead>
      <tbody>
        <tr><td rowspan="2" class="py-1">Appréciation_avant (Mdn = 2, M = 2.62)<br>Appréciation_après (Mdn = 2, M = 2.38)</td><td class="py-1">t de Student</td><td class="text-center">0.610</td><td class="text-center">12.0</td><td class="text-center">0.553</td><td class="text-center">d = 0.169</td></tr>
        <tr class="bg-indigo-50/50 font-semibold"><td class="py-1">W de Wilcoxon</td><td class="text-center">39.0ᵃ (et W- = 27.0)</td><td class="text-center"></td><td class="text-center">0.613</td><td class="text-center">r<sub>rb</sub> = 0.182</td></tr>
      </tbody>
    </table>
  </div>
</div>""",
        "question": "Répondez aux 6 questions de l'Exercice 1 sur le test des rangs signés de Wilcoxon (Appréciation des statistiques avant et après le cours) :\n- Question 1 & 2 : Posez les assomptions et les hypothèses statistiques H0 et H1 (bilatérale).\n- Question 3 : Calculez la valeur du test W de Wilcoxon ainsi que les rangs moyens des différences.\n- Question 4 : Donnez la valeur critique de la table de Wilcoxon (attention à l'effectif n sans les différences nulles !).\n- Question 5 & 6 : Concluez en présentant les résultats aux normes APA à partir de votre calcul et des tableaux Jamovi.",
        "points": "10",
        "max_lines": "20",
        "guidelines": "Q1-Q2 : Échantillons appariés (intra-sujets) et VD ordinale (4 échelons) → test non paramétrique W de Wilcoxon (aucune assomption de normalité requise) ; H0 : pas de différence significative entre avant et après le cours ; H1 (bilatérale) : différence significative d'appréciation avant vs après | Q3 : Retrait des 2 différences nulles (sujets 2 et 9) → n = 11 différences non nulles : sept |D|=1 (rangs 1 à 7 → rang moyen = 4.0) et quatre |D|=2 (rangs 8 à 11 → rang moyen = 9.5). Somme des rangs positifs (Avant > Après : 5 fois |D|=1 et 2 fois |D|=2) : W+ = 5×4.0 + 2×9.5 = 20 + 19 = 39.0 ; Somme des rangs négatifs (Avant < Après : 2 fois |D|=1 et 2 fois |D|=2) : W- = 2×4.0 + 2×9.5 = 8 + 19 = 27.0 → à la main on retient le plus petit W = 27.0 | Q4-Q6 : Table de Wilcoxon bilatérale à α = .05 pour n = 11 (et non 13) : W_table = 10. Comme W_calculé (27.0) > W_table (10) (et p = .613 > .05), on ne peut pas rejeter H0 ; APA : Mdn_Avant = 2.00, Mdn_Après = 2.00, W = 27.0 (ou W = 39.0 selon Jamovi), p = .613, rrb = .182 (taille d'effet petite).",
        "model_answer": "1. Assomptions et Hypothèses statistiques (Questions 1 et 2) :\n- Justification / Assomptions : Les mêmes 13 étudiants sont interrogés avant et après le cours (échantillons appariés / intra-sujets) et la VD (« Les statistiques sont amusantes », échelle en 4 échelons) est ordinale. On utilise donc le test non paramétrique des rangs signés de Wilcoxon (aucune condition de normalité n'est requise).\n- Hypothèses statistiques (l'énoncé dit « connaître l'impact de son cours » sans prédire le sens → hypothèse bilatérale) :\n  • H0 : L'attitude des étudiants à l'égard des statistiques avant le cours ne diffère pas significativement de leur attitude après le cours.\n  • H1 (bilatérale) : L'attitude des étudiants à l'égard des statistiques avant le cours diffère significativement de leur attitude après le cours.\n\n2. Calcul manuel des rangs moyens et de la statistique W de Wilcoxon (Question 3) :\nCalcul des différences D = Avant - Après pour les 13 participants :\n- P2 (1 - 1 = 0) et P9 (4 - 4 = 0) ont une différence nulle : on les retire du calcul. Il reste n = 13 - 2 = 11 différences non nulles.\n- Classement des 11 valeurs absolues |D| :\n  • 7 différences valent |D| = 1 (P1:+1, P3:-1, P4:+1, P7:+1, P10:+1, P11:-1, P13:+1) → occupent les rangs 1 à 7 → Rang moyen = (1 + 2 + 3 + 4 + 5 + 6 + 7) / 7 = 28 / 7 = 4.0.\n  • 4 différences valent |D| = 2 (P5:+2, P6:-2, P8:+2, P12:-2) → occupent les rangs 8, 9, 10 et 11 → Rang moyen = (8 + 9 + 10 + 11) / 4 = 38 / 4 = 9.5.\n- Calcul des sommes de rangs W+ et W- :\n  • Différences positives (Avant > Après : P1, P4, P7, P10, P13 avec |D|=1 et P5, P8 avec |D|=2) : W+ = (5 × 4.0) + (2 × 9.5) = 20.0 + 19.0 = 39.0.\n  • Différences négatives (Avant < Après : P3, P11 avec |D|=1 et P6, P12 avec |D|=2) : W- = (2 × 4.0) + (2 × 9.5) = 8.0 + 19.0 = 27.0.\n- Pour la lecture de la table à la main, on conserve le plus petit des deux W : W = min(39.0 ; 27.0) = 27.0 (on remarque sur la page 24 du livret que Jamovi affiche W = 39.0 si l'on entre Avant puis Après, et W = 27.0 si l'on entre Après puis Avant).\n\n3. Valeur de la table, décision et conclusion aux normes APA (Questions 4, 5 et 6) :\n- Valeur de la table (Q4) : On cherche dans la table de Wilcoxon (page 36 du livret) à la ligne n = 11 (nombre de différences non nulles, et non 13 !) dans la colonne « Test bilatéral, risque 5% » : on lit W_table = 10.\n- Décision : Pour rejeter H0 au test de Wilcoxon, il faut que W_calculé ≤ W_table. Or ici W_calculé (27.0) > W_table (10) (et dans Jamovi p = .613 > .05) : on ne peut donc pas rejeter H0.\n- Conclusion aux normes APA (Q5 & Q6 — en rapportant uniquement les médianes Mdn car la VD est ordinale) : L'attitude des étudiants à l'égard des statistiques avant le cours (Mdn = 2.00) ne se différencie pas significativement de leur attitude après le cours (Mdn = 2.00), W = 27.0 (ou W = 39.0), p = .613, rrb = .182 (taille d'effet petite)."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 4 : Test des rangs signés de Wilcoxon (p. 24–25)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — Test de Wilcoxon, Exercice 2 (Jeu vidéo Raufvaidis 2 et énervement)",
        "q_num": "TD-WILCOX-2",
        "theme": "Ch. 5 (5.2) & (5.3) Calcul manuel complet du W de Wilcoxon (Raufvaidis 2, N = 12) et conclusion APA",
        "context_title": "Livret TD — Test de Wilcoxon — Exercice 2 : Jeux vidéo de combat (Raufvaidis 2) et régulation de l'énervement (p. 24–25)",
        "context": (
            "Un chercheur fait l'hypothèse que les jeux vidéo de combat permettent de réguler les émotions d'énervement des joueurs. "
            "Il demande à 12 joueurs de jeux vidéo de regarder une émission de téléréalité pendant deux heures afin de les énerver, puis leur pose la question suivante :\n"
            "« Évaluez votre niveau d'énervement » : 1 (Pas du tout énervé) — 2 (plutôt pas énervé) — 3 (un peu énervé) — 4 (Très énervé) — 5 (affreusement énervé) — 6 (J'ai envie de jeter ma tv).\n"
            "Il les fait alors jouer au jeu de combat Raufvaidis 2 pendant une heure. À l'issue de leur partie, il leur pose la même question. "
            "Le chercheur fait l'hypothèse que le niveau d'énervement aura diminué après qu'ils aient joué."
        ),
        "tables_html": """<div class="space-y-2">
  <div>
    <div class="font-bold text-slate-900 text-xs mb-1">Résultats des 12 joueurs (Avant vs Après la partie de Raufvaidis 2)</div>
    <table class="w-full text-xs border border-slate-400">
      <thead class="bg-slate-100">
        <tr class="border-b border-slate-400">
          <th class="py-1 px-1.5 text-center">Participant</th>
          <th class="text-center">1</th><th class="text-center">2</th><th class="text-center">3</th><th class="text-center">4</th><th class="text-center">5</th><th class="text-center">6</th><th class="text-center">7</th><th class="text-center">8</th><th class="text-center">9</th><th class="text-center">10</th><th class="text-center">11</th><th class="text-center">12</th>
        </tr>
      </thead>
      <tbody>
        <tr class="border-b border-slate-300"><td class="py-0.5 px-1.5 font-semibold">Avant</td><td class="text-center">4</td><td class="text-center">5</td><td class="text-center">6</td><td class="text-center">3</td><td class="text-center">4</td><td class="text-center">2</td><td class="text-center">6</td><td class="text-center">3</td><td class="text-center">6</td><td class="text-center">2</td><td class="text-center">5</td><td class="text-center">3</td></tr>
        <tr class="border-b border-slate-300"><td class="py-0.5 px-1.5 font-semibold">Après</td><td class="text-center">1</td><td class="text-center">2</td><td class="text-center">4</td><td class="text-center">3</td><td class="text-center">3</td><td class="text-center">4</td><td class="text-center">1</td><td class="text-center">5</td><td class="text-center">5</td><td class="text-center">2</td><td class="text-center">4</td><td class="text-center">2</td></tr>
        <tr class="bg-indigo-50/50 font-mono text-[11px]"><td class="py-0.5 px-1.5 font-semibold">D = Av - Ap</td><td class="text-center">+3</td><td class="text-center">+3</td><td class="text-center">+2</td><td class="text-center text-slate-400">0</td><td class="text-center">+1</td><td class="text-center">-2</td><td class="text-center">+5</td><td class="text-center">-2</td><td class="text-center">+1</td><td class="text-center text-slate-400">0</td><td class="text-center">+1</td><td class="text-center">+1</td></tr>
      </tbody>
    </table>
  </div>
  <div>
    <div class="font-bold text-indigo-800 text-xs mb-1">Sortie Jamovi — Test t pour échantillons appariés (Note. H<sub>a</sub> &mu;<sub>Mesure 1 - Mesure 2</sub> &gt; 0 | 2 paires ex-aequo : sujets 4 et 10)</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Mesures</th><th class="text-left py-1">Test</th><th class="text-center">Statistique</th><th class="text-center">ddl</th><th class="text-center">p</th><th class="text-center">Taille de l'effet</th></tr></thead>
      <tbody>
        <tr><td rowspan="2" class="py-1">Avant_la_partie (Mdn = 4.00, M = 4.08, SD = 1.51)<br>Après_la_partie (Mdn = 3.00, M = 3.00, SD = 1.41)</td><td class="py-1">t de Student</td><td class="text-center">1.86</td><td class="text-center">11.0</td><td class="text-center">0.045</td><td class="text-center">d = 0.536</td></tr>
        <tr class="bg-indigo-50/50 font-semibold"><td class="py-1">W de Wilcoxon</td><td class="text-center">43.0ᵃ (et W- = 12.0)</td><td class="text-center"></td><td class="text-center">0.061</td><td class="text-center">r<sub>rb</sub> = 0.564</td></tr>
      </tbody>
    </table>
  </div>
</div>""",
        "question": "Répondez aux 6 questions de l'Exercice 2 sur le test de Wilcoxon (Jeux vidéo de combat Raufvaidis 2 et régulation de l'énervement) :\n- Question 1 & 2 : Posez les assomptions et les hypothèses nulle (H0) et alternative (H1).\n- Question 3 : Commentez le tableau des statistiques descriptives (quel indicateur retenir et pourquoi ?).\n- Question 4 : Calculez manuellement la valeur du test W de Wilcoxon à partir des 12 joueurs.\n- Question 5 : Donnez la valeur critique de la table de Wilcoxon.\n- Question 6 : Concluez en présentant les résultats aux normes APA (et expliquez pourquoi il ne faut surtout pas lire la ligne du t de Student où p = .045 !).",
        "points": "10",
        "max_lines": "20",
        "guidelines": "Q1-Q2 : Échantillons appariés (intra-sujets) et VD ordinale (échelle en 6 échelons verbaux) → W de Wilcoxon ; H0 : le niveau d'énervement ne diffère pas significativement avant et après la partie ; H1 (unilatérale) : le niveau d'énervement est significativement plus faible après la partie qu'avant | Q3 : VD ordinale → il faut commenter les MÉDIANES (Mdn_Avant = 4.00 vs Mdn_Après = 3.00) et non les moyennes | Q4 : Retrait des 2 différences nulles (P4 et P10) → n = 10 différences non nulles : quatre |D|=1 (rangs 1..4 → rang moyen = 2.5), trois |D|=2 (rangs 5..7 → rang moyen = 6.0), deux |D|=3 (rangs 8..9 → rang moyen = 8.5), une |D|=5 (rang 10). Somme des rangs négatifs (P6 et P8 avec D = -2) : W- = 6.0 + 6.0 = 12.0 ; Somme des rangs positifs : W+ = 4×2.5 + 6.0 + 2×8.5 + 10.0 = 43.0 → W = min(43.0 ; 12.0) = 12.0 | Q5-Q6 : Table de Wilcoxon unilatérale à α = .05 pour n = 10 : W_table = 10. Comme W_calculé (12.0) > W_table (10) (et p = .061 > .05), on ne peut pas rejeter H0 ! Piège : le t de Student donne p = .045 < .05 mais il est interdit car la VD est ordinale ; APA : Mdn_Avant = 4.00, Mdn_Après = 3.00, W = 12.0 (ou 43.0), p = .061, rrb = .564 (effet grand).",
        "model_answer": "1. Assomptions et Hypothèses statistiques (Questions 1 et 2) :\n- Justification / Assomptions : Plan à mesures répétées (les mêmes 12 joueurs avant et après la partie = échantillons appariés / intra-sujets) et VD mesurée sur une échelle ordinale à 6 échelons (« Pas du tout énervé » à « J'ai envie de jeter ma tv »). Le test adapté est donc le test non paramétrique des rangs signés de Wilcoxon (aucune assomption de normalité n'est requise).\n- Hypothèses statistiques (unilatérale : diminution de l'énervement après avoir joué, soit Avant > Après) :\n  • H0 : Le niveau d'énervement des joueurs après la partie de jeu vidéo de combat ne diffère pas significativement de leur niveau d'énervement avant la partie.\n  • H1 (unilatérale) : Le niveau d'énervement des joueurs après la partie de jeu vidéo de combat est significativement inférieur à leur niveau d'énervement avant la partie.\n\n2. Commentaire du tableau des statistiques descriptives (Question 3) :\nLa VD étant ordinale, il est interdit d'interpréter les moyennes (M = 4.08 et M = 3.00) affichées par défaut par Jamovi : il faut commenter exclusivement les MÉDIANES. Avant la partie, le niveau médian d'énervement des joueurs est de Mdn = 4.00, contre Mdn = 3.00 après une heure de jeu.\n\n3. Calcul manuel détaillé du W de Wilcoxon (Question 4) :\nEn calculant D = Avant - Après pour les 12 participants :\n- P4 (3 - 3 = 0) et P10 (2 - 2 = 0) présentent une différence nulle et sont exclus → il reste n = 12 - 2 = 10 différences non nulles.\n- Classement croissant des 10 valeurs absolues |D| :\n  • 4 différences valent |D| = 1 (P5:+1, P9:+1, P11:+1, P12:+1) → occupent les rangs 1, 2, 3, 4 → Rang moyen = (1 + 2 + 3 + 4) / 4 = 2.5.\n  • 3 différences valent |D| = 2 (P3:+2, P6:-2, P8:-2) → occupent les rangs 5, 6, 7 → Rang moyen = (5 + 6 + 7) / 3 = 6.0.\n  • 2 différences valent |D| = 3 (P1:+3, P2:+3) → occupent les rangs 8, 9 → Rang moyen = (8 + 9) / 2 = 8.5.\n  • 1 différence vaut |D| = 5 (P7:+5) → occupe le rang 10 → Rang = 10.0.\n- Somme des rangs positifs (Avant > Après : P1, P2, P3, P5, P7, P9, P11, P12) : W+ = (4 × 2.5) + 6.0 + (2 × 8.5) + 10.0 = 10 + 6 + 17 + 10 = 43.0 (valeur affichée par Jamovi).\n- Somme des rangs négatifs (Avant < Après : P6 et P8 avec D = -2) : W- = 6.0 + 6.0 = 12.0.\n- Pour comparer à la table critique, on retient le plus petit des deux : W = min(43.0 ; 12.0) = 12.0.\n\n4. Valeur de la table, décision et conclusion aux normes APA (Questions 5 et 6) :\n- Valeur de la table (Q5) : Dans la table de Wilcoxon (page 36 du livret) pour n = 10 (nombre de différences non nulles) en test unilatéral au risque 5% (α = .05), la valeur critique est W_table = 10.\n- Décision et piège Jamovi (Q6) : Comme W_calculé (12.0) > W_table (10), ce que confirme Jamovi sur la ligne « W de Wilcoxon » avec p = .061 (> .05), ON NE PEUT PAS REJETER H0 ! (Attention au piège : sur la première ligne du tableau Jamovi, le t de Student affiche p = .045 < .05, ce qui conduirait à la conclusion inverse, mais le t de Student est inapproprié car la VD est ordinale).\n- Conclusion aux normes APA : Le niveau d'énervement des joueurs après une heure de jeu vidéo de combat (Mdn = 3.00) n'est pas significativement inférieur à leur niveau d'énervement avant la partie (Mdn = 4.00), W = 12.0 (ou W = 43.0), p = .061, rrb = .564 (taille d'effet grande ≥ .50)."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 4 : Test des rangs signés de Wilcoxon (p. 25–28)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — Test de Wilcoxon, Exercice 3 (Sommet de la COP 26)",
        "q_num": "TD-WILCOX-3",
        "theme": "Ch. 5 (5.2) & (5.3) Analyse complète et calcul manuel du W de Wilcoxon (COP 26, N = 24) et conclusion APA",
        "context_title": "Livret TD — Test de Wilcoxon — Exercice 3 : Sommet de la COP 26 (p. 25–28)",
        "context": TD_WILCOX_EX3_COP26_CONTEXT,
        "tables_html": TD_WILCOX_EX3_COP26_TABLE_HTML,
        "question": "Répondez aux questions ouvertes et de calcul de l'Exercice 3 sur le test de Wilcoxon (Déception des 24 écologistes après le sommet de la COP 26, p. 25–28) :\n- Question 4 : Justifiez le choix du test des rangs signés de Wilcoxon pour échantillons appariés.\n- Question 5 : Posez les hypothèses statistiques H0 et H1.\n- Question 7 & 8 : Justifiez votre conclusion statistique (ainsi que le calcul manuel sur les 24 participants de la page 28) et présentez les résultats aux normes APA.",
        "points": "8",
        "max_lines": "18",
        "guidelines": "Q4 : Les 24 écologistes sont interrogés avant ET après la COP 26 (échantillons appariés / intra-sujets) et la VD est ordinale (4 échelons d'accord) → test des rangs signés de Wilcoxon pour échantillons appariés | Q5 : H0 : l'opinion des écologistes sur la COP 26 ne diffère pas significativement avant et après le sommet ; H1 (unilatérale : déception après le sommet) : l'adhésion des écologistes est significativement plus faible après le sommet qu'avant (Avant > Après) | Q7-Q8 : Sur les 24 participants (p. 28), 4 différences sont nulles (sujets 2, 7, 8, 23) → n = 20 différences non nulles (15 positives Avant > Après pour W+ = 172, et 5 négatives Avant < Après pour W- = 38). Dans la table de Wilcoxon pour n = 20 en unilatéral à α = .05 : W_table = 60. Comme W_calculé (38) ≤ W_table (60) et p = .006 < .05, on rejette H0 ; APA : Mdn_Avant = 3.00, Mdn_Après = 2.00, W = 172 (ou W = 38), p = .006, rrb = .633 (taille d'effet grande).",
        "model_answer": "1. Justification du test (Question 4) :\nLe même groupe de 24 écologistes est interrogé à deux reprises, juste avant et juste après le sommet de la COP 26 : il s'agit donc d'échantillons appariés (plan intra-sujets). Par ailleurs, la variable dépendante (degré d'accord en 4 modalités : « Pas du tout d'accord » à « tout à fait d'accord ») est une variable ordinale. Le test adapté est donc le test non paramétrique des rangs signés de Wilcoxon pour échantillons appariés (et non pour échantillons indépendants, d'où la réponse « Aucune de ces réponses » à la Question 3).\n\n2. Hypothèses statistiques (Question 5) :\nLe chercheur fait l'hypothèse unilatérale que les écologistes ont été « déçus » par le sommet (leur degré d'accord diminue après le sommet, soit Avant > Après) :\n- H0 : Le degré d'accord des écologistes quant à l'efficacité de la COP 26 ne diffère pas significativement avant et après le sommet.\n- H1 (unilatérale) : Le degré d'accord des écologistes quant à l'efficacité de la COP 26 est significativement plus élevé avant le sommet qu'après le sommet (diminution après le sommet).\n\n3. Justification de la décision, calcul manuel (p. 28) et conclusion aux normes APA (Questions 7 et 8) :\n- Lecture Jamovi (Q7) : Sur la ligne « W de Wilcoxon », on lit W = 172 et p = .006. Comme p = .006 < α (.05), on rejette H0 avec une probabilité de se tromper inférieure à α.\n- Vérification par le calcul manuel à partir du tableau brut des 24 participants (p. 28) :\n  • En calculant D = Avant - Après sur les 24 sujets, 4 participants ont une différence nulle D = 0 (P2: 2-2=0 ; P7: 3-3=0 ; P8: 2-2=0 ; P23: 3-3=0). Il reste donc n = 24 - 4 = 20 différences non nulles.\n  • Parmi ces 20 différences non nulles :\n    - 11 différences valent |D| = 1 (7 positives : P6, P10, P17, P18, P19, P22, P24 ; 4 négatives : P1, P3, P14, P21) → rangs 1 à 11 → Rang moyen = (1 + 11) / 2 = 6.0.\n    - 6 différences valent |D| = 2 (5 positives : P9, P13, P15, P16, P20 ; 1 négative : P12) → rangs 12 à 17 → Rang moyen = (12 + 17) / 2 = 14.5.\n    - 3 différences valent |D| = 3 (3 positives : P4, P5, P11) → rangs 18 à 20 → Rang moyen = (18 + 20) / 2 = 19.0.\n  • Somme des rangs positifs (Avant > Après) : W+ = (7 × 6.0) + (5 × 14.5) + (3 × 19.0) = 42 + 72.5 + 57 = 171.5 ≈ 172 (valeur affichée par Jamovi).\n  • Somme des rangs négatifs (Avant < Après) : W- = (4 × 6.0) + (1 × 14.5) = 24 + 14.5 = 38.5 → W = min(171.5 ; 38.5) = 38.5.\n  • Dans la table de Wilcoxon (page 36) pour n = 20 en test unilatéral à α = .05, la valeur critique est W_table = 60. Comme W_calculé (38.5) ≤ W_table (60), on rejette H0.\n- Conclusion aux normes APA (Q8 — avec les médianes Mdn car la VD est ordinale) : Les écologistes étaient significativement plus convaincus que la COP 26 permettrait d'endiguer le réchauffement climatique avant le sommet (Mdn = 3.00) qu'après le sommet (Mdn = 2.00), W = 172 (ou W = 38.5), p = .006, rrb = .633 (taille d'effet grande ≥ .50)."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 5 : Test t échantillon unique (p. 29)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — Test t échantillon unique, Exercice 1 (Consommation de cigarettes)",
        "q_num": "TD-T-UNIQ-1",
        "theme": "Ch. 5 (5.4) Test t de Student pour échantillon unique : assomptions, calcul manuel, table et normes APA",
        "context_title": "Livret TD — Test t échantillon unique — Exercice 1 : Consommation quotidienne de cigarettes (p. 29)",
        "context": (
            "Un chercheur fait une étude sur les fumeurs. Les N = 15 fumeurs qu'il a interrogés fument en moyenne 16.5 cigarettes par jour (M = 16.5, Mdn = 16, SD = 4.52, SE = 1.17). "
            "Or, en France, le nombre moyen de cigarettes consommées quotidiennement est de 13.9 (µ0 = 13.9).\n"
            "Le chercheur s'inquiète de savoir si les fumeurs de son étude ont une consommation supérieure à la consommation moyenne des Français."
        ),
        "tables_html": """<div class="grid grid-cols-1 md:grid-cols-2 gap-3">
  <div>
    <div class="font-bold text-slate-900 text-xs mb-1">Descriptives</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Variable</th><th class="text-center">N</th><th class="text-center">Mean</th><th class="text-center">Median</th><th class="text-center">SD</th><th class="text-center">SE</th></tr></thead>
      <tbody>
        <tr><td class="py-1">cigarettes</td><td class="text-center">15</td><td class="text-center">16.5</td><td class="text-center">16</td><td class="text-center">4.52</td><td class="text-center">1.17</td></tr>
      </tbody>
    </table>
  </div>
  <div>
    <div class="font-bold text-indigo-800 text-xs mb-1">One Sample T-Test (Note. H<sub>a</sub> &mu; &gt; 13.9)</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Test</th><th class="text-center">Statistic</th><th class="text-center">df</th><th class="text-center">p</th><th class="text-center">Cohen's d</th></tr></thead>
      <tbody>
        <tr><td class="py-1">Student's t</td><td class="text-center">2.26</td><td class="text-center">14.0</td><td class="text-center">0.020</td><td class="text-center">0.583</td></tr>
      </tbody>
    </table>
  </div>
</div>""",
        "question": "Répondez aux 6 questions de l'Exercice 1 sur le test t pour échantillon unique (Consommation quotidienne de cigarettes comparée à la moyenne nationale de 13.9) :\n- Question 1 : Posez les assomptions.\n- Question 2 : Posez les hypothèses statistiques H0 et H1.\n- Question 3 : Calculez la valeur du test t.\n- Question 4 : Quelle est la valeur de la table (= valeur critique) au seuil α = .05 ?\n- Question 5 & 6 : Présentez et qualifiez la taille de l'effet d de Cohen et concluez en présentant les résultats aux normes APA.",
        "points": "8",
        "max_lines": "16",
        "guidelines": "Q1 : Un seul échantillon comparé à une norme fixe (13.9), variable d'intervalles (nombre de cigarettes) et normalité de la distribution vérifiée (Shapiro-Wilk p ≥ .05) | Q2 : Soit µ la moyenne du nombre de cigarettes fumées quotidiennement dans la population parente dont est issu l'échantillon : H0 : µ = 13.9 et H1 (unilatérale) : µ > 13.9 | Q3 : t = (M - µ0) / (SD / √n) = (16.5 - 13.9) / (4.52 / √15) = 2.6 / 1.167 = 2.23 à 2.26, avec ddl = n - 1 = 15 - 1 = 14 | Q4 : Table du t pour ddl = 14 en test unilatéral à α = .05 : t_table = 1.761 | Q5-Q6 : t (2.26) > 1.761 (p = .020 < .05) → on rejette H0 ; d = 0.583 (taille d'effet moyenne car comprise entre 0.50 et 0.80) ; APA : t(14) = 2.26, p = .020, d = 0.583.",
        "model_answer": "1. Assomptions (Question 1) :\nOn compare la moyenne d'un échantillon unique (N = 15 fumeurs) à une valeur de référence connue (la moyenne nationale µ0 = 13.9 cigarettes/jour). Les conditions d'application du t de Student pour échantillon unique sont : (1) la variable mesurée (nombre quotidien de cigarettes) est une variable quantitative d'intervalles ; (2) la distribution des scores dans l'échantillon suit une loi normale (vérifiée par le test de Shapiro-Wilk, p ≥ .05).\n\n2. Hypothèses statistiques (Question 2) :\nSoit µ le nombre moyen de cigarettes consommées quotidiennement dans la population parente des fumeurs de l'étude :\n- H0 : µ = 13.9\n- H1 (unilatérale, « consommation supérieure ») : µ > 13.9\n\n3. Calcul de la valeur du test t et valeur critique de la table (Questions 3 et 4) :\n- Formule (page 33 du livret) : t = (M - µ0) / (SD / √n) = (M - µ0) / ES.\n- Application numérique : ES = 4.52 / √15 = 4.52 / 3.873 = 1.167 (affiché 1.17 dans le tableau). D'où t = (16.5 - 13.9) / 1.167 = 2.60 / 1.167 = 2.23 (ou 2.26 avec les décimales exactes sous Jamovi), avec ddl = n - 1 = 15 - 1 = 14.\n- Valeur critique de la table (Q4) : Dans la table du t de Student (page 34) pour ddl = 14 en test unilatéral au seuil α = .05, on lit t_table = 1.761.\n\n4. Décision, Taille d'effet et Conclusion aux normes APA (Questions 5 et 6) :\n- Décision : Comme t_calculé (2.26) > t_table (1.761) (et p = .020 < .05), on rejette H0 avec un risque d'erreur inférieur à 5%.\n- Taille d'effet (Q6) : Jamovi indique d de Cohen = 0.583 (calcul manuel retiré du programme : d = |M - µ0| / SD = |16.5 - 13.9| / 4.52 = 2.6 / 4.52 = 0.575 ≈ 0.583). Comme 0.50 ≤ d < 0.80, il s'agit d'une taille d'effet MOYENNE.\n- Conclusion aux normes APA (Q5) : Les fumeurs interrogés dans cette étude ont une consommation quotidienne moyenne de cigarettes (M = 16.5, SD = 4.52) significativement supérieure à la consommation moyenne nationale des fumeurs français (13.9), t(14) = 2.26, p = .020, d = 0.583."
    },
    {
        "document": "Livret d'exercices TD UE303 (S. Perrissol)",
        "source": "Livret d'exercices UE303 — Partie 5 : Test t échantillon unique (p. 30)",
        "c_type": "official",
        "c_src": "Corrigé officiel TD",
        "c_detail": "Livret d'exercices TD UE303 — Test t échantillon unique, Exercice 2 (Estimation des calories dans 100g de chips)",
        "q_num": "TD-T-UNIQ-2",
        "theme": "Ch. 5 (5.4) Test t de Student pour échantillon unique (hypothèse bilatérale, N = 35) et normes APA",
        "context_title": "Livret TD — Test t échantillon unique — Exercice 2 : Estimation du nombre de calories dans 100g de chips (p. 30)",
        "context": (
            "Un psychologue de la santé s'intéresse à la capacité qu'ont les personnes obèses à estimer correctement le nombre de calories présent dans 100 grs de chips. "
            "Il leur demande donc d'estimer le nombre de calories. Il ignore si les personnes obèses vont surestimer ou sous-estimer le nombre de calories. "
            "Dans 100 grs de chips, le nombre réel de calories est de 536 calories (µ0 = 536)."
        ),
        "tables_html": """<div class="grid grid-cols-1 md:grid-cols-2 gap-3">
  <div>
    <div class="font-bold text-slate-900 text-xs mb-1">Descriptives</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Variable</th><th class="text-center">N</th><th class="text-center">Mean</th><th class="text-center">Median</th><th class="text-center">SD</th><th class="text-center">SE</th></tr></thead>
      <tbody>
        <tr><td class="py-1">Calories</td><td class="text-center">35</td><td class="text-center">388</td><td class="text-center">368</td><td class="text-center">99.9</td><td class="text-center">16.9</td></tr>
      </tbody>
    </table>
  </div>
  <div>
    <div class="font-bold text-indigo-800 text-xs mb-1">Tests of Normality</div>
    <table class="w-full text-xs border-t-2 border-b-2 border-slate-800">
      <thead><tr class="border-b border-slate-400"><th class="text-left py-1">Test</th><th class="text-center">statistic</th><th class="text-center">p</th></tr></thead>
      <tbody>
        <tr class="bg-indigo-50/50 font-semibold"><td class="py-1">Shapiro-Wilk</td><td class="text-center">0.941</td><td class="text-center">0.059</td></tr>
        <tr><td class="py-1">Kolmogorov-Smirnov</td><td class="text-center">0.122</td><td class="text-center">0.670</td></tr>
        <tr><td class="py-1">Anderson-Darling</td><td class="text-center">0.648</td><td class="text-center">0.083</td></tr>
      </tbody>
    </table>
  </div>
</div>""",
        "question": "Répondez aux 6 questions de l'Exercice 2 sur le test t pour échantillon unique (Estimation du nombre de calories dans 100g de chips par N = 35 personnes obèses, p. 30) :\n- Question 1 : Posez et vérifiez les assomptions à l'aide du tableau « Tests of Normality » (attention à p = 0.059 !).\n- Question 2 : Posez les hypothèses statistiques H0 et H1.\n- Question 3 : Calculez la valeur du test t.\n- Question 4 : Quelle est la valeur de la table (= valeur critique) au seuil α = .05 ?\n- Question 5 & 6 : Présentez et qualifiez la taille de l'effet d de Cohen et concluez en présentant les résultats aux normes APA.",
        "points": "8",
        "max_lines": "16",
        "guidelines": "Q1 : Variable d'intervalles (nombre de calories estimé) ; Normalité vérifiée car au test de Shapiro-Wilk W = 0.941, p = .059 > .050 (attention au piège : .059 est supérieur à .050 !) | Q2 : Le chercheur « ignore si les personnes obèses vont surestimer ou sous-estimer » → hypothèse BILATÉRALE : H0 : µ = 536 et H1 : µ ≠ 536 | Q3 : t = (388 - 536) / 16.9 = -148 / 16.9 = -8.76 (avec ES = 99.9 / √35 = 16.89), ddl = 35 - 1 = 34 | Q4 : Table du t pour ddl = 34 (entre ddl = 30 : 2.042 et ddl = 40 : 2.021) en test BILATÉRAL à α = .05 : t_table ≈ 2.032 (ou 2.042) | Q5-Q6 : |t| (8.76) > 2.042 → on rejette H0 (p < .001) ; d = |388 - 536| / 99.9 = 148 / 99.9 = 1.48 (taille d'effet grande ≥ 0.80) ; APA : t(34) = -8.76, p < .001, d = 1.48.",
        "model_answer": "1. Assomptions et vérification de la normalité (Question 1) :\n- La variable mesurée (nombre de calories estimé) est une variable quantitative d'intervalles.\n- Vérification de la normalité dans le tableau « Tests of Normality » : Au test de Shapiro-Wilk, on lit W = 0.941 et p = 0.059. Attention au piège classique : 0.059 (5,9%) est strictement supérieur au seuil α = 0.050 (5,0%) ! La normalité de la distribution est donc bien vérifiée, ce qui autorise l'utilisation du test t de Student pour échantillon unique.\n\n2. Hypothèses statistiques (Question 2) :\nLe psychologue « ignore si les personnes obèses vont surestimer ou sous-estimer le nombre de calories » → l'hypothèse alternative est donc BILATÉRALE. Soit µ la moyenne du nombre de calories estimé pour 100g de chips dans la population parente des personnes obèses :\n- H0 : µ = 536\n- H1 (bilatérale) : µ ≠ 536\n\n3. Calcul de la valeur du test t et valeur critique de la table (Questions 3 et 4) :\n- Erreur standard : ES = SD / √n = 99.9 / √35 = 99.9 / 5.916 = 16.886 (affiché SE = 16.9 dans le tableau Descriptives).\n- Statistique t : t = (M - µ0) / ES = (388 - 536) / 16.886 = -148 / 16.886 = -8.76 (ou -148 / 16.9 = -8.76), avec ddl = n - 1 = 35 - 1 = 34.\n- Valeur critique de la table (Q4) : Dans la table du t de Student (page 34) pour un test BILATÉRAL au seuil α = .05, ddl = 34 se situe entre ddl = 30 (t_table = 2.042) et ddl = 40 (t_table = 2.021), soit t_table ≈ 2.032 (ou 2.042 par valeur prudente).\n\n4. Décision, Taille d'effet et Conclusion aux normes APA (Questions 5 et 6) :\n- Décision : Comme |t_calculé| (8.76) > t_table (2.042), on rejette H0 avec une probabilité de se tromper inférieure à α = .05 (p < .001).\n- Taille d'effet (Q6) : d = |M - µ0| / SD = |388 - 536| / 99.9 = 148 / 99.9 = 1.48 (positif aux normes APA). Comme d ≥ 0.80, il s'agit d'une taille d'effet GRANDE (très importante).\n- Conclusion aux normes APA (Q5) : Les personnes obèses sous-estiment significativement le nombre moyen de calories présent dans 100 grammes de chips (M = 388, SD = 99.9) par rapport à la valeur calorique réelle de 536 calories, t(34) = -8.76, p < .001, d = 1.48."
    }
]


