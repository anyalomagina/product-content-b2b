from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path

W, H = 1600, 1000


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def shadow_paste(base, layer, xy, blur=18, offset=(0, 14), alpha=55):
    shadow = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    shadow.putalpha(layer.split()[-1].point(lambda p: min(alpha, p)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(shadow, (xy[0] + offset[0], xy[1] + offset[1]))
    base.alpha_composite(layer, xy)


source = Image.open("alpaca-landing-source.png").convert("RGBA")

# The Figma export is a full long landing page. Keep only the true hero area,
# before the patient journey section starts.
hero = source.crop((0, 0, source.width, 650))
scale = min(1390 / hero.width, 690 / hero.height)
hero = hero.resize((int(hero.width * scale), int(hero.height * scale)), Image.Resampling.LANCZOS)

image = Image.new("RGBA", (W, H), "#eef6f2")
d = ImageDraw.Draw(image)
rounded(d, (42, 40, W - 42, H - 40), 26, "#ffffff", "#c8d7e5", 2)
d.rectangle((43, 100, W - 43, 102), fill="#dbe6ee")
for i, color in enumerate(["#e15e42", "#e7b83f", "#16786f"]):
    d.ellipse((80 + i * 28, 62, 94 + i * 28, 76), fill=color)

frame = Image.new("RGBA", (1460, 760), (255, 255, 255, 0))
fd = ImageDraw.Draw(frame)
rounded(fd, (0, 0, 1460, 760), 18, "#fbf8ec", "#d6d8cf", 2)
fd.rectangle((0, 0, 1460, 52), fill="#fbf8ec")
for i, color in enumerate(["#e15e42", "#e7b83f", "#16786f"]):
    fd.ellipse((18 + i * 24, 20, 30 + i * 24, 32), fill=color)
frame.alpha_composite(hero, ((1460 - hero.width) // 2, 66))

shadow_paste(image, frame, (70, 130), 22, (0, 16), 45)
image.convert("RGB").save("preview-alpaca-ru.png", quality=95)
image.convert("RGB").save("preview-alpaca-en.png", quality=95)
image.convert("RGB").save("preview-alpaca.png", quality=95)
