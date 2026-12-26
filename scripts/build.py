"""Draws every SVG. Runs with no packages; set GITHUB_TOKEN for live numbers."""
import json, os, pathlib, textwrap, urllib.request
from html import escape
USER = "divya-160106"
ROOT = pathlib.Path(__file__).resolve().parent.parent
BG, PANEL, GOLD, MINT, INK, DIM, LINE = "#0c2018", "#112b20", "#e6b84c", "#35d399", "#eef5f0", "#7fa393", "#24503d"

def text(x, y, s, size=13, fill=INK, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{escape(str(s))}</text>'
def box(x, y, w, h, fill=PANEL, stroke=LINE, r=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'
def board(name, w, h, body, holes=True):
    out = box(1, 1, w-2, h-2, BG, GOLD, 8) + box(8, 8, w-16, h-16, "none", LINE)
    if holes:
        for x in (18, w-18):
            for y in ((18, h-18) if h > 60 else (h//2,)):
                out += f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{GOLD}" stroke-width="3"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'font-family="Consolas,Menlo,monospace">{out}{body}</svg>')
    (ROOT/"assets"/f"{name}.svg").write_text(svg, encoding="utf-8")

def live():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return {"repos": 33, "stars": 0, "followers": 3, "weeks": [[0]*7 for _ in range(53)]}
    q = """query($u:String!){user(login:$u){followers{totalCount}
      repositories(ownerAffiliations:OWNER,privacy:PUBLIC,first:100){totalCount nodes{stargazerCount}}
      contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount weekday}}}}}}"""
    req = urllib.request.Request("https://api.github.com/graphql",
        json.dumps({"query": q, "variables": {"u": USER}}).encode(), {"Authorization": f"bearer {token}"})
    u = json.load(urllib.request.urlopen(req))["data"]["user"]
    weeks = []
    for w in u["contributionsCollection"]["contributionCalendar"]["weeks"]:
        col = [0]*7
        for d in w["contributionDays"]: col[d["weekday"]] = d["contributionCount"]
        weeks.append(col)
    return {"repos": u["repositories"]["totalCount"], "followers": u["followers"]["totalCount"],
            "stars": sum(n["stargazerCount"] for n in u["repositories"]["nodes"]), "weeks": weeks}

def header(d):
    b = text(36, 27, "REV 2.6 // PCB-846 · ENIG GOLD · @"+USER, 11, GOLD, 'font-weight="bold"')
    b += text(844, 27, "divyasree-manikandan.vercel.app", 11, DIM, 'text-anchor="end"')
    b += f'<path d="M18 36H860M30 44H197L215 62H582M582 124H645L665 104H672M582 164H645L665 144H672" fill="none" stroke="{LINE}"/>'
    b += text(28, 66, "SILKSCREEN // DIVYASREE MANIKANDAN", 11, MINT, 'font-weight="bold"')
    b += text(28, 110, "DIVYA-160106", 38, INK, 'font-weight="bold"')
    for i, s in enumerate(["I'm a designer and a developer in the fields of Machine Learning, App",
                           "and web design and development. Additionally, I am a business developer."]):
        b += text(28, 141+i*19, s, 13, "#c3d9cd")
    b += box(28, 188, 552, 30) + text(40, 207, "BUS:", 11, INK) + text(72, 207, "Python · React · MongoDB · FastAPI", 11, GOLD)
    # chip with pins and gold dot portrait
    for i in range(6):
        p = 694+i*14
        b += f'<path d="M{p} 65h7v13h-7zM{p} 173h7v13h-7zM671 {88+i*14}h13v7h-13zM780 {88+i*14}h13v7h-13z" fill="{GOLD}"/>'
    b += box(683, 77, 98, 97, BG, GOLD, 4) + f'<circle cx="692" cy="88" r="3" fill="{GOLD}"/>'
    rows = (ROOT/"scripts"/"portrait.txt").read_text().split()
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            b += f'<rect x="{697+x*1.75}" y="{87+y*1.75}" width="1.5" height="1.5" fill="{GOLD}" opacity="{0.08+int(c)*0.23:.2f}"/>'
    b += text(732, 204, "U1 · D1-SOC · 3.3V", 9, DIM, 'text-anchor="middle"')
    board("header", 878, 236, b)

def button(name, label, primary=False):
    w = len(label)*8+44
    body = box(1, 1, w-2, 34, GOLD if primary else BG, GOLD, 7)
    ink = BG if primary else INK
    body += f'<rect x="13" y="15" width="6" height="6" fill="{BG if primary else GOLD}"/>' + text(27, 23, label, 13, ink, 'font-weight="bold"')
    (ROOT/"assets"/f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="36" font-family="Consolas,Menlo,monospace">{body}</svg>', encoding="utf-8")

def bar(name, title, note):
    board(name, 878, 40, text(32, 25, title, 12, INK, 'font-weight="bold"') + text(846, 25, note, 10, GOLD, 'text-anchor="end"'))

def card(name, tag, title, lines, foot, color):
    b = text(32, 28, tag, 11, color, 'font-weight="bold"') + f'<path d="M18 40H418M28 160H408" stroke="{LINE}"/>'
    b += text(28, 74, title, 19, INK, 'font-weight="bold"')
    b += "".join(text(28, 102+i*19, s, 12, "#c3d9cd") for i, s in enumerate(lines))
    board(name, 436, 200, b + text(34, 180, foot, 10, DIM))

def shooter(d):
    b = text(38, 24, "SPACE SHOOTER", 11, INK, 'font-weight="bold"') + text(846, 24, f"@{USER} · LIVE SVG", 10, GOLD, 'text-anchor="end"')
    b += f'<rect x="24" y="16" width="7" height="7" fill="{GOLD}"/><path d="M18 34H860M70 168H130l8 6h40l8-6H330l8 6h40l8-6H560l8 6h40l8-6H830" fill="none" stroke="{LINE}"/>'
    for i, s in enumerate(("MON", "WED", "FRI")): b += text(40, 59+i*22, s, 9, DIM)
    weeks = d["weeks"][-52:]; top = max(1, max(map(max, weeks))); colors = ["#14332a", "#1b5541", "#25805e", MINT, GOLD]
    for x, col in enumerate(weeks):
        for y, n in enumerate(col):
            level = 0 if n == 0 else min(4, 1+n*4//(top+1))
            b += f'<rect x="{78+x*14.8:.1f}" y="{42+y*11}" width="10" height="9" fill="{colors[level]}"/>'
    ship = f'<rect x="-14" y="182" width="28" height="26" rx="3" fill="{INK}"/>' + text(0, 199, "U7", 9, GOLD, 'text-anchor="middle"')
    ship += "".join(f'<path d="M-19 {186+i*7}h5M14 {186+i*7}h5" stroke="{GOLD}" stroke-width="3"/>' for i in range(3))
    ship += f'<rect x="-1" y="165" width="3" height="12" fill="{GOLD}"><animate attributeName="y" values="170;60" dur="0.8s" repeatCount="indefinite"/></rect>'
    b += f'<g>{ship}<animateTransform attributeName="transform" type="translate" values="90,0;790,0;90,0" dur="14s" repeatCount="indefinite"/></g>'
    total = sum(map(sum, weeks))
    b += text(32, 228, "GITHUB GRAPHQL · U7 QFP-SHIP", 10, DIM) + text(846, 228, f"SCORE {total}", 11, INK, 'text-anchor="end"')
    board("shooter", 878, 246, b)

d = live()
header(d); shooter(d)
for n, label in [("site", "Portfolio"), ("github", "GitHub"), ("linkedin", "LinkedIn"),
                 ("leetcode", "LeetCode"), ("medium", "Medium"), ("goodreads", "Goodreads")]:
    button("btn-"+n, label, n == "site")
bar("bar-repos", "BUS 01 // SELECTED REPOSITORIES", "04 REPOS")
bar("bar-work", "BUS 02 // STACK + EXPERIENCE", "SKILLS + LATEST 3 ROLES")
card("argus-pro", "U2 · PYTHON", "Argus_Pro", ["Warehouse congestion prediction with a", "GRU model, ONNX, FastAPI and React."], "TP1 // MACHINE LEARNING", MINT)
card("quill", "U3 · AI AGENT", "Quill", ["RAG chatbot about my work, built with", "LangChain, ChromaDB, FastAPI and React."], "TP2 // GEN AI", "#38bdf8")
card("clio", "U4 · FULL STACK", "Clio", ["AI-powered book discovery with", "React, FastAPI, MongoDB and GraphQL."], "TP3 // FULL STACK", "#f59e0b")
card("logistic-ai", "U5 · OPTIMIZATION", "LogisticAI", ["Final-mile route optimization with", "Q-learning, 2-opt, FastAPI and React."], "TP4 // REINFORCEMENT LEARNING", GOLD)
def stack():
    rows = [("Languages", "Python, Java, JavaScript, C++"),
        ("Frontend", "React.js, HTML5, CSS3, Tailwind CSS, Vite, Figma"),
        ("Backend", "Node.js, Express.js, FastAPI, Flask, REST APIs, GraphQL, JWT Auth"),
        ("Databases", "MongoDB, SQL, Firebase, ChromaDB, Cloudinary"),
        ("AI / ML & Data", "TensorFlow, Keras, ONNX Runtime, ResNet50, OpenCV, LangChain, RAG, Pandas, YOLO, PyQt5"),
        ("Core CS", "Data Structures & Algorithms, OOP, Operating Systems, DBMS"),
        ("Tools & Platforms", "Git, GitHub, Postman, Power BI, MS Excel, Selenium, BeautifulSoup, Vercel, Render")]
    b = text(36, 34, "SKILLS", 14, MINT, 'font-weight="bold"') + f'<path d="M28 46H850" stroke="{LINE}"/>'
    for i, (k, v) in enumerate(rows):
        b += text(32, 72+i*26, k, 12, GOLD, 'font-weight="bold"') + text(180, 72+i*26, v, 12, INK)
    board("stack", 878, 252, b)

def experience():
    jobs = [("AI/ML Developer Intern", "Tech Mahindra Limited", "Jul 2026 – Aug 2026", [
        "Developed and deployed machine learning solutions for warehouse congestion prediction using Python, TensorFlow/Keras, FastAPI, React.js, MongoDB, and ONNX Runtime.",
        "Built data preprocessing pipelines, trained and optimized GRU-based models, developed REST APIs for real-time inference, and integrated prediction services with full-stack applications."]),
      ("Software Developer Intern", "DonutTech Private Limited", "Aug 2025 – Oct 2025", [
        "Modernized the company website end-to-end, collaborating with cross-functional teams to debug, test, and enhance user-facing modules built with React, HTML, CSS, and JavaScript.",
        "Contributed to an AI-Powered IT Return Support Service Agent by building browser-level automation with Python, Selenium, and BeautifulSoup, optimizing the client-side experience within the Chromium environment."]),
      ("Web Developer Intern", "Sortyx Ventures Private Limited", "Jul 2025 – Aug 2025", [
        "Built multiple internal dashboards and contributed to the e-commerce website for YuvaIOT using React, HTML, CSS, JavaScript, and Figma.",
        "Scraped large volumes of sensor data from The Things Network (TTN) into Firebase and used a YOLO model with PyQt5 to help automate a smart-bin IoT prototype. Redesigned the company logo and product catalogue in Figma."])]
    b = text(36, 34, "EXPERIENCE", 14, MINT, 'font-weight="bold"') + f'<path d="M28 46H850" stroke="{LINE}"/>'
    y = 72
    for role, company, dates, points in jobs:
        b += text(32, y, f"{role} — {company}", 13, GOLD, 'font-weight="bold"') + text(846, y, dates, 11, DIM, 'text-anchor="end"')
        y += 22
        for point in points:
            for i, line in enumerate(textwrap.wrap(point, 104)):
                b += text(32 if i == 0 else 46, y, ("• " if i == 0 else "") + line, 12, "#c3d9cd")
                y += 17
            y += 3
        y += 16
    board("experience", 878, y, b)

stack(); experience()
