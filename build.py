#!/usr/bin/env python3
"""Build the static QCM apps.

Usage:
    python3 build.py            # build every UE folder (one containing ue.json) + the landing page
    python3 build.py 304 301    # build only the given UEs (+ the landing page)

Each UE folder (e.g. 304/) holds only its own content:
    ue.json                  identity: code, title, short_title, level
    data/questions_database.json, data/open_questions.json, data/embedded_ai_bank.json
    allowed_emails.json      access list (local only, never committed)
The shared HTML/JS lives in template/app.html. The output is <UE>/index.html, and a landing
page linking to all UEs is written to ./index.html (served by GitHub Pages).
"""
import hashlib
import html as html_lib
import json
import os
import subprocess
import sys
import tempfile
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(ROOT, "template", "app.html")
CDN_TAG = '<script src="https://cdn.tailwindcss.com"></script>'


def load_json(path, default=None):
    if not os.path.exists(path):
        if default is not None:
            return default
        sys.exit(f"❌ Missing file: {os.path.relpath(path, ROOT)}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def discover_ues():
    return sorted(
        d for d in os.listdir(ROOT)
        if os.path.isfile(os.path.join(ROOT, d, "ue.json"))
    )


# --------------------------------------------------------------------------
# Dark mode (generated from a palette map; kept outside Tailwind's purge)
# --------------------------------------------------------------------------
def build_dark_css():
    P = "html.dark "
    rules = []

    def add(selector, decl):
        rules.append(f"{P}{selector}{{{decl}}}")

    def tok(t):
        return f'[class~="{t}"]'

    surfaces = {
        "bg-white": "#1e293b", "bg-slate-50": "#0f172a", "bg-slate-100": "#1e293b",
        "bg-slate-100/80": "rgba(30,41,59,.85)",
        "bg-slate-200": "#334155", "bg-slate-300": "#475569",
        "bg-white/80": "rgba(15,23,42,.7)", "bg-white/85": "rgba(15,23,42,.75)",
        "bg-white/90": "rgba(15,23,42,.75)", "bg-white/95": "rgba(30,41,59,.95)",
    }
    for t, c in surfaces.items():
        add(tok(t), f"background-color:{c}")
    for t, c in {"hover:bg-slate-50": "#273449", "hover:bg-slate-100": "#273449",
                 "hover:bg-slate-100/80": "#273449", "hover:bg-slate-200": "#3b4a61",
                 "hover:bg-slate-300": "#475569"}.items():
        add(tok(t) + ":hover", f"background-color:{c}")
    for t in ("bg-slate-50/40", "bg-slate-50/50", "bg-slate-50/70", "hover:bg-slate-50/70", "hover:bg-slate-50/80"):
        add(tok(t) + (":hover" if t.startswith("hover:") else ""), "background-color:rgba(15,23,42,.55)")
    for t in ("bg-slate-200/70", "bg-slate-200/80"):
        add(tok(t), "background-color:rgba(51,65,85,.8)")

    hues = {"amber": "245,158,11", "emerald": "16,185,129", "indigo": "99,102,241",
            "purple": "168,85,247", "rose": "244,63,94", "blue": "59,130,246"}
    for hue, rgb in hues.items():
        for shade, alpha in (("50", .12), ("100", .2), ("200", .3)):
            names = [f"bg-{hue}-{shade}"] + [f"bg-{hue}-{shade}/{a}" for a in (20, 30, 40, 50, 60, 70, 80, 90, 95)]
            for n in names:
                add(tok(n), f"background-color:rgba({rgb},{alpha})")
                add(tok("hover:" + n) + ":hover", f"background-color:rgba({rgb},{alpha + .08})")
    for hue in hues:
        for n in (f"from-{hue}-50", f"from-{hue}-50/40", f"from-{hue}-50/70", f"from-{hue}-50/80",
                  f"to-{hue}-50", f"to-{hue}-50/20", f"to-{hue}-50/50", f"to-{hue}-50/80", f"via-{hue}-50"):
            add(tok(n), "background-image:none;background-color:rgba(30,41,59,.9)")
    add(tok("via-white"), "background-image:none;background-color:rgba(30,41,59,.9)")

    texts = {"text-slate-900": "#f1f5f9", "text-slate-800": "#e2e8f0", "text-slate-700": "#cbd5e1",
             "text-slate-600": "#cbd5e1", "text-slate-500": "#94a3b8", "text-slate-400": "#94a3b8",
             "hover:text-slate-900": "#f8fafc", "hover:text-slate-800": "#f8fafc"}
    for t, c in texts.items():
        add(tok(t) + (":hover" if t.startswith("hover:") else ""), f"color:{c}")
    light = {"amber": "#fcd34d", "emerald": "#6ee7b7", "indigo": "#a5b4fc",
             "purple": "#d8b4fe", "rose": "#fda4af", "blue": "#93c5fd"}
    bright = {"amber": "#fef3c7", "emerald": "#d1fae5", "indigo": "#e0e7ff",
              "purple": "#f3e8ff", "rose": "#ffe4e6", "blue": "#dbeafe"}
    for hue, c in light.items():
        for shade in ("600", "700", "800", "900"):
            add(tok(f"text-{hue}-{shade}"), f"color:{c}")
        add(tok(f"text-{hue}-950"), f"color:{bright[hue]}")
    for n in ("hover:text-indigo-800", "hover:text-rose-800"):
        add(tok(n) + ":hover", "color:#e0e7ff")

    for t, c in {"border-slate-100": "#273449", "border-slate-200": "#334155", "border-slate-200/70": "#334155",
                 "border-slate-200/80": "#334155", "border-slate-300": "#475569", "divide-slate-200": "#334155"}.items():
        if t.startswith("divide"):
            add(tok(t) + " > * + *", f"border-color:{c}")
        else:
            add(tok(t), f"border-color:{c}")
    for hue, rgb in hues.items():
        for shade in ("100", "200", "300"):
            for n in (f"border-{hue}-{shade}", f"border-{hue}-{shade}/60"):
                add(tok(n), f"border-color:rgba({rgb},.4)")

    return (
        "html.dark{color-scheme:dark;}"
        "html.dark body{background-color:#0b1220 !important;color:#e2e8f0 !important}"
        "html.dark .card-white{background-color:#1e293b !important;border-color:#334155 !important;color:#e2e8f0 !important;box-shadow:none}"
        "html.dark textarea,html.dark input,html.dark select{background-color:#0f172a;color:#e2e8f0;border-color:#475569}"
        "html.dark ::placeholder{color:#64748b}"
        "html.dark .custom-scrollbar::-webkit-scrollbar-track{background:#0f172a}"
        "html.dark .custom-scrollbar::-webkit-scrollbar-thumb{background:#475569}"
        + "\n".join(rules)
    )


# --------------------------------------------------------------------------
# Tailwind precompilation (replaces the Play CDN <script>)
# --------------------------------------------------------------------------
def inline_tailwind(page):
    tw_bin = os.path.join(ROOT, "node_modules", ".bin", "tailwindcss")
    tw_source = os.path.join(ROOT, "template", ".tw_source.html")
    if not os.path.exists(tw_bin):
        print("⚠️  Tailwind CLI not found (run 'npm install' at the project root). Using the CDN script instead.")
        return page
    try:
        with open(tw_source, "w", encoding="utf-8") as f:
            f.write(page)
        with tempfile.TemporaryDirectory() as tmp:
            css_in = os.path.join(tmp, "in.css")
            css_out = os.path.join(tmp, "out.css")
            with open(css_in, "w", encoding="utf-8") as f:
                f.write("@tailwind base;\n@tailwind components;\n@tailwind utilities;\n")
            subprocess.run(
                [tw_bin, "-c", os.path.join(ROOT, "tailwind.config.js"), "-i", css_in, "-o", css_out, "--minify"],
                cwd=ROOT, check=True, capture_output=True, text=True,
            )
            with open(css_out, "r", encoding="utf-8") as f:
                css = f.read()
        print(f"   Tailwind precompiled and inlined ({len(css)} bytes of CSS).")
        return page.replace(CDN_TAG, "<style>" + css + "</style>")
    except (subprocess.CalledProcessError, OSError) as exc:
        print(f"⚠️  Tailwind precompilation failed, falling back to the CDN script: {getattr(exc, 'stderr', exc)}")
        return page
    finally:
        if os.path.exists(tw_source):
            os.remove(tw_source)


# --------------------------------------------------------------------------
# Per-UE build
# --------------------------------------------------------------------------
def read_allowed_users(ue_dir):
    raw_users = load_json(os.path.join(ue_dir, "allowed_emails.json"), default=[])
    users = []
    for item in raw_users:
        if isinstance(item, dict):
            email = str(item.get("email", "")).strip().lower()
            pin = str(item.get("pin", "")).strip()
            if email and pin:
                users.append({"email": email, "pin": pin})
        elif isinstance(item, str) and item.strip():
            parts = item.strip().split(":")
            email = parts[0].strip().lower()
            pin = parts[1].strip() if len(parts) > 1 else "1234"
            if email:
                users.append({"email": email, "pin": pin})
    return users


PROFILE_EMAIL_ALIASES = {
    "edantes610@protonmail.com": "k.burdillat@tbs-education.org",
    "k.burdillat@tbs-education.org": "k.burdillat@tbs-education.org",
}


def canonicalize_profile_email(email):
    norm = str(email or "").strip().lower() or "invite.local"
    return PROFILE_EMAIL_ALIASES.get(norm, norm)


def prune_ghost_unfinished_sessions(profile):
    sessions = profile.get("sessions")
    unfinished = profile.get("unfinishedSessions")
    if not isinstance(sessions, list) or not isinstance(unfinished, list):
        return
    completed_by_quiz = {}
    for s in sessions:
        if not isinstance(s, dict):
            continue
        ts = s.get("timestamp") or 0
        for qid_key in ("quizId", "fullQuizId"):
            qid = s.get(qid_key)
            if qid:
                completed_by_quiz[qid] = max(completed_by_quiz.get(qid, 0), ts)
    cleaned = []
    for d in unfinished:
        if not isinstance(d, dict):
            continue
        qid = d.get("fullQuizId") or d.get("quizId")
        started_at = d.get("startedAt") or 0
        if qid and qid in completed_by_quiz and completed_by_quiz[qid] >= started_at:
            continue
        cleaned.append(d)
    profile["unfinishedSessions"] = cleaned


def load_seeded_profiles(ue_dir, code):
    seed_dir = os.path.join(ue_dir, "data", "seeded_profiles")
    if not os.path.isdir(seed_dir):
        return {}
    by_email = {}
    for fname in sorted(os.listdir(seed_dir)):
        if not fname.endswith(".json"):
            continue
        fpath = os.path.join(seed_dir, fname)
        data = load_json(fpath, default=None)
        if not isinstance(data, dict) or not isinstance(data.get("questionStats"), dict):
            continue
        canonical = canonicalize_profile_email(data.get("email") or fname[:-5])
        prof = {
            "version": 1,
            "ueCode": str(code),
            "ueTitle": data.get("ueTitle", ""),
            "email": canonical,
            "createdAt": data.get("createdAt") or 0,
            "updatedAt": data.get("updatedAt") or 0,
            "sessions": list(data.get("sessions") or []),
            "questionStats": dict(data.get("questionStats") or {}),
            "savedQuizzes": list(data.get("savedQuizzes") or []),
            "unfinishedSessions": list(data.get("unfinishedSessions") or []),
        }
        prune_ghost_unfinished_sessions(prof)
        if canonical not in by_email:
            by_email[canonical] = prof
        else:
            existing = by_email[canonical]
            seen_s = {s.get("id") for s in existing["sessions"] if isinstance(s, dict) and s.get("id")}
            for s in prof["sessions"]:
                if isinstance(s, dict) and (not s.get("id") or s.get("id") not in seen_s):
                    existing["sessions"].append(s)
                    if s.get("id"):
                        seen_s.add(s["id"])
            existing["sessions"].sort(key=lambda x: x.get("timestamp") or 0, reverse=True)

            seen_q = {sq.get("quizId") for sq in existing["savedQuizzes"] if isinstance(sq, dict) and sq.get("quizId")}
            for sq in prof["savedQuizzes"]:
                if isinstance(sq, dict) and sq.get("quizId") and sq["quizId"] not in seen_q:
                    existing["savedQuizzes"].append(sq)
                    seen_q.add(sq["quizId"])
            existing["savedQuizzes"].sort(key=lambda x: x.get("savedAt") or 0, reverse=True)

            seen_d = {d.get("id") for d in existing["unfinishedSessions"] if isinstance(d, dict) and d.get("id")}
            for d in prof["unfinishedSessions"]:
                if isinstance(d, dict) and d.get("id") and d["id"] not in seen_d:
                    existing["unfinishedSessions"].append(d)
                    seen_d.add(d["id"])
            existing["unfinishedSessions"].sort(key=lambda x: x.get("updatedAt") or 0, reverse=True)

            for qk, st in prof["questionStats"].items():
                if not isinstance(st, dict):
                    continue
                ex_st = existing["questionStats"].get(qk)
                if not ex_st or (st.get("lastAttemptAt") or 0) >= (ex_st.get("lastAttemptAt") or 0):
                    existing["questionStats"][qk] = st
            existing["updatedAt"] = max(existing["updatedAt"] or 0, prof["updatedAt"] or 0)
            prune_ghost_unfinished_sessions(existing)

    result = {}
    for canonical, prof in by_email.items():
        raw_bytes = json.dumps(prof, sort_keys=True, ensure_ascii=False).encode("utf-8")
        seed_hash = "seed_" + hashlib.sha256(raw_bytes).hexdigest()[:16]
        result[canonical] = {
            "seedHash": seed_hash,
            "profile": prof,
        }
    return result


def build_ue(code):
    ue_dir = os.path.join(ROOT, code)
    cfg = load_json(os.path.join(ue_dir, "ue.json"))
    course_cfg = load_json(os.path.join(ue_dir, "config.json"), default={})
    data_dir = os.path.join(ue_dir, "data")

    qcm = load_json(os.path.join(data_dir, "questions_database.json"))
    for q in qcm:
        q["type"] = "qcm"
    open_q = load_json(os.path.join(data_dir, "open_questions.json"))
    for q in open_q:
        q["type"] = "open"
    ai_bank = load_json(os.path.join(data_dir, "embedded_ai_bank.json"))
    for q in ai_bank:
        if not q.get("type"):
            q["type"] = "qcm" if q.get("options") else "open"

    users = read_allowed_users(ue_dir)
    hashes = [hashlib.sha256(f"{u['email']}:{u['pin']}".encode("utf-8")).hexdigest() for u in users]

    parts_cfg = course_cfg.get("parts", {})
    categories = course_cfg.get("categories", [])
    official_docs = course_cfg.get("official_documents", [])
    ai_cfg = course_cfg.get("ai", {})
    open_ui_cfg = course_cfg.get("open_questions_ui", {})

    open_type_label = open_ui_cfg.get("label", "Questions ouvertes ✍️")
    open_type_short_label = open_ui_cfg.get("short_label", "Questions ouvertes")
    open_type_desc = open_ui_cfg.get("description", "Questions rédactionnelles notées sur barème officiel (4 à 12 pts)")
    open_default_checked = bool(open_ui_cfg.get("default_checked", False))

    part1_title = parts_cfg.get("part1", {}).get("title", "Partie 1")
    part1_icon = parts_cfg.get("part1", {}).get("icon", "🧠")
    part2_title = parts_cfg.get("part2", {}).get("title", "Partie 2")
    part2_icon = parts_cfg.get("part2", {}).get("icon", "📊")

    # Format CHAPTER_CATEGORIES JavaScript code
    cat_js_entries = []
    for c in categories:
        filter_js = c.get("filter_js")
        if not filter_js and "filter_contains" in c:
            conds = " || ".join([f"t.includes({json.dumps(x)})" for x in c["filter_contains"]])
            filter_js = f"(t) => {conds}"
        elif filter_js and not filter_js.startswith("("):
            filter_js = f"(t) => {filter_js}"
        entry = (
            f"      {{\n"
            f"        id: {json.dumps(c['id'])},\n"
            f"        partNum: {c.get('partNum', 1)},\n"
            f"        title: {json.dumps(c.get('title', ''))},\n"
            f"        description: {json.dumps(c.get('description', ''))},\n"
            f"        filterFn: {filter_js}\n"
            f"      }}"
        )
        cat_js_entries.append(entry)
    categories_js = "[\n" + ",\n".join(cat_js_entries) + "\n    ]"

    # Format dynamic category pills HTML
    pills = []
    current_part = None
    for cat in categories:
        if current_part is not None and cat.get("partNum") != current_part:
            pills.append('<span class="text-slate-300 font-light px-0.5">|</span>')
        current_part = cat.get("partNum")
        cid = cat['id']
        pill_label = cat.get("short_pill", cat.get("title", ""))
        pills.append(
            f'<button type="button" onclick="filterCategoryPill(\'{cid}\')" data-cat-id="{cid}" '
            f'class="cat-pill px-2.5 py-1 rounded-lg font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-50 transition whitespace-nowrap">\n'
            f'                  {html_lib.escape(pill_label)}\n'
            f'                </button>'
        )
    dynamic_pills_html = '\n                '.join(pills)
    if dynamic_pills_html:
        dynamic_pills_html = '<span class="text-slate-300 font-light px-0.5">|</span>\n                ' + dynamic_pills_html

    total_qcm_count = len(qcm)
    total_open_count = len(open_q)
    total_questions_count = total_qcm_count + total_open_count
    total_sessions_count = len(official_docs)
    total_qcm_sessions = len(set(q.get("document") for q in qcm if q.get("document")))
    total_open_sessions = len(set(q.get("document") for q in open_q if q.get("document")))

    years = []
    for d in official_docs:
        years.extend([int(y) for y in re.findall(r'\b(20\d\d)\b', d.get("name", ""))])
    years_range = f"{min(years)} - {max(years)}" if years else "2018 - 2025"

    ai_discipline = ai_cfg.get("discipline", cfg.get("title", f"UE {code}"))
    ai_instructions = ai_cfg.get("prompt_instructions", "")

    perim_cfg = course_cfg.get("exam_perimeter")
    exam_perimeter_exclude = perim_cfg.get("exclude_theme_substrings", []) if isinstance(perim_cfg, dict) else []
    exam_perimeter_html = ""
    if isinstance(perim_cfg, dict) and perim_cfg.get("title"):
        has_action_btn = bool(exam_perimeter_exclude)
        btn_html = ""
        if has_action_btn:
            btn_html = """
          <button type="button" id="btn-select-exam-perimeter" onclick="selectExamPerimeter()" class="px-3.5 py-1.5 rounded-xl bg-amber-600 hover:bg-amber-700 text-white text-xs font-extrabold shadow-xs transition flex items-center gap-1.5 cursor-pointer self-start sm:self-auto shrink-0">
            <span>🎯</span>
            <span id="btn-select-exam-perimeter-label">Sélectionner uniquement le périmètre du partiel</span>
          </button>"""
        elif perim_cfg.get("badge_right"):
            btn_html = f"""
          <span class="px-3 py-1 rounded-xl bg-amber-100 text-amber-900 border border-amber-300 text-xs font-extrabold self-start sm:self-auto shrink-0">
            {html_lib.escape(perim_cfg.get("badge_right", ""))}
          </span>"""
        p1_icon = html_lib.escape(perim_cfg.get("part1_icon", "🧠"))
        p2_icon = html_lib.escape(perim_cfg.get("part2_icon", "📊"))
        p1_label = html_lib.escape(perim_cfg.get("part1_label", "Partie 1 • " + perim_cfg.get("part1_teacher", "")))
        p2_label = html_lib.escape(perim_cfg.get("part2_label", "Partie 2 • " + perim_cfg.get("part2_teachers", "")))
        exam_perimeter_html = f"""
      <!-- Official Exam Perimeter Notice -->
      <div class="card-white rounded-2xl p-4 sm:p-5 shadow-sm border-2 border-amber-300 bg-amber-50/40 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2.5 border-b border-amber-200/80 pb-2.5">
          <div class="flex items-center gap-2 flex-wrap">
            <span class="px-2.5 py-0.5 rounded-full text-xs font-extrabold bg-amber-600 text-white shadow-2xs">📌 CONSIGNES OFFICIELLES DE L'ENSEIGNANT</span>
            <h2 class="text-xs sm:text-sm font-extrabold text-slate-900">{html_lib.escape(perim_cfg.get("title", ""))}</h2>
          </div>{btn_html}
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-1.5">
            <div class="font-extrabold text-indigo-900 flex items-center gap-1.5">
              <span>{p1_icon}</span>
              <span>{p1_label}</span>
            </div>
            <p class="text-slate-700 leading-relaxed"><strong class="text-emerald-700">✓ Inclus :</strong> {html_lib.escape(perim_cfg.get("part1_included", ""))}</p>
            <p class="text-slate-600 leading-relaxed"><strong class="text-rose-700">✗ Retiré du programme :</strong> {html_lib.escape(perim_cfg.get("part1_excluded", ""))}</p>
          </div>
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 space-y-1.5">
            <div class="font-extrabold text-indigo-900 flex items-center gap-1.5">
              <span>{p2_icon}</span>
              <span>{p2_label}</span>
            </div>
            <p class="text-slate-700 leading-relaxed"><strong class="text-emerald-700">✓ Attendu à l'examen :</strong> {html_lib.escape(perim_cfg.get("part2_included", ""))}</p>
            <p class="text-slate-600 leading-relaxed"><strong class="text-amber-800">⚠️ Points d'attention :</strong> {html_lib.escape(perim_cfg.get("part2_excluded", ""))}</p>
          </div>
        </div>
      </div>"""

    seeded_profiles = load_seeded_profiles(ue_dir, code)

    print(f"\n=== UE {code} ===")
    print(f"   Loaded {len(qcm)} QCM, {len(open_q)} Open, {len(ai_bank)} AI bank items, {len(users)} authorized user(s).")
    if seeded_profiles:
        print(f"   Seeded {len(seeded_profiles)} member profile(s) for GitHub sync.")
    print(f"   Structure: {len(categories)} categories, {total_sessions_count} official documents ({total_qcm_sessions} QCM, {total_open_sessions} Open).")

    with open(TEMPLATE_PATH, "r", encoding="utf-8") as f:
        page = f.read()

    def esc(s):
        return html_lib.escape(str(s), quote=False)

    def js_json(value):
        # json.dumps output is embedded in <script>: neutralise "</" so it can't close the tag.
        return json.dumps(value, ensure_ascii=False).replace("</", "<\\/")

    substitutions = {
        "{{QCM_DATA}}": js_json(qcm),
        "{{OPEN_DATA}}": js_json(open_q),
        "{{AI_BANK_DATA}}": js_json(ai_bank),
        "{{ALLOWED_HASHES}}": js_json(hashes),
        "{{SEEDED_MEMBER_PROFILES_JS}}": js_json(seeded_profiles),
        "{{DARK_CSS}}": build_dark_css(),
        "{{UE_CODE}}": esc(code),
        "{{UE_TITLE}}": esc(cfg.get("title", f"UE {code}")),
        "{{UE_SHORT_TITLE}}": esc(cfg.get("short_title", cfg.get("title", ""))),
        "{{PART1_TITLE}}": esc(part1_title),
        "{{PART1_ICON}}": esc(part1_icon),
        "{{PART2_TITLE}}": esc(part2_title),
        "{{PART2_ICON}}": esc(part2_icon),
        "{{CHAPTER_CATEGORIES_JS}}": categories_js,
        "{{OFFICIAL_DOCUMENTS_JS}}": js_json(official_docs),
        "{{DYNAMIC_PILLS_HTML}}": dynamic_pills_html,
        "{{TOTAL_QUESTIONS}}": str(total_questions_count),
        "{{TOTAL_QCM}}": str(total_qcm_count),
        "{{TOTAL_OPEN}}": str(total_open_count),
        "{{TOTAL_SESSIONS}}": str(total_sessions_count),
        "{{TOTAL_QCM_SESSIONS}}": str(total_qcm_sessions),
        "{{TOTAL_OPEN_SESSIONS}}": str(total_open_sessions),
        "{{ANNALES_YEARS_RANGE}}": years_range,
        "{{AI_DISCIPLINE}}": esc(ai_discipline),
        "{{AI_PROMPT_INSTRUCTIONS}}": esc(ai_instructions),
        "{{EXAM_PERIMETER_HTML}}": exam_perimeter_html,
        "{{EXAM_PERIMETER_EXCLUDE_JS}}": js_json(exam_perimeter_exclude),
        "{{OPEN_TYPE_LABEL}}": esc(open_type_label),
        "{{OPEN_TYPE_SHORT_LABEL}}": esc(open_type_short_label),
        "{{OPEN_TYPE_DESC}}": esc(open_type_desc),
        "{{OPEN_DEFAULT_CHECKED_JS}}": "true" if open_default_checked else "false",
        "{{OPEN_DEFAULT_CHECKED_ATTR}}": "checked" if open_default_checked else "",
    }
    for token, value in substitutions.items():
        page = page.replace(token, value)

    page = inline_tailwind(page)

    out_path = os.path.join(ue_dir, "index.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"   Generated {os.path.relpath(out_path, ROOT)} ({len(page)} characters).")

    if users:
        print(f"   🔒 Access restricted to {len(users)} user(s). Magic links (relative to the site root):")
        for u in users:
            print(f"      - {u['email']} | PIN: {u['pin']}  →  {code}/?email={u['email']}&pin={u['pin']}")
    else:
        print(f"   ⚠️  No user configured in {code}/allowed_emails.json: access is currently open.")
    return cfg


# --------------------------------------------------------------------------
# Landing page
# --------------------------------------------------------------------------
def build_landing(ues):
    cards = []
    all_hashes = []
    seen_hashes = set()
    ue_hashes_map = {}
    hub_seeded_profiles = {}
    for code in ues:
        ue_dir = os.path.join(ROOT, code)
        seeded_for_ue = load_seeded_profiles(ue_dir, code)
        if seeded_for_ue:
            hub_seeded_profiles[code] = seeded_for_ue
        code_hashes = []
        for u in read_allowed_users(ue_dir):
            h = hashlib.sha256(f"{u['email']}:{u['pin']}".encode("utf-8")).hexdigest()
            code_hashes.append(h)
            if h not in seen_hashes:
                seen_hashes.add(h)
                all_hashes.append(h)
        ue_hashes_map[code] = code_hashes

        cfg = load_json(os.path.join(ROOT, code, "ue.json"))
        course_cfg = load_json(os.path.join(ROOT, code, "config.json"), default={})
        data_dir = os.path.join(ROOT, code, "data")
        qcm = load_json(os.path.join(data_dir, "questions_database.json"), default=[])
        open_q = load_json(os.path.join(data_dir, "open_questions.json"), default=[])
        total_q = len(qcm) + len(open_q)
        official_docs = course_cfg.get("official_documents", [])
        total_sessions = len(official_docs) or len(set(q.get("document") for q in qcm + open_q if q.get("document")))

        title = html_lib.escape(cfg.get("title", f"UE {code}"))
        level = html_lib.escape(cfg.get("level", "L2 Psychologie"))
        default_icon = "👶" if code == "301" else ("📊" if code == "303" else ("🧠" if code == "304" else ("🇮🇹" if code.upper().startswith("ITA") else "📚")))
        icon = html_lib.escape(cfg.get("icon", default_icon))
        sessions_label = html_lib.escape(cfg.get("sessions_label", f"{total_sessions} sessions d'annales"))
        badge_text = html_lib.escape(cfg.get("badge", f"UE {code}"))

        cards.append(f"""
      <div class="card-wrapper" data-ue-code="{html_lib.escape(code)}" data-total-q="{total_q}">
        <a class="card" href="./{html_lib.escape(code)}/index.html">
          <div class="card-header">
            <span class="badge">{badge_text}</span>
            <span class="icon">{icon}</span>
          </div>
          <div class="title">{title}</div>
          <div class="meta">
            <span>{level}</span> • <span>{total_q} questions</span> • <span>{sessions_label}</span>
          </div>
          <div class="ue-progress-strip" id="ue-progress-{html_lib.escape(code)}">
            <div class="ue-progress-top">
              <span id="ue-cov-text-{html_lib.escape(code)}">Votre avancement : 0% (0/{total_q})</span>
              <span class="ue-avg" id="ue-avg-text-{html_lib.escape(code)}">Aucun test</span>
            </div>
            <div class="ue-bar-bg">
              <div class="ue-bar-fill" id="ue-bar-{html_lib.escape(code)}" style="width: 0%"></div>
            </div>
            <div class="ue-progress-bottom">
              <span class="ue-err-label" id="ue-err-text-{html_lib.escape(code)}">✨ Prêt à démarrer vos révisions</span>
              <span class="ue-profile-link" onclick="openUeProfile(event, '{html_lib.escape(code)}')">Mon Profil →</span>
            </div>
          </div>
          <div class="action">
            <span>Accéder aux révisions</span>
            <span>→</span>
          </div>
        </a>
      </div>
        """.strip())

    cards_html = "\n".join("      " + c for c in cards).strip()
    hashes_js = json.dumps(all_hashes, ensure_ascii=False)
    ue_hashes_js = json.dumps(ue_hashes_map, ensure_ascii=False)
    ues_js = json.dumps(list(ues), ensure_ascii=False)
    hub_seeded_js = json.dumps(hub_seeded_profiles, ensure_ascii=False).replace("</", "<\\/")
    page = """<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="robots" content="noindex, nofollow, noarchive">
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
  <meta http-equiv="Pragma" content="no-cache">
  <meta http-equiv="Expires" content="0">
  <title>Révisions QCM • UT2J</title>
  <style>
    :root {
      color-scheme: light dark;
      --bg: #f8fafc;
      --fg: #0f172a;
      --muted: #64748b;
      --card: #ffffff;
      --card-hover: #f8fafc;
      --subcard: #f1f5f9;
      --border: #e2e8f0;
      --border-hover: #6366f1;
      --accent: #4f46e5;
      --accent-hover: #4338ca;
      --emerald: #059669;
      --rose: #e11d48;
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --bg: #0b1220;
        --fg: #e2e8f0;
        --muted: #94a3b8;
        --card: #1e293b;
        --card-hover: #243247;
        --subcard: #0f172a;
        --border: #334155;
        --border-hover: #818cf8;
        --accent: #6366f1;
        --accent-hover: #4f46e5;
        --emerald: #34d399;
        --rose: #fb7185;
      }
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      min-height: 100vh;
      background: var(--bg);
      color: var(--fg);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      padding: 2.5rem 1rem;
      display: flex;
      flex-direction: column;
      align-items: center;
    }
    /* Central Login Window */
    .auth-gate {
      width: 100%;
      max-width: 26rem;
      margin: auto;
      background: var(--card);
      border: 1.5px solid var(--border);
      border-radius: 1.5rem;
      padding: 2rem 1.75rem;
      box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.12);
      display: flex;
      flex-direction: column;
      gap: 1.25rem;
    }
    .auth-gate-top {
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 0.5rem;
    }
    .auth-lock-icon {
      width: 3.5rem;
      height: 3.5rem;
      border-radius: 1rem;
      background: rgba(99, 102, 241, 0.12);
      border: 1px solid rgba(99, 102, 241, 0.3);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.6rem;
      margin-bottom: 0.25rem;
    }
    .auth-badge {
      font-size: 0.7rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 0.25rem 0.7rem;
      border-radius: 999px;
      background: rgba(99, 102, 241, 0.12);
      color: var(--accent);
    }
    .auth-title {
      font-size: 1.35rem;
      font-weight: 800;
      letter-spacing: -0.02em;
    }
    .auth-desc {
      font-size: 0.82rem;
      color: var(--muted);
      line-height: 1.45;
    }
    .auth-form {
      display: flex;
      flex-direction: column;
      gap: 1rem;
    }
    .auth-field label {
      display: block;
      font-size: 0.72rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--muted);
      margin-bottom: 0.4rem;
    }
    .auth-field input {
      width: 100%;
      padding: 0.75rem 0.9rem;
      border-radius: 0.85rem;
      border: 1.5px solid var(--border);
      background: var(--subcard);
      color: var(--fg);
      font-size: 0.92rem;
      outline: none;
      transition: border-color 0.15s;
    }
    .auth-field input:focus {
      border-color: var(--border-hover);
    }
    .auth-pin-input {
      font-family: monospace;
      letter-spacing: 0.25em;
      text-align: center;
      font-size: 1.05rem !important;
      font-weight: 700;
    }
    .auth-error {
      display: none;
      padding: 0.75rem 0.9rem;
      border-radius: 0.85rem;
      background: rgba(225, 29, 72, 0.1);
      border: 1px solid rgba(225, 29, 72, 0.3);
      color: var(--rose);
      font-size: 0.78rem;
      font-weight: 600;
      line-height: 1.4;
    }
    .auth-btn {
      width: 100%;
      padding: 0.85rem 1rem;
      border-radius: 0.9rem;
      border: none;
      background: var(--accent);
      color: #ffffff;
      font-size: 0.9rem;
      font-weight: 800;
      cursor: pointer;
      transition: background 0.15s, transform 0.1s;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 0.5rem;
    }
    .auth-btn:hover {
      background: var(--accent-hover);
    }
    .auth-foot {
      text-align: center;
      font-size: 0.72rem;
      color: var(--muted);
      border-top: 1px solid var(--border);
      padding-top: 0.85rem;
    }
    main {
      width: 100%;
      max-width: 44rem;
    }
    header {
      margin-bottom: 1.5rem;
      text-align: left;
    }
    h1 {
      font-size: 1.85rem;
      font-weight: 800;
      letter-spacing: -0.02em;
      margin-bottom: 0.35rem;
    }
    p.sub {
      color: var(--muted);
      font-size: 0.95rem;
      line-height: 1.5;
    }
    .user-pill {
      display: none;
      align-items: center;
      gap: 0.5rem;
      margin-top: 0.75rem;
      padding: 0.35rem 0.85rem;
      border-radius: 999px;
      font-size: 0.78rem;
      font-weight: 600;
      background: rgba(99, 102, 241, 0.1);
      color: var(--border-hover);
      border: 1px solid rgba(99, 102, 241, 0.25);
      width: fit-content;
    }
    .profile-widget {
      display: flex;
      flex-direction: column;
      gap: 0.9rem;
      padding: 1.15rem 1.35rem;
      margin-bottom: 1.5rem;
      background: var(--card);
      border: 1.5px solid rgba(99, 102, 241, 0.35);
      border-radius: 1.25rem;
      box-shadow: 0 2px 8px rgba(99, 102, 241, 0.06);
    }
    .profile-widget-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 0.5rem;
    }
    .profile-id {
      display: flex;
      align-items: center;
      gap: 0.7rem;
    }
    .profile-avatar {
      width: 2.35rem;
      height: 2.35rem;
      border-radius: 0.7rem;
      background: var(--accent);
      color: #fff;
      font-weight: 800;
      font-size: 0.85rem;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .profile-label {
      font-size: 0.68rem;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      color: var(--border-hover);
    }
    .profile-email {
      font-size: 0.85rem;
      font-weight: 700;
      font-family: monospace;
    }
    .profile-sessions-pill {
      font-size: 0.75rem;
      font-weight: 700;
      padding: 0.25rem 0.65rem;
      border-radius: 999px;
      background: rgba(16, 185, 129, 0.12);
      color: var(--emerald);
      border: 1px solid rgba(16, 185, 129, 0.3);
    }
    .profile-kpis {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 0.65rem;
    }
    .profile-kpi-box {
      padding: 0.65rem 0.8rem;
      border-radius: 0.8rem;
      background: var(--subcard);
      border: 1px solid var(--border);
    }
    .profile-kpi-title {
      font-size: 0.72rem;
      color: var(--muted);
      font-weight: 600;
    }
    .profile-kpi-val {
      font-size: 1.05rem;
      font-weight: 800;
      margin-top: 0.15rem;
    }
    .grid {
      display: grid;
      gap: 1.25rem;
    }
    .card {
      display: flex;
      flex-direction: column;
      gap: 0.6rem;
      padding: 1.35rem 1.6rem;
      background: var(--card);
      border: 1.5px solid var(--border);
      border-radius: 1.25rem;
      text-decoration: none;
      color: inherit;
      transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
    }
    .card:hover, .card:focus-visible {
      transform: translateY(-2px);
      border-color: var(--border-hover);
      box-shadow: 0 10px 25px -5px rgba(99, 102, 241, 0.15);
      background: var(--card-hover);
      outline: none;
    }
    .card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
    }
    .badge {
      font-size: 0.75rem;
      font-weight: 800;
      padding: 0.2rem 0.7rem;
      border-radius: 999px;
      background: var(--accent);
      color: #fff;
      letter-spacing: 0.03em;
    }
    .icon {
      font-size: 1.6rem;
    }
    .title {
      font-weight: 800;
      font-size: 1.15rem;
      line-height: 1.35;
    }
    .meta {
      color: var(--muted);
      font-size: 0.85rem;
      font-weight: 500;
    }
    .ue-progress-strip {
      margin-top: 0.25rem;
      padding: 0.7rem 0.85rem;
      border-radius: 0.85rem;
      background: var(--subcard);
      border: 1px solid var(--border);
      display: flex;
      flex-direction: column;
      gap: 0.4rem;
    }
    .ue-progress-top, .ue-progress-bottom {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 0.76rem;
      font-weight: 700;
      gap: 0.5rem;
    }
    .ue-avg {
      color: var(--border-hover);
    }
    .ue-bar-bg {
      width: 100%;
      height: 0.38rem;
      border-radius: 999px;
      background: var(--card);
      overflow: hidden;
    }
    .ue-bar-fill {
      height: 100%;
      border-radius: 999px;
      background: var(--accent);
      transition: width 0.3s ease;
    }
    .ue-err-label {
      font-weight: 600;
      color: var(--muted);
    }
    .ue-profile-link {
      color: var(--border-hover);
      font-weight: 800;
      cursor: pointer;
    }
    .ue-profile-link:hover {
      text-decoration: underline;
    }
    .action {
      margin-top: 0.2rem;
      display: flex;
      align-items: center;
      gap: 0.35rem;
      font-size: 0.85rem;
      font-weight: 700;
      color: var(--border-hover);
    }
    footer {
      margin-top: 3rem;
      text-align: center;
      color: var(--muted);
      font-size: 0.75rem;
    }
  </style>
</head>
<body>

  <!-- Central Login Window (shown first before entering the main portal) -->
  <div id="hub-auth-gate" class="auth-gate">
    <div class="auth-gate-top">
      <div class="auth-lock-icon">🔒</div>
      <span class="auth-badge">Portail Privé • L2 Psychologie UT2J</span>
      <h2 class="auth-title">Connexion Membre</h2>
      <p class="auth-desc">
        Identifiez-vous une seule fois pour accéder à votre profil global, vos statistiques et vos espaces d'entraînement autorisés.
      </p>
    </div>

    <form class="auth-form" onsubmit="handleHubLogin(event)">
      <div class="auth-field">
        <label for="hub-email-input">Votre adresse email</label>
        <input type="email" id="hub-email-input" required autocomplete="email" placeholder="ex: prenom.nom@gmail.com" />
      </div>
      <div class="auth-field">
        <label for="hub-pin-input">Code PIN personnel</label>
        <input type="password" id="hub-pin-input" required maxlength="10" autocomplete="current-password" placeholder="••••" class="auth-pin-input" />
      </div>
      <div id="hub-auth-error" class="auth-error"></div>
      <button type="submit" class="auth-btn">
        <span>Entrer sur le portail</span>
        <span>→</span>
      </button>
    </form>

    <div class="auth-foot">
      ✨ Session mémorisée automatiquement sur votre appareil
    </div>
  </div>

  <!-- Main Portal Content (unlocked after login) -->
  <main id="hub-main-content" style="display: none;">
    <header>
      <h1>📚 Révisions QCM • UT2J</h1>
      <p class="sub">Bienvenue sur votre espace personnel. Consultez votre synthèse globale ou choisissez votre UE.</p>
      <div id="user-session-badge" class="user-pill">
        <span>👤</span>
        <span>Connecté : <strong id="user-email-text" style="font-family: monospace;"></strong></span>
        <button onclick="clearSession(event)" style="margin-left: 0.4rem; background: none; border: none; color: inherit; text-decoration: underline; cursor: pointer; font-size: inherit;">(Déconnexion)</button>
      </div>
    </header>

    <!-- Global Member Summary Widget -->
    <section id="global-member-profile-widget" class="profile-widget">
      <div class="profile-widget-top">
        <div class="profile-id">
          <div id="hub-profile-initials" class="profile-avatar">👤</div>
          <div>
            <div class="profile-label">Profil Étudiant • Synthèse Globale</div>
            <div id="hub-profile-email" class="profile-email"></div>
          </div>
        </div>
        <span id="hub-profile-sessions-badge" class="profile-sessions-pill">0 session terminée</span>
      </div>
      <div class="profile-kpis">
        <div class="profile-kpi-box">
          <div class="profile-kpi-title">Moyenne générale</div>
          <div id="hub-profile-avg" class="profile-kpi-val" style="color: var(--border-hover);">—</div>
        </div>
        <div class="profile-kpi-box">
          <div class="profile-kpi-title">Temps d'étude</div>
          <div id="hub-profile-time" class="profile-kpi-val">0m</div>
        </div>
        <div class="profile-kpi-box">
          <div class="profile-kpi-title">Erreurs à revoir</div>
          <div id="hub-profile-errors" class="profile-kpi-val" style="color: var(--rose);">0 question</div>
        </div>
      </div>
    </section>

    <div class="grid">
      {{CARDS}}
    </div>

    <footer>
      Université Toulouse Jean Jaurès • Psychologie L2 S3
    </footer>
  </main>

  <script>
    const ALLOWED_CREDENTIAL_HASHES = {{ALLOWED_HASHES}};
    const UE_ALLOWED_HASHES = {{UE_ALLOWED_HASHES_JS}};
    const AVAILABLE_UES = {{AVAILABLE_UES}};
    let activeHubEmail = '';
    let activeHubPin = '';

    function sha256Sync(ascii) {
      function rightRotate(value, amount) {
        return (value >>> amount) | (value << (32 - amount));
      }
      var mathPow = Math.pow;
      var maxWord = mathPow(2, 32);
      var lengthProperty = "length";
      var i, j;
      var result = "";
      var words = [];
      var asciiBitLength = ascii[lengthProperty] * 8;
      var hash = sha256Sync.h = sha256Sync.h || [];
      var k = sha256Sync.k = sha256Sync.k || [];
      var primeCounter = k[lengthProperty];
      var isComposite = {};
      for (var candidate = 2; primeCounter < 64; candidate++) {
        if (!isComposite[candidate]) {
          for (i = 0; i < 313; i += candidate) {
            isComposite[i] = candidate;
          }
          hash[primeCounter] = (mathPow(candidate, .5) * maxWord) | 0;
          k[primeCounter++] = (mathPow(candidate, 1 / 3) * maxWord) | 0;
        }
      }
      hash = hash.slice(0);
      words = [];
      for (i = 0; i < ascii[lengthProperty]; i++) {
        var code = ascii.charCodeAt(i);
        words[i >> 2] |= (code & 0xff) << ((3 - (i % 4)) * 8);
      }
      words[asciiBitLength >> 5] |= 0x80 << (24 - (asciiBitLength % 32));
      words[(((asciiBitLength + 64) >> 9) << 4) + 15] = asciiBitLength;
      for (i = 0; i < words[lengthProperty]; i += 16) {
        var w = words.slice(i, i + 16);
        var oldHash = hash.slice(0);
        for (j = 0; j < 64; j++) {
          var w15 = w[j - 15], w2 = w[j - 2];
          var s0 = rightRotate(w15, 7) ^ rightRotate(w15, 18) ^ (w15 >>> 3);
          var s1 = rightRotate(w2, 17) ^ rightRotate(w2, 19) ^ (w2 >>> 10);
          w[j] = j < 16 ? (w[j] | 0) : ((w[j - 16] + s0 + w[j - 7] + s1) | 0);
          var ch = (hash[4] & hash[5]) ^ (~hash[4] & hash[6]);
          var maj = (hash[0] & hash[1]) ^ (hash[0] & hash[2]) ^ (hash[1] & hash[2]);
          var temp1 = (hash[7] + (rightRotate(hash[4], 6) ^ rightRotate(hash[4], 11) ^ rightRotate(hash[4], 25)) + ch + k[j] + w[j]) | 0;
          var temp2 = ((rightRotate(hash[0], 2) ^ rightRotate(hash[0], 13) ^ rightRotate(hash[0], 22)) + maj) | 0;
          hash[7] = hash[6];
          hash[6] = hash[5];
          hash[5] = hash[4];
          hash[4] = (hash[3] + temp1) | 0;
          hash[3] = hash[2];
          hash[2] = hash[1];
          hash[1] = hash[0];
          hash[0] = (temp1 + temp2) | 0;
        }
        for (j = 0; j < 8; j++) {
          hash[j] = (hash[j] + oldHash[j]) | 0;
        }
      }
      for (i = 0; i < 8; i++) {
        for (j = 3; j >= 0; j--) {
          var b = (hash[i] >> (8 * j)) & 255;
          result += (b < 16 ? "0" : "") + b.toString(16);
        }
      }
      return result;
    }

    function normalizeEmail(e) {
      return (e || '').trim().toLowerCase();
    }

    function normalizePin(p) {
      return (p || '').trim();
    }

    function isAuthorizedOnHub(email, pin) {
      if (!ALLOWED_CREDENTIAL_HASHES || ALLOWED_CREDENTIAL_HASHES.length === 0) return true;
      const e = normalizeEmail(email);
      const p = normalizePin(pin);
      if (!e || !p) return false;
      return ALLOWED_CREDENTIAL_HASHES.includes(sha256Sync(e + ':' + p));
    }

    function isAuthorizedForUe(code, email, pin) {
      const ueHashes = UE_ALLOWED_HASHES && UE_ALLOWED_HASHES[code];
      if (!ueHashes || ueHashes.length === 0) return true;
      const e = normalizeEmail(email);
      const p = normalizePin(pin);
      if (!e || !p) return false;
      return ueHashes.includes(sha256Sync(e + ':' + p));
    }

    function persistHubAuth(email, pin) {
      const e = normalizeEmail(email);
      const p = normalizePin(pin);
      activeHubEmail = e;
      activeHubPin = p;
      try {
        localStorage.setItem('ut2j_auth_email', e);
        localStorage.setItem('ut2j_auth_pin', p);
        AVAILABLE_UES.forEach(code => {
          if (isAuthorizedForUe(code, e, p)) {
            localStorage.setItem('ue' + code + '_auth_email', e);
            localStorage.setItem('ue' + code + '_auth_pin', p);
          } else {
            localStorage.removeItem('ue' + code + '_auth_email');
            localStorage.removeItem('ue' + code + '_auth_pin');
          }
        });
      } catch (err) {}
    }

    function unlockHubPortal(email, pin) {
      persistHubAuth(email, pin);
      const urlParams = new URLSearchParams(window.location.search);
      const nextUe = urlParams.get('next_ue');
      const liveCode = urlParams.get('live');
      if (nextUe && AVAILABLE_UES.includes(nextUe) && isAuthorizedForUe(nextUe, activeHubEmail, activeHubPin)) {
        let target = './' + nextUe + '/index.html';
        const q = new URLSearchParams();
        if (activeHubEmail && activeHubPin) {
          q.set('email', activeHubEmail);
          q.set('pin', activeHubPin);
        }
        if (liveCode) q.set('live', liveCode);
        if (q.toString()) target += '?' + q.toString();
        window.location.href = target;
        return;
      }

      const gate = document.getElementById('hub-auth-gate');
      const main = document.getElementById('hub-main-content');
      if (gate) gate.style.display = 'none';
      if (main) main.style.display = 'block';

      document.querySelectorAll('.card-wrapper').forEach(wrap => {
        const code = wrap.getAttribute('data-ue-code');
        const allowed = isAuthorizedForUe(code, activeHubEmail, activeHubPin);
        wrap.style.display = allowed ? '' : 'none';
      });

      document.querySelectorAll('a.card').forEach(a => {
        const baseHref = a.getAttribute('href').split('?')[0];
        if (activeHubEmail && activeHubPin) {
          const q = new URLSearchParams();
          q.set('email', activeHubEmail);
          q.set('pin', activeHubPin);
          a.href = baseHref + '?' + q.toString();
        } else {
          a.href = baseHref;
        }
      });

      const badge = document.getElementById('user-session-badge');
      const userSpan = document.getElementById('user-email-text');
      if (badge && userSpan && activeHubEmail) {
        userSpan.textContent = activeHubEmail;
        badge.style.display = 'inline-flex';
      }

      renderHubMemberDashboard(activeHubEmail);
    }

    function handleHubLogin(e) {
      e.preventDefault();
      const emailEl = document.getElementById('hub-email-input');
      const pinEl = document.getElementById('hub-pin-input');
      const errEl = document.getElementById('hub-auth-error');
      const email = normalizeEmail(emailEl ? emailEl.value : '');
      const pin = normalizePin(pinEl ? pinEl.value : '');

      if (isAuthorizedOnHub(email, pin)) {
        if (errEl) errEl.style.display = 'none';
        unlockHubPortal(email, pin);
      } else {
        if (errEl) {
          errEl.textContent = "Combinaison email et code PIN incorrecte. Ce code d'accès est strictement personnel.";
          errEl.style.display = 'block';
        }
      }
    }

    function clearSession(e) {
      if (e) e.preventDefault();
      try {
        localStorage.removeItem('ut2j_auth_email');
        localStorage.removeItem('ut2j_auth_pin');
        AVAILABLE_UES.forEach(code => {
          localStorage.removeItem('ue' + code + '_auth_email');
          localStorage.removeItem('ue' + code + '_auth_pin');
        });
      } catch (err) {}
      window.location.href = window.location.pathname;
    }

    function openUeProfile(e, ueCode) {
      if (e) {
        e.preventDefault();
        e.stopPropagation();
      }
      window.location.href = './' + ueCode + '/index.html?tab=profile';
    }

    const HUB_PROFILE_ALIASES = {
      'edantes610@protonmail.com': 'k.burdillat@tbs-education.org',
      'k.burdillat@tbs-education.org': 'k.burdillat@tbs-education.org'
    };

    const HUB_SEEDED_PROFILES = {{HUB_SEEDED_PROFILES_JS}};

    function getCanonicalHubProfileEmail(email) {
      const norm = (email || '').trim().toLowerCase() || 'invite.local';
      return HUB_PROFILE_ALIASES[norm] || norm;
    }

    function applyHubSeededProfile(code, normEmail, storageKey, profile) {
      const ueSeeds = HUB_SEEDED_PROFILES && HUB_SEEDED_PROFILES[code];
      const seedEntry = ueSeeds && ueSeeds[normEmail];
      if (!seedEntry || !seedEntry.seedHash || !seedEntry.profile) return profile;
      const applied = (profile && Array.isArray(profile.appliedSeeds)) ? profile.appliedSeeds : [];
      if (applied.includes(seedEntry.seedHash)) return profile;

      const seedProf = JSON.parse(JSON.stringify(seedEntry.profile));
      if (!profile || typeof profile !== 'object') {
        seedProf.email = normEmail;
        seedProf.ueCode = String(code);
        seedProf.appliedSeeds = [seedEntry.seedHash];
        try { localStorage.setItem(storageKey, JSON.stringify(seedProf)); } catch (e) {}
        return seedProf;
      }

      const seedSessionIds = new Set((seedProf.sessions || []).map(s => s && s.id).filter(Boolean));
      const localOnlySessions = (profile.sessions || []).filter(s => s && (!s.id || !seedSessionIds.has(s.id)));

      const mergedSessions = [...(seedProf.sessions || []), ...localOnlySessions];
      mergedSessions.sort((a, b) => (b.timestamp || 0) - (a.timestamp || 0));

      const mergedSaved = [...(seedProf.savedQuizzes || [])];
      const seenSaved = new Set(mergedSaved.map(q => q && q.quizId).filter(Boolean));
      (profile.savedQuizzes || []).forEach(sq => {
        if (sq && sq.quizId && !seenSaved.has(sq.quizId)) {
          mergedSaved.push(sq);
          seenSaved.add(sq.quizId);
        }
      });
      mergedSaved.sort((a, b) => (b.savedAt || 0) - (a.savedAt || 0));

      const mergedDrafts = [...(seedProf.unfinishedSessions || [])];
      const seenDrafts = new Set(mergedDrafts.map(d => d && d.id).filter(Boolean));
      (profile.unfinishedSessions || []).forEach(d => {
        if (d && d.id && !seenDrafts.has(d.id)) {
          mergedDrafts.push(d);
          seenDrafts.add(d.id);
        }
      });
      const completedByQuiz = {};
      mergedSessions.forEach(s => {
        if (!s) return;
        const ts = s.timestamp || 0;
        if (s.quizId) completedByQuiz[s.quizId] = Math.max(completedByQuiz[s.quizId] || 0, ts);
        if (s.fullQuizId) completedByQuiz[s.fullQuizId] = Math.max(completedByQuiz[s.fullQuizId] || 0, ts);
      });
      const cleanedDrafts = mergedDrafts.filter(d => {
        if (!d) return false;
        const qid = d.fullQuizId || d.quizId;
        if (qid && completedByQuiz[qid] !== undefined && completedByQuiz[qid] >= (d.startedAt || 0)) return false;
        return true;
      });
      cleanedDrafts.sort((a, b) => (b.updatedAt || 0) - (a.updatedAt || 0));

      const extraCounts = {};
      localOnlySessions.forEach(sess => {
        (sess.items || []).forEach(it => {
          if (!it || !it.qKey) return;
          if (!extraCounts[it.qKey]) extraCounts[it.qKey] = { attempts: 0, correct: 0, missed: 0 };
          extraCounts[it.qKey].attempts += 1;
          if (it.isMissed) extraCounts[it.qKey].missed += 1;
          else extraCounts[it.qKey].correct += 1;
        });
      });

      const mergedStats = { ...(seedProf.questionStats || {}) };
      Object.keys(profile.questionStats || {}).forEach(qKey => {
        const localStat = profile.questionStats[qKey];
        if (!localStat) return;
        const seedStat = mergedStats[qKey];
        if (!seedStat) {
          mergedStats[qKey] = localStat;
        } else {
          const extra = extraCounts[qKey];
          const takeLocal = (localStat.lastAttemptAt || 0) > (seedStat.lastAttemptAt || 0);
          if (extra && extra.attempts > 0) {
            mergedStats[qKey] = {
              ...(takeLocal ? localStat : seedStat),
              attempts: (seedStat.attempts || 0) + extra.attempts,
              correctCount: (seedStat.correctCount || 0) + extra.correct,
              missedCount: (seedStat.missedCount || 0) + extra.missed,
              activeError: takeLocal ? localStat.activeError : seedStat.activeError
            };
          } else if (takeLocal) {
            mergedStats[qKey] = localStat;
          }
        }
      });

      profile.sessions = mergedSessions;
      profile.savedQuizzes = mergedSaved;
      profile.unfinishedSessions = cleanedDrafts;
      profile.questionStats = mergedStats;
      profile.email = normEmail;
      profile.ueCode = String(code);
      profile.createdAt = Math.min(profile.createdAt || Date.now(), seedProf.createdAt || Date.now());
      profile.updatedAt = Math.max(profile.updatedAt || 0, seedProf.updatedAt || 0, Date.now());
      profile.appliedSeeds = [...applied, seedEntry.seedHash];
      try { localStorage.setItem(storageKey, JSON.stringify(profile)); } catch (e) {}
      return profile;
    }

    function renderHubMemberDashboard(email) {
      const rawEmail = (email || '').trim().toLowerCase() || 'invite.local';
      const normEmail = getCanonicalHubProfileEmail(rawEmail);
      let totalSessions = 0;
      let weightedPctSum = 0;
      let totalSeconds = 0;
      let totalActiveErrors = 0;

      document.querySelectorAll('.card-wrapper').forEach(wrap => {
        const code = wrap.getAttribute('data-ue-code');
        if (!isAuthorizedForUe(code, activeHubEmail, activeHubPin)) return;
        const totalQ = parseInt(wrap.getAttribute('data-total-q') || '0', 10) || 1;
        const storageKey = `ut2j_profile_v1_${code}_${normEmail}`;
        let profile = null;
        try {
          const raw = localStorage.getItem(storageKey);
          if (raw) profile = JSON.parse(raw);
          const legacyKeys = [];
          if (normEmail === 'k.burdillat@tbs-education.org') {
            legacyKeys.push(`ut2j_profile_v1_${code}_edantes610@protonmail.com`);
          }
          if (normEmail !== 'invite.local') {
            legacyKeys.push(`ut2j_profile_v1_${code}_invite.local`);
          }
          legacyKeys.forEach(legacyKey => {
            const legacyRaw = localStorage.getItem(legacyKey);
            if (!legacyRaw) return;
            const legacyProfile = JSON.parse(legacyRaw);
            if (!profile) {
              profile = legacyProfile;
            } else if (legacyProfile && typeof legacyProfile === 'object') {
              if (Array.isArray(legacyProfile.sessions)) {
                const seenIds = new Set((profile.sessions || []).map(s => s && s.id).filter(Boolean));
                profile.sessions = profile.sessions || [];
                legacyProfile.sessions.forEach(s => {
                  if (s && (!s.id || !seenIds.has(s.id))) {
                    profile.sessions.push(s);
                    if (s.id) seenIds.add(s.id);
                  }
                });
                profile.sessions.sort((a, b) => (b.timestamp || 0) - (a.timestamp || 0));
              }
              if (Array.isArray(legacyProfile.savedQuizzes)) {
                profile.savedQuizzes = profile.savedQuizzes || [];
                const seenQIds = new Set(profile.savedQuizzes.map(q => q && q.quizId).filter(Boolean));
                legacyProfile.savedQuizzes.forEach(sq => {
                  if (sq && sq.quizId && !seenQIds.has(sq.quizId)) {
                    profile.savedQuizzes.push(sq);
                    seenQIds.add(sq.quizId);
                  }
                });
              }
              if (legacyProfile.questionStats && typeof legacyProfile.questionStats === 'object') {
                profile.questionStats = profile.questionStats || {};
                Object.keys(legacyProfile.questionStats).forEach(qKey => {
                  const s = legacyProfile.questionStats[qKey];
                  if (!s) return;
                  const ex = profile.questionStats[qKey];
                  if (!ex) {
                    profile.questionStats[qKey] = s;
                  } else {
                    const takeSrc = (s.lastAttemptAt || 0) > (ex.lastAttemptAt || 0);
                    profile.questionStats[qKey] = {
                      ...(takeSrc ? s : ex),
                      attempts: (ex.attempts || 0) + (s.attempts || 0),
                      correctCount: (ex.correctCount || 0) + (s.correctCount || 0),
                      missedCount: (ex.missedCount || 0) + (s.missedCount || 0),
                      activeError: takeSrc ? s.activeError : ex.activeError
                    };
                  }
                });
              }
            }
            if (profile) {
              profile.email = normEmail;
              localStorage.setItem(storageKey, JSON.stringify(profile));
              localStorage.removeItem(legacyKey);
            }
          });
          profile = applyHubSeededProfile(code, normEmail, storageKey, profile);
        } catch (err) {}

        const covEl = document.getElementById('ue-cov-text-' + code);
        const avgEl = document.getElementById('ue-avg-text-' + code);
        const barEl = document.getElementById('ue-bar-' + code);
        const errEl = document.getElementById('ue-err-text-' + code);

        if (profile && typeof profile === 'object') {
          const sessions = Array.isArray(profile.sessions) ? profile.sessions : [];
          const stats = Object.values(profile.questionStats || {});
          const seenOfficial = stats.filter(s => s && !s.isAiGenerated).length;
          const activeErr = stats.filter(s => s && s.activeError).length;
          const covPct = Math.min(100, Math.round((seenOfficial / totalQ) * 100));

          totalSessions += sessions.length;
          totalActiveErrors += activeErr;
          sessions.forEach(s => {
            weightedPctSum += (s.pct || 0);
            totalSeconds += (s.elapsedSeconds || 0);
          });

          if (covEl) covEl.textContent = `Votre avancement : ${covPct}% (${seenOfficial}/${totalQ})`;
          if (barEl) barEl.style.width = `${covPct}%`;

          if (sessions.length > 0) {
            const ueAvg = Math.round(sessions.reduce((a, b) => a + (b.pct || 0), 0) / sessions.length);
            if (avgEl) avgEl.textContent = `Score moyen : ${ueAvg}%`;
          } else {
            if (avgEl) avgEl.textContent = 'Aucun test';
          }

          if (errEl) {
            if (activeErr > 0) {
              errEl.textContent = `🎯 ${activeErr} erreur${activeErr > 1 ? 's' : ''} à retravailler`;
              errEl.style.color = 'var(--rose)';
            } else if (sessions.length > 0) {
              errEl.textContent = `✓ Aucune erreur en attente (${sessions.length} session${sessions.length > 1 ? 's' : ''})`;
              errEl.style.color = 'var(--emerald)';
            }
          }
        }
      });

      const widget = document.getElementById('global-member-profile-widget');
      if (widget && (email || totalSessions > 0)) {
        widget.style.display = 'flex';
        const emailEl = document.getElementById('hub-profile-email');
        if (emailEl) emailEl.textContent = email || 'Session locale';

        const initEl = document.getElementById('hub-profile-initials');
        if (initEl && email) {
          const namePart = email.split('@')[0] || 'UT';
          const segs = namePart.split(/[._-]/).filter(Boolean);
          initEl.textContent = segs.length >= 2
            ? (segs[0][0] + segs[1][0]).toUpperCase()
            : namePart.slice(0, 2).toUpperCase();
        }

        const sessBadge = document.getElementById('hub-profile-sessions-badge');
        if (sessBadge) {
          sessBadge.textContent = `🔥 ${totalSessions} session${totalSessions > 1 ? 's' : ''} complétée${totalSessions > 1 ? 's' : ''}`;
        }

        const avgGlobalEl = document.getElementById('hub-profile-avg');
        if (avgGlobalEl) {
          avgGlobalEl.textContent = totalSessions > 0 ? `${Math.round(weightedPctSum / totalSessions)}%` : '—';
        }

        const timeGlobalEl = document.getElementById('hub-profile-time');
        if (timeGlobalEl) {
          const hrs = Math.floor(totalSeconds / 3600);
          const mins = Math.floor((totalSeconds % 3600) / 60);
          timeGlobalEl.textContent = hrs > 0 ? `${hrs}h ${String(mins).padStart(2, '0')}m` : `${mins}m`;
        }

        const errGlobalEl = document.getElementById('hub-profile-errors');
        if (errGlobalEl) {
          errGlobalEl.textContent = `${totalActiveErrors} question${totalActiveErrors > 1 ? 's' : ''}`;
        }
      }
    }

    document.addEventListener('DOMContentLoaded', () => {
      const urlParams = new URLSearchParams(window.location.search);
      const urlEmail = normalizeEmail(urlParams.get('email'));
      const urlPin = normalizePin(urlParams.get('pin'));

      if (urlEmail && urlPin && isAuthorizedOnHub(urlEmail, urlPin)) {
        unlockHubPortal(urlEmail, urlPin);
        try {
          window.history.replaceState({}, document.title, window.location.pathname);
        } catch (e) {}
        return;
      }

      let rawSavedEmail = localStorage.getItem('ut2j_auth_email') || '';
      let rawSavedPin = localStorage.getItem('ut2j_auth_pin') || '';
      if (!rawSavedEmail || !rawSavedPin) {
        for (const c of AVAILABLE_UES) {
          const ce = localStorage.getItem('ue' + c + '_auth_email');
          const cp = localStorage.getItem('ue' + c + '_auth_pin');
          if (ce && cp) { rawSavedEmail = ce; rawSavedPin = cp; break; }
        }
      }
      const savedEmail = normalizeEmail(rawSavedEmail);
      const savedPin = normalizePin(rawSavedPin);

      if (savedEmail && savedPin && isAuthorizedOnHub(savedEmail, savedPin)) {
        unlockHubPortal(savedEmail, savedPin);
        return;
      }

      if (!ALLOWED_CREDENTIAL_HASHES || ALLOWED_CREDENTIAL_HASHES.length === 0) {
        unlockHubPortal('', '');
        return;
      }

      // Show the Central Login Window
      const emailInput = document.getElementById('hub-email-input');
      if (emailInput) setTimeout(() => emailInput.focus(), 100);
    });
  </script>
</body>
</html>
""".replace("{{CARDS}}", cards_html).replace("{{ALLOWED_HASHES}}", hashes_js).replace("{{UE_ALLOWED_HASHES_JS}}", ue_hashes_js).replace("{{AVAILABLE_UES}}", ues_js).replace("{{HUB_SEEDED_PROFILES_JS}}", hub_seeded_js)
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print(f"\nGenerated landing page index.html listing: {', '.join(ues)}")


def main():
    available = discover_ues()
    if not available:
        sys.exit("❌ No UE folder found (a UE folder contains a ue.json).")
    requested = [a for a in sys.argv[1:] if a != "all"]
    for code in requested:
        if code not in available:
            sys.exit(f"❌ Unknown UE '{code}'. Available: {', '.join(available)}")
    for code in (requested or available):
        build_ue(code)
    build_landing(available)


if __name__ == "__main__":
    main()
