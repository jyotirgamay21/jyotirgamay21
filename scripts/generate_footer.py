
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "assets" / "cosmic-footer.gif"

WIDTH = 1000
HEIGHT = 300
FRAMES = 120
DURATION = 50

BACKGROUND = (3, 3, 3)
ORANGE = (255, 140, 50)
GOLD = (255, 179, 100)
WHITE = (255, 240, 223)
MUTED = (197, 166, 141)

random.seed(42)

STARS = [
    (
        random.uniform(0, WIDTH),
        random.uniform(0, HEIGHT),
        random.choice([1, 1, 1, 2]),
        random.uniform(0, math.tau)
    )
    for _ in range(180)
]


def get_font(size, bold=False):

    paths = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        if bold else
        "/System/Library/Fonts/Supplemental/Arial.ttf",

        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    ]

    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass

    return ImageFont.load_default(size=size)


TITLE_FONT = get_font(34, True)
SUBTITLE_FONT = get_font(17)
SMALL_FONT = get_font(13)
BOTTOM_FONT = get_font(12)


def centered_text(draw, text, y, font, color):

    draw.text(
        (WIDTH // 2, y),
        text,
        font=font,
        fill=color,
        anchor="mt"
    )


def render_frame(index):

    phase = math.tau * index / FRAMES

    image = Image.new(
        "RGB",
        (WIDTH, HEIGHT),
        BACKGROUND
    )

    draw = ImageDraw.Draw(image)

    # Animated cosmic stars

    for x, y, size, offset in STARS:

        sx = (x + 12 * math.sin(phase + offset)) % WIDTH

        brightness = int(
            75 + 140 * (
                0.5 + 0.5 * math.sin(phase + offset)
            )
        )

        color = (
            brightness,
            int(brightness * 0.65),
            int(brightness * 0.35)
        )

        draw.ellipse(
            (sx, y, sx + size, y + size),
            fill=color
        )

    cx, cy = WIDTH // 2, 78

    # Accretion disk glow

    glow = Image.new("RGB", image.size)
    gd = ImageDraw.Draw(glow)

    gd.ellipse(
        (cx - 125, cy - 30, cx + 125, cy + 30),
        outline=(220, 75, 10),
        width=16
    )

    gd.ellipse(
        (cx - 42, cy - 42, cx + 42, cy + 42),
        outline=ORANGE,
        width=5
    )

    glow = glow.filter(
        ImageFilter.GaussianBlur(17)
    )

    from PIL import ImageChops

    image = ImageChops.add(image, glow)
    draw = ImageDraw.Draw(image)

    # Rotating accretion disk

    tilt = -0.17

    def orbit(angle, rx, ry):

        x = rx * math.cos(angle)
        y = ry * math.sin(angle)

        return (
            cx + x * math.cos(tilt) - y * math.sin(tilt),
            cy + x * math.sin(tilt) + y * math.cos(tilt)
        )

    for ring in range(15):

        rx = 64 + ring * 4
        ry = 11 + ring * 1.2

        points = [
            orbit(math.tau * j / 160, rx, ry)
            for j in range(161)
        ]

        color = (
            110 + ring * 9,
            45 + ring * 5,
            8 + ring * 2
        )

        draw.line(points, fill=color, width=1)

    # Black hole event horizon

    radius = 39

    draw.ellipse(
        (
            cx - radius,
            cy - radius,
            cx + radius,
            cy + radius
        ),
        fill=(0, 0, 0),
        outline=GOLD,
        width=2
    )

    # Foreground cosmic particles

    for i in range(280):

        angle = i * 0.47 + phase
        rx = 65 + (i % 17) * 3
        ry = 12 + (i % 17) * 1.1

        x, y = orbit(angle, rx, ry)

        # Keep the rear disk behind the event horizon

        if math.sin(angle) < 0:
            if (x - cx)**2 + (y - cy)**2 < radius**2:
                continue

        color = GOLD if i % 4 == 0 else ORANGE

        draw.point((int(x), int(y)), fill=color)

    # Cinematic closing text

    centered_text(
        draw,
        "T H E   J O U R N E Y   C O N T I N U E S",
        150,
        SMALL_FONT,
        ORANGE
    )

    centered_text(
        draw,
        "Beyond the Event Horizon",
        178,
        TITLE_FONT,
        WHITE
    )

    centered_text(
        draw,
        "The universe is infinite. So is the potential to learn.",
        225,
        SUBTITLE_FONT,
        MUTED
    )

    centered_text(
        draw,
        "KEEP EXPLORING  /  KEEP BUILDING",
        270,
        BOTTOM_FONT,
        GOLD
    )

    return image.quantize(colors=128)


def main():

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    frames = []

    print("Generating Animated Cosmic Footer...")

    for i in range(FRAMES):

        frames.append(render_frame(i))

        if (i + 1) % 10 == 0:
            print(f"Rendered {i + 1}/{FRAMES} frames")

    frames[0].save(
        OUTPUT,
        save_all=True,
        append_images=frames[1:],
        duration=DURATION,
        loop=0,
        optimize=True,
        disposal=2
    )

    size = OUTPUT.stat().st_size / (1024 * 1024)

    print("\nCOSMIC FOOTER COMPLETE")
    print(f"Output: {OUTPUT}")
    print(f"File size: {size:.2f} MB")
    print("Animation: 6 seconds")
    print("Loop: Infinite")


if __name__ == "__main__":
    main()

