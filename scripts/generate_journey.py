
from pathlib import Path

# EVENT HORIZON — PROFESSIONAL JOURNEY

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "journey"

SVG = '''<svg xmlns="http://www.w3.org/2000/svg"
    width="1000" height="580"
    viewBox="0 0 1000 580">

    <defs>
        <linearGradient id="bg" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#1C1008"/>
            <stop offset="100%" stop-color="#030303"/>
        </linearGradient>

        <linearGradient id="timeline"
            x1="0%" y1="0%" x2="0%" y2="100%">
            <stop offset="0%" stop-color="#FFB364"/>
            <stop offset="100%" stop-color="#77431F"/>
        </linearGradient>

        <linearGradient id="progress">
            <stop offset="0%" stop-color="#AD6231"/>
            <stop offset="100%" stop-color="#FFB364"/>
        </linearGradient>
    </defs>

    <rect width="1000" height="580"
        rx="16" fill="#030303"/>

    <!-- Cosmic timeline -->

    <line x1="48" y1="40" x2="48" y2="540"
        stroke="url(#timeline)" stroke-width="2"/>

    <circle cx="48" cy="65" r="10"
        fill="#030303" stroke="#FF8C32"
        stroke-width="2"/>

    <circle cx="48" cy="65" r="4"
        fill="#FFB364"/>

    <circle cx="48" cy="330" r="10"
        fill="#030303" stroke="#FF8C32"
        stroke-width="2"/>

    <circle cx="48" cy="330" r="4"
        fill="#FFB364"/>

    <!-- Internship card -->

    <rect x="80" y="20" width="890" height="245"
        rx="14" fill="url(#bg)"
        stroke="#77431F" stroke-width="1.5"/>

    <g font-family="Arial, sans-serif">

        <text x="110" y="52" font-size="13"
            letter-spacing="2" fill="#FF9B4B">
            APRIL 2026 - MAY 2026
        </text>

        <text x="110" y="90" font-size="30"
            font-weight="bold" fill="#FFB364">
            BlueStock.in
        </text>

        <text x="110" y="120" font-size="21"
            fill="#F0DDD0">
            Data Analyst Intern
        </text>

        <text x="110" y="145" font-size="14"
            fill="#A88B77">
            Remote Internship
        </text>

        <line x1="110" y1="160" x2="940" y2="160"
            stroke="#58341D"/>

        <text x="110" y="185" font-size="16"
            fill="#C5A68D">
            Data preprocessing, automated transformations and exploratory data analysis.
        </text>

        <text x="110" y="208" font-size="16"
            fill="#C5A68D">
            Power BI dashboards and business reporting.
        </text>

        <text x="110" y="242" font-size="14"
            fill="#FF9B4B">
            Python / EDA / Power BI / Data Analytics
        </text>

    </g>

    <!-- Education card -->

    <rect x="80" y="285" width="890" height="265"
        rx="14" fill="url(#bg)"
        stroke="#77431F" stroke-width="1.5"/>

    <g font-family="Arial, sans-serif">

        <text x="110" y="317" font-size="13"
            letter-spacing="2" fill="#FF9B4B">
            2024 - 2028 / PURSUING
        </text>

        <text x="110" y="355" font-size="26"
            font-weight="bold" fill="#FFB364">
            SRM Institute of Science and Technology
        </text>

        <text x="110" y="387" font-size="19"
            fill="#F0DDD0">
            B.Tech - Computer Science and Engineering
        </text>

        <text x="110" y="414" font-size="16"
            fill="#C5A68D">
            Specialization in Big Data Analytics
        </text>

        <line x1="110" y1="433" x2="940" y2="433"
            stroke="#58341D"/>

        <text x="110" y="460" font-size="12"
            letter-spacing="2" fill="#A88B77">
            ACADEMIC PERFORMANCE
        </text>

        <text x="110" y="495" font-size="32"
            font-weight="bold" fill="#FFB364">
            9.80
        </text>

        <text x="195" y="495" font-size="16"
            fill="#C5A68D">
            / 10 CGPA
        </text>

        <rect x="110" y="515" width="830"
            height="7" rx="3.5" fill="#301B0E"/>

        <rect x="110" y="515" width="813.4"
            height="7" rx="3.5" fill="url(#progress)"/>

    </g>

</svg>'''


def main():

    OUTPUT.mkdir(parents=True, exist_ok=True)

    path = OUTPUT / "professional-journey.svg"

    path.write_text(SVG, encoding="utf-8")

    section = """
<div align="center">

<h2>04 / PROFESSIONAL JOURNEY</h2>

<p>Every milestone brings me closer to the unknown.</p>

<img src="./assets/journey/professional-journey.svg"
     width="100%"
     alt="Professional Journey - BlueStock internship and SRM education"/>

<p>✦ THE JOURNEY CONTINUES ✦</p>

</div>

<img src="./assets/cosmic-divider.svg"
     width="100%"
     alt="Cosmic divider"/>
"""

    snippet = ROOT / "scripts" / "journey_section.html"

    snippet.write_text(section, encoding="utf-8")

    print("PROFESSIONAL JOURNEY COMPLETE")
    print("Internship: BlueStock.in")
    print("Education: SRM IST")
    print("CGPA: 9.80 / 10")
    print(f"Asset: {path}")
    print(f"README section: {snippet}")


if __name__ == "__main__":
    main()
