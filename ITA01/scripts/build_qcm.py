#!/usr/bin/env python3
"""Generate 50 QCM questions (single and multiple choice) for ITA01 Chapters 1-4."""
import json
import os

DOC_CH1 = "Chapitre 1 (2026-2027) – L'alfabeto italiano e l'ortografia"
DOC_CH2 = "Chapitre 2 (2026-2027) – Il genere del nome & Gli articoli"
DOC_CH3 = "Chapitre 3 (2026-2027) – Presentarsi ! Pronomi, Essere & Avere"
DOC_CH4 = "Chapitre 4 (2026-2027) – Il presente dell'indicativo"

SRC_CH1 = "IRIS-IT A1A 0LT-SI-2026-27.pdf (Ch. 1, p. 7-11)"
SRC_CH2 = "IRIS-IT A1A 0LT-SI-2026-27.pdf (Ch. 2, p. 12-18 & corrigés p. 59-61)"
SRC_CH3 = "IRIS-IT A1A 0LT-SI-2026-27.pdf (Ch. 3, p. 19-23 & corrigés p. 61)"
SRC_CH4 = "IRIS-IT A1A 0LT-SI-2026-27.pdf (Ch. 4, p. 24-32 & corrigés p. 61-64, 67)"

CORR_DETAIL = "IRIS-IT A1A 0LT-SI-2026-27.pdf (Polycopié officiel Italien Niveau A1A – Prof. Giuseppino Floris)"


def make_qcm(qid, doc, src, q_num, theme, question, options_tuples, correct, explanation):
    return {
        "id": qid,
        "document": doc,
        "source": src,
        "q_num": str(q_num),
        "theme": theme,
        "question": question,
        "options": [
            {"letter": letter, "text": text, "explanation": exp}
            for letter, text, exp in options_tuples
        ],
        "correct": correct,
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "PDF du cours",
        "correction_source_detail": CORR_DETAIL,
        "explanation": explanation,
    }


