#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build the full UE303_questions_database.xlsx, CSVs, and JSON databases in 303/data/
Matches UE301 and UE304 in structure, styling, and column ordering.
"""

import os
import json
import csv
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

from data_exam_blanc_2026 import EXAMS_BLANC_2026
from data_exams_part1 import EXAMS_PART1
from data_exams_part2 import EXAMS_PART2
from data_exams_part3 import EXAMS_PART3
from data_td_livret import EXAMS_TD_LIVRET, OPEN_TD_LIVRET
from data_open_questions import OPEN_QUESTIONS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCS_DIR = os.path.join(BASE_DIR, "..", "docs")
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
OUTPUT_XLSX = os.path.join(DOCS_DIR, "UE303_questions_database.xlsx")

LETTERS = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]


def main():
    os.makedirs(DOCS_DIR, exist_ok=True)
    os.makedirs(DATA_DIR, exist_ok=True)

    all_exams = EXAMS_BLANC_2026 + EXAMS_PART1 + EXAMS_PART2 + EXAMS_TD_LIVRET + EXAMS_PART3
    all_open = OPEN_TD_LIVRET + OPEN_QUESTIONS
    total_qcm = sum(len(e["questions"]) for e in all_exams)
    print(f"Loaded {len(all_exams)} exam sets with a total of {total_qcm} QCM questions.")
    print(f"Loaded {len(all_open)} open questions.")

    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    header_font = Font(name="Arial", size=10, bold=True, color="FFFFFF")
    header_fill = PatternFill(start_color="1F3864", end_color="1F3864", fill_type="solid")
    header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)

    cell_font = Font(name="Arial", size=9)
    cell_align_left = Alignment(horizontal="left", vertical="top", wrap_text=True)
    cell_align_center = Alignment(horizontal="center", vertical="top", wrap_text=True)

    thin_border = Border(
        left=Side(style="thin", color="D9D9D9"),
        right=Side(style="thin", color="D9D9D9"),
        top=Side(style="thin", color="D9D9D9"),
        bottom=Side(style="thin", color="D9D9D9")
    )

    # -------------------------------------------------------------------------
    # 1. SHEET: QCM
    # -------------------------------------------------------------------------
    ws_qcm = wb.create_sheet(title="QCM")
    ws_qcm.views.sheetView[0].showGridLines = True
    qcm_headers = [
        "Document", "Source file(s)", "Q n°", "Theme / chapter", "Question",
        "Answer A", "Answer B", "Answer C", "Answer D", "Answer E",
        "Answer F", "Answer G", "Answer H", "Answer I", "Answer J",
        "Answer", "Correction Source"
    ]
    ws_qcm.append(qcm_headers)
    ws_qcm.row_dimensions[1].height = 28

    for col_idx in range(1, len(qcm_headers) + 1):
        cell = ws_qcm.cell(1, col_idx)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_align

    qcm_col_widths = {
        "A": 26, "B": 35, "C": 8, "D": 42, "E": 68,
        "F": 35, "G": 35, "H": 35, "I": 35, "J": 35,
        "K": 35, "L": 35, "M": 35, "N": 35, "O": 35,
        "P": 12, "Q": 38
    }
    for col_letter, width in qcm_col_widths.items():
        ws_qcm.column_dimensions[col_letter].width = width

    qcm_json_list = []
    global_q_id = 1

    for exam in all_exams:
        doc_name = exam["document"]
        src_file = exam["source"]
        c_type = exam.get("c_type", "syllabus")
        c_src = exam.get("c_src", "PDF du cours")
        c_detail = exam.get("c_detail", "PY00303T-SI_26-27-R-IRIS.pdf (Polycopié officiel S. Perrissol)")

        for q in exam["questions"]:
            q_num = q["q_num"]
            theme = q["theme"]
            q_text = q["question"]
            opts = q.get("options", {})
            ans = q.get("answer", "")
            q_exp = q.get("explanation", "")
            opt_exps = q.get("option_explanations", {})

            excel_q_text = f"[{q['context_title']}] {q['context']}\n\n{q_text}" if q.get("context") else q_text
            row_opts = [opts.get(l, "") for l in LETTERS]
            row_data = [
                doc_name, src_file, q_num, theme, excel_q_text,
                *row_opts, ans, f"{c_src} : {c_detail}"
            ]
            ws_qcm.append(row_data)
            curr_row = ws_qcm.max_row

            for c_idx in range(1, len(row_data) + 1):
                c = ws_qcm.cell(curr_row, c_idx)
                c.font = cell_font
                c.border = thin_border
                if c_idx in (3, 16):
                    c.alignment = cell_align_center
                else:
                    c.alignment = cell_align_left

            options_json = []
            for letter in LETTERS:
                if letter in opts and opts[letter]:
                    opt_obj = {"letter": letter, "text": opts[letter]}
                    if letter in opt_exps and opt_exps[letter]:
                        opt_obj["explanation"] = opt_exps[letter]
                    options_json.append(opt_obj)

            correct_letters = [l.strip() for l in ans.split(",") if l.strip()]

            item_json = {
                "id": global_q_id,
                "document": doc_name,
                "source": src_file,
                "q_num": str(q_num),
                "theme": theme,
                "question": q_text,
                "options": options_json,
                "correct": correct_letters,
                "type": "qcm",
                "correction_source_type": c_type,
                "correction_source": c_src,
                "correction_source_detail": c_detail
            }
            if q_exp:
                item_json["explanation"] = q_exp
            if q.get("context"):
                item_json["context"] = q["context"]
            if q.get("context_title"):
                item_json["context_title"] = q["context_title"]
            if q.get("tables_html"):
                item_json["tables_html"] = q["tables_html"]

            qcm_json_list.append(item_json)
            global_q_id += 1

    # -------------------------------------------------------------------------
    # 2. SHEET: Open questions
    # -------------------------------------------------------------------------
    ws_open = wb.create_sheet(title="Open questions")
    ws_open.views.sheetView[0].showGridLines = True
    open_headers = [
        "Document", "Source file", "Q n°", "Theme / chapter", "Question",
        "Points", "Max lines", "Answer Guidelines", "Model Answer (Corrigé type rédigé)",
        "Correction Source"
    ]
    ws_open.append(open_headers)
    ws_open.row_dimensions[1].height = 28

    for col_idx in range(1, len(open_headers) + 1):
        cell = ws_open.cell(1, col_idx)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_align

    open_col_widths = {
        "A": 28, "B": 32, "C": 10, "D": 42, "E": 65,
        "F": 10, "G": 10, "H": 55, "I": 85, "J": 35
    }
    for col_letter, width in open_col_widths.items():
        ws_open.column_dimensions[col_letter].width = width

    open_json_list = []
    for idx, oq in enumerate(all_open, start=1):
        c_type = oq.get("c_type", "syllabus")
        c_src = oq.get("c_src", "PDF du cours")
        c_detail = oq.get("c_detail", "PY00303T-SI_26-27-R-IRIS.pdf (Polycopié officiel S. Perrissol)")
        row_data = [
            oq["document"], oq["source"], oq["q_num"], oq["theme"], oq["question"],
            oq["points"], oq["max_lines"], oq["guidelines"], oq["model_answer"],
            f"{c_src} : {c_detail}"
        ]
        ws_open.append(row_data)
        curr_row = ws_open.max_row

        for c_idx in range(1, len(row_data) + 1):
            c = ws_open.cell(curr_row, c_idx)
            c.font = cell_font
            c.border = thin_border
            if c_idx in (3, 6, 7):
                c.alignment = cell_align_center
            else:
                c.alignment = cell_align_left

        guidelines_list = [g.strip() for g in oq["guidelines"].split("|") if g.strip()]
        oq_item = {
            "id": f"OPEN-{idx}",
            "type": "open",
            "document": oq["document"],
            "source": oq["source"],
            "q_num": oq["q_num"],
            "theme": oq["theme"],
            "question": oq["question"],
            "points": oq["points"],
            "max_lines": oq["max_lines"],
            "guidelines": guidelines_list,
            "model_answer": oq["model_answer"],
            "correction_source_type": c_type,
            "correction_source": c_src,
            "correction_source_detail": c_detail
        }
        if oq.get("context"):
            oq_item["context"] = oq["context"]
        if oq.get("context_title"):
            oq_item["context_title"] = oq["context_title"]
        if oq.get("tables_html"):
            oq_item["tables_html"] = oq["tables_html"]
        open_json_list.append(oq_item)

    # -------------------------------------------------------------------------
    # 3. SHEET: Notes
    # -------------------------------------------------------------------------
    ws_notes = wb.create_sheet(title="Notes")
    ws_notes.views.sheetView[0].showGridLines = True
    notes_headers = ["Topic", "Note"]
    ws_notes.append(notes_headers)
    ws_notes.row_dimensions[1].height = 28

    for col_idx in range(1, len(notes_headers) + 1):
        cell = ws_notes.cell(1, col_idx)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_align

    ws_notes.column_dimensions["A"].width = 24
    ws_notes.column_dimensions["B"].width = 110

    notes_data = [
        ("Scope & Structure", "Base de données exhaustive des questions d'examen de l'UE PY00303T (Statistiques en psychologie, Stéphane Perrissol, Université Toulouse Jean Jaurès). La structure reproduit rigoureusement celle des UE 301 et 304 avec trois onglets : 'QCM', 'Open questions' et 'Notes'."),
        ("Correction Source", "Chaque question précise l'origine exacte de sa clé de correction : (1) 'Corrigé officiel' pour les annales disposant du document ou diaporama de correction officiel de S. Perrissol (2024-2025 Session 1, 2024-2025 Examen Blanc, 2023-2024 Session 1) ; (2) 'PDF du cours' pour les réponses établies et vérifiées à partir du polycopié officiel PY00303T-SI_26-27-R-IRIS.pdf (2023-2024 Examen Blanc n°2, 2022-2023 Session 1, 2016-2017 Session 1, Entraînement Intensif, Exercices ouverts) ; (3) 'Généré par IA' pour la banque complémentaire."),
        ("Exams covered", f"{len(all_exams)} sujets complets intégrés pour un total de {total_qcm} QCM : 2026-2027 Examen Blanc (14 Q), 2024-2025 Session 1 (14 Q), 2024-2025 Examen Blanc (14 Q), 2023-2024 Session 1 (17 Q), 2023-2024 Examen Blanc n°2 (15 Q), 2022-2023 Session 1 (16 Q), 2016-2017 Session 1 (18 Q), Livret d'exercices TD UE303 (19 Q), et Entraînement Intensif – Cas Similaires aux Annales (20 Q)."),
        ("Chapitres & Thèmes", "Les questions sont structurées en 5 chapitres couvrant 2 parties : Partie 1 (Ch. 1 Variables & Plans expérimentaux ; Ch. 2 Hypothèses H0/H1, seuil α, erreurs Type 1/2 et décision) et Partie 2 (Ch. 3 Conditions d'application Shapiro-Wilk/Levene & Choix du test ; Ch. 4 Échantillons indépendants : t de Student, t de Welch, U de Mann-Whitney ; Ch. 5 Échantillons appariés & échantillon unique : t apparié, W de Wilcoxon, test du signe, t unique, normes APA).")
    ]

    for topic, note in notes_data:
        ws_notes.append([topic, note])
        curr_row = ws_notes.max_row
        c_a = ws_notes.cell(curr_row, 1)
        c_b = ws_notes.cell(curr_row, 2)
        c_a.font = Font(name="Arial", size=9, bold=True)
        c_a.alignment = cell_align_left
        c_a.border = thin_border
        c_b.font = cell_font
        c_b.alignment = cell_align_left
        c_b.border = thin_border

    wb.save(OUTPUT_XLSX)
    print(f"✅ Successfully written Excel file to: {OUTPUT_XLSX}")

    csv_qcm_path = os.path.join(DOCS_DIR, "UE303_questions.csv")
    with open(csv_qcm_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        for row in ws_qcm.iter_rows(values_only=True):
            writer.writerow(row)
    print(f"✅ Saved QCM CSV data to: {csv_qcm_path}")

    csv_open_path = os.path.join(DOCS_DIR, "UE303_open_questions.csv")
    with open(csv_open_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        for row in ws_open.iter_rows(values_only=True):
            writer.writerow(row)
    print(f"✅ Saved Open Questions CSV to: {csv_open_path}")

    json_qcm_path = os.path.join(DATA_DIR, "questions_database.json")
    with open(json_qcm_path, "w", encoding="utf-8") as f:
        json.dump(qcm_json_list, f, ensure_ascii=False, indent=2)
    print(f"✅ Saved QCM JSON data to: {json_qcm_path}")

    json_open_path = os.path.join(DATA_DIR, "open_questions.json")
    with open(json_open_path, "w", encoding="utf-8") as f:
        json.dump(open_json_list, f, ensure_ascii=False, indent=2)
    print(f"✅ Saved Open Questions JSON data to: {json_open_path}")


if __name__ == "__main__":
    main()
