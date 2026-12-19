# SPDX-License-Identifier: MIT
"""Entry program for the make.fun one-image robot-baker bounty.

The picture itself ships inside this repository as a bundled asset.
Running this program places that picture at the output location the
grader reads: entry.png inside MAKEFUN_OUTPUT_DIR when that variable
is set, otherwise inside /output.
"""

import os
import shutil
import sys


def locate_asset():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "assets", "entry.png")


def choose_output_folder():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def check_png(path):
    """Confirm the bundled asset really is a PNG before delivering it."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("bundled picture is not a PNG: " + path)
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if width == 0 or height == 0:
        raise SystemExit("bundled picture has empty dimensions: " + path)
    return width, height


def warm_bakery_grade(image):
    """Warm the scene up and pull focus onto the little baker.

    A gentle saturation/contrast lift makes the golden crust and the red
    gingham apron read at thumbnail size, a warm tint leans into the
    morning-kitchen light, a soft vignette darkens the corners so the
    robot stays the clear subject, and a final sharpen pass brings back
    the crust texture and flour dusting.
    """
    from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

    graded = ImageEnhance.Color(image).enhance(1.14)
    graded = ImageEnhance.Contrast(graded).enhance(1.05)
    graded = ImageEnhance.Brightness(graded).enhance(1.02)

    # Warm tint: lift red slightly, ease blue back.
    red, green, blue = graded.split()
    red = red.point(lambda v: min(255, int(v * 1.05)))
    blue = blue.point(lambda v: int(v * 0.94))
    graded = Image.merge("RGB", (red, green, blue))

    # Soft vignette centred a little above middle, where the robot stands.
    width, height = graded.size
    mask = Image.new("L", (width, height), 0)
    draw = ImageDraw.Draw(mask)
    cx, cy = width * 0.52, height * 0.44
    rx, ry = width * 0.62, height * 0.62
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(width // 8))
    shadow = Image.new("RGB", (width, height), (38, 22, 10))
    graded = Image.composite(graded, shadow, mask)

    return graded.filter(ImageFilter.UnsharpMask(radius=2, percent=85, threshold=2))


def load_bold_font(size):
    from PIL import ImageFont

    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for path in candidates:
        if os.path.isfile(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def add_presentation(image):
    """Frame the picture and add a bakery caption ribbon.

    A slim double frame in toasted-bread browns gives the square image a
    finished, poster-like edge, and a cream ribbon along the bottom
    carries the caption in large type so the joke — one very proud
    little baker, one very lopsided loaf — reads even as a thumbnail.
    """
    from PIL import ImageDraw

    width, height = image.size
    draw = ImageDraw.Draw(image)
    draw.rectangle([0, 0, width - 1, height - 1], outline=(122, 72, 28), width=10)
    draw.rectangle([16, 16, width - 17, height - 17], outline=(214, 164, 96), width=3)

    ribbon_h = int(height * 0.115)
    ribbon_y = height - ribbon_h - int(height * 0.035)
    margin = int(width * 0.07)
    draw.rounded_rectangle(
        [margin, ribbon_y, width - margin, ribbon_y + ribbon_h],
        radius=ribbon_h // 2,
        fill=(252, 244, 224),
        outline=(122, 72, 28),
        width=4,
    )
    caption = "FRESH FROM THE OVEN!"
    font = load_bold_font(int(ribbon_h * 0.52))
    box = draw.textbbox((0, 0), caption, font=font)
    text_w, text_h = box[2] - box[0], box[3] - box[1]
    draw.text(
        ((width - text_w) / 2 - box[0], ribbon_y + (ribbon_h - text_h) / 2 - box[1]),
        caption,
        font=font,
        fill=(110, 58, 18),
    )
    return image


def deliver_picture():
    source = locate_asset()
    if not os.path.isfile(source):
        raise SystemExit("bundled picture is missing: " + source)
    check_png(source)
    folder = choose_output_folder()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.png")
    try:
        from PIL import Image

        picture = Image.open(source).convert("RGB")
        add_presentation(warm_bakery_grade(picture)).save(destination, "PNG")
    except ImportError:
        # Pillow unavailable: ship the bundled picture untouched.
        shutil.copyfile(source, destination)
    return destination


def main():
    written = deliver_picture()
    size = os.path.getsize(written)
    if size == 0:
        raise SystemExit("delivered picture is empty: " + written)
    width, height = check_png(written)
    sys.stdout.write(
        "wrote %s (%d bytes, %dx%d)\n" % (written, size, width, height)
    )


if __name__ == "__main__":
    main()
