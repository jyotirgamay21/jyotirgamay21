
from pathlib import Path
from xml.sax.saxutils import escape

# EVENT HORIZON — ACTIVE MISSIONS

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "project-cards"

PROJECTS = [
    {
        "id": "001",
        "file": "flyease",
        "name": "FLYEASE",
        "subtitle": "Smart Flight Booking System",
        "status": "COMPLETED",
        "description": [
            "Full-stack flight reservation and authentication system.",
            "Booking Confidence Score, crowd tracking and priority waitlist.",
        ],
        "stack": "Java / JDBC / MySQL / HTML / CSS / JavaScript",
    },
    {
        "id": "002",
        "file": "lango",
        "name": "LANGO",
        "subtitle": "AI-Powered Multilingual Voice Translation",
        "status": "IN DEVELOPMENT",
        "description": [
            "Building an end-to-end voice translation pipeline.",
            "Speech recognition, neural translation and audio synthesis.",
        ],
        "stack": "NLP / STT / TTS / REST APIs",
    },
    {
        "id": "003",
        "file": "sportscout",
        "name": "SPORTSCOUT AI",
        "subtitle": "AI-Powered Sports Talent Assessment",
        "status": "RESEARCH PROJECT",
        "description": [
            "Video upload, processing and performance reporting workflow.",
            "AI pose detection and biomechanics analysis pipeline design.",
        ],
        "stack": "React.js / Vite / Tailwind CSS / Framer Motion",
    },
    {
        "id": "004",
        "file": "food-analytics",
        "name": "FOOD DELIVERY ANALYTICS",
        "subtitle": "Data Warehouse & Customer Segmentation",
        "status": "DATA ANALYTICS PROJECT",
        "description": [
            "Processed 13,328 records across 35 columns.",
            "K-Means customer segmentation with silhouette validation.",
        ],
        "stack": "Python / Pandas / PostgreSQL / Scikit-learn",
    },
]


def create_card(project):

    name = escape(project["name"])
    subtitle = escape(project["subtitle"])
    status = escape(project["status"])
    stack = escape(project["stack"])

    line1 = escape(project["description"][0])
    line2 = escape(project["description"][1])

    return f'''<svg xmlns="http://www.w3.org/2000/svg"
        width="1000" height="245"
        viewBox="0 0 1000 245">

        <defs>
            <linearGradient id="background"
                x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#180D06"/>
                <stop offset="100%" stop-color="#030303"/>
            </linearGradient>

            <radialGradient id="glow">
                <stop offset="0%" stop-color="#FF8C32"
                    stop-opacity="0.18"/>
                <stop offset="100%" stop-color="#FF8C32"
                    stop-opacity="0"/>
            </radialGradient>
        </defs>

        <rect x="2" y="2" width="996" height="241"
            rx="15" fill="url(#background)"
            stroke="#77431F" stroke-width="1.5"/>

        <circle cx="75" cy="120" r="100"
            fill="url(#glow)"/>

        <g font-family="Arial, sans-serif">

            <text x="28" y="30" font-size="12"
                letter-spacing="3" fill="#A88B77">
                MISSION / {project["id"]}
            </text>

            <text x="970" y="30" font-size="12"
                text-anchor="end"
                fill="#FF9B4B">{status}</text>

            <circle cx="78" cy="116" r="42"
                fill="#100905"
                stroke="#FF8C32" stroke-width="2"/>

            <ellipse cx="78" cy="116" rx="57" ry="15"
                fill="none" stroke="#77431F"
                transform="rotate(-20 78 116)"/>

            <text x="78" y="125"
                text-anchor="middle"
                font-size="26" font-weight="bold"
                fill="#FFB364">{project["id"]}</text>

            <text x="155" y="77" font-size="29"
                font-weight="bold" fill="#FFB364">
                {name}
            </text>

            <text x="155" y="106" font-size="19"
                fill="#F0DDD0">{subtitle}</text>

            <text x="155" y="143" font-size="16"
                fill="#C5A68D">{line1}</text>

            <text x="155" y="168" font-size="16"
                fill="#C5A68D">{line2}</text>

            <line x1="155" y1="188"
                x2="965" y2="188"
                stroke="#58341D"/>

            <text x="155" y="215" font-size="14"
                fill="#FF9B4B">{stack}</text>

        </g>

        <rect x="30" y="238" width="940" height="2"
            rx="1" fill="#77431F"/>

    </svg>'''


def main():

    OUTPUT.mkdir(parents=True, exist_ok=True)

    section = [
        '<div align="center">',
        '',
        '<h2>02 / ACTIVE MISSIONS</h2>',
        '<p>Turning ideas into reality, one mission at a time.</p>',
        '',
    ]

    for project in PROJECTS:

        filename = project["file"] + ".svg"

        path = OUTPUT / filename

        path.write_text(
            create_card(project),
            encoding="utf-8"
        )

        section.append(
            f'<img src="./assets/project-cards/{filename}" '
            f'width="100%" alt="{escape(project["name"])}"/>'
        )

        section.append("<br/>")
        section.append("")

        print(f'Generated: {project["name"]}')

    section.extend([
        '<p>✦ BUILD · INNOVATE · EXPLORE ✦</p>',
        '</div>',
        '',
        '<img src="./assets/cosmic-divider.svg" '
        'width="100%" alt="Cosmic divider"/>',
    ])

    snippet = ROOT / "scripts" / "projects_section.html"

    snippet.write_text(
        "\n".join(section),
        encoding="utf-8"
    )

    print("\nACTIVE MISSIONS COMPLETE")
    print(f"Total project cards: {len(PROJECTS)}")
    print(f"Assets: {OUTPUT}")
    print(f"README section: {snippet}")


if __name__ == "__main__":
    main()
