#!/usr/bin/env python3
"""Add 25 complex exam-level QCMs and 3 open questions strictly within the UE 304 partiel perimeter
(Part 1: CM 1 to CM 5 up to Psychosis + TD 1-4; Part 2: CM 1 Biopsychosocial, CM 3 Methods,
CM 4 Diagnostic Announcement & Psychoeducation, CM 5 Developmental Psychopathology).
Excludes Perversion, Classifications/DSM (CM2), and ASD/TSA (CM6).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UE_304_DIR = os.path.join(ROOT, "304")
DATA_DIR = os.path.join(UE_304_DIR, "data")

DOC_NAME = "Sujet Blanc Avancé – Spécial Périmètre Partiel (P1 & P2)"
DOC_SOURCE = "CM 1 à 5 (Harrati & Vavassori) & Polycopié P2 CM 1, 3, 4, 5 (Rousseau & Séjourné)"
DOC_DETAIL = "Périmètre officiel du partiel UE 304 (Supports CM commentés & Polycopié IRIS)"

NEW_QCMS = [
    # =========================================================================
    # PARTIE 1 : PSYCHOLOGIE CLINIQUE & PSYCHOPATHOLOGIE PSYCHANALYTIQUE (CM 1 à 5)
    # =========================================================================
    {
        "id": 164,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-01",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "À propos de la fondation de la psychologie clinique par Daniel Lagache (conférence de 1949 « Psychologie clinique et méthode clinique ») et du clivage épistémologique analysé dans le CM 1, quelles propositions sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "Lagache situe la psychologie clinique au carrefour des traditions médicale et psychanalytique pour fonder simultanément une profession et une discipline des sciences de l'homme.",
                "explanation": "La slide 10 du CM 1 rappelle ce double ancrage historique voulu par Lagache, Favez-Boutonnier et Anzieu en 1949."
            },
            {
                "letter": "B",
                "text": "Paradoxalement, alors même que Lagache souhaite détacher la psychologie de la médecine, il rejoint la norme médicale en faisant du diagnostic la finalité principale de cette discipline.",
                "explanation": "C'est exactement l'analyse critique soulignée dans le CM 1 (slide 10) : ce rattachement au diagnostic induit un clivage durable dans la discipline."
            },
            {
                "letter": "C",
                "text": "Ce positionnement initial résout définitivement toute opposition entre psychologie centrée sur l'objet et psychologie centrée sur le sujet.",
                "explanation": "Au contraire, il induit un clivage majeur opposant avec virulence une tendance naturaliste (objectivante, instrumentale) et une tendance humaniste (subjectivante, clinique de la parole)."
            },
            {
                "letter": "D",
                "text": "L'élaboration par chaque clinicien du corpus théorique sur lequel il fonde son action constitue un moment nécessaire pour aboutir à une identité professionnelle, sans verser ni dans l'enfermement doctrinal ni dans l'éclectisme.",
                "explanation": "La slide 13 du CM 1 insiste sur cette exigence épistémologique face aux incompatibilités cliniques d'un éclectisme dit intégratif."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slides 10-13)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Dans le CM 1, l'analyse du geste fondateur de Lagache (1949) montre un paradoxe structurant : en voulant émanciper la psychologie de la médecine tout en conservant le diagnostic comme finalité centrale, il ouvre le clivage entre tendance naturaliste (centrée sur l'objet) et tendance humaniste (centrée sur le sujet et la parole)."
    },
    {
        "id": 165,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-02",
        "theme": "P1 – Ch.1 (1.2) Métapsychologie : point de vue topique (1re topique)",
        "question": "Sur le plan métapsychologique (CM 1 & Ch. 1.2), comment s'articulent l'« identité de perception » et l'« identité de pensée » dans l'opposition dialectique entre processus primaires et processus secondaires ?",
        "options": [
            {
                "letter": "A",
                "text": "Les processus primaires sont dépourvus de tout sens psychique et ne relèvent que d'un dysfonctionnement neurologique aléatoire.",
                "explanation": "Le cours souligne expressément que contrairement à la psychologie classique, les processus inconscients ne se caractérisent pas par l'absence de sens, mais par le glissement incessant du sens (déplacement, condensation, surdétermination)."
            },
            {
                "letter": "B",
                "text": "Les processus primaires visent à établir par les voies les plus courtes une « identité de perception », cherchant à retrouver hallucinatoirement la perception liée à l'expérience primitive de satisfaction.",
                "explanation": "Gouvernés par le principe de plaisir et l'énergie libre, les processus primaires ignorent le temps et la contradiction logique pour reproduire immédiatement la trace perceptive satisfaisante."
            },
            {
                "letter": "C",
                "text": "Les processus secondaires visent l'« identité de pensée » : l'énergie y est liée, la décharge est différée et la pensée se plie aux lois logiques, grammaticales et temporelles sous l'égide du principe de réalité.",
                "explanation": "Les processus secondaires suspendent la satisfaction immédiate afin de tester mentalement et rationnellement les voies de liaison vers l'objet réel."
            },
            {
                "letter": "D",
                "text": "Chez l'adulte sain, les processus secondaires éliminent définitivement toute activité des processus primaires.",
                "explanation": "L'appareil psychique demeure fondamentalement dialectique : tout être humain reste pris en permanence dans la contradiction entre processus primaires et secondaires (rêves, lapsus, créations, symptômes)."
            }
        ],
        "correct": ["B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slide 32) & Polycopié P1 (p. 14-15)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Freud oppose deux régimes dialectiques du fonctionnement psychique : le processus primaire (Inconscient, énergie libre, glissement du sens par condensation/déplacement, recherche immédiate de l'identité de perception) et le processus secondaire (Préconscient-Conscient, énergie liée, ajournement de la satisfaction et recherche logique de l'identité de pensée)."
    },
    {
        "id": 166,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-03",
        "theme": "P1 – Ch.1 (1.4) Aspect psychogénétique : stades et Œdipe",
        "question": "Concernant la psychogenèse des stades libidinaux (CM 1 slides 22-27 & Polycopié P1 p. 16-18), quelles propositions traduisent avec exactitude les concepts de Karl Abraham, Jacques Lacan et Jean Bergeret ?",
        "options": [
            {
                "letter": "A",
                "text": "Au stade sadique-anal, Karl Abraham distingue une phase expulsive (plaisir autoérotique narcissique et sadisme destructeur d'opposition) et une phase rétentive (plaisir autoérotique masochique passif et conservatoire).",
                "explanation": "Distinction classique de Karl Abraham exposée dans le cours (p. 16-17) entre le sous-stade de réjection/expulsion et le sous-stade de rétention."
            },
            {
                "letter": "B",
                "text": "Au stade phallique, « pénis » et « phallus » sont strictement synonymes et désignent uniquement l'organe anatomique masculin.",
                "explanation": "Les psychanalystes différencient nettement le pénis (organe anatomique réel ou sa représentation figurée) du phallus (référence symbolique ; chez Lacan, signifiant renvoyant à l'instauration de la loi et médiatisant le désir)."
            },
            {
                "letter": "C",
                "text": "Jean Bergeret (1974) qualifie la période de latence de « silence évolutif » (et Jeanclaude de « dormance » couvant un feu pulsionnel), où se développent des formations réactionnelles telles que la honte, la pudeur et le dégoût.",
                "explanation": "Durant la latence, aucune organisation sexuelle nouvelle n'intervient, contrastant avec le retour bruyant du refoulé œdipien lors de la flambée pubertaire à l'adolescence."
            },
            {
                "letter": "D",
                "text": "Dès le début du stade oral, l'objet de la pulsion est génétiquement préprogrammé, fixe et non substituable.",
                "explanation": "Au contraire, l'objet est l'élément le plus variable et interchangeable de la pulsion (le sein prend la place du lait, puis le regard, la voix, un coin de drap), tandis que le plaisir s'étaye sur le besoin vital avant de devenir autoérotique."
            }
        ],
        "correct": ["A", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slides 21-27) & Polycopié P1 (p. 11, 16-18)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "L'évolution psychosexuelle repose sur la plasticité de l'objet pulsionnel et l'étayage : après l'oralité symbiotique, le stade anal s'organise selon Abraham en phases expulsive (sadique) et rétentive (masochique) ; le stade phallique introduit le primat symbolique du phallus et la triangulation œdipienne, suivis du « silence évolutif » de la latence (Bergeret) avant le remaniement pubertaire."
    },
    {
        "id": 167,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-04",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "Dans le Chapitre 2 sur la clinique psychanalytique du symptôme, comment Freud explique-t-il l'« inertie du symptôme » et son caractère de « formation mixte ou composite » ?",
        "options": [
            {
                "letter": "A",
                "text": "Le symptôme ne comporte pas seulement une face d'inconfort dont le patient se plaint : il recèle une valeur cachée de satisfaction pulsionnelle substitutive (jouissance paradoxale) qui explique sa résistance au traitement.",
                "explanation": "C'est cette complaisance et cette satisfaction inconnue nichée au cœur même de la souffrance qui rendent compte de l'inertie du symptôme et invalident les promesses de guérison magique immédiate."
            },
            {
                "letter": "B",
                "text": "Sur le versant du sens (1re topique), le symptôme est une formation de l'inconscient au même titre que le rêve, le lapsus ou l'acte manqué, résultant du retour déformé du refoulé par condensation et déplacement.",
                "explanation": "Pour franchir la censure, la représentation refoulée subit une substitution signifiante qui rend le symptôme énigmatique mais déchiffrable par l'interprétation."
            },
            {
                "letter": "C",
                "text": "La butée clinique liée à l'inertie du symptôme et à la compulsion de répétition conduit Freud, à partir de 1920 (« Au-delà du principe de plaisir »), à élaborer la seconde topique et le dualisme pulsions de vie / pulsions de mort.",
                "explanation": "Le constat que le malade ne renonce pas aisément à son symptôme oblige Freud à théoriser un au-delà du principe de plaisir et le masochisme économique."
            },
            {
                "letter": "D",
                "text": "Pour la psychanalyse, le symptôme est un pur déficit organique dépourvu d'intentionnalité psychique qu'il faut éradiquer le plus rapidement possible sans l'écouter.",
                "explanation": "Pour la clinique psychanalytique, le symptôme a valeur de solution et de suppléance dans l'économie subjective : chercher à l'abraser brutalement sans entendre sa fonction expose au déplacement ou à la décompensation."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slide 17) & Polycopié P1 Ch. 2.1 (p. 19-20)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le symptôme psychanalytique est une formation composite articulant deux versants : une substitution signifiante (sens refoulé déchiffrable comme un rêve) et une satisfaction pulsionnelle substitutive (suppléance libidinale liée à la compulsion de répétition), ce qui explique son inertie face à la levée du refoulement."
    },
    {
        "id": 168,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-05",
        "theme": "P1 – Ch.2 (2.2) Le trauma et la causalité psychique",
        "question": "Concernant les remaniements historiques de la théorie du traumatisme chez Freud, Sándor Ferenczi et Thierry Bokanowski (Ch. 2.2), quelles affirmations sont rigoureusement exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "En 1897 (lettre à Fliess), Freud abandonne sa première théorie de la séduction réelle systématique (« neurotica ») pour découvrir le rôle organisateur du fantasme et de la réalité psychique, tout en articulant la temporalité en deux temps de l'après-coup.",
                "explanation": "Ce tournant fondateur place la réalité psychique et le remaniement post-pubertaire (après-coup) au centre de la causalité névrotique."
            },
            {
                "letter": "B",
                "text": "En 1920 (« Au-delà du principe de plaisir »), Freud définit économiquement le traumatisme par l'effraction de la barrière pare-excitante chez un Moi impréparé — faute d'angoisse-signal — submergé par l'effroi (Schreck), déclenchant la compulsion de répétition.",
                "explanation": "C'est l'absence d'angoisse-signal préparatoire face à un afflux excessif d'excitations non liables qui provoque la sidération et la répétition traumatique."
            },
            {
                "letter": "C",
                "text": "Sándor Ferenczi (« Confusion des langues ») minimise totalement le rôle de l'objet externe réel et nie tout impact du déni parental sur l'enfant.",
                "explanation": "C'est tout l'inverse : Ferenczi réhabilite le poids du trauma réel précoce (excitation adulte prématurée) et montre que c'est surtout le déni ou la disqualification par l'adulte de la souffrance de l'enfant qui rend le trauma sidérant et clivant."
            },
            {
                "letter": "D",
                "text": "Thierry Bokanowski (2017) distingue les « traumatismes organisateurs » (liés aux processus secondaires, événements datables de perte objectale sans entrave globale de la symbolisation) des « traumas désorganisateurs » précoces (liés à une défaillance de contenance de l'objet primaire entravant l'économie pulsionnelle et la symbolisation).",
                "explanation": "Distinction contemporaine majeure exposée p. 23 du cours entre traumatismes secondarisés organisateurs et traumas précoces pré-verbaux désorganisateurs."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slide 7) & Polycopié P1 Ch. 2.2 (p. 21-23)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le cours retrace les trois jalons majeurs de la clinique du trauma : 1) abandon de la neurotica (1897) au profit de la réalité psychique et de l'après-coup ; 2) tournant économique de 1920 (effraction du pare-excitation sans angoisse-signal, effroi, compulsion de répétition) ; 3) enjeux narcissiques et relationnels avec la « Confusion des langues » de Ferenczi (rôle pathogène du déni par l'objet réel) et la distinction de Bokanowski entre traumatismes organisateurs et traumas précoces désorganisateurs."
    },
    {
        "id": 169,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-06",
        "theme": "P1 – Ch.3 (3.1) Définition de la psychopathologie",
        "question": "Dans le CM 3-4 et le Chapitre 3.1-3.2, quelles distinctions épistémologiques et cliniques séparent psychopathologie, psychiatrie et approches du normal et du pathologique ?",
        "options": [
            {
                "letter": "A",
                "text": "Bien que partageant le même champ d'étude (les troubles mentaux), la psychopathologie a pour but la compréhension et la connaissance psychologiques, tandis que la psychiatrie vise prioritairement la thérapeutique, la prophylaxie et la réadaptation par des moyens médicaux et psychologiques.",
                "explanation": "Distinction fondamentale de Capdevielle & Doucet (1999) reprise p. 25 du cours : même champ d'étude, mais finalités et moyens distincts."
            },
            {
                "letter": "B",
                "text": "La psychopathologie clinique rejette par principe toute forme de classification des états pathologiques.",
                "explanation": "Le cours affirme explicitement : « Il est faux de penser que la psychopathologie clinique répugne aux classifications : elles y sont omniprésentes », en opposant classifications syndromiques (observables, DSM/CIM) et classifications étio-pathogéniques (fondées sur les conflits et mécanismes inconscients)."
            },
            {
                "letter": "C",
                "text": "Dans une perspective continuiste chez l'enfant et l'adolescent, Ajuriaguerra et Marcelli (1982) montrent que normal et pathologique s'interpénètrent : un enfant peut être « pathologiquement normal » (hyper-conformisme, hypermaturité) ou « normalement pathologique » (phobies de la petite enfance, conduites de rupture adolescentes).",
                "explanation": "Formules canoniques d'Ajuriaguerra & Marcelli (p. 27) illustrant l'échec de la norme purement statistique ou médicale en clinique infantile et adolescente."
            },
            {
                "letter": "D",
                "text": "Dans l'Abrégé de psychanalyse (1940), Freud établit une ligne de démarcation scientifique stricte et discontinuiste entre états normaux et états névrotiques.",
                "explanation": "Freud écrit exactement l'inverse : il est « impossible d'établir scientifiquement une ligne de démarcation entre états normaux et anormaux »."
            }
        ],
        "correct": ["A", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 4-6) & Polycopié P1 Ch. 3.1-3.2 (p. 25-27)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La psychopathologie vise l'intelligibilité des processus psychiques (classifications étio-pathogéniques vs syndromiques) dans une perspective continuiste héritée de Freud et illustrée chez l'enfant par les paradoxes du « pathologiquement normal » et du « normalement pathologique » (Ajuriaguerra & Marcelli)."
    },
    {
        "id": 170,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-07",
        "theme": "P1 – Ch.3 (3.3) Structures de personnalité",
        "question": "Comment le cours (CM 3-4 & Ch. 3.3) articule-t-il la modélisation structurale (Bergeret, Lacan) et l'évolution contemporaine vers l'« analyse processuelle » ?",
        "options": [
            {
                "letter": "A",
                "text": "Chez Bergeret, on distingue deux grandes structures stables (névrotique et psychotique) et une « astructuration » (les états-limites), repérées par le croisement de l'instance dominante, de la nature de l'angoisse, du mécanisme de défense principal et de la relation d'objet.",
                "explanation": "Tableau récapitulatif de Bergeret (p. 30) : Névrose (Surmoi / Castration / Refoulement / Génitale), Psychose (Ça / Morcellement / Déni / Fusionnelle), États-limites (Idéal du Moi / Perte d'objet / Clivage / Anaclitique)."
            },
            {
                "letter": "B",
                "text": "Chez Lacan, « l'inconscient est structuré comme un langage » où la condensation freudienne s'assimile à la métonymie et le déplacement à la métaphore.",
                "explanation": "Attention à l'inversion piège ! Chez Lacan (p. 30), la condensation correspond à la métaphore et le déplacement correspond à la métonymie."
            },
            {
                "letter": "C",
                "text": "L'évolution contemporaine vers une « analyse processuelle » permet une vision moins figée, postulant qu'un même sujet peut mobiliser différents types de processus, en adéquation avec les souffrances narcissiques-identitaires actuelles.",
                "explanation": "La page 31 du cours souligne cette transition essentielle de l'analyse structurale vers l'analyse processuelle."
            },
            {
                "letter": "D",
                "text": "L'analyse processuelle ne prétend jamais énoncer « la vérité » absolue du sujet, mais construit des hypothèses rigoureuses de mise en sens des logiques inconscientes à partir des indices cliniques recueillis.",
                "explanation": "Prudence épistémologique fondamentale rappelée p. 31 : nous ne produisons que des hypothèses démontrées avec rigueur pour restituer la complexité psychique."
            }
        ],
        "correct": ["A", "C", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 7-8) & Polycopié P1 Ch. 3.3 (p. 29-31)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Tout en s'appuyant sur les repères structuraux de Bergeret et de Lacan (métaphore = condensation ; métonymie = déplacement), la clinique contemporaine privilégie l'analyse processuelle : plus souple, elle dégage les processus prévalents sans figer le sujet et formule des hypothèses de mise en sens adaptées aux problématiques narcissiques-identitaires."
    },
    {
        "id": 171,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-08",
        "theme": "P1 – Ch.3 (3.4) La névrose",
        "question": "Vignette clinique (CM 3-4) : Une patiente de 28 ans consulte avec inquiétude pour des épisodes récurrents de « boule dans la gorge » (dysphagie) et une crampe paralysant sa main droite lorsqu'elle rédige au travail, associés à deux épisodes soudains d'oubli sélectif d'événements biographiques récents après une rupture sentimentale. Les examens neurologiques sont strictement normaux. Quelles analyses correspondent au CM 3-4 ?",
        "options": [
            {
                "letter": "A",
                "text": "La dysphagie et la crampe de l'écrivain relèvent des symptômes somatiques de conversion hystérique (troubles de la motricité et du tonus), réversibles et sans lésion organique sous-jacente.",
                "explanation": "La page 15 du CM 3-4 cite explicitement la dysphagie (« boule dans la gorge ») et la crampe de l'écrivain parmi les conversions motrices et toniques de la névrose hystérique."
            },
            {
                "letter": "B",
                "text": "Les épisodes d'oubli biographique sélectif correspondent à une amnésie psychogène (symptôme psychique intermittent de l'hystérie), dont le mécanisme défensif est analogue à celui de l'amnésie infantile.",
                "explanation": "La page 16 du CM 3-4 décrit l'amnésie psychogène lacunaire ou sélective comme un symptôme psychique transitoire de l'hystérie, analogue au refoulement de l'amnésie infantile."
            },
            {
                "letter": "C",
                "text": "Le fait que la patiente soit consciente du caractère troublant de ses symptômes et demande de l'aide exclut une organisation névrotique et signe une psychose débutante.",
                "explanation": "Au contraire (synthèse page 23 du CM 3-4), la conscience du caractère pathologique des troubles, la souffrance éprouvée et la capacité à demander de l'aide sont les critères positifs mêmes de la névrose."
            },
            {
                "letter": "D",
                "text": "Dans cette organisation, l'agir est identifié par le CM 3-4 comme un mécanisme purement intrapsychique strictement identique au refoulement.",
                "explanation": "La page 12 du CM 3-4 précise expressément que si l'agir peut parfois atténuer l'angoisse névrotique, il s'agit d'un « mécanisme toutefois différent puisque non intrapsychique »."
            }
        ],
        "correct": ["A", "B"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 12, 15-16, 23)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Ce tableau illustre l'association classique dans la névrose hystérique de symptômes somatiques de conversion (dysphagie, crampe de l'écrivain, sans lésion organique) et de symptômes psychiques intermittents (amnésie psychogène sélective), sur fond de demande d'aide et de maintien du rapport à la réalité."
    },
    {
        "id": 172,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-09",
        "theme": "P1 – Ch.3 (3.4.2) Névrose obsessionnelle",
        "question": "Diagnostic différentiel fin des troubles anxieux et obsessionnels (CM 3-4, pages 17-22) : quelles distinctions permettent de ne pas confondre phobie simple, obsession phobique, phobie d'impulsion et rituel conjuratoire ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans la phobie simple, l'angoisse surgit lors de l'exposition réelle ou imminente à l'objet phobogène et s'apaise en son absence ; dans l'obsession phobique, l'angoisse naît de la simple évocation mentale et persiste même en l'absence totale de l'objet.",
                "explanation": "C'est le critère différentiel cardinal posé aux pages 18 et 20 du CM 3-4 entre névrose phobique (évitement efficace) et obsession phobique (assiègement mental inévitable)."
            },
            {
                "letter": "B",
                "text": "La « phobie d'impulsion » est en réalité une variété d'obsession (obsession impulsive) caractérisée par la crainte obsédante et égodystonique de commettre un acte absurde, sacrilège ou criminel, lequel n'est pratiquement jamais commis.",
                "explanation": "Malgré son nom trompeur de « phobie d'impulsion », le CM 3-4 (page 18) la classe bien parmi les trois variétés d'obsessions de la névrose obsessionnelle."
            },
            {
                "letter": "C",
                "text": "Contrairement à une simple compulsion de lavage ou de vérification dotée d'une logique apparente, le rituel obsessionnel revêt un caractère magique et conjuratoire : si le sujet tente d'y résister ou craint une imperfection dans son exécution, l'angoisse augmente et impose de tout recommencer.",
                "explanation": "La page 19 du CM 3-4 détaille ce mécanisme d'annulation et d'enlisement pouvant occuper plusieurs heures par jour (Angoisse -> Rituel -> Apaisement temporaire -> Répétition)."
            },
            {
                "letter": "D",
                "text": "Dans l'obsession idéative, le sujet n'éprouve aucune rumination mentale mais présente uniquement une paralysie motrice hystérique.",
                "explanation": "L'obsession idéative consiste précisément en des ruminations mentales envahissantes portant sur la morale, la métaphysique, les mots sacrilèges, les chiffres, l'ordre ou la symétrie."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 3 & 4 (Pages 17-22)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le CM 3-4 exige de maîtriser ces nuances sémiologiques : persistance mentale hors présence de l'objet dans l'obsession phobique (vs apaisement par évitement dans la phobie), appartenance de la phobie d'impulsion à la névrose obsessionnelle sans passage à l'acte, et caractère conjuratoire/magique des rituels."
    },
    {
        "id": 173,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-10",
        "theme": "P1 – Ch.3 (3.5) La psychose : fonctionnement psychotique, délire",
        "question": "Dans le CM 5 consacré à la psychose (pages 2-6), comment s'articulent le rapport à la réalité, les processus psychiques, la relation d'objet et l'échec du narcissisme ?",
        "options": [
            {
                "letter": "A",
                "text": "Le fonctionnement psychotique est marqué par l'envahissement du Moi par les processus primaires, la défaillance de la fonction de symbolisation et un conflit opposant les besoins pulsionnels élémentaires à la réalité extérieure.",
                "explanation": "Contrairement à la névrose (conflit interne désirs/interdits avec primat des processus secondaires), la psychose voit les processus primaires submerger un Moi fragmentaire."
            },
            {
                "letter": "B",
                "text": "L'organisation défensive psychotique associe déni de la réalité, projection et clivage du Moi, concourant à des phénomènes de dédoublement, de dépersonnalisation ou de déréalisation.",
                "explanation": "La page 4 du CM 5 relie explicitement cette triade défensive archaïque aux troubles de l'expérience de soi et du monde."
            },
            {
                "letter": "C",
                "text": "L'échec du narcissisme entraîne un repli autistique, un désinvestissement des objets de la réalité commune et une néo-construction objectale (« néo-réalité » délirante) d'autant plus radicale que les fixations sont régressives.",
                "explanation": "Le délire constitue une tentative de reconstruction d'un monde conforme au désir face à une réalité extérieure rejetée."
            },
            {
                "letter": "D",
                "text": "Sémiologiquement, une idée délirante se définit comme une fabulation volontaire que le patient corrige aisément dès qu'on lui présente un argument logique.",
                "explanation": "La page 6 du CM 5 distingue formellement le délire du mensonge, de la fabulation et de l'idée fausse (rectifiable) : le délire se caractérise par une certitude inébranlable, inaccessible au raisonnement logique."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 2-6)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le CM 5 synthétise la métapsychologie de la psychose : Moi morcelé, indifférenciation fusionnelle Moi/non-Moi, défaut de symbolisation, envahissement par les processus primaires, défenses par déni/projection/clivage et construction d'une néo-réalité délirante marquée par l'adhésion inébranlable et la méconnaissance de l'état morbide."
    },
    {
        "id": 174,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-11",
        "theme": "P1 – Ch.3 (3.5.2) La schizophrénie",
        "question": "Vignette clinique (CM 5, pages 7-15) : Un jeune homme de 21 ans est hospitalisé en urgence. Depuis 48 heures, sans prodrome, il affirme avec une conviction absolue que ses organes se liquéfient, que ses membres bougent à distance par ondes magnétiques et que ses pensées résonnent en écho hors de son crâne ; il passe en quelques minutes de l'exaltation mystique aux sanglots terrifiés. Quel diagnostic et quelle surveillance évolutive s'imposent d'après le CM 5 ?",
        "options": [
            {
                "letter": "A",
                "text": "Le début brutal, le polymorphisme thématique et mécanismique ainsi que les fluctuations thymiques intenses orientent en premier lieu vers une psychose délirante aiguë (bouffée délirante aiguë).",
                "explanation": "Tableau typique décrit aux pages 14-15 du CM 5 : installation brutale, richesse polymorphe des thèmes (influence, transformation, mystique) et labilité thymique majeure."
            },
            {
                "letter": "B",
                "text": "Ce tableau illustre la coexistence d'hallucinations psychiques sans sensorialité (écho de la pensée), d'hallucinations cénesthésiques (liquéfaction des organes) et d'hallucinations kinesthésiques (mouvements imposés).",
                "explanation": "La page 14 du CM 5 définit précisément les hallucinations cénesthésiques (transformation corporelle interne), kinesthésiques (mouvements) et psychiques (sans sensorialité)."
            },
            {
                "letter": "C",
                "text": "Si ce tableau délirant persiste au-delà de quelques semaines sans résolution, le diagnostic de bouffée délirante aiguë doit être récusé au profit de la crainte d'une entrée dans une schizophrénie chronique ou une psychose maniaco-dépressive.",
                "explanation": "Règle pronostique cardinale de la page 15 du CM 5 : la BDA est par définition transitoire et résolutive à court terme."
            },
            {
                "letter": "D",
                "text": "Il s'agit d'un délire paranoïaque chronique systématisé de jalousie, ne nécessitant aucune hospitalisation.",
                "explanation": "Le délire paranoïaque est chronique, ordonné, cohérent et interprétatif sans hallucinations polymorphes ni bouleversement aigu ; à l'inverse, la BDA exige une hospitalisation."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 11, 14-15)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Cette vignette réunit tous les marqueurs sémiologiques de la bouffée délirante aiguë (début brutal, polymorphisme, hallucinations psychiques + cénesthésiques + kinesthésiques, oscillations thymiques) ainsi que son enjeu évolutif majeur vis-à-vis de la schizophrénie et de la PMD."
    },
    {
        "id": 175,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-12",
        "theme": "P1 – Ch.3 (3.5.3) Délires chroniques systématisés / paranoïa",
        "question": "Comparez, à l'appui du CM 5 (pages 12-19), la paranoïa, la psychose maniaco-dépressive (PMD) et la dépression névrotique/non psychotique :",
        "options": [
            {
                "letter": "A",
                "text": "Dans la paranoïa (« pathologie de la croyance »), le délire est ordonné, clair et systématisé ; le sujet conserve une perception conforme à la réalité et ses capacités d'adaptation en dehors du secteur délirant de sa pensée.",
                "explanation": "C'est la spécificité des délires chroniques systématisés (interprétation, relation/référence, passionnels) exposée page 12 du CM 5."
            },
            {
                "letter": "B",
                "text": "Dans la PMD, l'évolution alterne des accès mélancoliques et/ou maniaques séparés par des « intervalles libres » exempts de toute manifestation thymique ou psychotique, contrairement à l'état dépressif chronique où le sujet garde contact avec la réalité et conscience de son trouble.",
                "explanation": "La page 17 du CM 5 fonde le diagnostic différentiel entre PMD et dépression sur trois critères : aspect cyclique, caractère transitoire (intervalles libres) et perte de contact avec la réalité lors des accès."
            },
            {
                "letter": "C",
                "text": "Lors du traitement d'un accès mélancolique de PMD (thèmes d'indignité, ruine, damnation, incurabilité), le risque suicidaire disparaît dès que le ralentissement psychomoteur commence à se lever.",
                "explanation": "Piège clinique majeur (page 17 du CM 5) ! Le risque suicidaire est au contraire particulièrement élevé au moment précis de la levée de l'inhibition psychomotrice."
            },
            {
                "letter": "D",
                "text": "Lorsqu'un sujet paranoïaque présente des vérifications répétitives (ex : inspecter ses serrures), celles-ci découlent d'une interprétation délirante égosyntonique sans conscience morbide, à l'inverse du TOC névrotique où le sujet critique l'absurdité de sa compulsion.",
                "explanation": "Distinction sémiologique essentielle soulignée page 13 du CM 5 (« Les obsessions et les rituels dans la paranoïa »)."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 5 (Pages 12-13, 17-19)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le CM 5 met en relief la cohérence sectorisée de la paranoïa (sans conscience morbide même dans ses pseudo-rituels), la cyclicité avec intervalles libres et perte de réalité de la PMD, et l'extrême vigilance requise face au risque suicidaire lors de la levée de l'inhibition mélancolique."
    },
    {
        "id": 176,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-13",
        "theme": "P1 – Ch.1 (1.1) Psychologie clinique : repères, définition, éthique",
        "question": "Dans la conclusion générale de la Partie 1 (Vavassori & Harrati, 2018 ; Sironi, 2003, p. 63-64), quels défis contemporains s'imposent au psychologue clinicien ?",
        "options": [
            {
                "letter": "A",
                "text": "Les logiques managériales néolibérales et de rendement bousculent le temps du sujet en obstruant les notions d'historicisation, de résistance du symptôme et d'après-coup.",
                "explanation": "Vavassori & Harrati (2018) analysent l'inconfort du clinicien face aux discours scientistes, sanitaires et gestionnaires qui tentent de confisquer la clinique du singulier."
            },
            {
                "letter": "B",
                "text": "Selon Françoise Sironi (2003), la psychologie clinique contemporaine repose sur trois axes : éclairer la complexité des mécanismes psychologiques en interaction avec le monde, être « action » en réinterrogeant les pratiques, et être « prospective » face aux mutations technologiques et scientifiques.",
                "explanation": "Ces trois axes (p. 63-64) font de la psychologie clinique une science incontournable parmi les sciences du vivant."
            },
            {
                "letter": "C",
                "text": "Face aux avancées des neurosciences, le psychologue clinicien doit renoncer définitivement à l'écoute de l'histoire subjective pour n'utiliser que des protocoles standardisés de rendement.",
                "explanation": "Tout le propos de Vavassori & Harrati invite au contraire à assumer une position d'action pour défendre une clinique de l'histoire du sujet dans ses dimensions psychiques et biopsychosociales."
            },
            {
                "letter": "D",
                "text": "Comme le montre également l'étude de Weisberg et al. (2008, CM 1), une vigilance critique est indispensable face aux arguments neuroscientifiques réductionnistes utilisés dans les champs judiciaire, éducatif ou politique.",
                "explanation": "Cette conclusion fait directement écho aux slides 14-15 du CM 1 sur l'attrait trompeur des détails neuroscientifiques chez les non-experts."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slides 14-15) & Polycopié P1 Conclusion (p. 63-64)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La conclusion de S. Harrati et D. Vavassori articule les enjeux sociopolitiques actuels : résister à l'effacement de la temporalité psychique (historicisation, après-coup) par les logiques de rendement et incarner les trois axes de Sironi (complexité, action réflexive, prospective)."
    },

    # =========================================================================
    # PARTIE 2 : APPROCHE MULTIDIMENSIONNELLE (CM1/TD1, CM3/TD3, CM4/TD4, CM5/TD5)
    # =========================================================================
    {
        "id": 177,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-14",
        "theme": "P2 – Approche multidimensionnelle : modèles en psychopathologie (§1-3)",
        "question": "À propos des fondements historiques et épistémologiques du modèle biopsychosocial (Partie 2, CM1/TD1, p. 6-8), quelles propositions sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "Dès la première moitié du XXe siècle, Adolf Meyer fait figure de précurseur en insistant sur les contributions égales des déterminismes biologiques, psychologiques et socioculturels, avant la théorisation du modèle biopsychosocial par George L. Engel dans Science en 1977.",
                "explanation": "Le cours (p. 6-7) identifie Adolf Meyer comme précurseur direct puis George L. Engel (1977) comme théoricien du modèle biopsychosocial en réaction au réductionnisme biomédical."
            },
            {
                "letter": "B",
                "text": "Cette approche intègre trois dimensions complémentaires : une dimension objective (biologique), une dimension subjective (psychologique, affective, vécue) et une dimension intersubjective (sociale, familiale, culturelle).",
                "explanation": "Ce triptyque (objectif / subjectif / intersubjectif, p. 7) fonde l'absence de dichotomie rigide entre maladies physiques et troubles psychologiques."
            },
            {
                "letter": "C",
                "text": "Parmi les 4 postulats de Cole, Saravay & Levinson (1998), l'alliance et le maintien de la relation thérapeutique sont jugés secondaires dès lors qu'un traitement pharmacologique est prescrit.",
                "explanation": "Le 4e postulat de Cole, Saravay & Levinson (1998, p. 7) stipule explicitement : « pour évaluer et prendre en charge les patients, la relation thérapeutique doit être établie et maintenue »."
            },
            {
                "letter": "D",
                "text": "Selon Barlow et Durand (2007), la causalité multidimensionnelle fonctionne comme un système de boucles rétroactives où chaque composante affecte les autres et ne peut plus être isolée hors de son contexte.",
                "explanation": "Conception systémique de la causalité (p. 8) dépassant tout modèle causal linéaire unidimensionnel."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM1/TD1 Approche biopsychosociale (p. 6-8)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le modèle biopsychosocial (Meyer, puis Engel 1977) dépasse les causalités linéaires en articulant les dimensions objective (bio), subjective (psycho) et intersubjective (sociale) au sein de boucles rétroactives systémiques (Barlow & Durand) et de quatre postulats incluant la relation thérapeutique (Cole et al., 1998)."
    },
    {
        "id": 178,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-15",
        "theme": "P2 – Approche multidimensionnelle : modèles en psychopathologie (§1-3)",
        "question": "Comment s'articulent finement le modèle « diathèse-stress » et le « modèle réciproque gènes-environnement » (Rendle & Plomin, 1992 ; Kendler, 2001) présentés en Partie 2 (CM1/TD1, p. 8-9) ?",
        "options": [
            {
                "letter": "A",
                "text": "Il existe une relation inverse entre intensité de la diathèse et sévérité du stresseur requis : plus la vulnérabilité est élevée, plus des circonstances de vie anodines suffisent à déclencher le trouble (et inversement).",
                "explanation": "Principe quantitatif fondamental du modèle diathèse-stress détaillé page 8 du polycopié P2."
            },
            {
                "letter": "B",
                "text": "Dans tous les modèles de vulnérabilité-stress, la diathèse est exclusivement de nature génétique ou neurochimique.",
                "explanation": "La page 9 précise expressément : « Tous les modèles de vulnérabilité n'incluent pas une vulnérabilité biologique » — la diathèse peut aussi être psychologique (trait de personnalité, schémas cognitifs dysfonctionnels) ou situationnelle."
            },
            {
                "letter": "C",
                "text": "Le modèle réciproque gènes-environnement postule que la dotation génétique d'un individu peut elle-même augmenter la probabilité qu'il rencontre ou provoque des événements de vie stressants (ex : impulsivité favorisant les petits accidents déclenchant une phobie sang-accident-injection).",
                "explanation": "Exemple exact de Barlow & Durand / Kendler (p. 8-9) montrant que gènes et environnement ne sont pas deux variables indépendantes passives."
            },
            {
                "letter": "D",
                "text": "Une personne porteuse d'une vulnérabilité pour un trouble peut ne jamais le développer (ou n'en présenter qu'une forme bénigne) si le niveau de stress reste bas ou si ses stratégies d'ajustement (coping) sont fonctionnelles.",
                "explanation": "La diathèse n'est qu'une prédisposition probabiliste modulée par l'environnement et les ressources adaptatives (Nevid et al., 2009)."
            }
        ],
        "correct": ["A", "C", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM1/TD1 Modèle diathèse-stress (p. 8-9)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Au-delà de l'interaction classique vulnérabilité/stresseur (où la diathèse peut être biologique mais aussi psychologique/cognitive), le modèle réciproque gènes-environnement (Rendle & Plomin ; Kendler) montre que certaines dispositions héritées accroissent activement l'exposition aux stresseurs."
    },
    {
        "id": 179,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-16",
        "theme": "P2 – Approche multidimensionnelle : facteurs de risque et de protection (§4)",
        "question": "Concernant les facteurs de risque et de protection ainsi que les limites méthodologiques de l'approche biopsychosociale (Partie 2, CM1/TD1, p. 9-10 ; Chabrol, 2011), quelles affirmations sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "Les adversités de l'enfance (trouble psychiatrique parental, violence familiale, carences, abus) ont tendance à s'associer et exercent un effet additif dans le développement et la persistance des troubles à l'âge adulte.",
                "explanation": "Effet cumulatif/additif des facteurs de risque familiaux et précoces souligné p. 9-10 (les facteurs familiaux se situant à la charnière de l'individuel et du socioculturel)."
            },
            {
                "letter": "B",
                "text": "Selon Chabrol (2011), les troubles de l'adolescence peuvent traduire des réponses face à une société de compétition et d'exclusion : résignation dans les dépressions, fuite dans l'abus de substances psychoactives et protestation dans les conduites délinquantes.",
                "explanation": "Lecture psychosociale précise de Chabrol (2011) citée page 10 sur les facteurs socioculturels et scolaires souvent négligés."
            },
            {
                "letter": "C",
                "text": "Un facteur de risque constitue une cause directe, nécessaire et obligatoire qui entraîne systématiquement l'apparition de la pathologie.",
                "explanation": "Le cours (p. 9) insiste : « un facteur de risque ou de protection n'est en rien obligatoire à l'apparition ou non de la pathologie. Ce sont des susceptibilités »."
            },
            {
                "letter": "D",
                "text": "Si la grande complexité du modèle biopsychosocial rend difficile l'isolement d'une cause précise chez un individu, les études longitudinales permettent de démontrer qu'une variable a précédé le trouble et y contribue de façon unique et indépendante.",
                "explanation": "Limite épistémologique du modèle (Nevid et al., 2009) et apport méthodologique décisif des études longitudinales (Chabrol, 2011, p. 10)."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM1/TD1 Facteurs de risque & Limites (p. 9-10)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Les facteurs de risque et de protection agissent comme des susceptibilités probabilistes (avec effet additif des adversités précoces et résonance sociale à l'adolescence selon Chabrol). Les études longitudinales sont indispensables pour établir l'antériorité temporelle d'un facteur."
    },
    {
        "id": 180,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-17",
        "theme": "P2 – Les méthodes : entretien clinique, évaluation",
        "question": "Dans le cours sur les méthodes d'évaluation en psychologie (Partie 2, CM3/TD3, p. 20-23), comment se structurent la démarche en « entonnoir », l'étude de cas et les objectifs de Shea (2005) ?",
        "options": [
            {
                "letter": "A",
                "text": "Comparée à un « entonnoir » (Hawkins, 1979 ; Peterson, 1968), l'évaluation clinique débute par un recueil très large sur de multiples sphères de fonctionnement avant de resserrer progressivement l'investigation vers la source du problème.",
                "explanation": "Métaphore méthodologique centrale (p. 20) articulant entretiens non structurés au départ puis semi-structurés ou structurés pour vérifier des hypothèses précises."
            },
            {
                "letter": "B",
                "text": "L'analyse psychopathologique d'un cas (Fischer & Tarquinio, 2006) intègre trois niveaux : l'analyse sémiologique, l'analyse diagnostique et l'analyse psychologique (mode de fonctionnement du sujet, histoire, personnalité en contexte), allant ainsi au-delà du seul diagnostic.",
                "explanation": "La démarche d'évaluation clinique dépasse le simple étiquetage diagnostique pour fonder une prise en charge adaptée à la singularité du sujet."
            },
            {
                "letter": "C",
                "text": "Selon Nevid, Rathus et Greene (2009), l'entretien clinique est une méthode purement intuitive qui ne requiert aucun apprentissage théorique ni schéma-type.",
                "explanation": "Les auteurs dénoncent précisément « l'illusion qu'il s'agit d'une méthode intuitive » (p. 23) et rappellent les 5 rubriques du schéma-type anamnestique."
            },
            {
                "letter": "D",
                "text": "Parmi les 7 objectifs principaux de l'entretien d'évaluation définis par Shea (2005) figurent l'engagement dans l'alliance thérapeutique, le recueil de données valides, la compréhension empathique évolutive, mais aussi la réduction partielle de l'anxiété, le fait de donner espoir et de s'assurer de la venue au rendez-vous suivant.",
                "explanation": "Shea (2005, p. 23) intègre pleinement la dimension thérapeutique et contenante dès le premier entretien d'évaluation."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM3/TD3 L'entretien clinique (p. 20-23)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "L'évaluation clinique procède en entonnoir et articule analyse sémiologique, diagnostique et psychologique. Loin d'être intuitif, l'entretien obéit à une méthodologie rigoureuse (anamnèse en 5 axes) et poursuit les 7 objectifs cliniques et relationnels de Shea (2005)."
    },
    {
        "id": 181,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-18",
        "theme": "P2 – Les méthodes : entretien clinique, évaluation",
        "question": "Quelles propositions décrivent exactement l'« examen de l'état mental » (Barlow & Durand, 2007), les qualités psychométriques des tests et les modalités de l'observation (Partie 2, CM3/TD3, p. 23-25) ?",
        "options": [
            {
                "letter": "A",
                "text": "L'examen de l'état mental repose sur l'observation systématique (notamment non verbale) couvrant 5 catégories : apparence et comportements, processus de pensée, humeur et affect, fonctionnement intellectuel, et orientation (spatio-temporelle et identitaire).",
                "explanation": "Ce sont exactement les 5 catégories de l'examen mental selon Barlow & Durand (2007) détaillées page 23."
            },
            {
                "letter": "B",
                "text": "En psychométrie, la « fidélité » désigne le degré de pertinence du test à mesurer ce qu'il prétend mesurer, tandis que la « validité » désigne la constance de la mesure dans le temps.",
                "explanation": "Inversion classique ! La validité est le degré de pertinence du test à mesurer ce qu'il prétend mesurer, tandis que la fidélité est la constance du test à donner la même mesure pour un même élément (p. 24)."
            },
            {
                "letter": "C",
                "text": "Les échelles de Wechsler (WPPSI en préscolaire, WISC en âge scolaire, WAIS chez l'adulte) évaluent l'intelligence, le MMPI est un inventaire de personnalité (vrai/faux), la figure de Rey est un test neuropsychologique et le Rorschach / TAT / Patte Noire sont des tests projectifs.",
                "explanation": "Correspondance exacte de l'ensemble des outils psychométriques et projectifs enseignés page 24 du cours."
            },
            {
                "letter": "D",
                "text": "Dans l'observation formelle et l'évaluation comportementale, le clinicien cible un comportement spécifique mesurable pour repérer ses antécédents et ses conséquences, démarche pouvant être complétée par l'auto-observation (self-monitoring) du patient.",
                "explanation": "Analyse fonctionnelle comportementale (antécédent -> comportement cible -> conséquences) et self-monitoring présentés page 25."
            }
        ],
        "correct": ["A", "C", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM3/TD3 Examen mental, Tests & Observation (p. 23-25)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le chapitre sur les méthodes exige de distinguer validité (pertinence de l'objet mesuré) et fidélité (constance de la mesure), de maîtriser les 5 axes de l'examen mental, la typologie des tests (projectifs, personnalité, intelligence, neuropsychologiques, échelles VABS/ADOS/CBCL) et l'observation fonctionnelle."
    },
    {
        "id": 182,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-19",
        "theme": "P2 – Annonce diagnostique et psychoéducation",
        "question": "Concernant le processus diagnostique (Maxmen & Ward, 1995), le cadre légal (loi du 4 mars 2002) et les limites du diagnostic (Partie 2, CM4/TD4, p. 26-28), quelles propositions sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "Selon Maxmen et Ward (1995), la démarche diagnostique rigoureuse comporte 7 étapes allant du recueil multi-sources et de l'examen clinique jusqu'à l'évaluation de l'incertitude et au diagnostic différentiel tenant compte des comorbidités.",
                "explanation": "Les 7 étapes séquentielles de Maxmen & Ward (1995) garantissent que le diagnostic ne repose jamais sur une impression hâtive."
            },
            {
                "letter": "B",
                "text": "En vertu de la loi du 4 mars 2002, l'information sur l'état de santé est délivrée lors d'un entretien individuel, mais la volonté d'un patient d'être tenu dans l'ignorance d'un diagnostic doit être respectée, sauf lorsque des tiers sont exposés à un risque de transmission.",
                "explanation": "Nuance juridique essentielle citée textuellement page 26 du cours (droit de savoir ET droit de ne pas savoir, avec sa seule exception légale)."
            },
            {
                "letter": "C",
                "text": "Lane et Flemming (2001) recommandent de poser rapidement un diagnostic définitif sur la base d'un seul symptôme pathognomonique dès la première rencontre.",
                "explanation": "Au contraire (p. 28), Lane et Flemming dénoncent l'incapacité de certains cliniciens à reconnaître les limites de leurs compétences et les effets néfastes du diagnostic précipité fondé sur des positions pathognomoniques abusives."
            },
            {
                "letter": "D",
                "text": "Si l'annonce diagnostique met souvent fin à une errance angoissante et oriente le traitement, Morrison (2008) souligne le risque d'étiquetage et de stigmatisation sociale lorsqu'elle n'est pas accompagnée de psychoéducation et d'une description du fonctionnement singulier.",
                "explanation": "Un diagnostic isolé « lancé à la tête du patient » est contre-productif ; seule son intégration psychoéducative lui confère une vertu thérapeutique."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM4/TD4 Diagnostic, Loi de 2002 & Limites (p. 26-28)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Le diagnostic obéit aux 7 étapes de Maxmen & Ward et au cadre de la loi Kouchner du 4 mars 2002 (entretien individuel et respect du souhait d'ignorance hors risque de transmission). Il doit éviter trois écueils : simplification réductrice, étiquetage stigmatisant (Morrison) et précipitation pathognomonique (Lane & Flemming)."
    },
    {
        "id": 183,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-20",
        "theme": "P2 – Annonce diagnostique et psychoéducation",
        "question": "Lors de l'annonce d'un diagnostic psychiatrique lourd et de la mise en place de la psychoéducation (Partie 2, CM4/TD4, p. 28-31 ; Bonsack, Rexhaj & Favrod, 2015 ; HAS), quelles affirmations correspondent au cours ?",
        "options": [
            {
                "letter": "A",
                "text": "Pendant l'annonce, le praticien doit rester volontairement évasif sur les risques futurs (emploi, couple, effets secondaires comme la prise de poids) afin de ménager le patient.",
                "explanation": "Piège explicite de la page 29 ! « Il serait tentant de rester plutôt évasif, les risques ne se réalisant pas toujours ; mais le principe de précaution incite les autorités sanitaires à demander qu'ils soient tous mentionnés. »"
            },
            {
                "letter": "B",
                "text": "Le processus réactionnel du patient et de l'entourage traverse typiquement le choc, la négation (où le professionnel annonciateur est souvent clivé et pris pour « bouc émissaire / oiseau de mauvais augure »), la détresse/désespoir, puis — après un temps variable de résilience — l'adaptation et enfin la réorganisation.",
                "explanation": "Séquence complète des réactions psychologiques décrite page 29 du polycopié P2."
            },
            {
                "letter": "C",
                "text": "Selon Bonsack, Rexhaj et Favrod (2015), la psychoéducation articule trois dimensions (pédagogique, psychologique, comportementale) et transforme la relation soignant-soigné en réduisant l'asymétrie du savoir au profit d'un partenariat éclairé.",
                "explanation": "Au-delà de l'information, elle vise la clarification de l'identité, l'empowerment (appropriation du pouvoir d'agir) et la prévention des rechutes."
            },
            {
                "letter": "D",
                "text": "Une séance psychoéducative ponctuelle unique suffit à garantir une efficacité définitive sur le long terme sans rappel ultérieur.",
                "explanation": "La page 27 précise formellement : « une intervention psycho-éducative ponctuelle n'est efficace que sur le moyen terme. Il est nécessaire de répéter les informations, guider et remotiver périodiquement le patient et son entourage »."
            }
        ],
        "correct": ["B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM4/TD4 Annonce, Réactions & Psychoéducation (p. 27-31)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "L'annonce diagnostique (encadrée par les recommandations HAS) exige souplesse, préparation, transparence sur l'avenir (principe de précaution) et accueil des défenses initiales (choc, négation, professionnel pris pour bouc émissaire). Couplée à une psychoéducation répétée dans la durée (Bonsack et al., 2015), elle instaure un partenariat réduisant l'asymétrie thérapeutique."
    },
    {
        "id": 184,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-21",
        "theme": "P2 – Psychopathologie développementale",
        "question": "Quels principes théoriques définissent le paradigme de la « psychopathologie développementale » selon Sroufe & Rutter (1984), Bowlby (1978) et Cicchetti (1984) (Partie 2, CM5/TD5, p. 32-35) ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans son acception paradigmatique, la psychopathologie développementale se limite strictement à l'inventaire des troubles survenant avant la puberté.",
                "explanation": "Le cours (p. 32) distingue la « psychopathologie de l'enfant » du paradigme de la « psychopathologie développementale », qui étudie les origines et trajectoires des patterns inadaptés sur toute la vie (enfance, adolescence et âge adulte) en articulant développement normal et pathologique."
            },
            {
                "letter": "B",
                "text": "Héritée des « developmental pathways » de Bowlby (1978), la métaphore de l'arborescence de Sroufe (1997) distingue quatre trajectoires types, dont la trajectoire D (inadaptation initiale réorientée positivement) correspond au phénomène de résilience.",
                "explanation": "Les 4 trajectoires de Sroufe (p. 32-33) sont : A (adaptation continue), B (inadaptation continue), C (adaptation initiale puis bascule pathologique) et D (inadaptation initiale suivie de changements positifs = résilience)."
            },
            {
                "letter": "C",
                "text": "Le développement obéit à l'épigenèse et à un modèle transactionnel (Sameroff) : individu et environnement se modifient mutuellement par boucles de feed-back dans une causalité circulaire probabiliste (et jamais selon un déterminisme linéaire strict).",
                "explanation": "À chaque étape émergent des tâches normatives dont la résolution influence de manière probabiliste (non fatale) l'adaptation à l'étape suivante (p. 34)."
            },
            {
                "letter": "D",
                "text": "Contrairement aux approches psychanalytique ou cognitivo-comportementale, la psychopathologie développementale n'est pas associée à une technique psychothérapeutique unique per se, mais inspire fortement les interventions préventives.",
                "explanation": "Il n'existe pas de clé thérapeutique universelle face à la diversité des trajectoires ; le clinicien doit aménager sur mesure les contextes relationnel, institutionnel et préventif (p. 34-35)."
            }
        ],
        "correct": ["B", "C", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM5/TD5 Psychopathologie développementale (p. 32-35)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La psychopathologie développementale (Sroufe & Rutter, Cicchetti, Sameroff) est un paradigme intégratif vie entière fondé sur l'interaction réciproque normal/pathologique, l'arborescence probabiliste des trajectoires (4 voies de Sroufe), la causalité transactionnelle circulaire et la prévention."
    },
    {
        "id": 185,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-22",
        "theme": "P2 – Psychopathologie développementale",
        "question": "Vignette développementale (CM5/TD5, p. 33) : Suite au décès brutal d'un parent (même facteur de risque initial), Léa, qui présentait un attachement insécure, développe un épisode dépressif, tandis que son frère Enzo, fréquentant un groupe de pairs déviants, développe un trouble des conduites ; un troisième enfant entouré d'un tuteur soutenant poursuit une scolarité harmonieuse. Par ailleurs, dans la classe d'Enzo, un autre élève présente le même trouble des conduites mais issu d'une tout autre histoire (carence précoce sans deuil). Quels concepts sont illustrés ici ?",
        "options": [
            {
                "letter": "A",
                "text": "Les devenirs divergents de Léa, d'Enzo et du troisième enfant à partir d'un même facteur de vulnérabilité/risque initial illustrent le principe de « multifinalité ».",
                "explanation": "Définition et exemple exacts de Wenar & Kerig (2000) cités page 33 du cours : un même facteur initial génère des issues différentes selon l'interaction avec d'autres facteurs."
            },
            {
                "letter": "B",
                "text": "Le fait qu'Enzo et son camarade aboutissent tous deux à un même trouble des conduites à partir de constellations de facteurs et de trajectoires différentes illustre le principe d'« équifinalité ».",
                "explanation": "L'équifinalité désigne la convergence de voies développementales distinctes vers une même issue clinique (p. 33)."
            },
            {
                "letter": "C",
                "text": "Conjuguées à la nature transactionnelle du développement, l'équifinalité et la multifinalité posent le « problème de la spécificité » et éclairent la fréquence élevée des comorbidités dans l'enfance et l'adolescence (de l'ordre de 50 % selon Price & Lento, 2001).",
                "explanation": "Il devient très difficile d'associer un facteur unique à un trouble unique, expliquant la co-occurrence fréquente anxiété/dépression ou TDAH/troubles des conduites (p. 33)."
            },
            {
                "letter": "D",
                "text": "Cette situation démontre que le point de départ traumatique prédit de façon linéaire et irréversible le point d'arrivée psychopathologique.",
                "explanation": "Elle démontre exactement l'inverse : « une trajectoire développementale n'obéit jamais à un déterminisme strict (le point de départ ne prédit pas le point d'arrivée de manière linéaire) » (p. 33)."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM5/TD5 Équifinalité, Multifinalité & Spécificité (p. 33)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "Ce cas concret met en scène le triptyque conceptuel majeur du CM5 de Partie 2 : multifinalité (une même origine -> issues plurielles), équifinalité (origines plurielles -> même issue) et problème de la spécificité (comorbidité avoisinant 50 % chez l'enfant et l'adolescent)."
    },
    {
        "id": 186,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-23",
        "theme": "P2 – Psychopathologie développementale",
        "question": "Dans l'étude de la dépression de l'enfant et de l'adolescent (Partie 2, CM5/TD5, p. 35-36), comment l'expression sémiologique évolue-t-elle précisément selon l'âge et la maturation cognitive ?",
        "options": [
            {
                "letter": "A",
                "text": "Chez le nourrisson prédominent les perturbations de l'attachement et des apprentissages ; la perte d'estime de soi n'apparaît pas avant 5-6 ans, l'auto-dépréciation ne s'exprime qu'après 8 ans et le pessimisme après 10 ans.",
                "explanation": "Repères chronologiques précis donnés page 35 du cours illustrant la dépendance du symptôme au développement cognitif et affectif."
            },
            {
                "letter": "B",
                "text": "Chez l'enfant, la colère prédomine fréquemment et masque la tristesse, ce qui peut piéger le clinicien en l'orientant à tort vers un trouble de l'opposition ou des conduites.",
                "explanation": "Piège sémiologique majeur signalé p. 35-36 : l'affect dépressif infantile s'exprime souvent sur un versant externalisé colérique."
            },
            {
                "letter": "C",
                "text": "À l'adolescence, la tristesse est toujours spontanément verbalisée, l'insomnie totale remplace systématiquement le sommeil et l'irritabilité disparaît.",
                "explanation": "C'est l'inverse (p. 36) : chez l'adolescent, la tristesse est moins verbalisée (peur de stigmatisation, déni), l'irritabilité est souvent le principal trouble des affects, l'hypersomnie est habituelle, les conduites alimentaires sont perturbées et les idées suicidaires doivent être activement recherchées."
            },
            {
                "letter": "D",
                "text": "La prévalence de la dépression majeure est estimée à environ 2 % chez l'enfant et de 4 à 8 % chez l'adolescent (chiffres probablement sous-estimés en raison de la méconnaissance du trouble).",
                "explanation": "Données épidémiologiques exactes du polycopié P2 (p. 35)."
            }
        ],
        "correct": ["A", "B", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM5/TD5 Dépression de l'enfant et de l'adolescent (p. 35-36)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "L'exemple de la dépression juvénile illustre parfaitement la psychopathologie développementale : les symptômes se transforment avec l'âge (attachement chez le bébé -> perte d'estime de soi dès 5-6 ans, auto-dépréciation > 8 ans, pessimisme > 10 ans ; colère trompeuse chez l'enfant ; irritabilité, anxiété, hypersomnie et risque suicidaire chez l'adolescent)."
    },
    {
        "id": 187,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-24",
        "theme": "P2 – Psychopathologie développementale",
        "question": "Concernant les facteurs déterminants (cognitifs, familiaux, génétiques), le pronostic et le mécanisme d'« auto-aggravation » de la dépression de l'enfant et de l'adolescent (Partie 2, CM5/TD5, p. 36-37), quelles affirmations sont exactes ?",
        "options": [
            {
                "letter": "A",
                "text": "Sur le plan cognitif, les enfants déprimés s'attribuent peu les événements positifs (qu'ils imputent à la chance) mais se mettent davantage en cause personnellement pour les événements négatifs.",
                "explanation": "Biais attributionnel dépressogène décrit page 36, tandis que les activités physiques et sportives constituent un facteur de protection valorisant."
            },
            {
                "letter": "B",
                "text": "Les données génétiques (15 % de risque si un parent est dépressif — même en cas d'adoption par des parents non dépressifs — contre 2 à 3 % en population générale, et 70 % de concordance chez les jumeaux monozygotes) prouvent que les gènes déclenchent inévitablement la maladie sans rôle de l'environnement.",
                "explanation": "La page 36-37 conclut expressément l'inverse : même avec 70 % chez les monozygotes, les gènes ne déclenchent pas inévitablement la maladie mais transmettent seulement une susceptibilité activée par le modèle éducatif, les conflits familiaux ou les événements de vie."
            },
            {
                "letter": "C",
                "text": "Un début précoce (avant 15 ans), la sévérité clinique, l'altération psychosociale, les idées suicidaires, les comorbidités et la psychopathologie parentale sont prédictifs d'une durée prolongée de la dépression (avec un taux de rechute estimé entre 40 et 70 %).",
                "explanation": "Liste exacte des 6 facteurs pronostiques de chronicisation et du taux de rechute figurant page 37."
            },
            {
                "letter": "D",
                "text": "Le processus dépressif comporte une boucle d'« auto-aggravation » : les troubles de l'attention font chuter les résultats scolaires et l'irritabilité provoque des ruptures relationnelles, ce qui dégrade en retour l'estime de soi et aggrave l'humeur dépressive.",
                "explanation": "Cercle vicieux transactionnel décrit en conclusion du chapitre (p. 37) illustrant le renforcement réciproque entre le trouble et ses répercussions."
            }
        ],
        "correct": ["A", "C", "D"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM5/TD5 Déterminants & Pronostic de la dépression (p. 36-37)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "La dépression de l'enfant et de l'adolescent conjugue susceptibilité génétique non déterministe (15 % enfants biologiques ou adoptés, 70 % jumeaux monozygotes), facteurs relationnels/familiaux (50 % des enfants déprimés ont un parent déprimé), biais cognitifs d'attribution et boucles d'auto-aggravation scolaire et interpersonnelle."
    },
    {
        "id": 188,
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-25",
        "theme": "P2 – Les méthodes : entretien clinique, évaluation",
        "question": "Synthèse transversale Partie 1 & Partie 2 (dans le strict périmètre du partiel) : quelles articulations entre posture clinique psychanalytique et démarche d'évaluation multidimensionnelle sont conformes aux enseignements de l'UE 304 ?",
        "options": [
            {
                "letter": "A",
                "text": "Dans le schéma-type de l'entretien anamnestique (P2, CM3), l'exploration de l'état de santé somatique et des prises médicamenteuses est indispensable car certaines affections physiques ou traitements retentissent directement sur l'humeur et le fonctionnement psychologique.",
                "explanation": "Cinquième volet du schéma-type anamnestique (p. 22) incarnant concrètement l'interaction somato-psychique du modèle biopsychosocial."
            },
            {
                "letter": "B",
                "text": "Lorsqu'un patient enfant ou adulte présente d'importantes difficultés d'expression verbale, l'observation directe des interactions verbales et non verbales peut s'avérer plus pertinente que le seul entretien (Norimatsu & Pigem, 2008).",
                "explanation": "Principe méthodologique rappelé page 25 du cours de Partie 2."
            },
            {
                "letter": "C",
                "text": "Tant en Partie 1 (Chagnon, 2014 ; analyse processuelle) qu'en Partie 2 (Chabrol, 2011 ; étude de cas), les modèles théoriques et outils diagnostiques ne doivent jamais réduire ni figer le sujet dans une étiquette, mais servir d'hypothèses au service de sa singularité.",
                "explanation": "Convergence éthique majeure des deux parties du cours : refus de la réification du patient et primat de la compréhension globale du sujet en situation."
            },
            {
                "letter": "D",
                "text": "Les épreuves projectives (Rorschach, TAT, Patte Noire) reposent sur un matériel standardisé entièrement univoque interdisant toute projection imaginaire ou association libre.",
                "explanation": "C'est l'inverse (p. 24) : les tests projectifs utilisent un matériel ambigu sollicitant l'association libre afin de permettre la projection des conflits, défenses et désirs inconscients."
            }
        ],
        "correct": ["A", "B", "C"],
        "type": "qcm",
        "correction_source_type": "syllabus",
        "correction_source": "Synthèse transversale CM P1 & Polycopié P2 (CM1, CM3, CM4, CM5)",
        "correction_source_detail": DOC_DETAIL,
        "explanation": "À travers leurs épistémologies respectives, les deux parties évaluées au partiel convergent sur la rigueur du recueil clinique (anamnèse somato-psychique, observation, tests projectifs à matériel ambigu) et sur le respect éthique de la singularité irréductible du patient."
    }
]

NEW_OPEN = [
    {
        "id": "OPEN-15",
        "type": "open",
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-OUV-01",
        "theme": "P1 – Ch.2 (2.1) Clinique psychanalytique du symptôme",
        "question": "En vous appuyant sur le CM 1 et le Chapitre 2 de la Partie 1, expliquez en quoi la conception psychanalytique du symptôme s'oppose à la conception médicale psychiatrique, puis développez les trois caractéristiques fondamentales du symptôme (inertie, sens et valeur de satisfaction pulsionnelle).",
        "points": "8",
        "max_lines": "20",
        "guidelines": [
            "1. Opposition épistémologique (CM 1) : clinique médicale objectivante (symptôme = signe d'un dysfonctionnement à supprimer, classification critériologique athéorique) vs clinique psychanalytique subjectivante (symptôme = marque singulière du sujet ayant une fonction de solution dans l'économie subjective) (2 pts)",
            "2. L'inertie du symptôme : résistance à la guérison rapide et complaisance du Moi, conduisant Freud (1920) à introduire la 2e topique et l'au-delà du principe de plaisir (2 pts)",
            "3. Le sens du symptôme : formation de l'inconscient (comme le rêve ou le lapsus) issue du retour du refoulé déformé par condensation et déplacement — substitution signifiante (2 pts)",
            "4. La valeur de satisfaction pulsionnelle : satisfaction substitutive paradoxale (jouissance cachée dans la souffrance, compulsion de répétition), faisant du symptôme une « formation mixte / composite » (2 pts)"
        ],
        "model_answer": "1. Deux conceptions opposées du symptôme (CM 1) :\nLa clinique d'inspiration médicale psychiatrique (tendance naturaliste) envisage le symptôme de l'extérieur comme le signe objectif d'un dysfonctionnement venant troubler une harmonie préalable, classé dans une nosographie critériologique athéorique et voué à être supprimé. À l'inverse, la clinique d'orientation psychanalytique (tendance humaniste) conçoit le symptôme comme la marque singulière du sujet, produit de son histoire et remplissant une véritable fonction de solution et d'équilibre dans son économie subjective.\n\n2. Les trois caractéristiques du symptôme (Chapitre 2) :\n- L'inertie du symptôme : bien que le patient se plaigne de la face d'encombrement et de souffrance de son symptôme, Freud constate très tôt une résistance tenace à sa disparition (complaisance du Moi). Cette butée thérapeutique conduit Freud, dès 1920 (« Au-delà du principe de plaisir »), à remanier sa théorie avec la seconde topique et le dualisme pulsions de vie / pulsions de mort.\n- Le sens du symptôme (versant signifiant) : construit sur le même modèle que le rêve, le lapsus ou l'acte manqué, le symptôme est une formation de l'inconscient traduisant le retour du refoulé. Pour franchir la censure, la représentation inconsciente se déforme par condensation et déplacement : le symptôme porte ainsi un « vouloir dire » énigmatique adressé à l'écoute clinique.\n- La valeur de satisfaction pulsionnelle (versant libidinal) : le symptôme procure à l'insu du sujet une satisfaction sexuelle substitutive venant suppléer celle qui a été empêchée par le refoulement, sous l'emprise de la compulsion de répétition. Le symptôme apparaît dès lors comme une « formation mixte ou composite », nouant substitution signifiante et satisfaction pulsionnelle paradoxale.",
        "correction_source_type": "syllabus",
        "correction_source": "CM 1 (Slide 12) & Polycopié P1 Ch. 2.1 (p. 19-20)",
        "correction_source_detail": DOC_DETAIL
    },
    {
        "id": "OPEN-16",
        "type": "open",
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-OUV-02",
        "theme": "P2 – Annonce diagnostique et psychoéducation",
        "question": "À partir du cours sur l'annonce diagnostique et la psychoéducation (Partie 2, CM4/TD4), exposez l'intérêt et le cadre légal du diagnostic ainsi que ses limites, puis décrivez les étapes réactionnelles traversées par le patient et son entourage lors de l'annonce et le rôle thérapeutique de la psychoéducation.",
        "points": "8",
        "max_lines": "20",
        "guidelines": [
            "1. Cadre légal (loi du 4 mars 2002 : droit à l'information en entretien individuel et respect du droit d'ignorer sauf risque de transmission à des tiers) et intérêts (fin de l'errance diagnostique, orientation du traitement, observance, communication interprofessionnelle, pronostic) (2 pts)",
            "2. Limites du diagnostic : risque de simplification réductrice, d'étiquetage et de stigmatisation sociale (Morrison, 2008), et danger du diagnostic précipité fondé sur des signes supposés pathognomoniques (Lane & Flemming, 2001) (2 pts)",
            "3. Étapes réactionnelles à l'annonce : choc initial -> négation / clivage (soignant pris pour bouc émissaire / oiseau de mauvais augure) -> détresse et désespoir -> temps de résilience -> adaptation -> réorganisation (2 pts)",
            "4. Rôle de la psychoéducation (Bonsack et al., 2015) : intervention didactique et psychothérapeutique en 3 dimensions (pédagogique, psychologique, comportementale), partenariat réduisant l'asymétrie du savoir, devant être répétée dans le temps pour prévenir les rechutes (2 pts)"
        ],
        "model_answer": "1. Cadre légal et utilité du diagnostic :\nEn France, la loi du 4 mars 2002 consacre le droit de toute personne à être informée sur son état de santé lors d'un entretien individuel, tout en imposant de respecter sa volonté d'être tenue dans l'ignorance (sauf risque de transmission à des tiers). Établi avec rigueur (7 étapes de Maxmen & Ward), le diagnostic soulage souvent l'angoisse liée à l'errance diagnostique, oriente la stratégie thérapeutique, favorise l'observance, facilite la communication entre praticiens et permet d'anticiper les facteurs de rechute.\n\n2. Limites et écueils à éviter :\nUn diagnostic isolé comporte toutefois trois limites majeures : il risque de simplifier abusivement la complexité singulière du sujet ; il peut induire un étiquetage source de stéréotypes et de stigmatisation sociale (Morrison, 2008) ; enfin, posé de manière précipitée sans reconnaître les limites de ses compétences (Lane & Flemming, 2001), il s'avère délétère.\n\n3. Dynamique réactionnelle à l'annonce :\nL'annonce d'un trouble sévère confronte le patient et sa famille à une séquence émotionnelle marquée par : 1) le choc initial ; 2) une phase de négation et parfois de clivage où le clinicien annonciateur devient le « bouc émissaire » focalisant la colère ; 3) une phase de détresse et de désespoir (anxiété, impuissance, vécu dépressif) ; puis, après un temps variable de résilience, 4) l'adaptation (reprise d'appui sur les ressources personnelles) et 5) la réorganisation (perspective constructive et adhésion aux soins).\n\n4. Apport indissociable de la psychoéducation :\nDéfinie par Bonsack, Rexhaj et Favrod (2015) autour de trois dimensions (pédagogique, psychologique et comportementale), la psychoéducation accompagne l'annonce en transformant la relation soignant-malade : elle réduit l'asymétrie du savoir au profit d'un partenariat éclairé, renforce l'autonomie et limite les rechutes, à condition d'être répétée et soutenue périodiquement sur le long terme.",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM4/TD4 Annonce diagnostique & Psychoéducation (p. 26-31)",
        "correction_source_detail": DOC_DETAIL
    },
    {
        "id": "OPEN-17",
        "type": "open",
        "document": DOC_NAME,
        "source": DOC_SOURCE,
        "q_num": "PTL-OUV-03",
        "theme": "P2 – Psychopathologie développementale",
        "question": "Définissez le paradigme de la psychopathologie développementale (Sroufe & Rutter, 1984 ; Sameroff) en présentant les quatre trajectoires de Sroufe (1997) ainsi que les concepts d'équifinalité, de multifinalité et de causalité transactionnelle. Illustrez votre propos à l'aide de l'exemple de la dépression de l'enfant et de l'adolescent.",
        "points": "10",
        "max_lines": "22",
        "guidelines": [
            "1. Définition paradigmatique : étude vie entière des origines et trajectoires des patterns inadaptés en articulant développement normal et pathologique (Sroufe & Rutter, 1984 ; Cicchetti, 1984) (2 pts)",
            "2. Arborescence de Sroufe (1997) : les 4 trajectoires types (adaptation continue, inadaptation continue, adaptation puis bascule négative, inadaptation initiale suivie de réorientation positive = résilience) (2.5 pts)",
            "3. Modèle transactionnel (causalité circulaire probabiliste individu <-> environnement), équifinalité (voies multiples -> même trouble), multifinalité (même risque -> issues multiples) et problème de la spécificité / comorbidités à 50 % (3 pts)",
            "4. Illustration par la dépression juvénile : variation développementale des symptômes selon l'âge (estime de soi 5-6 ans, auto-dépréciation > 8 ans, colère chez l'enfant, irritabilité/hypersomnie à l'adolescence), interaction vulnérabilité génétique / milieu familial et boucle d'auto-aggravation (2.5 pts)"
        ],
        "model_answer": "1. Paradigme de la psychopathologie développementale :\nAu-delà de la seule psychopathologie de l'enfant, la psychopathologie développementale (Sroufe & Rutter, 1984 ; Cicchetti, 1984) est un paradigme intégratif et holistique qui étudie la genèse et l'évolution des trajectoires d'inadaptation tout au long de la vie, en postulant que l'étude du développement normal et celle du pathologique s'éclairent mutuellement.\n\n2. Les trajectoires en arborescence (Sroufe, 1997) :\nDans la lignée de Bowlby, Sroufe représente le développement comme un arbre dont les branches illustrent quatre trajectoires probabilistes : A) continuité d'adaptations positives ; B) continuité d'inadaptations culminant en trouble ; C) adaptation positive initiale rompue par des bouleversements négatifs ; D) inadaptation initiale réorientée positivement grâce à des facteurs protecteurs (résilience).\n\n3. Causalité transactionnelle, équifinalité et multifinalité :\nSelon les modèles transactionnels (Sameroff), l'enfant et son environnement se transforment mutuellement via des boucles de rétroaction (causalité circulaire non déterministe). Deux principes majeurs en découlent : l'équifinalité (des constellations différentes de facteurs mènent à un même trouble) et la multifinalité (un même facteur de risque initial débouche sur des issues variées selon les facteurs associés), ce qui pose le problème de la spécificité et explique le taux élevé de comorbidités (~50 %).\n\n4. Illustration par la dépression de l'enfant et de l'adolescent :\nCe trouble illustre premièrement la transformation développementale de l'expression clinique : perturbations de l'attachement chez le nourrisson, perte d'estime de soi à partir de 5-6 ans, auto-dépréciation après 8 ans, pessimisme après 10 ans, colère masquant la tristesse chez l'enfant, puis irritabilité prédominante, hypersomnie et risque suicidaire à l'adolescence. Il illustre enfin la dynamique transactionnelle : une susceptibilité génétique (non fatale) interagit avec les événements de vie et le climat familial, tandis qu'un cercle vicieux d'auto-aggravation (chute scolaire et conflits liés à l'irritabilité dégradant en retour l'estime de soi) entretient la trajectoire dépressive.",
        "correction_source_type": "syllabus",
        "correction_source": "Polycopié P2 – CM5/TD5 Psychopathologie développementale (p. 32-37)",
        "correction_source_detail": DOC_DETAIL
    }
]


def main():
    # 1. Update 304/config.json
    config_path = os.path.join(UE_304_DIR, "config.json")
    with open(config_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    doc_ids = [d["id"] for d in cfg.get("official_documents", [])]
    if "doc-partiel-complexe-2025" not in doc_ids:
        cfg["official_documents"].append({
            "id": "doc-partiel-complexe-2025",
            "name": DOC_NAME,
            "filename": "304_Sujet_Blanc_Complexe_Perimetre_Partiel.pdf",
            "format": "25 QCM Complexes • 3 Questions ouvertes",
            "year": "2025-2026",
            "session": "Périmètre Officiel Partiel",
            "description": "25 QCM exigeants à choix multiples fins, vignettes cliniques et diagnostics différentiels + 3 questions ouvertes couvrant strictement le périmètre officiel du partiel (P1 : CM 1 à 5 jusqu'à la psychose ; P2 : CM 1, 3, 4 et 5 — hors perversion, classifications et TSA)."
        })
        with open(config_path, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
        print(f"✓ Added '{DOC_NAME}' to 304/config.json (total: {len(cfg['official_documents'])} docs)")

    # 2. Update 304/data/questions_database.json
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
    print(f"✓ Added {added_qcms} complex QCMs to 304/data/questions_database.json (total: {len(qcms)} QCMs)")

    # 3. Update 304/data/open_questions.json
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
    print(f"✓ Added {added_open} complex open questions to 304/data/open_questions.json (total: {len(opens)} open questions)")


if __name__ == "__main__":
    main()
