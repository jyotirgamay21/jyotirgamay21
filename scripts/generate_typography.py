
import re
import html
from pathlib import Path

# Project paths
ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "typography"
README = ROOT / "README.md"

ASSETS.mkdir(parents=True, exist_ok=True)

# Cosmic colour palette
GOLD = "#FFD18B"
ORANGE = "#FF8C32"
CHAMPAGNE = "#E9B778"
LIGHT_GOLD = "#FFB364"
TAGLINE = "#FF9D48"

WIDTH = 1000


def generate_svg(lines, kind, filename):

    styles = {
        "heading": (32, 700, GOLD, 2.5, 5, 76),
        "subheading": (23, 600, LIGHT_GOLD, 1.5, 3, 56),
        "description": (23, 400, CHAMPAGNE, 0.3, 2, 48),
        "tagline": (18, 500, TAGLINE, 2.0, 3, 48),
        "footer": (19, 400, CHAMPAGNE, 0.8, 2, 44),
    }

    size, weight, color, spacing, blur, height = styles[kind]

    line_height = size * 1.5
    height += int((len(lines) - 1) * line_height)

    text_elements = []

    for i, line in enumerate(lines):

        y = height / 2 + (
            i - (len(lines) - 1) / 2
        ) * line_height

        safe_text = html.escape(line)

        text_elements.append(f"""
        <text
            x="500"
            y="{y}"
            text-anchor="middle"
            dominant-baseline="central"
            font-family="Arial, Helvetica, sans-serif"
            font-size="{size}"
            font-weight="{weight}"
            letter-spacing="{spacing}"
            fill="{color}"
            filter="url(#glow)"
        >{safe_text}</text>
        """)

    content = "\n".join(text_elements)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg"
        width="{WIDTH}"
        height="{height}"
        viewBox="0 0 {WIDTH} {height}">

        <defs>
            <filter id="glow"
                x="-50%" y="-100%"
                width="200%" height="300%">

                <feGaussianBlur
                    in="SourceAlpha"
                    stdDeviation="{blur}"
                    result="blur"/>

                <feFlood
                    flood-color="{ORANGE}"
                    flood-opacity="0.85"
                    result="glowColor"/>

                <feComposite
                    in="glowColor"
                    in2="blur"
                    operator="in"
                    result="coloredGlow"/>

                <feMerge>
                    <feMergeNode in="coloredGlow"/>
                    <feMergeNode in="SourceGraphic"/>
                </feMerge>

            </filter>
        </defs>

        <g>
            <animate
                attributeName="opacity"
                values="0.82;1;0.82"
                dur="3.5s"
                repeatCount="indefinite"/>

            {content}
        </g>

    </svg>
    """

    output = ASSETS / filename
    output.write_text(svg, encoding="utf-8")

    print(f"Generated: {filename}")


def clean_text(content):

    content = re.sub(
        r"<br\s*/?>",
        "\n",
        content,
        flags=re.IGNORECASE
    )

    content = re.sub(r"<[^>]+>", "", content)
    content = html.unescape(content)

    return [
        " ".join(line.split())
        for line in content.splitlines()
        if line.strip()
    ]


def main():

    original = README.read_text(encoding="utf-8")
    count = 0

    pattern = re.compile(
        r"<(h[1-6]|p)\b[^>]*>(.*?)</\1\s*>",
        re.IGNORECASE | re.DOTALL
    )

    def replace_text(match):

        nonlocal count

        tag = match.group(1).lower()
        lines = clean_text(match.group(2))

        if not lines:
            return match.group(0)

        text = " ".join(lines)

        if tag in ("h1", "h2", "h3"):
            kind = "heading"

        elif tag in ("h4", "h5", "h6"):
            kind = "subheading"

        elif text.startswith("✦"):
            kind = "tagline"

        elif text.startswith("©") or text.startswith("Made with"):
            kind = "footer"

        else:
            kind = "description"

        count += 1

        slug = re.sub(
            r"[^a-z0-9]+",
            "-",
            text.lower()
        ).strip("-")[:60]

        filename = f"{count:02d}-{slug}.svg"

        generate_svg(lines, kind, filename)

        alt = html.escape(text, quote=True)

        return (
            f'<img src="./assets/typography/{filename}" '
            f'width="100%" alt="{alt}"/>'
            f'\n<br/>\n'
        )

    updated = pattern.sub(replace_text, original)

    if count == 0:
        print("No plain text blocks found. README unchanged.")
        return

    README.write_text(updated, encoding="utf-8")

    print("\n" + "=" * 50)
    print("COSMIC TYPOGRAPHY UPGRADE COMPLETE")
    print("=" * 50)
    print(f"Text blocks converted: {count}")
    print(f"Assets: {ASSETS}")
    print(f"README updated: {README}")
    print("=" * 50)


if __name__ == "__main__":
    main()
