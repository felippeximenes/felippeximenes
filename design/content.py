"""Everything you would want to edit lives here: copy, projects, stack, links.
After editing, run `python build_static.py` (cards, stack, links) and
`python main.py --demo` (hero) to regenerate the SVGs locally."""

HERO = {
    "pill": "Felippe Ximenes  ·  Full-Stack & AI Engineer",
    "headline": ["LLM-powered products,", "built to ship."],
    "sub": "RAG pipelines, agents and the full-stack apps around them — Rio de Janeiro, BR.",
}

# layout: "wide" cards take ~62% of the row, "narrow" ~38%.
# Rows alternate wide/narrow then narrow/wide (bento).
PROJECTS = [
    dict(slug="certara", n="01", tag="AI · RAG", name="Certara", size="wide",
         url="https://github.com/felippeximenes/certara-app",
         desc="AI-powered AWS certification prep: generated questions and personalised feedback, served serverless.",
         stack="Lambda · Bedrock · Qdrant · Cognito · React"),
    dict(slug="certara-agent", n="02", tag="AGENTS", name="Certara Agent", size="narrow",
         url="https://github.com/felippeximenes/certara-agent",
         desc="LangGraph agent that blends RAG with live AWS pricing lookups, on Lambda.",
         stack="LangGraph · RAG · Lambda"),
    dict(slug="edutrack", n="03", tag="FULL-STACK", name="EduTrack", size="narrow",
         url="https://github.com/felippeximenes/edu-track",
         desc="Learning platform with roles, progress tracking and QR-verified certificates.",
         stack="Node.js · Prisma · React 19"),
    dict(slug="moldz3d", n="04", tag="E-COMMERCE · LIVE", name="Moldz3D", size="wide",
         url="https://moldz3d.com.br",
         desc="3D-printing store with native MercadoPago checkout (Pix, boleto, card), live shipping quotes and a PostHog-powered admin.",
         stack="React · FastAPI · MongoDB · MercadoPago · Resend"),
]

STACK = [
    ("AI / LLM", ["LangGraph", "Amazon Bedrock", "RAG", "Qdrant"]),
    ("Backend", ["Python", "FastAPI", "Node.js", "Prisma"]),
    ("Frontend", ["TypeScript", "React", "Next.js", "Angular"]),
    ("Cloud & data", ["AWS Lambda", "PostgreSQL", "MongoDB", "Docker"]),
]
LANGUAGES = "Português — native   ·   English — fluent   ·   Español — advanced"

LINKS = [
    ("site", "felippeximenes.com.br", "https://felippeximenes.com.br"),
    ("linkedin", "LinkedIn", "https://linkedin.com/in/felippeximenes"),
    ("instagram", "Instagram", "https://instagram.com/felippidios"),
]

# Section labels (transparent background, readable on GitHub light and dark).
LABELS = {
    "work": ("SELECTED WORK", "projetos selecionados"),
    "stack": ("TOOLBOX", "ferramentas"),
    "contact": ("GET IN TOUCH", "contato"),
}
