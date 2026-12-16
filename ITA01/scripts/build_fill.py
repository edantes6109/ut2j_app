#!/usr/bin/env python3
"""Generate 50 fill-in-the-blank questions for ITA01 Chapters 1-4."""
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


def make_fill(num, doc, src, theme, question, accepted_answers, model_answer, explanation, hint=None):
    item = {
        "id": f"FILL-{num}",
        "type": "open",
        "subtype": "fill",
        "document": doc,
        "source": src,
        "q_num": f"TC-{num}",
        "theme": theme,
        "question": question,
        "points": "1",
        "accepted_answers": accepted_answers,
        "guidelines": [
            f"Réponse attendue : {' / '.join(accepted_answers)}",
            explanation,
        ],
        "model_answer": model_answer,
        "explanation": explanation,
        "correction_source_type": "syllabus",
        "correction_source": "PDF du cours",
        "correction_source_detail": CORR_DETAIL,
    }
    if hint:
        item["hint"] = hint
    return item


FILL_QUESTIONS = [
    # =========================================================================
    # CHAPITRE 1 : L'ALFABETO ITALIANO E L'ORTOGRAFIA (6 questions : 1 à 6)
    # =========================================================================
    make_fill(
        1, DOC_CH1, SRC_CH1,
        "Ch. 1 (1.1) Accent tonique : parole tronche, piane, sdrucciole, bisdrucciole",
        "Complétez le terme grammatical italien désignant les mots accentués sur la dernière syllabe (toujours écrit, ex. « città », « caffè », « virtù ») :\nCe sont des « parole ______ ».",
        ["tronche"],
        "Parole tronche (città, caffè, perché, così, virtù).",
        "En italien (tableau p. 8-9), les mots portant l'accent tonique (toujours écrit) sur la dernière syllabe sont appelés « parole tronche »."
    ),
    make_fill(
        2, DOC_CH1, SRC_CH1,
        "Ch. 1 (1.1) Accent tonique : parole tronche, piane, sdrucciole, bisdrucciole",
        "Complétez le terme grammatical italien désignant les mots accentués sur l'avant-dernière syllabe (la majorité des mots italiens, ex. « libro », « scuola », « amico ») :\nCe sont des « parole ______ ».",
        ["piane"],
        "Parole piane (càsa, lìbro, scuòla, amìco).",
        "La grande majorité des mots italiens ont l'accent tonique (non écrit) sur l'avant-dernière syllabe : ce sont les « parole piane » (p. 8-9)."
    ),
    make_fill(
        3, DOC_CH1, SRC_CH1,
        "Ch. 1 (1.1) Accent tonique : parole tronche, piane, sdrucciole, bisdrucciole",
        "Écrivez en italien le mot signifiant « pourquoi / parce que » (attention au sens de l'accent graphique final !) :\n______ studi l'italiano?",
        ["Perché"],
        "Perché studi l'italiano?",
        "Contrairement à « caffè » ou « città » (accent grave), « perché » (ainsi que « né » et « sé ») prend un accent AIGU fermé sur le -é final (p. 8-9)."
    ),
    make_fill(
        4, DOC_CH1, SRC_CH1,
        "Ch. 1 (1.1) Accent tonique : parole tronche, piane, sdrucciole, bisdrucciole",
        "Écrivez en italien le nom signifiant « café » (attention à la consonne double et au sens de l'accent final !) :\nPrendo un ______ italiano.",
        ["caffè"],
        "Prendo un caffè italiano.",
        "En italien, « caffè » s'écrit avec deux f et un accent GRAVE (è ouvert) sur la dernière syllabe ; c'est une parola tronca invariable au pluriel (un caffè / due caffè)."
    ),
    make_fill(
        5, DOC_CH1, SRC_CH1,
        "Ch. 1 (1.2) Prononciation des lettres (c, g, h, qu, s, z)",
        "Complétez avec le pronom interrogatif italien signifiant « qui » (son dur [k] devant la voyelle i) :\n______ è questo ragazzo?",
        ["Chi"],
        "Chi è questo ragazzo?",
        "Pour conserver le son dur [k] devant e ou i, l'italien intercale un h muet après c : « che » (quoi/que) et « chi » (qui) (section 1.2, p. 9-10)."
    ),
    make_fill(
        6, DOC_CH1, SRC_CH1,
        "Ch. 1 (1.3) Groupes de lettres : digrammes et trigrammes",
        "Complétez avec le mot italien signifiant « glace » (dessert glacé, prononcé avec un g doux [dʒ] devant e, p. 7 & 10) :\nIl ______ è freddo.",
        ["gelato"],
        "Il gelato è freddo.",
        "Devant e et i, la lettre g se prononce [dʒ] (« dj ») comme dans « gelato » (glace, cf. grille p. 7, p. 10 et Esercizio 1 n°15 : Il gelato è freddo)."
    ),

    # =========================================================================
    # CHAPITRE 2 : IL GENERE DEL NOME & GLI ARTICOLI (14 questions : 7 à 20)
    # =========================================================================
    make_fill(
        7, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Complétez avec l'article défini qui convient (IL / LO / L' / LA / I / GLI / LE) :\n______ studente è nuovo.",
        ["Lo"],
        "Lo studente è nuovo.",
        "Esercizio 1 n°2 (p. 59) : devant un nom masculin singulier commençant par s + consonne (st-), on emploie l'article défini « Lo »."
    ),
    make_fill(
        8, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Complétez avec l'article défini qui convient (IL / LO / L' / LA / I / GLI / LE) :\n______ psicologo è preparato.",
        ["Lo"],
        "Lo psicologo è preparato.",
        "Esercizio 1 n°12 (p. 59) : devant un nom masculin singulier commençant par ps- (ainsi que s+consonne, z, gn, x, y), l'article défini est « Lo »."
    ),
    make_fill(
        9, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Complétez avec l'article défini qui convient (IL / LO / L' / LA / I / GLI / LE) :\n______ orologio è rotto.",
        ["L'"],
        "L'orologio è rotto.",
        "Esercizio 1 n°11 (p. 59) : devant un nom singulier (masculin ou féminin) commençant par une voyelle, l'article défini s'élide en « L' »."
    ),
    make_fill(
        10, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Complétez avec l'article défini qui convient (IL / LO / L' / LA / I / GLI / LE) :\n______ occhi sono verdi.",
        ["Gli"],
        "Gli occhi sono verdi.",
        "Esercizio 1 n°20 (p. 59) : « occhio » est un nom masculin commençant par une voyelle (l'occhio) ; son article défini pluriel est « Gli »."
    ),
    make_fill(
        11, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Complétez avec l'article défini qui convient (IL / LO / L' / LA / I / GLI / LE) :\n______ amiche parlano italiano.",
        ["Le"],
        "Le amiche parlano italiano.",
        "Esercizio 1 n°5 (p. 59) : « LE » est le seul article défini féminin pluriel, même devant une voyelle (il ne s'élide jamais au pluriel !)."
    ),
    make_fill(
        12, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Complétez avec l'article indéfini qui convient (UN / UNO / UNA / UN') :\n______ zaino rosso è sul tavolo.",
        ["Uno"],
        "Uno zaino rosso è sul tavolo.",
        "Esercizio 4 n°6 (p. 60) : devant z- (ainsi que s+consonne, gn, ps, x, y), l'article indéfini masculin singulier est « Uno »."
    ),
    make_fill(
        13, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Complétez avec l'article indéfini qui convient (UN / UNO / UNA / UN' — attention à l'apostrophe !) :\n______ amico francese mi ha scritto.",
        ["Un"],
        "Un amico francese mi ha scritto.",
        "Esercizio 4 n°3 (p. 60) : devant un nom MASCULIN commençant par une voyelle, on emploie toujours « Un » SANS apostrophe (Un amico, Un orologio)."
    ),
    make_fill(
        14, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.4-2.5) Articles définis et indéfinis",
        "Complétez avec l'article indéfini qui convient (UN / UNO / UNA / UN' — attention à l'apostrophe !) :\n______ università americana è molto costosa.",
        ["Un'"],
        "Un'università americana è molto costosa.",
        "Esercizio 4 n°15 (p. 61) : « università » est un nom FÉMININ commençant par une voyelle ; « una » s'élide donc obligatoirement avec apostrophe en « Un' »."
    ),
    make_fill(
        15, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Transformez ce groupe nominal masculin en -a au pluriel (écrivez l'article défini + le nom) :\nil giornalista → ______",
        ["i giornalisti"],
        "il giornalista → i giornalisti",
        "Esercizio 3 n°8 (p. 60) : les noms masculins terminés par -a au singulier (il giornalista, il problema) prennent la terminaison -i au pluriel masculin (i giornalisti).",
        "Écrivez l'article défini pluriel suivi du nom au pluriel."
    ),
    make_fill(
        16, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Transformez ce groupe nominal au pluriel (écrivez l'article défini + le nom) :\nla freccia → ______",
        ["le frecce"],
        "la freccia → le frecce",
        "Esercizio 3 n°10 (p. 60) : lorsque -cia est précédé d'une consonne (cc), le -i- disparaît au pluriel (-ce) : la freccia → le frecce.",
        "Écrivez l'article défini pluriel suivi du nom au pluriel."
    ),
    make_fill(
        17, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Transformez ce groupe nominal au pluriel (écrivez l'article défini + le nom) :\nla ciliegia → ______",
        ["le ciliegie"],
        "la ciliegia → le ciliegie",
        "Esercizio 3 n°3 (p. 60) : lorsque -gia est précédé d'une voyelle (e), on conserve le -i- au pluriel (-gie) : la ciliegia → le ciliegie.",
        "Écrivez l'article défini pluriel suivi du nom au pluriel."
    ),
    make_fill(
        18, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.3) Cas particuliers et pluriels irréguliers",
        "Transformez ce groupe nominal irrégulier au pluriel (écrivez l'article défini + le nom) :\nl'uomo → ______",
        ["gli uomini"],
        "l'uomo → gli uomini",
        "Esercizio 3 n°14 (p. 60) & tableau 2.3 (p. 13) : « uomo » possède le pluriel irrégulier « uomini », précédé de l'article masculin pluriel « gli » devant voyelle.",
        "Écrivez l'article défini pluriel suivi du nom au pluriel."
    ),
    make_fill(
        19, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.1-2.2) Genre du nom, terminaisons et noms invariables",
        "Accordez correctement l'adjectif entre parenthèses en genre et en nombre avec le sujet :\nLe studentesse sono ______ (simpatico).",
        ["simpatiche"],
        "Le studentesse sono simpatiche.",
        "Esercizio 2 n°4 (p. 59) : au féminin pluriel, « simpatico » (-co) conserve le son dur [k] grâce à un h intercalaire : « simpatiche »."
    ),
    make_fill(
        20, DOC_CH2, SRC_CH2,
        "Ch. 2 (2.1-2.2) Genre du nom, terminaisons et noms invariables",
        "Accordez correctement l'adjectif entre parenthèses en genre et en nombre avec le sujet :\nLe macchine sono ______ (veloce).",
        ["veloci"],
        "Le macchine sono veloci.",
        "Esercizio 2 n°8 (p. 59) : les adjectifs terminés par -e au singulier (veloce, gentile, intelligente, leale) font leur pluriel en -i aux deux genres (le macchine veloci)."
    ),

    # =========================================================================
    # CHAPITRE 3 : PRESENTARSI ! PRONOMI, ESSERE & AVERE (12 questions : 21 à 32)
    # =========================================================================
    make_fill(
        21, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Complétez la formule courante pour dire « Je m'appelle Elisa » en italien :\n______ chiamo Elisa.",
        ["Mi"],
        "Mi chiamo Elisa.",
        "Section 3 (p. 20) : avec le verbe réfléchi « chiamarsi » (s'appeler), la 1re personne du singulier est « Mi chiamo... »."
    ),
    make_fill(
        22, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Complétez la question de politesse FORMELLE (« Comment vous appelez-vous ? ») :\nBuongiorno, come ______ chiama?",
        ["si"],
        "Buongiorno, come si chiama?",
        "Section 3 (p. 20) : au registre formel (Lei de politesse, 3e personne du singulier), on demande « Come si chiama? » (contre « Come ti chiami? » au registre informel)."
    ),
    make_fill(
        23, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Complétez la question INFORMELLE pour demander à un ami « Comment vas-tu ? » :\nCiao Tom, come ______ ?",
        ["stai"],
        "Ciao Tom, come stai?",
        "Section 3 (p. 20) : au registre familier (tu), on utilise la 2e personne du singulier du verbe stare : « Come stai? » (et au registre formel : « Come sta? »)."
    ),
    make_fill(
        24, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.0) Se présenter et formules de salutation",
        "Complétez l'expression italienne utilisée dans le dialogue Lina & Tom pour dire « À bientôt ! » :\nBene! Allora, a ______ !",
        ["presto"],
        "Bene! Allora, a presto!",
        "Dialogue p. 19 & liste « Prendre congé » p. 20 : « A presto! » signifie « À bientôt ! » (tandis que « A domani! » signifie « À demain ! »)."
    ),
    make_fill(
        25, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.1) Pronoms personnels sujets et Lei de politesse",
        "Complétez avec le pronom personnel sujet de 3e personne du pluriel (« ils / elles ») pour marquer le contraste :\nNoi restiamo a casa, ma ______ vanno al cinema.",
        ["loro"],
        "Noi restiamo a casa, ma loro vanno al cinema.",
        "Tableau 3.1 (p. 21) : la liste des pronoms sujets italiens est io, tu, lui, lei, Lei (politesse), noi, voi, loro (ils/elles)."
    ),
    make_fill(
        26, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Complétez avec la forme correcte du verbe « essere » ou « avere » au présent :\nMaria ______ ventidue anni.",
        ["ha"],
        "Maria ha ventidue anni.",
        "Esercizio 5 n°3 (p. 61) : en italien, l'âge s'exprime toujours avec l'auxiliaire « avere » → Maria (3e pers. sing.) ha ventidue anni."
    ),
    make_fill(
        27, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Complétez avec la forme correcte du verbe « essere » ou « avere » au présent :\nTu ______ fame?",
        ["hai"],
        "Tu hai fame?",
        "Esercizio 5 n°2 (p. 61) : « avoir faim » se dit « avere fame » → à la 2e personne du singulier, « Tu hai fame? » (avec h initial muet)."
    ),
    make_fill(
        28, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Complétez avec la forme correcte du verbe « essere » ou « avere » au présent :\nIo non ______ sete.",
        ["ho"],
        "Io non ho sete.",
        "Esercizio 5 n°8 (p. 61) : « avoir soif » se dit « avere sete » → à la 1re personne du singulier, « Io non ho sete »."
    ),
    make_fill(
        29, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Complétez avec la forme correcte du verbe « essere » ou « avere » au présent :\nNoi ______ studenti di francese.",
        ["siamo"],
        "Noi siamo studenti di francese.",
        "Esercizio 5 n°4 (p. 61) : pour indiquer le statut ou la profession avec « noi », on emploie essere à la 1re personne du pluriel : « siamo »."
    ),
    make_fill(
        30, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Complétez avec la forme correcte du verbe « essere » ou « avere » au présent :\nVoi ______ di Napoli?",
        ["siete"],
        "Voi siete di Napoli?",
        "Esercizio 5 n°5 (p. 61) : pour indiquer la ville d'origine (« essere di... ») à la 2e personne du pluriel (voi), la forme de essere est « siete »."
    ),
    make_fill(
        31, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Complétez avec la forme correcte du verbe « essere » ou « avere » au présent (attention à l'accent obligatoire !) :\nCarlo ______ a casa.",
        ["è"],
        "Carlo è a casa.",
        "Esercizio 5 n°9 (p. 61) : la localisation (« a casa ») s'exprime avec essere ; à la 3e personne du singulier, « è » prend obligatoirement un accent grave pour se distinguer de « e » (et)."
    ),
    make_fill(
        32, DOC_CH3, SRC_CH3,
        "Ch. 3 (3.2) Les auxiliaires essere et avere au présent",
        "Complétez avec la forme correcte du verbe « essere » ou « avere » au présent :\nNoi ______ una casa grande.",
        ["abbiamo"],
        "Noi abbiamo una casa grande.",
        "Esercizio 5 n°10 (p. 61) : la possession s'exprime avec avere ; à la 1re personne du pluriel (noi), la forme est « abbiamo » (sans h et avec deux b)."
    ),

    # =========================================================================
    # CHAPITRE 4 : IL PRESENTE DELL'INDICATIVO (18 questions : 33 à 50)
    # =========================================================================
    make_fill(
        33, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif :\nTu ______ (mangiare) una pizza.",
        ["mangi"],
        "Tu mangi una pizza.",
        "Esercizio 6 n°2 (p. 61) : les verbes en -iare comme mangiare, studiare ou viaggiare ne doublent pas le -i à la 2e personne du singulier : « tu mangi »."
    ),
    make_fill(
        34, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif (attention au maintien du son dur [k] !) :\nNoi ______ (cercare) il ristorante.",
        ["cerchiamo"],
        "Noi cerchiamo il ristorante.",
        "Esercizio 6 n°10 (p. 61) : les verbes en -care et -gare (cercare, giocare, pagare) ajoutent un -h- devant -i et -iamo pour garder le son dur : « noi cerchiamo »."
    ),
    make_fill(
        35, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif (attention au maintien du son dur [g] !) :\nTu ______ (pagare) il conto?",
        ["paghi"],
        "Tu paghi il conto?",
        "Section 4.1 Remarques (p. 25) : le verbe en -gare « pagare » prend un -h- devant -i et -iamo : « tu paghi, noi paghiamo »."
    ),
    make_fill(
        36, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif :\nLoro ______ (abitare) a Roma.",
        ["abitano"],
        "Loro abitano a Roma.",
        "Esercizio 6 n°12 (p. 62) : à la 3e personne du pluriel (loro), les verbes du 1er groupe en -ARE prennent la terminaison « -ano » : abitano."
    ),
    make_fill(
        37, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif :\nNoi ______ (conoscere) Maria.",
        ["conosciamo"],
        "Noi conosciamo Maria.",
        "Esercizio 7 n°25 (p. 62) : au présent de l'indicatif, « conoscere » (2e groupe -ERE) donne à la 1re personne du pluriel « noi conosciamo »."
    ),
    make_fill(
        38, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif :\nLoro ______ (prendere) il treno ogni mattina.",
        ["prendono"],
        "Loro prendono il treno ogni mattina.",
        "Tableau 4.1 (p. 24) : à la 3e personne du pluriel (loro), les verbes du 2e groupe en -ERE prennent la terminaison « -ono » : loro prendono."
    ),
    make_fill(
        39, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif :\nLoro ______ (offrire) un caffè.",
        ["offrono"],
        "Loro offrono un caffè.",
        "Esercizio 8 n°36 (p. 62) : « offrire » appartient au sous-groupe des verbes en -IRE SANS -isc- (comme dormire, partire, aprire, sentire) → loro offrono."
    ),
    make_fill(
        40, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif :\nLei ______ (finire) presto.",
        ["finisce"],
        "Lei finisce presto.",
        "Esercizio 8 n°39 (p. 62) : « finire » est un verbe en -IRE du type -isc- (-isco, -isci, -isce, -iamo, -ite, -iscono) → à la 3e personne du singulier : « finisce »."
    ),
    make_fill(
        41, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif (attention à la personne « noi » !) :\nNoi ______ (capire) tutto.",
        ["capiamo"],
        "Noi capiamo tutto.",
        "Esercizio 8 n°40 (p. 62) & tableau p. 25 : même pour un verbe de type -isc- comme capire, les personnes « noi » et « voi » ne prennent JAMAIS -isc- → « noi capiamo »."
    ),
    make_fill(
        42, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.1) Verbes réguliers au présent (-are, -ere, -ire, -isc-)",
        "Conjuguez le verbe entre parenthèses au présent de l'indicatif :\nLoro ______ (pulire) la casa.",
        ["puliscono"],
        "Loro puliscono la casa.",
        "Esercizio 8 n°42 (p. 62) : « pulire » suit le modèle avec ajout de -isc- ; à la 3e personne du pluriel (loro), la terminaison est « -iscono » : puliscono."
    ),
    make_fill(
        43, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.2) Verbes irréguliers et modaux au présent",
        "Conjuguez le verbe irrégulier entre parenthèses au présent de l'indicatif :\nIo ______ (andare) al cinema, ma lui resta a casa.",
        ["vado"],
        "Io vado al cinema, ma lui resta a casa.",
        "Tableau 4.2 (p. 27) & exemple p. 21 : « andare » est irrégulier au présent → io vado, tu vai, lui/lei va, noi andiamo, voi andate, loro vanno."
    ),
    make_fill(
        44, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.2) Verbes irréguliers et modaux au présent",
        "Conjuguez le verbe irrégulier entre parenthèses au présent de l'indicatif :\nNoi ______ (uscire) insieme stasera.",
        ["usciamo"],
        "Noi usciamo insieme stasera.",
        "Tableau 4.2 (p. 27) : « uscire » fait esco, esci, esce, escono, mais conserve son radical en u- à noi et voi : « noi usciamo, voi uscite »."
    ),
    make_fill(
        45, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.2) Verbes irréguliers et modaux au présent",
        "Conjuguez le verbe modal entre parenthèses au présent de l'indicatif (attention à l'accent !) :\nNulla ______ (potere) essere modificato.",
        ["può"],
        "Nulla può essere modificato.",
        "Tableau 4.2 (p. 27) & exemple p. 29 : « potere » au présent donne io posso, tu puoi, lui/lei può (avec accent grave obligatoire sur le ò !), noi possiamo, voi potete, loro possono."
    ),
    make_fill(
        46, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.3-4.4) Verbes réfléchis (-si) et phrases négatives",
        "Conjuguez le verbe réfléchi entre parenthèses au présent de l'indicatif (écrivez le pronom réfléchi + le verbe) :\nNoi ______ (addormentarsi) tardi.",
        ["ci addormentiamo"],
        "Noi ci addormentiamo tardi.",
        "Section 4.3 Exemple 3 (p. 28) : à la 1re personne du pluriel (noi), le pronom réfléchi est « ci » → « ci addormentiamo ».",
        "Écrivez le pronom réfléchi suivi du verbe conjugué."
    ),
    make_fill(
        47, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.5-4.6) Traduction de « il y a » (c'è / ci sono) et de « aimer » (piacere)",
        "Complétez avec « c'è » ou « ci sono » (attention à l'apostrophe et à l'accent !) :\n______ un messaggio per te.",
        ["C'è"],
        "C'è un messaggio per te.",
        "Esercizio 9 n°15 (p. 63) : « un messaggio » étant au singulier, on traduit « il y a » par « C'è »."
    ),
    make_fill(
        48, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.5-4.6) Traduction de « il y a » (c'è / ci sono) et de « aimer » (piacere)",
        "Complétez avec « c'è » ou « ci sono » :\n______ molte domande nell'esame.",
        ["Ci sono"],
        "Ci sono molte domande nell'esame.",
        "Esercizio 9 n°14 (p. 63) : « molte domande » étant au pluriel, on traduit « il y a » par « Ci sono »."
    ),
    make_fill(
        49, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.5-4.6) Traduction de « il y a » (c'è / ci sono) et de « aimer » (piacere)",
        "Complétez avec « mi piace » ou « mi piacciono » :\n______ viaggiare in treno.",
        ["Mi piace"],
        "Mi piace viaggiare in treno.",
        "Esercizio 10 n°4 (p. 63) : devant un verbe à l'infinitif (« viaggiare »), on emploie toujours le singulier « Mi piace »."
    ),
    make_fill(
        50, DOC_CH4, SRC_CH4,
        "Ch. 4 (4.5-4.6) Traduction de « il y a » (c'è / ci sono) et de « aimer » (piacere)",
        "Complétez avec « mi piace » ou « mi piacciono » :\n______ gli esercizi di grammatica.",
        ["Mi piacciono"],
        "Mi piacciono gli esercizi di grammatica.",
        "Esercizio 10 n°7 (p. 63) : le verbe piacere s'accorde avec la chose aimée ; « gli esercizi » étant au pluriel, on emploie « Mi piacciono »."
    ),
]


def main():
    assert len(FILL_QUESTIONS) == 50, f"Expected 50 fill questions, got {len(FILL_QUESTIONS)}"
    out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "open_questions.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(FILL_QUESTIONS, f, ensure_ascii=False, indent=2)
    print(f"✅ Wrote {len(FILL_QUESTIONS)} fill-in-the-blank questions to {out_path}")


if __name__ == "__main__":
    main()
