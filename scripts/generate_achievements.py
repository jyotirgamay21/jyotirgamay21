
from pathlib import Path
from xml.sax.saxutils import escape

# EVENT HORIZON — HALL OF ACHIEVEMENTS

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "achievements"

ACHIEVEMENTS = [
    (
        "cgpa",
        "9.80 / 10",
        "ACADEMIC EXCELLENCE",
        "B.Tech CSE - Big Data Analytics",
    ),
    (
        "dsa",
        "100+",
        "DSA PROBLEMS SOLVED",
        "Problem Solving",
    ),
    (
        "best-paper",
        "BEST PAPER",
        "SCOFT 2026",
        "Research Excellence",
    ),
    (
        "qualcomm",
        "QUALCOMM",
        "AI TECHNICAL FOUNDATIONS",
        "Qualcomm Academy",
    ),
]


def create_card(value, title, subtitle):

    return f'''<svg xmlns="http://www.w3.org/2000/svg"
        width="460" height="200"
        viewBox="0 0 460 200">

        <defs>
            <linearGradient id="bg" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#1C1008"/>
                <stop offset="100%" stop-color="#030303"/>
            </linearGradient>

            <radialGradient id="glow">
                <stop offset="0%" stop-color="#FF8C32"
                    stop-opacity="0.15"/>
                <stop offset="100%" stop-color="#FF8C32"
                    stop-opacity="0"/>
            </radialGradient>
        </defs>

        <rect x="2" y="2" width="456" height="196"
            rx="14" fill="url(#bg)"
            stroke="#77431F" stroke-width="1.5"/>

        <circle cx="230" cy="75" r="100"
            fill="url(#glow)"/>

        <g font-family="Arial, sans-serif"
            text-anchor="middle">

            <circle cx="230" cy="32" r="8"
                fill="#000000" stroke="#FF8C32"/>

            <ellipse cx="230" cy="32"
                rx="15" ry="4"
                fill="none" stroke="#FFB364"
                transform="rotate(-20 230 32)"/>

            <text x="230" y="87"
                font-size="34" font-weight="bold"
                fill="#FFB364">{escape(value)}</text>

            <text x="230" y="120"
                font-size="15" letter-spacing="1"
                fill="#FF9B4B">{escape(title)}</text>

            <text x="230" y="151"
                font-size="14"
                fill="#C5A68D">{escape(subtitle)}</text>

        </g>

        <line x1="50" y1="180" x2="410" y2="180"
            stroke="#77431F"/>

    </svg>'''


def create_wide_card(title, lines):

    text_lines = ""

    for i, line in enumerate(lines):
        text_lines += f'''
        <text x="40" y="{78 + i * 28}"
            font-size="17" fill="#C5A68D">
            {escape(line)}
        </text>
        '''

    return f'''<svg xmlns="http://www.w3.org/2000/svg"
        width="1000" height="160"
        viewBox="0 0 1000 160">

        <rect x="2" y="2" width="996" height="156"
            rx="14" fill="#100B07"
            stroke="#77431F" stroke-width="1.5"/>

        <g font-family="Arial, sans-serif">

            <text x="40" y="40"
                font-size="22" font-weight="bold"
                fill="#FFB364">{escape(title)}</text>

            {text_lines}

        </g>

        <line x1="40" y1="140" x2="960" y2="140"
            stroke="#77431F"/>

    </svg>'''


def main():

    OUTPUT.mkdir(parents=True, exist_ok=True)

    section = [
        '<div align="center">',
        '',
        '<h2>03 / HALL OF ACHIEVEMENTS</h2>',
        '<p>Milestones across my digital universe</p>',
        '',
    ]

    for i, achievement in enumerate(ACHIEVEMENTS):

        filename, value, title, subtitle = achievement

        path = OUTPUT / f"{filename}.svg"

        path.write_text(
            create_card(value, title, subtitle),
            encoding="utf-8"
        )

        section.append(
            f'<img src="./assets/achievements/{filename}.svg" '
            f'width="48%" alt="{escape(value + " - " + title)}"/>'
        )

        if i % 2 == 1:
            section.append("<br/>")

        print(f"Generated: {title}")

    wide_cards = [
        (
            "research",
            "RESEARCH EXCELLENCE",
            [
                "SportScout: A Computer Vision Framework for Badminton Movement Analysis",
                "Best Paper Award / Research Presentation / SCOFT 2026, Chennai",
            ],
        ),
        (
            "hackathons",
            "INNOVATION & HACKATHONS",
            [
                "Samsung ennovateX Hackathon",
                "ISRO Hackathon - Participation",
            ],
        ),
    ]

    for filename, title, lines in wide_cards:

        path = OUTPUT / f"{filename}.svg"

        path.write_text(
            create_wide_card(title, lines),
            encoding="utf-8"
        )

        section.append(
            f'<img src="./assets/achievements/{filename}.svg" '
            f'width="100%" alt="{escape(title)}"/>'
        )

        section.append("<br/>")

        print(f"Generated: {title}")

    section.extend([
        '',
        '<p>✦ BEYOND LIMITS · BEYOND EXPECTATIONS ✦</p>',
        '</div>',
        '',
        '<img src="./assets/cosmic-divider.svg" '
        'width="100%" alt="Cosmic divider"/>',
    ])

    snippet = ROOT / "scripts" / "achievements_section.html"

    snippet.write_text(
        "\n".join(section),
        encoding="utf-8"
    )

    print("\nHALL OF ACHIEVEMENTS COMPLETE")
    print("Total cards: 6")
    print(f"Assets: {OUTPUT}")


if __name__ == "__main__":
    main()
