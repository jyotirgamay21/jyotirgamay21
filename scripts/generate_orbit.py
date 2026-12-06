
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from PIL import ImageFilter, ImageChops

# ==========================================
# EVENT HORIZON — TECHNOLOGY ORBIT
# Resume Edition
# ==========================================

WIDTH = 1000
HEIGHT = 600

FPS = 20
DURATION = 12
TOTAL_FRAMES = FPS * DURATION

CX = WIDTH // 2
CY = HEIGHT // 2

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "technology-orbit.gif"

# Three orbital rings
RINGS = [
    {
        "rx": 155,
        "ry": 105,
        "speed": 3,
        "skills": [
            "Java",
            "Python",
            "C++",
            "SQL",
        ],
    },
    {
        "rx": 285,
        "ry": 180,
        "speed": 2,
        "skills": [
            "React.js",
            "Node.js",
            "MySQL",
            "PostgreSQL",
        ],
    },
    {
        "rx": 430,
        "ry": 250,
        "speed": 1,
        "skills": [
            "NumPy",
            "Pandas",
            "AI / ML",
            "GitHub",
        ],
    },
]


def get_font(size, bold=False):

    path = (
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        if bold else
        "/System/Library/Fonts/Supplemental/Arial.ttf"
    )

    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size=size)


tech_font = get_font(16)
core_font = get_font(18, bold=True)


# Static background
def create_background():

    image = Image.new(
        "RGB", (WIDTH, HEIGHT), "#030303"
    )

    draw = ImageDraw.Draw(image)

    # Orbital paths
    for ring in RINGS:

        rx = ring["rx"]
        ry = ring["ry"]

        draw.ellipse(
            (
                CX-rx,
                CY-ry,
                CX+rx,
                CY+ry,
            ),
            outline="#58341D",
            width=2,
        )

    # Central cosmic glow
    glow = Image.new("RGB", (WIDTH, HEIGHT))
    gd = ImageDraw.Draw(glow)

    gd.ellipse(
        (CX-50, CY-50, CX+50, CY+50),
        outline="#FF8C32",
        width=12,
    )

    glow = glow.filter(
        ImageFilter.GaussianBlur(15)
    )

    image = ImageChops.add(image, glow)
    draw = ImageDraw.Draw(image)

    # Central black hole
    draw.ellipse(
        (CX-45, CY-45, CX+45, CY+45),
        fill="#000000",
        outline="#FF9B42",
        width=2,
    )

    draw.text(
        (CX, CY),
        "AI CORE",
        font=core_font,
        fill="#FFB575",
        anchor="mm",
    )

    return image


BACKGROUND = create_background()


def render_frame(index):

    phase = 2 * np.pi * index / TOTAL_FRAMES

    image = BACKGROUND.copy()
    draw = ImageDraw.Draw(image)

    # Draw technologies
    for ring_index, ring in enumerate(RINGS):

        skills = ring["skills"]

        for i, skill in enumerate(skills):

            angle = (
                i * 2 * np.pi / len(skills)
                + ring_index * 0.6
                + phase * ring["speed"]
            )

            px = CX + np.cos(angle) * ring["rx"]
            py = CY + np.sin(angle) * ring["ry"]

            radius = 38

            # Technology node
            draw.ellipse(
                (
                    px-radius,
                    py-radius,
                    px+radius,
                    py+radius,
                ),
                fill="#1C1008",
                outline="#AD6231",
                width=2,
            )

            # Technology name
            font = tech_font

            if len(skill) > 9:
                font = get_font(13)

            draw.text(
                (px, py),
                skill,
                font=font,
                fill="#FFBF8C",
                anchor="mm",
            )

    return image


def main():

    OUTPUT.parent.mkdir(
        parents=True, exist_ok=True
    )

    frames = []

    # Fixed palette for consistent GIF colours
    palette = BACKGROUND.quantize(colors=128)

    print("EVENT HORIZON")
    print("Technology Orbit — Rendering started")

    for index in range(TOTAL_FRAMES):

        frame = render_frame(index)

        frames.append(
            frame.quantize(
                palette=palette,
                dither=Image.Dither.NONE,
            )
        )

        if (index + 1) % 20 == 0:
            print(
                f"Rendered {index+1}/{TOTAL_FRAMES}"
            )

    frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=frames[1:],
        duration=int(1000 / FPS),
        loop=0,
        optimize=True,
        disposal=1,
    )

    size = OUTPUT.stat().st_size / (1024 * 1024)

    print("\nRendering complete!")
    print(f"Output: {OUTPUT}")
    print(f"File size: {size:.2f} MB")


if __name__ == "__main__":
    main()
