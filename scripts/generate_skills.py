
from pathlib import Path
from xml.sax.saxutils import escape

# EVENT HORIZON — TECHNOLOGY ARSENAL

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "skills"

SKILLS = {
    "programming": [
        "Java", "Python", "C++", "C", "SQL"
    ],

    "fullstack": [
        "React.js", "Node.js", "Express.js",
        "JDBC", "JavaScript", "HTML5",
        "CSS3", "Tailwind CSS", "REST APIs"
    ],

    "databases": [
        "MySQL", "PostgreSQL", "SQLite",
        "MongoDB", "Data Warehousing"
    ],

    "data-ai": [
        "NumPy", "Pandas", "Scikit-learn",
        "Power BI", "Machine Learning",
        "NLP", "Generative AI",
        "Speech-to-Text", "EDA", "Data Cleaning"
    ],

    "fundamentals": [
        "DSA", "OOPs", "DBMS",
        "Operating Systems", "Computer Networks",
        "Problem Solving"
    ],

    "developer-tools": [
        "Git", "GitHub", "Vercel",
        "Debugging", "Troubleshooting",
        "Process Automation",
        "Workflow & Pipeline Design"
    ],

    "learning": [
        "AWS S3", "DynamoDB", "EC2",
        "JUnit", "Java Multithreading",
        "Concurrency"
    ],
}


def create_badge(skill):

    width = max(65, len(skill) * 9 + 32)
    height = 36

    return f'''<svg xmlns="http://www.w3.org/2000/svg"
        width="{width}" height="{height}"
        viewBox="0 0 {width} {height}">

        <rect x="1" y="1"
              width="{width - 2}"
              height="{height - 2}"
              rx="6"
              fill="#1C1008"
              stroke="#77431F"
              stroke-width="1.5"/>

        <circle cx="12" cy="18" r="2.5"
                fill="#FF8C32"/>

        <text x="{width / 2 + 5}" y="18"
              text-anchor="middle"
              dominant-baseline="central"
              font-family="Arial, sans-serif"
              font-size="13"
              font-weight="600"
              fill="#FFBF8C">{escape(skill)}</text>

    </svg>'''


def main():

    OUTPUT.mkdir(parents=True, exist_ok=True)

    total = 0
    markdown = []

    headings = {
        "programming": "PROGRAMMING & SCRIPTING",
        "fullstack": "FULL STACK DEVELOPMENT",
        "databases": "DATABASE SYSTEMS",
        "data-ai": "DATA & ARTIFICIAL INTELLIGENCE",
        "fundamentals": "CORE COMPUTER SCIENCE",
        "developer-tools": "DEVELOPER TOOLS & PRACTICES",
        "learning": "CURRENTLY EXPLORING",
    }

    markdown.append('<div align="center">')
    markdown.append("")
    markdown.append("<h2>TECHNOLOGY ARSENAL</h2>")
    markdown.append(
        "<p>The tools powering my digital universe</p>"
    )

    for category, skills in SKILLS.items():

        markdown.append("")
        markdown.append(
            f"<h4>{escape(headings[category])}</h4>"
        )
        markdown.append("")

        for index, skill in enumerate(skills):

            filename = f"{category}-{index + 1}.svg"

            path = OUTPUT / filename

            path.write_text(
                create_badge(skill),
                encoding="utf-8"
            )

            markdown.append(
                f'<img src="./assets/skills/{filename}" '
                f'alt="{escape(skill)}"/>'
            )

            total += 1

        markdown.append("<br/>")

        print(f"Generated: {category}")

    markdown.append("")
    markdown.append(
        "<p>✦ CONSTANTLY LEARNING · "
        "CONTINUOUSLY EVOLVING ✦</p>"
    )
    markdown.append("</div>")
    markdown.append("")
    markdown.append(
        '<img src="./assets/cosmic-divider.svg" '
        'width="100%" alt="Cosmic divider"/>'
    )

    snippet = ROOT / "scripts" / "skills_section.html"

    snippet.write_text(
        "\n".join(markdown),
        encoding="utf-8"
    )

    print("\nTECHNOLOGY ARSENAL COMPLETE")
    print(f"Total badges: {total}")
    print(f"Assets: {OUTPUT}")
    print(f"README section: {snippet}")


if __name__ == "__main__":
    main()
