from pathlib import Path

from PIL import Image, ImageDraw


SCALE = 4
W, H = 320, 260


def p(x, y):
    return int(x * SCALE), int(y * SCALE)


def render_logo():
    canvas = Image.new("RGBA", (W * SCALE, H * SCALE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)

    body = [
        p(67, 222), p(112, 20), p(233, 20), p(267, 24), p(292, 35),
        p(310, 56), p(319, 84), p(319, 121), p(310, 154), p(292, 181),
        p(265, 202), p(232, 215), p(204, 219), p(140, 219),
        p(113, 302), p(31, 302)
    ]

    draw.polygon(body, fill=(53, 127, 232, 255))
    draw.polygon([p(112, 20), p(233, 20), p(267, 24), p(292, 35), p(310, 56),
                  p(319, 84), p(319, 98), p(105, 58)], fill=(105, 173, 255, 190))

    white = (255, 255, 255, 255)
    blue = (51, 127, 233, 255)
    draw.line([p(68, 205), p(109, 48), p(238, 48)], fill=white, width=24 * SCALE, joint="curve")
    draw.arc([p(208, 48), p(336, 190)], 270, 92, fill=white, width=24 * SCALE)
    draw.line([p(272, 205), p(119, 205), p(88, 308)], fill=white, width=24 * SCALE, joint="curve")
    draw.line([p(145, 88), p(238, 88)], fill=blue, width=24 * SCALE)
    draw.arc([p(208, 88), p(288, 158)], 270, 91, fill=blue, width=24 * SCALE)
    draw.line([p(246, 158), p(133, 158)], fill=blue, width=24 * SCALE)

    draw.line([p(125, 160), p(195, 160)], fill=white, width=18 * SCALE)
    draw.arc([p(181, 160), p(246, 222)], 270, 96, fill=white, width=18 * SCALE)
    draw.line([p(213, 222), p(117, 222)], fill=white, width=18 * SCALE)
    draw.line([p(139, 184), p(200, 184)], fill=blue, width=18 * SCALE)
    draw.arc([p(184, 184), p(228, 210)], 270, 90, fill=blue, width=18 * SCALE)
    draw.line([p(206, 210), p(132, 210)], fill=blue, width=18 * SCALE)

    cropped = canvas.crop(canvas.getbbox())
    return cropped.resize((cropped.width // SCALE, cropped.height // SCALE), Image.Resampling.LANCZOS)


def main():
    Path("assets").mkdir(exist_ok=True)
    render_logo().save("assets/polysan-logo.png")


if __name__ == "__main__":
    main()
