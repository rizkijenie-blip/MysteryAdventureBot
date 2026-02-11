from PIL import Image, ImageDraw, ImageFont
import os
import argparse

DEFAULT_TEXT = "🌳  SELAMAT DATANG DI WORLD OF MISERY  🌳"

FONT_PATHS = {
    "sans": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
    ],
    "serif": [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
    ]
}


def find_font(prefer="sans"):
    for p in FONT_PATHS.get(prefer, []):
        if os.path.isfile(p):
            return p
    return None


def render(text=DEFAULT_TEXT, font_choice="sans", out="outputs/title.png", width=900, height=200, bg=(255,255,255), fill=(10,10,10)):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    font_path = find_font(font_choice)
    if font_path:
        # start large and reduce to fit
        fontsize = 120
        font = ImageFont.truetype(font_path, fontsize)
    else:
        fontsize = 24
        font = ImageFont.load_default()

    img = Image.new("RGB", (width, height), color=bg)
    draw = ImageDraw.Draw(img)

    # adjust fontsize to fit width
    if font_path:
        while True:
            font = ImageFont.truetype(font_path, fontsize)
            tw, th = draw.textsize(text, font=font)
            if tw <= width - 40 or fontsize <= 10:
                break
            fontsize -= 4
    else:
        tw, th = draw.textsize(text, font=font)

    x = (width - tw) // 2
    y = (height - th) // 2
    draw.text((x, y), text, font=font, fill=fill)
    img.save(out)
    print(f"Saved title image: {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Render title image with chosen font family (sans/serif).")
    parser.add_argument("--font", choices=["sans","serif"], default="sans")
    parser.add_argument("--out", default="outputs/title.png")
    parser.add_argument("--text", default=DEFAULT_TEXT)
    args = parser.parse_args()
    render(text=args.text, font_choice=args.font, out=args.out)