QUESTIONS = [
    # =========================================================================
    # CHAPITRE 1 : L'ALFABETO ITALIANO E L'ORTOGRAFIA (10 QCM : 1 à 10)
    # =========================================================================
    make_qcm(
        1, DOC_CH1, SRC_CH1, 1,
        "Ch. 1 (1.0) Alphabet italien officiel et lettres étrangères",
        "Concernant l'alphabet italien officiel et les lettres utilisées dans les emprunts étrangers, quelles affirmations sont exactes ?",
        [
            ("A", "L'alphabet italien officiel se compose de 21 lettres issues de l'alphabet latin.",
             "Exact : l'alphabet italien standard compte 21 lettres (sans j, k, w, x, y)."),
            ("B", "Les lettres j, k, w, x et y ne font pas partie de l'alphabet officiel, mais apparaissent dans des mots étrangers ou d'anciens prénoms.",
             "Exact : on les rencontre par exemple dans jeans, Jesolo, ketchup, weekend, taxi ou yogurt."),
            ("C", "La lettre J se nomme « i lunga » et la lettre W se nomme « vu doppia » en italien.",
             "Exact : le tableau du cours indique J = [i lunga], K = [kappa], W = [vu doppia], X = [iks], Y = [ipsilon]."),
            ("D", "La lettre H ne fait pas partie des 21 lettres officielles car elle est toujours muette.",
             "Faux : la lettre H [akka] fait pleinement partie des 21 lettres de l'alphabet italien officiel, même si elle est muette à l'oral."),
            ("E", "La lettre Z a disparu de l'alphabet italien contemporain au profit de S.",
             "Faux : Z [dzeta] est la dernière des 21 lettres officielles de l'alphabet italien (ex. zaino, stazione).")
        ],
        ["A", "B", "C"],
        "L'alphabet italien officiel comprend 21 lettres (dont H [akka] et Z [dzeta]). Les 5 lettres étrangères J [i lunga], K [kappa], W [vu doppia], X [iks] et Y [ipsilon] ne servent que dans les emprunts linguistiques ou prénoms anciens."
    ),
    make_qcm(
        2, DOC_CH1, SRC_CH1, 2,
        "Ch. 1 (1.1) Accent tonique : parole tronche, piane, sdrucciole, bisdrucciole",
        "Comment classe-t-on les mots italiens selon la place de leur syllabe tonique ?",
        [
            ("A", "Les « parole piane » portent l'accent tonique sur l'avant-dernière syllabe et représentent la majorité des mots italiens.",
             "Exact : la plupart des mots italiens sont des parole piane (ex. càsa, lìbro, scuòla, amìco), sans accent écrit."),
            ("B", "Les « parole tronche » portent l'accent tonique sur la dernière syllabe et cet accent est toujours écrit.",
             "Exact : sur la dernière syllabe, l'accent graphique est obligatoire (ex. città, caffè, perché, virtù, così)."),
            ("C", "Les « parole sdrucciole » portent l'accent tonique sur l'antépénultième syllabe (troisième en partant de la fin).",
             "Exact : c'est le cas de telèfono, sàbato, domènica, mèdico ou ridìcolo."),
            ("D", "Les « parole bisdrucciole » portent l'accent sur la première syllabe uniquement lorsqu'elle comporte un accent circonflexe.",
             "Faux : l'italien n'utilise pas d'accent circonflexe ici ; les parole bisdrucciole ont l'accent sur la syllabe précédant l'antépénultième (non écrit), comme àbitano ou scrìvevano."),
            ("E", "Dans les « parole piane », l'accent tonique doit obligatoirement être marqué à l'écrit par un accent grave.",
             "Faux : l'accent tonique des parole piane n'est pas écrit (on écrit libro, scuola, amico).")
        ],
        ["A", "B", "C"],
        "En italien, on distingue 4 catégories selon la syllabe tonique : parole tronche (dernière syllabe, accent toujours écrit), parole piane (avant-dernière syllabe, majoritaires, non écrit), parole sdrucciole (antépénultième, non écrit) et parole bisdrucciole (avant l'antépénultième, très rares, non écrit)."
    ),
    make_qcm(
        3, DOC_CH1, SRC_CH1, 3,
        "Ch. 1 (1.1) Accent tonique : parole tronche, piane, sdrucciole, bisdrucciole",
        "Parmi les mots suivants étudiés au Chapitre 1, lesquels appartiennent à la catégorie des « parole sdrucciole » (accent tonique sur l'antépénultième syllabe) ?",
        [
            ("A", "telefono",
             "Exact : te·lè·fo·no porte l'accent tonique sur l'antépénultième syllabe (-lè-)."),
            ("B", "sabato",
             "Exact : sà·ba·to porte l'accent tonique sur l'antépénultième syllabe (sà-)."),
            ("C", "scuola",
             "Faux : scu·ò·la porte l'accent sur l'avant-dernière syllabe, c'est une parola piana."),
            ("D", "domenica",
             "Exact : do·mè·ni·ca porte l'accent tonique sur l'antépénultième syllabe (-mè-)."),
            ("E", "perché",
             "Faux : per·ché porte l'accent graphique et tonique sur la dernière syllabe, c'est une parola tronca.")
        ],
        ["A", "B", "D"],
        "Les mots te·lè·fo·no, sà·ba·to, do·mè·ni·ca (ainsi que mè·di·co et ri·dì·co·lo) sont des parole sdrucciole : l'accent tonique tombe sur la troisième syllabe en partant de la fin et ne s'écrit pas."
    ),
    make_qcm(
        4, DOC_CH1, SRC_CH1, 4,
        "Ch. 1 (1.1) Accent tonique : parole tronche, piane, sdrucciole, bisdrucciole",
        "Quelles propositions sont exactes au sujet de l'accent graphique (« l'accento grafico ») en italien ?",
        [
            ("A", "Il sert notamment à marquer l'accent tonique final des mots « tronchi » et à éviter des ambiguïtés entre homonymes.",
             "Exact : le cours cite trois emplois de l'accent graphique : mots tronchi, distinction d'homonymes (ex. è vs e, sé vs se) et certains mots invariables."),
            ("B", "L'accent grave (è, ò, à, ì, ù) correspond à un son plus ouvert et est très courant, comme dans « caffè », « città », « più » et « virtù ».",
             "Exact : l'accent grave est le plus fréquent en italien."),
            ("C", "L'accent aigu (é) indique un son plus fermé et est plus rare, comme dans « perché », « né » et « sé ».",
             "Exact : perché, né et sé prennent un accent aigu fermé."),
            ("D", "Le mot « caffè » s'écrit avec un accent aigu (« caffé ») exactement comme en français.",
             "Faux : contrairement au français « café », l'italien écrit « caffè » avec deux f et un accent grave !"),
            ("E", "Le mot « perché » s'écrit avec un accent grave sur le e final (« perchè »).",
             "Faux : « perché » (pourquoi / parce que) prend un accent aigu (son é fermé).")
        ],
        ["A", "B", "C"],
        "Piège orthographique fréquent pour les francophones : en italien, on écrit « caffè » avec un accent grave (son ouvert), mais « perché », « né » et « sé » avec un accent aigu (son fermé)."
    ),
    make_qcm(
        5, DOC_CH1, SRC_CH1, 5,
        "Ch. 1 (1.2) Prononciation des lettres (c, g, h, qu, s, z)",
        "Dans lesquels des mots italiens suivants la lettre C (ou le groupe CH) se prononce-t-elle avec le son dur [k] ?",
        [
            ("A", "cuore",
             "Exact : devant U (ainsi que A et O), la lettre C se prononce [k] (cuore, casa, colore)."),
            ("B", "cena",
             "Faux : devant E et I sans h, la lettre C se prononce [tʃ] (« tch »), donc cena se lit [tʃena]."),
            ("C", "chiave",
             "Exact : le groupe CH devant I ou E conserve le son dur [k] (che, chi, chiave, chiesa, chiuso)."),
            ("D", "ciao",
             "Faux : le groupe ci + voyelle (a, o, u) sert justement à produire le son doux [tʃ] (« tchao »)."),
            ("E", "chimica",
             "Exact : dans chimica, « chi- » (ch + i) et « -ca » (c + a) se prononcent tous deux avec le son dur [k].")
        ],
        ["A", "C", "E"],
        "La lettre C se prononce [k] devant a, o, u (casa, colore, cuore) et lorsqu'elle est suivie d'un h devant e ou i (che, chi, chiave, chimica). Devant e ou i sans h (cena, città) ou dans ci + a/o/u (ciao), elle se prononce [tʃ]."
    ),
    make_qcm(
        6, DOC_CH1, SRC_CH1, 6,
        "Ch. 1 (1.2) Prononciation des lettres (c, g, h, qu, s, z)",
        "Dans lesquels des mots suivants entend-on le son doux [dʒ] (comme « dj ») en italien ?",
        [
            ("A", "gelato",
             "Exact : G devant E se prononce [dʒ] (gelàto = glace)."),
            ("B", "ghepardo",
             "Faux : le groupe GH devant E garde le son dur [g] (ghepardo, ghiaia)."),
            ("C", "giardino",
             "Exact : le groupe gi + a (giardino) produit le son doux [dʒ], tout comme gioco et giugno."),
            ("D", "gufo",
             "Faux : G devant U (ainsi que A et O : gatto, gomma, gufo) a le son dur [g]."),
            ("E", "ghiaccio",
             "Faux : le trigramme ghi + voyelle dans ghiaccio garde le son dur [g] au début du mot (suivi de [ttʃo]).")
        ],
        ["A", "C"],
        "La lettre G se prononce [dʒ] (« dj ») devant e et i (gelato, giro) ainsi que dans le groupe gi + a/o/u (giardino, gioco, giugno). Devant a, o, u (gatto, gomma, gufo) ou suivie de h (ghe, ghi : ghepardo, ghiaccio), elle garde le son dur [g]."
    ),
    make_qcm(
        7, DOC_CH1, SRC_CH1, 7,
        "Ch. 1 (1.2) Prononciation des lettres (c, g, h, qu, s, z)",
        "Quelles règles de prononciation concernant les lettres H, QU, S et Z sont conformes au cours ?",
        [
            ("A", "La lettre H est toujours muette en italien (ex. « hotel » se prononce [otel]), mais elle modifie le son de C et G devant E et I.",
             "Exact : H ne s'entend jamais seule, mais transforme ce/ci [tʃ] en che/chi [k] et ge/gi [dʒ] en ghe/ghi [g]."),
            ("B", "Le groupe QU se prononce toujours [kw], en prononçant le u, comme dans « quando » et « quattro ».",
             "Exact : contrairement au français où « qu » vaut [k], en italien « qu » se prononce toujours [kw]."),
            ("C", "La lettre S est sourde [s] en début de mot ou devant une consonne (« scuola », « storia »), et sonore [z] entre deux voyelles (« casa »).",
             "Exact : le cours précise explicitement [s] sourd dans scuola/storia et [z] sonore entre deux voyelles dans casa [kaza]."),
            ("D", "La lettre Z peut se prononcer [ts] comme dans « stazione » ou [dz] comme dans « zaino ».",
             "Exact : Z possède deux réalisations affriquées en italien : sourde [ts] (stazione) ou sonore [dz] (zaino)."),
            ("E", "En fin de mot ou entre deux voyelles, le groupe QU devient muet en italien.",
             "Faux : QU n'apparaît jamais en fin de mot et se prononce systématiquement [kw] devant la voyelle qui suit.")
        ],
        ["A", "B", "C", "D"],
        "En italien : H est muette (hotel = [otel]) ; QU se prononce toujours [kw] (quando, quattro) ; S vaut [s] à l'initiale ou devant consonne (scuola, storia) et [z] entre deux voyelles (casa) ; Z vaut [ts] (stazione) ou [dz] (zaino)."
    ),
    make_qcm(
        8, DOC_CH1, SRC_CH1, 8,
        "Ch. 1 (1.3) Groupes de lettres : digrammes et trigrammes",
        "En règle générale, le groupe « gl + i » (ou « gli + voyelle ») se prononce comme un son mouillé unique (ex. « fogli », « famiglia », « moglie », « coniglio »). Toutefois, le tableau du cours signale trois exceptions où le G reste dur [gl]. Lesquelles ?",
        [
            ("A", "negligenza",
             "Exact : negligenza fait partie des trois exceptions citées dans le tableau 1.3 où « gli » se prononce avec un g dur."),
            ("B", "glicine",
             "Exact : glicine (glycine) se prononce avec un g dur [gl]."),
            ("C", "sveglia",
             "Faux : dans sveglia (réveil), le trigramme gli + voyelle a la prononciation mouillée régulière [ʎ]."),
            ("D", "glicerina",
             "Exact : glicerina (glycérine) est la troisième exception citée dans le cours où le g reste dur."),
            ("E", "egli",
             "Faux : dans egli, gl + i a le son mouillé standard.")
        ],
        ["A", "B", "D"],
        "Selon le tableau des digrammes et trigrammes (p. 11), gl + i se prononce mouillé (egli, fogli, sveglia, moglie, coniglio), à l'exception de negligenza, glicine et glicerina où le g reste dur."
    ),
    make_qcm(
        9, DOC_CH1, SRC_CH1, 9,
        "Ch. 1 (1.3) Groupes de lettres : digrammes et trigrammes",
        "À propos des groupes de lettres « sc / sci » et « gn » en italien (tableau 1.3 du cours), quelles affirmations sont vraies ?",
        [
            ("A", "Le digramme « gn » se prononce comme un seul son nasal palatal (proche du « gn » français de « montagne »), par exemple dans « campagna », « agnello », « sogno » et « ognuno ».",
             "Exact : gn forme toujours ce son unique en italien."),
            ("B", "Devant E ou I, le groupe « sc » produit le son chuintant [ʃ] (comme « ch » français), par exemple dans « scenario » et « sci ».",
             "Exact : sc + e/i se prononce [ʃ], tandis que sc + a/o/u se prononce [sk] (scuola)."),
            ("C", "Dans le trigramme « sci + voyelle » (ex. « sciare », « sciopero », « sciupare »), le i sert normalement à produire le son [ʃ] sans être prononcé séparément.",
             "Exact : sci + a/o/u note le son [ʃ] suivi directement de la voyelle (ex. sciopero = [ʃɔpero])."),
            ("D", "Par exception, le i est bel et bien prononcé dans « scienza », « coscienza » (et leurs dérivés « scientifico », « scienziato »), ainsi que dans « usciere » et « scie ».",
             "Exact : le tableau 1.3 mentionne explicitement ces exceptions (eccetto scienza e coscienza e composti: scientifico, scienziato, coscienzioso ecc.; usciere; scie).")
        ],
        ["A", "B", "C", "D"],
        "Toutes ces règles figurent dans le tableau 1.3 (p. 11) : gn vaut [ɲ] (campagna, sogno) ; sc + e/i et sci + voyelle valent [ʃ] (scenario, sciare, sciopero), avec maintien vocalique du i dans la famille de scienza/coscienza, usciere et scie."
    ),
    make_qcm(
        10, DOC_CH1, SRC_CH1, 10,
        "Ch. 1 (1.2) Prononciation des lettres (c, g, h, qu, s, z)",
        "Quel mot italien ci-dessous commence par une consonne muette et se prononce donc en réalité par un son vocalique ?",
        [
            ("A", "zaino",
             "Faux : zaino commence par le son consonantique [dz]."),
            ("B", "isola",
             "Faux : isola commence directement par la voyelle i, et non par une consonne écrite."),
            ("C", "hotel",
             "Exact : hotel commence par la consonne H qui est totalement muette en italien ([otel])."),
            ("D", "scuola",
             "Faux : scuola commence par le groupe consonantique s + c prononcé [sk]."),
            ("E", "quattro",
             "Faux : quattro commence par le son [kw].")
        ],
        ["C"],
        "En italien, la lettre H [akka] est une lettre muette : « hotel » se prononce [otel] (et au présent du verbe avere, ho, hai, ha, hanno se prononcent également sans aucune aspiration)."
    ),

    # =========================================================================
    # CHAPITRE 2 : IL GENERE DEL NOME & GLI ARTICOLI (14 QCM : 11 à 24)
    # =========================================================================
    make_qcm(
        11, DOC_CH2, SRC_CH2, 11,
        "Ch. 2 (2.1-2.2) Genre du nom, terminaisons et noms invariables",
        "Quelles affirmations concernant le genre et le pluriel régulier ou invariable des noms italiens sont exactes ?",
        [
            ("A", "Les noms masculins singuliers en -O forment régulièrement leur pluriel en -I (ex. « ragazzo → ragazzi », « libro → libri »).",
             "Exact : -o → -i est la terminaison masculine régulière par excellence."),
            ("B", "Les noms féminins singuliers en -A forment régulièrement leur pluriel en -E (ex. « ragazza → ragazze », « scarpa → scarpe »).",
             "Exact : -a → -e est la terminaison féminine régulière."),
            ("C", "Les noms singuliers en -E (qu'ils soient masculins ou féminins) forment leur pluriel en -I (ex. « studente → studenti », « attrice → attrici », « cane → cani »).",
             "Exact : au singulier -e peut être masculin ou féminin, mais son pluriel est toujours en -i !"),
            ("D", "Les noms accentués sur la dernière syllabe (« parole tronche » comme « città », « virtù », « caffè ») ainsi que les noms en -I (« crisi », « analisi ») sont invariables au pluriel.",
             "Exact : on dit la città → le città, il caffè → i caffè, la crisi → le crisi."),
            ("E", "En italien, comme en français et en anglais, le pluriel régulier des noms se forme en ajoutant un -S final.",
             "Faux : l'italien ne forme jamais son pluriel par ajout de -s, mais par changement de la voyelle finale (-i ou -e).")
        ],
        ["A", "B", "C", "D"],
        "En italien, le pluriel se marque par l'alternance vocalique (-o → -i au masculin ; -a → -e au féminin ; -e → -i pour les deux genres), tandis que les noms tronchi (città, virtù, caffè) et les noms en -i (crisi, analisi) restent invariables."
    ),
    make_qcm(
        12, DOC_CH2, SRC_CH2, 12,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Certains noms italiens se terminent par -A au singulier mais sont de genre masculin. Quel est alors leur pluriel, et lesquels des exemples suivants sont exacts ?",
        [
            ("A", "il problema → i problemi",
             "Exact : problema est un nom masculin en -a, son pluriel est donc en -i (i problemi)."),
            ("B", "il giornalista → i giornalisti",
             "Exact : dans l'Esercizio 3 (n°8), il giornalista devient au pluriel masculin i giornalisti."),
            ("C", "il collega → i colleghi",
             "Exact : collega au masculin prend le pluriel -i avec ajout d'un h pour conserver le son dur [g] : i colleghi."),
            ("D", "il duca → i duchi",
             "Exact : duca (masculin en -ca) conserve le son [k] au pluriel masculin : i duchi."),
            ("E", "il problema → le probleme",
             "Faux : problema étant masculin, il garde le genre masculin au pluriel et prend la désinence -i (i problemi).")
        ],
        ["A", "B", "C", "D"],
        "Selon le tableau 2.3 (p. 13) et l'Esercizio 3 (p. 16/60), les noms en -a qui sont masculins forment leur pluriel en -i (et en -chi/-ghi s'ils finissent par -ca/-ga) : il problema → i problemi, il giornalista → i giornalisti, il collega → i colleghi, il duca → i duchi."
    ),
    make_qcm(
        13, DOC_CH2, SRC_CH2, 13,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Comment les noms féminins terminés par -CA et -GA forment-ils leur pluriel en italien ?",
        [
            ("A", "Ils prennent toujours la terminaison -CHE et -GHE afin de conserver le son dur [k] ou [g] du singulier.",
             "Exact : contrairement aux noms en -co/-go qui hésitent entre deux pluriels, les féminins en -ca/-ga font toujours -che/-ghe."),
            ("B", "la banca → le banche",
             "Exact : banca conserve le son [k] devant -e grâce au h : le banche."),
            ("C", "l'amica → le amiche",
             "Exact : l'amica devient au pluriel le amiche (avec l'article le sans élision et -che)."),
            ("D", "la cronaca → le cronace",
             "Faux : sans h, « cronace » se prononcerait [tʃe] ; le pluriel correct donné p. 13 est le cronache."),
            ("E", "la collega (fém.) → le colleghe",
             "Exact : au féminin singulier la collega donne le colleghe (tandis qu'au masculin il collega donne i colleghi).")
        ],
        ["A", "B", "C", "E"],
        "Les noms en -ca/-ga conservent systématiquement leur consonne vélaire dure [k]/[g] au pluriel : -che/-ghe s'ils sont féminins (banca → banche, cronaca → cronache, amica → amiche), -chi/-ghi s'ils sont masculins (collega → colleghi, duca → duchi)."
    ),
    make_qcm(
        14, DOC_CH2, SRC_CH2, 14,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "À propos du pluriel des noms masculins en -CO et -GO (et de leurs exceptions signalées p. 13), lesquels des couples singulier/pluriel suivants sont exacts ?",
        [
            ("A", "il gioco → i giochi  ;  l'elenco → gli elenchi",
             "Exact : l'accent tonique étant sur l'avant-dernière syllabe (giò-co, e-lèn-co), le pluriel se fait régulièrement en -chi."),
            ("B", "il medico → i medici  ;  il sindaco → i sindaci",
             "Exact : l'accent tonique étant sur l'antépénultième syllabe (mè-di-co, sìn-da-co), le pluriel se fait régulièrement en -ci."),
            ("C", "l'amico → gli amici (exception)",
             "Exact : bien qu'accentué sur l'avant-dernière syllabe (a-mì-co), amico fait exception et donne gli amici !"),
            ("D", "l'incarico → gli incarichi  ;  l'obbligo → gli obblighi  ;  il profugo → i profughi (exceptions)",
             "Exact : bien qu'accentués sur l'antépénultième syllabe, ces trois mots font exception dans le tableau p. 13 et prennent -chi/-ghi."),
            ("E", "l'amico → gli amichi",
             "Faux : « amichi » est incorrect ; le pluriel masculin est gli amici (tandis que le féminin est le amiche).")
        ],
        ["A", "B", "C", "D"],
        "Règle des noms en -co/-go (p. 13) : accent sur l'avant-dernière syllabe → -chi/-ghi (gioco/giochi, elenco/elenchi, exception : amico/amici) ; accent sur l'antépénultième → -ci/-gi (sindaco/sindaci, medico/medici, exceptions : incarico/incarichi, obbligo/obblighi, profugo/profughi)."
    ),
    make_qcm(
        15, DOC_CH2, SRC_CH2, 15,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Quelle distinction le cours établit-il pour le pluriel des noms masculins se terminant par « -logo » ?",
        [
            ("A", "Ils font leur pluriel en « -loghi » lorsqu'ils désignent des choses (ex. « il dialogo → i dialoghi »).",
             "Exact : pour les choses/objets abstraits en -logo, on garde le son dur avec -loghi (dialogo → dialoghi)."),
            ("B", "Ils font leur pluriel en « -logi » lorsqu'ils désignent des personnes ou professions (ex. « lo psicologo → gli psicologi »).",
             "Exact : pour les spécialistes/personnes en -logo, le pluriel est en -logi (lo psicologo → gli psicologi)."),
            ("C", "« lo psicologo » devient au pluriel « i psicologhi ».",
             "Faux : double erreur ! Devant ps- il faut l'article « gli » (et non i), et s'agissant d'une personne, la finale est -logi : gli psicologi."),
            ("D", "Tous les noms en « -logo » sont invariables au pluriel.",
             "Faux : aucun nom en -logo n'est invariable ; ils alternent entre -loghi (choses) et -logi (personnes)."),
            ("E", "« il dialogo » devient au pluriel « i dialogi ».",
             "Faux : dialogo désignant une chose et non une personne, son pluriel est i dialoghi.")
        ],
        ["A", "B"],
        "Le tableau 2.3 (p. 13) distingue clairement : -logo → -loghi si ce sont des choses (dialogo → dialoghi) et -logo → -logi si ce sont des personnes (lo psicologo → gli psicologi)."
    ),
    make_qcm(
        16, DOC_CH2, SRC_CH2, 16,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Parmi les pluriels suivants de noms féminins en -CIA et -GIA, lesquels respectent parfaitement la règle orthographique italienne ?",
        [
            ("A", "la valigia → le valigie  ;  la camicia → le camicie  ;  la ciliegia → le ciliegie",
             "Exact : lorsque -cia/-gia est précédé d'une voyelle (i ou e), on conserve le i au pluriel (-cie / -gie)."),
            ("B", "la mancia → le mance  ;  la pioggia → le piogge  ;  la freccia → le frecce",
             "Exact : lorsque -cia/-gia (non accentué) est précédé d'une consonne (n, g, c), le i disparaît au pluriel (-ce / -ge)."),
            ("C", "la farmacia → le farmacie  ;  la bugia → le bugie",
             "Exact : lorsque le i de -cìa / -gìa porte l'accent tonique, il est bien entendu conservé au pluriel (-cie / -gie)."),
            ("D", "la freccia → le freccie",
             "Faux : dans freccia, -cia est précédé d'une consonne (cc), donc l'Esercizio 3 corrige : la freccia → le frecce."),
            ("E", "la pioggia → le pioggie",
             "Faux : -gia étant précédé d'une consonne (gg), le i tombe au pluriel : le piogge.")
        ],
        ["A", "B", "C"],
        "Règle empirique des noms en -cia/-gia (p. 13 & Esercizio 3 p. 60) : voyelle avant -cia/-gia (ou ì tonique) → on garde le i (-cie/-gie : valigie, camicie, ciliegie, farmacie, bugie) ; consonne avant -cia/-gia → on perd le i (-ce/-ge : mance, piogge, frecce)."
    ),
    make_qcm(
        17, DOC_CH2, SRC_CH2, 17,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Comment forme-t-on le pluriel des noms masculins se terminant par -IO en italien ?",
        [
            ("A", "Lorsque le -i- n'est pas accentué, le pluriel s'écrit avec un seul -i : « il figlio → i figli », « il bacio → i baci ».",
             "Exact : -io non accentué perd son -o sans doubler le -i."),
            ("B", "Dans l'Esercizio 3, « il dizionario » donne « i dizionari » et « il lampadario » donne « i lampadari ».",
             "Exact : dans dizionàrio et lampadàrio, le -i- final n'est pas tonique, d'où un seul -i au pluriel."),
            ("C", "Lorsque le -ì- de -ìo porte l'accent tonique, le pluriel conserve deux -i (-ii) : « lo zio → gli zii », « il pendio → i pendii ».",
             "Exact : dans zìo et pendìo, le ì est accentué, ce qui impose -ii au pluriel (gli zii, i pendii)."),
            ("D", "Tous les mots en -io prennent obligatoirement deux -ii au pluriel (ex. « i dizionarii »).",
             "Faux : seuls les mots où le -ì- porte l'accent tonique (zìo → zii, pendìo → pendii) prennent -ii."),
            ("E", "« lo zio » a pour pluriel « i zi ».",
             "Faux : devant z, l'article pluriel est « gli », et comme le ì de zio est tonique, le pluriel est « gli zii ».")
        ],
        ["A", "B", "C"],
        "Il faut distinguer -io atone → -i (figlio/figli, bacio/baci, dizionario/dizionari, lampadario/lampadari) et -ìo tonique → -ii (lo zio → gli zii, il pendio → i pendii)."
    ),
    make_qcm(
        18, DOC_CH2, SRC_CH2, 18,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Parmi les noms irréguliers figurant dans le tableau 2.3 (p. 13), lesquels changent même de genre (masculin au singulier → féminin en -a au pluriel) ou présentent une forme irrégulière exacte ?",
        [
            ("A", "l'uomo → gli uomini",
             "Exact : uomo a le pluriel masculin irrégulier gli uomini (avec l'article gli devant voyelle)."),
            ("B", "l'uovo → le uova",
             "Exact : il/l'uovo (masculin singulier) devient féminin pluriel en -a : le uova !"),
            ("C", "il braccio → le braccia  ;  il paio → le paia",
             "Exact : il braccio (le bras) et il paio (la paire) deviennent féminins au pluriel : le braccia, le paia."),
            ("D", "il dio → gli dei  ;  il bue → i buoi",
             "Exact : dio a le pluriel irrégulier gli dei (avec l'article irrégulier gli !) et bue donne i buoi."),
            ("E", "l'uomo → gli uomi",
             "Faux : « uomi » n'existe pas ; le pluriel de l'uomo est gli uomini.")
        ],
        ["A", "B", "C", "D"],
        "Les six pluriels irréguliers incontournables du tableau p. 13 sont : l'uomo → gli uomini, il bue → i buoi, il dio → gli dei, ainsi que les trois noms masculins devenant féminins en -a au pluriel : il paio → le paia, l'uovo → le uova, il braccio → le braccia."
    ),
    make_qcm(
        19, DOC_CH2, SRC_CH2, 19,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Devant lesquels des noms masculins singuliers suivants doit-on employer l'article défini « LO » (et non « IL » ni « L' ») ?",
        [
            ("A", "studente",
             "Exact : devant s + consonne (« s impura » : st-), on emploie obligatoirement lo : lo studente."),
            ("B", "zaino",
             "Exact : devant z-, on emploie lo : lo zaino (ainsi que lo zoo)."),
            ("C", "psicologo",
             "Exact : devant ps- (comme devant gn, x, y), on emploie lo : lo psicologo."),
            ("D", "libro",
             "Faux : libro commence par une consonne simple (l-), il prend donc l'article il : il libro."),
            ("E", "orologio",
             "Faux : orologio commence par une voyelle, il prend donc l'article élidé l' : l'orologio.")
        ],
        ["A", "B", "C"],
        "L'article défini masculin singulier LO s'emploie devant les mots commençant par s + consonne (lo studente), z (lo zaino, lo zoo), ps (lo psicologo), gn (lo gnomo), x et y (lo yogurt)."
    ),
    make_qcm(
        20, DOC_CH2, SRC_CH2, 20,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Quelles règles gouvernent les articles définis au pluriel (« I », « GLI », « LE ») en italien ?",
        [
            ("A", "« LE » est l'unique article défini féminin pluriel, quelle que soit la première lettre du nom, et ne s'élide jamais devant voyelle (ex. « le amiche », « le università »).",
             "Exact : au pluriel, on n'écrit jamais l' ! Tous les féminins pluriels prennent le : le ragazze, le amiche, le università, le automobili."),
            ("B", "« GLI » est le pluriel à la fois de « lo » et de « l' » (masculin) : on l'utilise devant voyelle, s + consonne, z, ps, gn, x, y.",
             "Exact : l'amico → gli amici, l'albero → gli alberi, l'occhio → gli occhi, lo studente → gli studenti, lo zio → gli zii."),
            ("C", "« I » est le pluriel de « il » et s'emploie devant un nom masculin pluriel commençant par une consonne simple (ex. « i ragazzi », « i libri », « i bambini »).",
             "Exact : il ragazzo → i ragazzi, il libro → i libri."),
            ("D", "Devant un nom féminin pluriel commençant par une voyelle, on utilise « GLI » (ex. « gli amiche »).",
             "Faux : gli est strictement masculin ! Au féminin pluriel devant voyelle, on emploie toujours le : le amiche."),
            ("E", "Devant un nom masculin pluriel commençant par une voyelle, on garde « L' » (ex. « l'amici »).",
             "Faux : l' ne s'utilise qu'au singulier ; au masculin pluriel devant voyelle, on emploie gli (gli amici, gli uomini).")
        ],
        ["A", "B", "C"],
        "Tableau 2.4 (p. 14) : I est le pluriel de IL (consonne simple) ; GLI est le pluriel de LO et de L' masculin (voyelle, s+cons., z, ps, gn, x, y) ; LE est le seul pluriel de LA et de L' féminin (même devant voyelle : le amiche, le università)."
    ),
    make_qcm(
        21, DOC_CH2, SRC_CH2, 21,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "D'après l'Esercizio 1 du Chapitre 2, lesquelles des associations « article défini + nom » suivantes sont grammaticalement correctes ?",
        [
            ("A", "Gli occhi sono verdi.",
             "Exact : occhio est un nom masculin commençant par une voyelle (l'occhio → gli occhi)."),
            ("B", "L'università è lontana.",
             "Exact : università est un nom féminin singulier commençant par une voyelle → l'università (et au pluriel : le università)."),
            ("C", "Lo zoo è interessante.",
             "Exact : zoo est un nom masculin singulier commençant par z- → lo zoo."),
            ("D", "Gli alberi sono alti.",
             "Exact : albero est masculin et commence par une voyelle (l'albero → gli alberi)."),
            ("E", "I studenti sono bravi.",
             "Faux : devant s + consonne (st-), l'article masculin pluriel est obligatoirement gli : Gli studenti sono bravi.")
        ],
        ["A", "B", "C", "D"],
        "Corrigé officiel de l'Esercizio 1 (p. 59) : Gli occhi sono verdi (n°20), L'università è lontana (n°10), Lo zoo è interessante (n°18), Gli alberi sono alti (n°19) — tandis que studente prend lo au singulier et gli au pluriel (Gli studenti)."
    ),
    make_qcm(
        22, DOC_CH2, SRC_CH2, 22,
        "Ch. 2 (2.1-2.2) Genre du nom, terminaisons et noms invariables",
        "Dans l'Esercizio 2 sur l'accord nom/adjectif (p. 15-16 & corrigé p. 59-60), quelles phrases présentent un accord exact ?",
        [
            ("A", "Le studentesse sono simpatiche.",
             "Exact : studentesse est féminin pluriel ; simpatico (-co) prend le féminin pluriel en -che : simpatiche."),
            ("B", "Le macchine sono veloci.",
             "Exact : veloce est un adjectif en -e (identique au masculin et au féminin singulier), dont le pluriel est en -i pour les deux genres : veloci !"),
            ("C", "Le amiche sono leali.",
             "Exact : leale est un adjectif en -e ; au féminin pluriel il devient leali (et jamais *leale)."),
            ("D", "La ragazza è gentile  ;  Il ragazzo è intelligente.",
             "Exact : gentile et intelligente se terminent en -e au singulier aussi bien au masculin qu'au féminin."),
            ("E", "Le finestre sono puliti.",
             "Faux : la finestra → le finestre est féminin pluriel, donc l'adjectif pulito doit s'accorder en -e : Le finestre sono pulite.")
        ],
        ["A", "B", "C", "D"],
        "Les adjectifs du 1er type (-o/-a) ont 4 formes (pulito, pulita, puliti, pulite ; simpatico, simpatica, simpatici, simpatiche), alors que ceux en -e (gentile, intelligente, veloce, grande, elegante, leale) n'en ont que 2 : -e au singulier (masc./fém.) et -i au pluriel (masc./fém.)."
    ),
    make_qcm(
        23, DOC_CH2, SRC_CH2, 23,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Attention au piège de l'apostrophe avec l'article indéfini en italien ! Lesquelles des formes suivantes sont exactes ?",
        [
            ("A", "un amico francese",
             "Exact : au masculin devant voyelle, on écrit TOUJOURS « un » SANS apostrophe (un amico, un orologio, un albero)."),
            ("B", "un'amica italiana",
             "Exact : « un' » AVEC apostrophe s'emploie exclusivement devant un nom FÉMININ commençant par une voyelle (un'amica, un'isola, un'università)."),
            ("C", "un'orologio elegante",
             "Faux : orologio étant masculin, il est interdit de mettre une apostrophe ! Le corrigé de l'Esercizio 4 (n°12) donne : Un orologio elegante."),
            ("D", "uno psicologo  ;  uno zaino  ;  uno gnomo  ;  uno yogurt",
             "Exact : devant ps-, z-, gn-, y- (et s + consonne : uno studente), l'article indéfini masculin est « uno »."),
            ("E", "una isola italiana",
             "Faux : devant une voyelle au féminin singulier, una s'élide en un' : Un'isola italiana (Esercizio 4, n°7).")
        ],
        ["A", "B", "D"],
        "Règle d'or de l'article indéfini (p. 17) : UN s'emploie devant un nom masculin commençant par une consonne simple OU une voyelle (sans apostrophe : un libro, un amico, un orologio) ; UN' avec apostrophe est réservé au féminin devant voyelle (un'amica, un'isola, un'università)."
    ),
    make_qcm(
        24, DOC_CH2, SRC_CH2, 24,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Que précise le cours (section 2.5, p. 17) au sujet du pluriel des articles indéfinis en italien ?",
        [
            ("A", "Les articles indéfinis « un, uno, una, un' » ne s'emploient qu'au singulier.",
             "Exact : il n'existe pas de forme plurielle directe de un/una."),
            ("B", "Au pluriel, on utilise soit l'absence d'article, soit des articles partitifs : « dei », « degli » ou « delle ».",
             "Exact : ex. Ci sono dei problemi (il y a des problèmes), degli studenti, delle ragazze."),
            ("C", "Le pluriel de « un / una » est « uni / une » devant tous les noms pluriels.",
             "Faux : « uni / une » ne s'utilise pas comme article indéfini pluriel ; on omet l'article ou on emploie dei / degli / delle."),
            ("D", "« degli » correspond au masculin pluriel devant voyelle, s + consonne, z, ps, gn, x, y, et « delle » au féminin pluriel.",
             "Exact : les partitifs dei, degli, delle suivent exactement la distribution des articles définis pluriels i, gli, le.")
        ],
        ["A", "B", "D"],
        "En italien (section 2.5, p. 17), un, uno, una et un' n'existent qu'au singulier. Au pluriel, pour traduire « des », on emploie soit zéro article, soit les partitifs dei (masc. pl. de il), degli (masc. pl. de lo/l') et delle (fém. pl. de la/l')."
    ),

    # =========================================================================
    # CHAPITRE 3 : PRESENTARSI ! PRONOMI, ESSERE & AVERE (11 QCM : 25 à 35)
    # =========================================================================
    make_qcm(
        25, DOC_CH3, SRC_CH3, 25,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Quelles formules sont grammaticalement exactes et idiomatiques pour se présenter en italien (Chapitre 3) ?",
        [
            ("A", "Io sono Lina.  /  Mi chiamo Elisa.",
             "Exact : pour donner son prénom, on utilise « Io sono... » (verbe essere) ou « Mi chiamo... » (verbe réfléchi chiamarsi)."),
            ("B", "Ho diciannove anni.  /  Hai vent'anni?",
             "Exact : comme en français, on exprime toujours l'âge avec l'auxiliaire avere (avoir) en italien."),
            ("C", "Sono venti anni.",
             "Faux : calque de l'anglais (« I am twenty ») ; en italien il faut impérativement le verbe avere : Ho venti anni / Ho vent'anni."),
            ("D", "Sono studente (masc.)  /  Sono studentessa (fém.).",
             "Exact : devant la profession ou le statut après essere, on n'emploie pas d'article indéfini : Sono studente / Sono studentessa."),
            ("E", "Anch'io sono studentessa all'università.",
             "Exact : formule du dialogue Lina & Tom p. 19 (« Moi aussi, je suis étudiante à l'université »).")
        ],
        ["A", "B", "D", "E"],
        "Pour se présenter (p. 19-20) : Io sono... / Mi chiamo... ; nationalité et statut avec essere sans article (Sono canadese, Sono spagnola, Sono studente/studentessa) ; âge obligatoirement avec avere (Ho vent'anni, Ho ventidue anni)."
    ),
    make_qcm(
        26, DOC_CH3, SRC_CH3, 26,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Parmi les salutations et questions suivantes, lesquelles relèvent spécifiquement du registre FORMEL (vouvoiement de politesse) ?",
        [
            ("A", "Buongiorno.  /  Buonasera.",
             "Exact : Buongiorno (jusqu'à l'après-midi) et Buonasera (bonsoir) sont les salutations formelles de référence."),
            ("B", "Come si chiama?",
             "Exact : « Comment vous appelez-vous ? » (3e personne du singulier correspondant au Lei de politesse)."),
            ("C", "Come ti chiami?  /  Come stai?",
             "Faux : ti chiami et stai sont à la 2e personne du singulier (tu) et relèvent du registre informel."),
            ("D", "Come sta?  /  E Lei?",
             "Exact : « Comment allez-vous ? » et « Et vous ? » utilisent la 3e personne du singulier et le pronom Lei avec majuscule."),
            ("E", "Ciao!",
             "Faux : Ciao ! (« Salut ! », à l'arrivée comme au départ) appartient exclusivement au registre informel.")
        ],
        ["A", "B", "D"],
        "Registre informel (tu) : Ciao!, Come ti chiami?, Come stai?, E tu? — Registre formel (Lei) : Buongiorno, Buonasera, Come si chiama?, Come sta?, E Lei?"
    ),
    make_qcm(
        27, DOC_CH3, SRC_CH3, 27,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Quelles expressions italiennes permettent de prendre congé (« au revoir / à bientôt / bonne journée »), et quelle est leur nuance exacte selon le cours (p. 20) ?",
        [
            ("A", "« A presto! » signifie « À bientôt ! » et « A domani! » signifie « À demain ! ».",
             "Exact : deux formules très courantes pour prendre congé (cf. dialogue Lina & Tom : Allora, a presto!)."),
            ("B", "« Ci vediamo! » signifie « On se voit bientôt ! ».",
             "Exact : littéralement « nous nous voyons », utilisé pour dire « à plus / on se voit bientôt ! »."),
            ("C", "« Arrivederci » signifie « Au revoir » (courant), tandis que « ArrivederLa » est une formule d'au revoir très formelle.",
             "Exact : le -La majuscule dans ArrivederLa renvoie à la personne vouvoyée (Lei) dans un registre très soutenu."),
            ("D", "« Buona giornata! » signifie « Bonne journée ! » et « Buona serata! » signifie « Bonne soirée ! ».",
             "Exact : on utilise Buona giornata / Buona serata en prenant congé (alors que Buongiorno / Buonasera servent surtout en saluant)."),
            ("E", "« Piacere! » s'emploie uniquement au moment de partir pour dire « Bon voyage ! ».",
             "Faux : « Piacere! » signifie « Enchanté(e) ! » et se dit lors des présentations, pas pour souhaiter bon voyage.")
        ],
        ["A", "B", "C", "D"],
        "Toutes les formules de prise de congé de la p. 20 sont à connaître : Ciao!, A presto!, A domani!, Ci vediamo!, Arrivederci, ArrivederLa (très formel), Buona giornata!, Buona serata! — tandis que Piacere! signifie « Enchanté(e) ! »."
    ),
    make_qcm(
        28, DOC_CH3, SRC_CH3, 28,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Dans le dialogue d'ouverture du Chapitre 3 entre Lina et Tom à Milan (p. 19), quelles informations et tournures sont exactes ?",
        [
            ("A", "Tom dit « No, non sono italiano. Sono canadese » : l'adjectif « canadese » en -e vaut aussi bien pour le masculin que pour le féminin singulier.",
             "Exact : canadese (comme francese) se termine par -e au masculin comme au féminin singulier, alors que spagnolo/spagnola varie (-o/-a)."),
            ("B", "Pour dire « vingt ans », Tom élide la voyelle finale devant « anni » : « Hai vent'anni? », tandis qu'on écrit « diciannove anni » et « ventidue anni ».",
             "Exact : venti s'élide fréquemment en vent'anni à l'oral et à l'écrit."),
            ("C", "Pour exprimer « moi aussi », Lina utilise la forme élidée « Anch'io » (« Anch'io sono studentessa all'università »).",
             "Exact : anche + io s'élide couramment en anch'io."),
            ("D", "En italien, les adjectifs de nationalité (« italiano », « canadese », « spagnola », « francese ») s'écrivent sans majuscule.",
             "Exact : contrairement à l'anglais (et au nom d'habitant en français), l'italien n'écrit pas de majuscule aux nationalités.")
        ],
        ["A", "B", "C", "D"],
        "Le dialogue p. 19 illustre plusieurs points clés : négation « non sono », nationalités sans majuscule (italiano/a, spagnola, canadese), âge avec avere (vent'anni, diciannove anni, ventidue anni) et élision anch'io."
    ),
    make_qcm(
        29, DOC_CH3, SRC_CH3, 29,
        "Ch. 3 (3.1) Pronoms personnels sujets et Lei de politesse",
        "En italien, le pronom personnel sujet (« io, tu, lui, lei, noi, voi, loro ») est très souvent omis (« Parlo italiano », « Sei stanco »). Dans quels cas le cours (p. 21) indique-t-il qu'on l'exprime explicitement ?",
        [
            ("A", "Pour insister sur la personne qui accomplit l'action ou la clarifier.",
             "Exact : l'emphase sur l'auteur de l'action justifie l'emploi du pronom sujet."),
            ("B", "Pour éviter une ambiguïté lorsque le contexte ou la forme verbale ne suffit pas.",
             "Exact : par exemple quand deux personnes partagent une même terminaison ou que le référent est incertain."),
            ("C", "Pour marquer un contraste entre deux sujets (ex. « Io vado al cinema, ma lui resta a casa » ; « Lei parla inglese, ma tu no »).",
             "Exact : ce sont exactement les exemples donnés p. 21 du polycopié !"),
            ("D", "Obligatoirement devant tout verbe conjugué commençant par une voyelle (ex. « Io abito », « Tu hai »).",
             "Faux : l'initiale vocalique du verbe n'impose nullement le pronom sujet ; on dit très naturellement « Abito a Roma » ou « Hai fame? ».")
        ],
        ["A", "B", "C"],
        "Comme la désinence verbale indique déjà la personne en italien, le pronom sujet est normalement omis, sauf pour : 1) insister/clarifier qui fait l'action, 2) lever une ambiguïté, ou 3) marquer un contraste entre sujets."
    ),
    make_qcm(
        30, DOC_CH3, SRC_CH3, 30,
        "Ch. 3 (3.1) Pronoms personnels sujets et Lei de politesse",
        "Comment fonctionne le vouvoiement de politesse envers une seule personne en italien (section 3.1, p. 21-22) ?",
        [
            ("A", "On utilise le pronom « Lei » (écrit avec une majuscule pour le distinguer de « lei » = « elle »).",
             "Exact : Lei avec majuscule est le pronom de politesse singulier (masculin comme féminin)."),
            ("B", "Le verbe s'accorde à la 3e personne du singulier (ex. « Lei parla molto bene l'italiano », « Lei ha un cane o un gatto? »).",
             "Exact : contrairement au français qui utilise la 2e personne du pluriel (« vous parlez »), l'italien conjugue à la 3e personne du singulier !"),
            ("C", "Le pronom « Voi » sert quant à lui à s'adresser à plusieurs personnes (« vous » pluriel : « Voi siete di Napoli? »).",
             "Exact : voi est la 2e personne du pluriel."),
            ("D", "Avec « Lei » de politesse, on conjugue le verbe en « -ate / -ete / -ite » comme en français (ex. « Lei parlate »).",
             "Faux : « *Lei parlate » est une faute grave ; avec Lei on emploie toujours la 3e personne du singulier : Lei parla, Lei è, Lei ha.")
        ],
        ["A", "B", "C"],
        "Différence essentielle avec le français : en italien, le vouvoiement d'une seule personne se fait avec « Lei » + verbe à la 3e personne du singulier (Lei è, Lei ha, Lei parla), tandis que « Voi » + 2e personne du pluriel (voi siete, voi avete, voi parlate) s'adresse à un groupe."
    ),
    make_qcm(
        31, DOC_CH3, SRC_CH3, 31,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Quelles particularités de la conjugaison de l'auxiliaire « essere » au présent de l'indicatif faut-il retenir ?",
        [
            ("A", "La 1re personne du singulier (« io sono ») et la 3e personne du pluriel (« loro sono ») ont exactement la même forme.",
             "Exact : sono signifie à la fois « je suis » et « ils/elles sont » selon le sujet ou l'accord de l'adjectif (sono stanco vs sono simpatici)."),
            ("B", "La 3e personne du singulier s'écrit obligatoirement avec un accent grave : « lui/lei è ».",
             "Exact : l'accent grave distingue le verbe « è » (il/elle est) de la conjonction « e » (et)."),
            ("C", "Les formes des trois personnes du pluriel sont : « noi siamo », « voi siete », « loro sono ».",
             "Exact : siamo, siete, sono."),
            ("D", "La 2e personne du singulier est « tu es » ou « tu ès ».",
             "Faux : la 2e personne du singulier en italien est « tu sei » (qui est aussi homonyme du chiffre 6, sei).")
        ],
        ["A", "B", "C"],
        "Conjugaison complète de essere au présent (p. 22) : io sono, tu sei, lui/lei è (avec accent grave obligatoire !), noi siamo, voi siete, loro sono."
    ),
    make_qcm(
        32, DOC_CH3, SRC_CH3, 32,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Dans la conjugaison du verbe « avere » (avoir) au présent de l'indicatif, quelles formes comportent un H initial muet ?",
        [
            ("A", "io ho",
             "Exact : « ho » prend un h pour se distinguer de « o » (ou)."),
            ("B", "tu hai  ;  lui/lei ha",
             "Exact : « hai » se distingue de la préposition contractée « ai » (aux), et « ha » se distingue de la préposition « a » (à)."),
            ("C", "noi abbiamo",
             "Faux : la 1re personne du pluriel s'écrit « abbiamo » SANS h !"),
            ("D", "voi avete",
             "Faux : la 2e personne du pluriel s'écrit « avete » SANS h !"),
            ("E", "loro hanno",
             "Exact : « hanno » prend un h initial (et deux n) pour se distinguer du nom « anno » (année).")
        ],
        ["A", "B", "E"],
        "Seules 4 formes sur 6 de avere au présent prennent un h orthographique muet : io ho, tu hai, lui/lei ha et loro hanno. En revanche, noi abbiamo et voi avete s'écrivent sans h !"
    ),
    make_qcm(
        33, DOC_CH3, SRC_CH3, 33,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Dans lesquels des cas suivants emploie-t-on l'auxiliaire « avere » (et non « essere ») en italien ?",
        [
            ("A", "Pour exprimer l'âge : « Maria ha ventidue anni. »",
             "Exact : avere sert à indiquer l'âge (p. 23)."),
            ("B", "Pour exprimer la faim et la soif : « Tu hai fame? », « Io non ho sete. »",
             "Exact : avere fame (avoir faim) et avere sete (avoir soif), cf. Esercizio 5 n°2 et n°8."),
            ("C", "Pour parler de la possession et de la famille : « Noi abbiamo una casa grande », « Tu hai due fratelli ».",
             "Exact : avere exprime la possession, la famille et les caractéristiques physiques (« Lucia ha gli occhi azzurri »)."),
            ("D", "Pour indiquer la nationalité et la ville d'origine : « Io ho italiana », « Voi avete di Napoli ».",
             "Faux : la nationalité, l'origine, la profession, l'état et le lieu s'expriment avec essere : Io sono italiana, Voi siete di Napoli?"),
            ("E", "Pour exprimer la fatigue ou la joie : « Io ho stanco », « Voi avete allegri ».",
             "Faux : stanco et allegri sont des adjectifs d'état construits avec essere : Io sono stanco, Voi siete allegri oggi! (Esercizio 5 n°11 & 13).")
        ],
        ["A", "B", "C"],
        "Répartition des emplois (p. 22-23 & Esercizio 5) : ESSERE s'emploie pour la profession, la nationalité, l'origine (di Napoli), l'état (stanco, allegri, simpatici) et le lieu (a casa, a Roma) ; AVERE s'emploie pour l'âge, la possession, la famille, les traits physiques et les sensations avere fame / avere sete."
    ),
    make_qcm(
        34, DOC_CH3, SRC_CH3, 34,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Lesquelles des phrases suivantes issues de l'Esercizio 5 (p. 23 & corrigé p. 61) sont correctement conjuguées ?",
        [
            ("A", "Noi siamo studenti di francese.",
             "Exact : essere à la 1re personne du pluriel → siamo."),
            ("B", "Carlo è a casa.",
             "Exact : localisation à la 3e personne du singulier avec essere → è (avec accent grave)."),
            ("C", "Loro hanno molti amici.",
             "Exact : possession/entourage à la 3e personne du pluriel avec avere → hanno."),
            ("D", "Tu sei intelligente e gentile.",
             "Exact : qualités personnelles à la 2e personne du singulier avec essere → sei."),
            ("E", "Noi aviamo una casa grande.",
             "Faux : « *aviamo » n'existe pas ! La 1re personne du pluriel de avere est « abbiamo » (Noi abbiamo una casa grande).")
        ],
        ["A", "B", "C", "D"],
        "Attention à la forme irrégulière « noi abbiamo » (avec deux b, jamais *aviamo). Les autres phrases (siamo, è, hanno, sei) correspondent exactement au corrigé de l'Esercizio 5 p. 61."
    ),
    make_qcm(
        35, DOC_CH3, SRC_CH3, 35,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Vous rencontrez pour la première fois votre professeur d'italien l'après-midi ou en début de soirée et souhaitez le saluer poliment, lui demander comment il va, puis prendre congé très formellement. Quelle séquence choisissez-vous ?",
        [
            ("A", "Ciao! Come stai? — Ci vediamo!",
             "Faux : ces trois formules sont familières/informelles (tutoiement entre amis)."),
            ("B", "Buonasera. Come sta? — ArrivederLa.",
             "Exact : Buonasera + Come sta? (3e pers. sing. de politesse) + ArrivederLa (au revoir très formel) respectent parfaitement le registre soutenu."),
            ("C", "Buonasera. Come stai? — A presto!",
             "Faux : « Come stai? » passe brusquement au tutoiement familier."),
            ("D", "Buongiorno. Come si chiami? — Ciao!",
             "Faux : « *Come si chiami » mélange le pronom réfléchi formel si et la désinence familière -i (il faut dire Come si chiama?), et Ciao! est familier."),
            ("E", "Buongiorno. Come sta? — Arrivederci / Buona giornata!",
             "Exact : si la rencontre a lieu jusqu'à l'après-midi, Buongiorno + Come sta? + Arrivederci (ou Buona giornata!) est également tout à fait poli et approprié.")
        ],
        ["B", "E"],
        "Face à un enseignant (registre formel), on emploie Buongiorno (jusqu'à l'après-midi) ou Buonasera, la 3e personne du singulier (Come sta?, Come si chiama?) et un congé poli (Arrivederci, ArrivederLa, Buona giornata! / Buona serata!)."
    ),

    # =========================================================================
    # CHAPITRE 4 : IL PRESENTE DELL'INDICATIVO (15 QCM : 36 à 50)
    # =========================================================================
    make_qcm(
        36, DOC_CH4, SRC_CH4, 36,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "En comparant les terminaisons du présent de l'indicatif des trois groupes réguliers (-ARE : parlare, -ERE : prendere, -IRE : dormire), quelles observations sont exactes ?",
        [
            ("A", "Les trois groupes ont exactement les mêmes terminaisons à trois personnes : « io → -o », « tu → -i » et « noi → -iamo ».",
             "Exact : parlo/prendo/dormo, parli/prendi/dormi, parliamo/prendiamo/dormiamo !"),
            ("B", "À la 3e personne du singulier (lui/lei), le 1er groupe (-ARE) se termine en « -a » (parla), tandis que les 2e et 3e groupes (-ERE et -IRE sans -isc-) se terminent en « -e » (prende, dorme).",
             "Exact : distinction cruciale entre -a (1er groupe) et -e (2e et 3e groupes)."),
            ("C", "À la 2e personne du pluriel (voi), la voyelle thématique de l'infinitif est conservée : « -ate » (parlate), « -ete » (prendete), « -ite » (dormite).",
             "Exact : voi permet toujours de reconnaître le groupe du verbe (-ate / -ete / -ite)."),
            ("D", "À la 3e personne du pluriel (loro), le 1er groupe fait « -ano » (parlano), tandis que les 2e et 3e groupes font « -ono » (prendono, dormono).",
             "Exact : parlano (-ano) vs prendono / dormono (-ono)."),
            ("E", "Les verbes en -ARE prennent la terminaison « -ono » à la 3e personne du pluriel (ex. « loro parlono »).",
             "Faux : « *parlono » est une erreur classique ; les verbes en -ARE font toujours -ano à la 3e personne du pluriel (loro parlano, cantano, abitano).")
        ],
        ["A", "B", "C", "D"],
        "Tableaux 4.1 (p. 24-25) : -o, -i, -iamo sont communs aux 3 groupes ; la 3e pers. sing. oppose -a (-ARE) à -e (-ERE/-IRE) ; la 2e pers. plur. distingue -ate / -ete / -ite ; la 3e pers. plur. oppose -ano (-ARE) à -ono (-ERE/-IRE)."
    ),
    make_qcm(
        37, DOC_CH4, SRC_CH4, 37,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Quelle règle orthographique s'applique au présent des verbes en -CARE et -GARE comme « giocare », « pagare » et « cercare » (p. 25 & Esercizio 6) ?",
        [
            ("A", "Ils ajoutent un « -h- » uniquement devant les terminaisons commençant par « -i » (c'est-à-dire à « tu » et à « noi ») afin de conserver le son dur [k] ou [g].",
             "Exact : devant -i et -iamo, on écrit -chi/-ghi et -chiamo/-ghiamo."),
            ("B", "On conjugue : « tu giochi, noi giochiamo » et « tu paghi, noi paghiamo ».",
             "Exact : exemples explicites de la remarque p. 25 (ainsi que « Noi cerchiamo il ristorante » dans l'Esercizio 6 n°10)."),
            ("C", "Aux autres personnes (io, lui/lei, voi, loro), on n'ajoute PAS de h : « io gioco, lui gioca, voi giocate, loro giocano ».",
             "Exact : devant -o et -a, c et g ont déjà le son dur [k]/[g] sans besoin de h (Esercizio 6 n°3 : Lui gioca a calcio)."),
            ("D", "Les verbes en -IARE comme « mangiare » et « viaggiare » doublent le -i à la 2e personne du singulier (« tu mangii », « tu viaggii »).",
             "Faux : comme le montre le corrigé de l'Esercizio 6 (n°2 et n°14, p. 61-62), on n'écrit qu'un seul -i : « Tu mangi una pizza », « Tu viaggi molto ».")
        ],
        ["A", "B", "C"],
        "Pour les verbes en -care/-gare (giocare, pagare, cercare), on intercale un -h- uniquement à tu et noi (giochi, giochiamo ; paghi, paghiamo ; cerchi, cerchiamo). En revanche, les verbes en -iare (mangiare, viaggiare, studiare) ne doublent pas le i : tu mangi, tu viaggi, tu studi."
    ),
    make_qcm(
        38, DOC_CH4, SRC_CH4, 38,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "D'après l'Esercizio 7 sur les verbes en -ERE (p. 26 & corrigé p. 62), lesquelles des phrases suivantes sont correctement conjuguées au présent ?",
        [
            ("A", "Io leggo un libro  ;  Tu leggi il giornale?",
             "Exact : leggere conserve deux g ; devant -o le son est dur [ggo] (io leggo), devant -i le son devient doux [ddʒi] (tu leggi)."),
            ("B", "Noi conosciamo Maria.",
             "Exact : conoscere donne io conosco [sko], tu conosci [ʃi], lui conosce [ʃe], noi conosciamo [ʃamo]."),
            ("C", "Voi correte ogni mattina?  ;  Loro vendono la macchina.",
             "Exact : correre (voi → -ete : correte) et vendere (loro → -ono : vendono) suivent le modèle régulier de prendere."),
            ("D", "Loro ricevono molti regali  ;  Lui perde le chiavi.",
             "Exact : ricevere → ricevono (-ono) et perdere → perde (-e)."),
            ("E", "Lei metta la giacca.",
             "Faux : mettere appartient au 2e groupe (-ERE) et non au 1er (-ARE) ; la 3e personne du singulier est donc en -e : « Lei mette la giacca » (n°24).")
        ],
        ["A", "B", "C", "D"],
        "Tous les verbes réguliers en -ERE de l'Esercizio 7 (leggere, scrivere, vivere, prendere, correre, vendere, vedere, chiudere, mettere, conoscere, credere, ricevere, perdere) prennent -o, -i, -e, -iamo, -ete, -ono."
    ),
    make_qcm(
        39, DOC_CH4, SRC_CH4, 39,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Comment fonctionne le deuxième sous-type de verbes du 3e groupe en -IRE (type « capire » avec ajout de « -isc- », p. 25) ?",
        [
            ("A", "Le suffixe « -isc- » s'insère entre le radical et la terminaison aux trois personnes du singulier (io, tu, lui/lei) et à la 3e personne du pluriel (loro).",
             "Exact : io capisco, tu capisci, lui/lei capisce, loro capiscono."),
            ("B", "Aux 1re et 2e personnes du pluriel (noi et voi), on n'ajoute JAMAIS « -isc- » : « noi capiamo », « voi capite ».",
             "Exact : piège majeur d'examen ! Noi et voi restent toujours réguliers sans -isc- (capiamo, capite ; preferiamo, preferite)."),
            ("C", "Parmi les verbes de l'Esercizio 8 qui suivent ce modèle en « -isc- », on trouve : finire, capire, preferire, pulire, spedire, costruire et obbedire.",
             "Exact : ce sont exactement les 7 verbes marqués « (verbe en -isc) » dans le corrigé officiel p. 62-63 (n°39 à 45) !"),
            ("D", "Les verbes « dormire », « partire », « sentire », « aprire », « seguire », « offrire », « servire » et « coprire » se conjuguent SANS « -isc- ».",
             "Exact : io dormo, tu parti, lui sente, noi apriamo, voi seguite, loro offrono, io servo, tu copri (Esercizio 8 n°31 à 38)."),
            ("E", "À la 2e personne du pluriel, « preferire » donne « voi preferiscite ».",
             "Faux : à voi, il n'y a jamais d'infixe -isc- ! L'Esercizio 8 (n°41, p. 62) corrige : « Voi preferite il vino rosso? ».")
        ],
        ["A", "B", "C", "D"],
        "Les verbes en -IRE se divisent en deux sous-groupes (p. 24-25 & 62-63) : 1) modèle dormire (sans -isc- : dormire, partire, sentire, aprire, seguire, offrire, servire, coprire) ; 2) modèle capire (avec -isc- à io/tu/lui-lei/loro mais JAMAIS à noi/voi : capire, finire, preferire, pulire, spedire, costruire, obbedire)."
    ),
    make_qcm(
        40, DOC_CH4, SRC_CH4, 40,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Lesquelles des formes verbales suivantes issues de l'Esercizio 8 (p. 27 & corrigé p. 62-63) sont exactes ?",
        [
            ("A", "Lei finisce presto.",
             "Exact : finire (type -isc-) à la 3e pers. sing. → finisce."),
            ("B", "Loro puliscono la casa.",
             "Exact : pulire (type -isc-) à la 3e pers. plur. → puliscono."),
            ("C", "Io spedisco una mail  ;  Tu costruisci una casa?",
             "Exact : spedire (1re sing. → spedisco) et costruire (2e sing. → costruisci)."),
            ("D", "Loro offriscono un caffè.",
             "Faux : offrire se conjugue SANS -isc- ! Le corrigé (n°36, p. 62) indique : « Loro offrono un caffè »."),
            ("E", "Lui obbedisce ai genitori  ;  Noi capiamo tutto.",
             "Exact : obbedire → obbedisce (3e sing.) et capire → capiamo (1re plur. sans -isc-).")
        ],
        ["A", "B", "C", "E"],
        "Attention à ne pas mettre -isc- sur offrire, aprire, partire, sentire, dormire, seguire, servire, coprire (loro offrono), et à bien l'employer sur finire, capire, preferire, pulire, spedire, costruire, obbedire (sauf à noi et voi)."
    ),
    make_qcm(
        41, DOC_CH4, SRC_CH4, 41,
        "Ch. 4 (4.2) Verbes irréguliers et modaux au présent",
        "Concernant les verbes irréguliers de mouvement et d'état au présent (« andare », « venire », « uscire », « stare » — tableau 4.2, p. 27), quelles conjugaisons sont entièrement exactes ?",
        [
            ("A", "andare (aller) : vado, vai, va, andiamo, andate, vanno",
             "Exact : radical en v- à io/tu/lui/loro (vado, vai, va, vanno), mais radical and- conservé à noi et voi (andiamo, andate) !"),
            ("B", "uscire (sortir) : esco, esci, esce, usciamo, uscite, escono",
             "Exact : alternance vocalique e- aux personnes accentuées sur le radical (esco, esci, esce, escono) et u- à noi et voi (usciamo, uscite) !"),
            ("C", "venire (venir) : vengo, vieni, viene, veniamo, venite, vengono",
             "Exact : g intercalaire à io et loro (vengo, vengono), diphtongue ie à tu et lui/lei (vieni, viene), formes régulières à noi/voi (veniamo, venite)."),
            ("D", "stare (rester / aller) : sto, stai, sta, stiamo, state, stanno",
             "Exact : noter en particulier noi stiamo et loro stanno (avec deux n, comme vanno, fanno, danno, sanno, hanno)."),
            ("E", "uscire (sortir) : esco, esci, esce, esciamo, escite, escono",
             "Faux : erreur très fréquente ! À noi et voi, uscire reprend son u- initial : « noi usciamo, voi uscite ».")
        ],
        ["A", "B", "C", "D"],
        "Dans andare et uscire, les personnes « noi » et « voi » (accentuées sur la terminaison) conservent le radical de l'infinitif : noi andiamo / voi andate (vs vado, vai, va, vanno) et noi usciamo / voi uscite (vs esco, esci, esce, escono)."
    ),
    make_qcm(
        42, DOC_CH4, SRC_CH4, 42,
        "Ch. 4 (4.2) Verbes irréguliers et modaux au présent",
        "Vérifiez les verbes irréguliers « fare » (faire), « dire » (dire), « sapere » (savoir) et « bere » (boire) dans le tableau 4.2 (p. 27). Quelles formes sont exactes ?",
        [
            ("A", "fare : faccio, fai, fa, facciamo, fate, fanno",
             "Exact : issue du latin facere, la conjugaison garde -cc- à io faccio et noi facciamo, et double le n à loro fanno."),
            ("B", "dire : dico, dici, dice, diciamo, dite, dicono",
             "Exact : issu de dicere, dire utilise le radical dic- partout sauf à voi dite !"),
            ("C", "sapere : so, sai, sa, sappiamo, sapete, sanno",
             "Exact : formes courtes au singulier (so, sai, sa), double p à noi sappiamo, régulier à voi sapete, double n à loro sanno."),
            ("D", "bere : bevo, bevi, beve, beviamo, bevete, bevono",
             "Exact : issu de bevere, bere se conjugue intégralement sur le radical bev- au présent."),
            ("E", "fare : fo, fai, fa, famo, fate, fono",
             "Faux : en italien standard enseigné dans le cours, on emploie io faccio, noi facciamo et loro fanno.")
        ],
        ["A", "B", "C", "D"],
        "Ces quatre verbes à infinitif contracté (fare, dire, bere) ou irrégulier (sapere) doivent être sus par cœur : faccio/facciamo/fanno, dico/diciamo/dite/dicono, so/sappiamo/sanno, bevo/beviamo/bevono."
    ),
    make_qcm(
        43, DOC_CH4, SRC_CH4, 43,
        "Ch. 4 (4.2) Verbes irréguliers et modaux au présent",
        "En italien, les trois verbes modaux (« potere » = pouvoir, « volere » = vouloir, « dovere » = devoir) sont très fréquents. Quelles propositions donnent leurs formes exactes au présent (tableau 4.2, p. 27) ?",
        [
            ("A", "potere : posso, puoi, può, possiamo, potete, possono",
             "Exact : attention à l'accent grave obligatoire sur la 3e pers. sing. « può » et à l'absence de double s à « voi potete » !"),
            ("B", "volere : voglio, vuoi, vuole, vogliamo, volete, vogliono",
             "Exact : son mouillé « gl » à io voglio, noi vogliamo et loro vogliono ; diphtongue uo à tu vuoi et lui/lei vuole."),
            ("C", "dovere : devo, devi, deve, dobbiamo, dovete, devono",
             "Exact : radical dev- à io/tu/lui/loro, mais « noi dobbiamo » (avec o et deux b !) et « voi dovete »."),
            ("D", "La 1re personne du pluriel de « dovere » est « noi deviamo ».",
             "Faux : « deviamo » vient du verbe deviare (dévier) ! Pour dovere (devoir), la forme est « noi dobbiamo ».")
        ],
        ["A", "B", "C"],
        "Repères clés sur les 3 modaux (p. 27) : potere → posso, puoi, può (accent !), possiamo, potete, possono ; volere → voglio, vuoi, vuole, vogliamo, volete, vogliono ; dovere → devo, devi, deve, dobbiamo, dovete, devono."
    ),
    make_qcm(
        44, DOC_CH4, SRC_CH4, 44,
        "Ch. 4 (4.3-4.4) Verbes réfléchis (-si) et phrases négatives",
        "Comment se reconnaissent et se conjuguent les verbes réfléchis (« verbi riflessivi ») au présent de l'indicatif (section 4.3, p. 28) ?",
        [
            ("A", "À l'infinitif, ils se terminent par la particule « -si » (ex. « alzarsi », « mettersi », « vestirsi », « svegliarsi », « chiamarsi »).",
             "Exact : le -e final de l'infinitif (-are, -ere, -ire) tombe devant -si : alzare → alzarsi, mettere → mettersi, vestire → vestirsi."),
            ("B", "La suite ordonnée des pronoms réfléchis placés devant le verbe (de io à loro) est : « mi, ti, si, ci, vi, si ».",
             "Exact : io mi alzo, tu ti alzi, lui/lei si alza, noi ci alziamo, voi vi alzate, loro si alzano."),
            ("C", "À la 1re personne du pluriel (noi), le pronom réfléchi est « ci » (ex. « Ci addormentiamo tardi », « Ci vestiamo »).",
             "Exact : contrairement au français qui répète « nous nous... », l'italien utilise le pronom réfléchi « ci » pour noi !"),
            ("D", "À la 3e personne du pluriel (loro), le pronom réfléchi est identique à celui de la 3e personne du singulier : « si » (ex. « loro si alzano », « si mettono », « si vestono »).",
             "Exact : si sert à la fois pour lui/lei (si alza) et pour loro (si alzano)."),
            ("E", "À la 1re personne du pluriel, on répète « noi » deux fois : « Noi noi alziamo ».",
             "Faux : le pronom réfléchi de la 1re personne du pluriel est « ci » : « (Noi) ci alziamo ».")
        ],
        ["A", "B", "C", "D"],
        "Les pronoms réfléchis italiens (p. 28) sont : mi (io), ti (tu), si (lui/lei), ci (noi), vi (voi), si (loro). Retenez bien ci pour « nous » (Ci addormentiamo tardi) et vi pour « vous » (Vi divertite alla festa?)."
    ),
    make_qcm(
        45, DOC_CH4, SRC_CH4, 45,
        "Ch. 4 (4.3-4.4) Verbes réfléchis (-si) et phrases négatives",
        "Comment forme-t-on une phrase négative standard avec « non » en italien (section 4.4, p. 28-29 & Esercizio 17 p. 67) ?",
        [
            ("A", "Contrairement au français qui encadre le verbe (« ne ... pas »), l'italien place simplement « non » juste devant le verbe (ex. « Luca non mangia i broccoli »).",
             "Exact : structure Sujet + NON + Verbe + Reste de la phrase."),
            ("B", "Lorsqu'il y a un pronom réfléchi ou complément devant le verbe, « non » se place AVANT ce pronom : « Non vi siete vestiti? », « Non mi ha telefonato tua madre ieri ».",
             "Exact : exemples tirés directement du corrigé de l'Esercizio 17 (n°5 et n°6, p. 67) !"),
            ("C", "Avec « piacere » précédé d'un complément en « A... », « non » se place après ce complément et juste devant le verbe : « A Marco non piace molto leggere ».",
             "Exact : corrigé de l'Esercizio 17 (n°2, p. 67)."),
            ("D", "Devant un verbe modal suivi d'un infinitif, « non » se place devant le verbe modal conjugué : « Noi non vogliamo andare al mare », « Non dobbiamo uscire in bicicletta ».",
             "Exact : corrigé de l'Esercizio 17 (n°3 et n°7, p. 67)."),
            ("E", "On place « non » après le verbe conjugué, comme en anglais ou en allemand (ex. « Alessia risponde non »).",
             "Faux : en italien, non précède toujours le groupe verbal (« Alessia non risponde »).")
        ],
        ["A", "B", "C", "D"],
        "En italien, la négation « non » est un mot unique qui se place immédiatement devant le bloc verbal (y compris devant les pronoms atones mi, ti, si, ci, vi : Non vi siete vestiti?, Non mi ha telefonato...)."
    ),
    make_qcm(
        46, DOC_CH4, SRC_CH4, 46,
        "Ch. 4 (4.3-4.4) Verbes réfléchis (-si) et phrases négatives",
        "Quelle règle grammaticale précise le cours (section 4.4, p. 29) au sujet des adverbes et pronoms négatifs « nessuno, neanche, nemmeno, neppure, niente, nulla » ?",
        [
            ("A", "Lorsqu'ils sont placés AVANT le verbe, l'adverbe « non » est omis (on n'ajoute pas « non »).",
             "Exact : règle encadrée p. 29 : « Lorsque nessuno, neanche, nemmeno, neppure, niente et nulla se trouvent avant le verbe, le NON est omis. »"),
            ("B", "« Nemmeno Sara si è presentata » traduit correctement « Même Sara ne s'est pas présentée ».",
             "Exact : nemmeno étant placé en tête avant le verbe, on n'ajoute pas non."),
            ("C", "« Nulla può essere modificato » et « Nessuno si è recato in aula » sont grammaticalement corrects.",
             "Exact : nulla (« rien ») et nessuno (« personne ») placés en sujet avant le verbe suffisent à porter la négation sans non."),
            ("D", "Lorsque « nessuno » est sujet devant le verbe, il faut obligatoirement écrire « Nessuno non si è recato in aula » comme le « ne » français.",
             "Faux : en italien, mettre « non » après un mot négatif antéposé (*Nessuno non...) est incorrect !")
        ],
        ["A", "B", "C"],
        "Différence capitale avec le français (« Personne ne... », « Rien ne... ») : en italien, quand nessuno, niente, nulla, nemmeno, neanche ou neppure précèdent le verbe, le NON est obligatoirement omis (Nessuno si è recato in aula, Nulla può essere modificato, Nemmeno Sara si è presentata)."
    ),
    make_qcm(
        47, DOC_CH4, SRC_CH4, 47,
        "Ch. 4 (4.5-4.6) Traduction de « il y a » (c'è / ci sono) et de « aimer » (piacere)",
        "Comment traduit-on « il y a » en italien (section 4.5, p. 30 & Esercizio 9 p. 63), et lesquelles des phrases suivantes sont exactes ?",
        [
            ("A", "On emploie « c'è » lorsque ce qui suit est au singulier, et « ci sono » lorsque ce qui suit est au pluriel.",
             "Exact : contrairement au français où « il y a » est invariable, l'italien accorde essere avec l'élément introduit !"),
            ("B", "C'è una bottiglia d'acqua nella borsa  ;  C'è una festa domani sera?",
             "Exact : una bottiglia et una festa sont au singulier → c'è (Esercizio 9 n°3 et n°11)."),
            ("C", "Ci sono molte persone al mercato  ;  Ci sono dei problemi con il computer.",
             "Exact : molte persone et dei problemi sont au pluriel → ci sono (Esercizio 9 n°6 et n°12)."),
            ("D", "C'è cinque studenti davanti alla porta.",
             "Faux : cinque studenti est au pluriel ; il faut donc dire « Ci sono cinque studenti davanti alla porta » (Esercizio 9 n°4)."),
            ("E", "Ci sono un messaggio per te.",
             "Faux : un messaggio est au singulier ; il faut dire « C'è un messaggio per te » (Esercizio 9 n°15).")
        ],
        ["A", "B", "C"],
        "En italien, « il y a » se traduit par « c'è » (= ci è) devant un nom singulier (C'è un libro, C'è un messaggio) et par « ci sono » devant un nom pluriel (Ci sono tre sedie, Ci sono molte domande nell'esame)."
    ),
    make_qcm(
        48, DOC_CH4, SRC_CH4, 48,
        "Ch. 4 (4.5-4.6) Traduction de « il y a » (c'è / ci sono) et de « aimer » (piacere)",
        "Dans quels cas utilise-t-on « mi piace » plutôt que « mi piacciono » pour exprimer « j'aime » en italien (section 4.6, p. 31-32 & Esercizio 10 p. 63-64) ?",
        [
            ("A", "Devant un nom au singulier : « Mi piace il caffè italiano », « Mi piace la pasta alla carbonara », « Mi piace la musica italiana ».",
             "Exact : le sujet grammatical du verbe piacere est le nom singulier (il caffè, la pasta, la musica) → piace."),
            ("B", "Devant un verbe à l'infinitif (ou plusieurs activités à l'infinitif) : « Mi piace andare al cinema », « Mi piace viaggiare in treno », « Mi piace cucinare con gli amici ».",
             "Exact : un verbe à l'infinitif commande toujours le singulier « mi piace » !"),
            ("C", "Devant un nom masculin pluriel commençant par une voyelle : « Mi piace gli esercizi di grammatica ».",
             "Faux : gli esercizi est un nom pluriel, il exige donc le pluriel « Mi piacciono gli esercizi di grammatica » (Esercizio 10 n°7)."),
            ("D", "Devant un nom féminin pluriel : « Mi piace le lingue straniere ».",
             "Faux : le lingue straniere est pluriel, on doit dire « Mi piacciono le lingue straniere » (Esercizio 10 n°5).")
        ],
        ["A", "B"],
        "Le verbe piacere signifie littéralement « plaire » et s'accorde avec la chose aimée : MI PIACE s'emploie avec un nom singulier (la pizza, il mare) OU un verbe à l'infinitif (leggere, fare sport, parlare in italiano), tandis que MI PIACCIONO s'emploie avec un nom pluriel (i biscotti, le vacanze, i film romantici)."
    ),
    make_qcm(
        49, DOC_CH4, SRC_CH4, 49,
        "Ch. 4 (4.5-4.6) Traduction de « il y a » (c'è / ci sono) et de « aimer » (piacere)",
        "Parmi les phrases suivantes tirées de l'Esercizio 10 (p. 31-32 & corrigé p. 63-64), lesquelles emploient correctement « Mi piacciono » ?",
        [
            ("A", "Mi piacciono i biscotti al cioccolato.",
             "Exact : i biscotti (masc. plur.) → Mi piacciono."),
            ("B", "Mi piacciono le vacanze in montagna.",
             "Exact : le vacanze (fém. plur.) → Mi piacciono."),
            ("C", "Mi piacciono i libri di storia  ;  Mi piacciono i film romantici.",
             "Exact : i libri et i film (invariable au pluriel mais déterminé par l'article pluriel i et l'adjectif romantici !) sont au pluriel → Mi piacciono."),
            ("D", "Mi piacciono parlare in italiano.",
             "Faux : parlare est un verbe à l'infinitif, il exige obligatoirement le singulier : « Mi piace parlare in italiano » (n°15).")
        ],
        ["A", "B", "C"],
        "Notez l'exemple « i film romantici » / « i film italiani » : même si l'emprunt « film » est invariable en italien, l'article « i » indique le pluriel et entraîne « Mi piacciono i film romantici » !"
    ),
    make_qcm(
        50, DOC_CH4, SRC_CH4, 50,
        "Ch. 4 (4.2) Verbes irréguliers et modaux au présent",
        "Synthèse des Chapitres 1 à 4 : lesquelles des phrases italiennes suivantes ne comportent AUCUNE erreur grammaticale ou orthographique ?",
        [
            ("A", "Lo psicologo ha ventotto anni e lavora in quell'ospedale.",
             "Exact : lo devant ps-, avere pour l'âge, verbe en -are à la 3e pers. sing. (lavora)."),
            ("B", "Noi usciamo con gli amici e andiamo al cinema, ma lui non può venire.",
             "Exact : usciamo (et non *esciamo), gli amici (devant voyelle), andiamo, contraste avec lui, non devant può (avec accent grave) + infinitif venire."),
            ("C", "Ci sono molte domande nell'esame, ma noi capiamo tutto!",
             "Exact : ci sono + pluriel (molte domande), capire sans -isc- à la 1re pers. du pluriel (noi capiamo)."),
            ("D", "Mi sveglio alle sette, mi vesto e bevo un caffè.",
             "Exact : verbes réfléchis svegliarsi (mi sveglio) et vestirsi (mi vesto), verbe irrégulier bere (bevo) et nom invariable accentué un caffè (accent grave)."),
            ("E", "Uno amico mi ha detto che nessuno non viene domani.",
             "Faux : deux fautes ! Devant voyelle au masculin il faut « Un amico » (jamais *uno amico), et après « nessuno » placé avant le verbe le « non » est omis (« nessuno viene domani »).")
        ],
        ["A", "B", "C", "D"],
        "Cette question de synthèse mobilise l'ensemble des acquis des Chapitres 1 à 4 : orthographe de caffè et può, articles définis/indéfinis (lo psicologo, un amico, gli amici), essere/avere, présent en -isc- (noi capiamo), verbes irréguliers (usciamo, andiamo, può, bevo), réfléchis (mi sveglio, mi vesto), négation avec nessuno sans non, et ci sono."
    ),
]


def main():
    assert len(QUESTIONS) == 50, f"Expected 50 QCMs, got {len(QUESTIONS)}"
    out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "questions_database.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(QUESTIONS, f, ensure_ascii=False, indent=2)
    print(f"✅ Wrote {len(QUESTIONS)} QCM questions to {out_path}")


if __name__ == "__main__":
    main()
