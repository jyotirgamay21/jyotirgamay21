
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

# ==========================================
# EVENT HORIZON — BLACK HOLE BANNER
# ==========================================

WIDTH = 1000
HEIGHT = 450
FPS = 15
DURATION = 20
TOTAL_FRAMES = FPS * DURATION

CX, CY = WIDTH // 2, 145
RADIUS = 80

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "blackhole-banner.gif"

rng = np.random.default_rng(42)

# Typography
def get_font(size, bold=False):
    paths = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        if bold else
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]

    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue

    return ImageFont.load_default(size=size)


name_font = get_font(48, bold=True)
subtitle_font = get_font(15)
role_font = get_font(20)
footer_font = get_font(12)

# Generate fixed star positions
stars = [
    (
        rng.integers(0, WIDTH),
        rng.integers(0, HEIGHT),
        rng.uniform(0.5, 1.6),
        rng.uniform(0, 2 * np.pi),
    )
    for _ in range(170)
]

# Accretion disk rotation
TILT = -0.16


def orbit_point(radius, angle, flatten=0.27):
    x = np.cos(angle) * radius
    y = np.sin(angle) * radius * flatten

    return (
        CX + x * np.cos(TILT) - y * np.sin(TILT),
        CY + x * np.sin(TILT) + y * np.cos(TILT),
    )


def draw_orbit(draw, radius, color, front=False):
    start = 0 if front else 0
    end = np.pi if front else 2 * np.pi

    points = [
        orbit_point(radius, angle)
        for angle in np.linspace(start, end, 160)
    ]

    draw.line(points, fill=color, width=2)


def render_frame(index):
    phase = 2 * np.pi * index / TOTAL_FRAMES

    image = Image.new("RGB", (WIDTH, HEIGHT), "#000000")
    draw = ImageDraw.Draw(image)

    # 1. Twinkling stars
    for sx, sy, radius, offset in stars:
        brightness = int(
            75 + 150 * (np.sin(phase + offset) + 1) / 2
        )

        draw.ellipse(
            (sx-radius, sy-radius, sx+radius, sy+radius),
            fill=(brightness, int(brightness*0.9),
                  int(brightness*0.8)),
        )

    # 2. Cosmic glow
    glow = Image.new("RGB", (WIDTH, HEIGHT))
    gd = ImageDraw.Draw(glow)

    gd.ellipse(
        (CX-230, CY-115, CX+230, CY+115),
        fill=(55, 15, 2),
    )

    gd.ellipse(
        (CX-RADIUS, CY-RADIUS,
         CX+RADIUS, CY+RADIUS),
        outline=(255, 110, 20),
        width=12,
    )

    glow = glow.filter(ImageFilter.GaussianBlur(24))

    from PIL import ImageChops
    image = ImageChops.add(image, glow)
    draw = ImageDraw.Draw(image)

    # 3. Rear accretion disk
    for i in range(28):
        radius = RADIUS * (1.08 + i * 0.065)

        color = (
            max(60, 240 - i * 5),
            max(15, 125 - i * 3),
            max(5, 40 - i),
        )

        draw_orbit(draw, radius, color)

    # 4. Event horizon
    draw.ellipse(
        (CX-RADIUS-2, CY-RADIUS-2,
         CX+RADIUS+2, CY+RADIUS+2),
        fill=(255, 165, 85),
    )

    draw.ellipse(
        (CX-RADIUS+2, CY-RADIUS+2,
         CX+RADIUS-2, CY+RADIUS-2),
        fill=(0, 0, 0),
    )

    # 5. Front accretion disk
    for i in range(24):
        radius = RADIUS * (1.08 + i * 0.075)

        color = (
            max(70, 255 - i * 7),
            max(20, 155 - i * 5),
            max(5, 60 - i * 2),
        )

        draw_orbit(draw, radius, color, front=True)

    # 6. Rotating cosmic particles
    for i in range(130):
        angle = i * 2.399 + phase * (1 + i % 3)
        radius = RADIUS * (1.1 + (i % 40) / 27)

        px, py = orbit_point(radius, angle)

        if py < CY and (px-CX)**2 + (py-CY)**2 < RADIUS**2:
            continue

        color = (
            (255, 240, 189)
            if i % 5 == 0
            else (249, 139, 57)
        )

        draw.ellipse(
            (px-1, py-1, px+1, py+1),
            fill=color,
        )

    # 7. Dark gradient behind typography
    overlay = Image.new("RGBA", (WIDTH, HEIGHT))
    od = ImageDraw.Draw(overlay)

    for y in range(250, HEIGHT):
        alpha = int(255 * (y - 250) / (HEIGHT - 250))
        od.line((0, y, WIDTH, y), fill=(0, 0, 0, alpha))

    image = Image.alpha_composite(
        image.convert("RGBA"), overlay
    ).convert("RGB")

    draw = ImageDraw.Draw(image)

    # 8. Name glow
    text_glow = Image.new("RGB", (WIDTH, HEIGHT))
    tg = ImageDraw.Draw(text_glow)

    tg.text(
        (CX, 337),
        "Jyotirgamay Maurya",
        font=name_font,
        fill=(255, 105, 30),
        anchor="mm",
    )

    text_glow = text_glow.filter(
        ImageFilter.GaussianBlur(10)
    )

    image = ImageChops.add(image, text_glow)
    draw = ImageDraw.Draw(image)

    # 9. Profile typography
    draw.text(
        (CX, 292),
        "B E Y O N D   T H E   E V E N T   H O R I Z O N",
        font=subtitle_font,
        fill="#F4A65B",
        anchor="mm",
    )

    draw.text(
        (CX, 337),
        "Jyotirgamay Maurya",
        font=name_font,
        fill="#FFFFFF",
        anchor="mm",
    )

    draw.text(
        (CX, 383),
        "AI & Data Science",
        font=role_font,
        fill="#FFBD85",
        anchor="mm",
    )

    draw.text(
        (CX, 420),
        "E X P L O R I N G   T H E   U N K N O W N",
        font=footer_font,
        fill="#A88B77",
        anchor="mm",
    )

    return image


# 10. Render and export animated GIF
def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    frames = []

    print("EVENT HORIZON — Rendering started")

    for index in range(TOTAL_FRAMES):
        frame = render_frame(index)

        frames.append(
            frame.quantize(colors=256)
        )

        if (index + 1) % 10 == 0:
            print(
                f"Rendered {index+1}/{TOTAL_FRAMES} frames"
            )

    frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=frames[1:],
        duration=int(1000 / FPS),
        loop=0,
        optimize=True,
        disposal=2,
    )

    size = OUTPUT.stat().st_size / (1024 * 1024)

    print("\nRendering complete!")
    print(f"Output: {OUTPUT}")
    print(f"File size: {size:.2f} MB")


if __name__ == "__main__":
    main()
