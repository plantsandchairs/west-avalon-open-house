#!/usr/bin/env python3
"""Build optimized email marketing assets from scratch."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = "/Users/mfdoom/west-avalon-portal"
OUT = os.path.join(BASE, "assets")

# Brand colors
SAGE = (197, 213, 192)
CREAM = (245, 242, 237)
GOLD = (155, 139, 78)
DARK = (26, 26, 26)
WHITE = (255, 255, 255)
GRAY = (136, 136, 136)
GRAY_LIGHT = (170, 170, 170)

FONT_SERIF = "/System/Library/Fonts/NewYork.ttf"
FONT_SERIF_IT = "/System/Library/Fonts/NewYorkItalic.ttf"
FONT_SANS = "/System/Library/Fonts/Geneva.ttf"

def load_font(path, size):
    return ImageFont.truetype(path, size)

def text_size(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]

def center_text(draw, text, font, y, color, width):
    w, h = text_size(draw, text, font)
    x = (width - w) // 2
    draw.text((x, y), text, font=font, fill=color)
    return w, h

def left_text(draw, text, font, x, y, color):
    draw.text((x, y), text, font=font, fill=color)
    return text_size(draw, text, font)

def right_text(draw, text, font, x, y, color, max_w):
    w, h = text_size(draw, text, font)
    draw.text((x + max_w - w, y), text, font=font, fill=color)
    return w, h

f_serif_lg = load_font(FONT_SERIF, 48)
f_serif_md = load_font(FONT_SERIF, 36)
f_serif_sm = load_font(FONT_SERIF, 28)
f_serif_it = load_font(FONT_SERIF_IT, 20)

f_sans_lg = load_font(FONT_SANS, 20)
f_sans_md = load_font(FONT_SANS, 16)
f_sans_reg = load_font(FONT_SANS, 14)
f_sans_sm = load_font(FONT_SANS, 12)
f_sans_xs = load_font(FONT_SANS, 11)

front_hero = Image.open("/Users/mfdoom/west-avalon-inkscape/front-hero-photo.png").convert("RGB")
back_landscape = Image.open("/Users/mfdoom/west-avalon-inkscape/back-landscape-photo.png").convert("RGB")
logo_dark = Image.open("/Users/mfdoom/west-avalon-logos/logo-dark.png").convert("RGBA")
logo_white = Image.open("/Users/mfdoom/west-avalon-logos/logo-white.png").convert("RGBA")

# ============================================================
# EMAIL HEADER (600x200)
# ============================================================
print("→ Email header...")

# FRONT
img = Image.new("RGB", (600, 200), SAGE)
draw = ImageDraw.Draw(img)

logo_d = logo_dark.resize((100, int(100 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
img.paste(logo_d, (30, 20), logo_d)

left_text(draw, "WEST AVALON SHOWROOM", f_sans_sm, 30, 110, GOLD)
left_text(draw, "Open House", f_serif_md, 30, 130, DARK)
left_text(draw, "June 26, 2026", f_sans_reg, 30, 170, DARK)

right_text(draw, "PRIVATE INVITATION", f_sans_xs, 380, 170, GRAY, 200)

img.save(os.path.join(OUT, "email-header-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (600, 200), DARK)
draw = ImageDraw.Draw(img)

logo_w = logo_white.resize((100, int(100 * logo_white.height / logo_white.width)), Image.LANCZOS)
img.paste(logo_w, (30, 20), logo_w)

left_text(draw, "WEST AVALON", f_sans_sm, 30, 110, GOLD)
left_text(draw, "Open House", f_serif_md, 30, 130, WHITE)
left_text(draw, "June 26 · 4PM – 9PM", f_sans_reg, 30, 170, GRAY_LIGHT)

right_text(draw, "westavalonstone.com", f_sans_xs, 400, 170, GRAY, 170)

img.save(os.path.join(OUT, "email-header-back.jpg"), quality=95)

# ============================================================
# EMAIL HERO BANNER (600x300)
# ============================================================
print("→ Email hero...")

# FRONT
img = front_hero.resize((600, int(600 * front_hero.height / front_hero.width)), Image.LANCZOS)
img = img.crop((0, (img.height - 300)//2, 600, (img.height - 300)//2 + 300))

overlay = Image.new("RGBA", (600, 300), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(150):
    alpha = int(160 * (y / 150))
    draw_o.line([(0, 300 - 150 + y), (600, 300 - 150 + y)], fill=(0, 0, 0, alpha))

img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
draw = ImageDraw.Draw(img)

center_text(draw, "OPEN HOUSE", f_serif_lg, 160, WHITE, 600)
draw.rectangle([240, 220, 360, 223], fill=GOLD)
center_text(draw, "June 26 · 4:00 PM – 9:00 PM", f_sans_md, 240, WHITE, 600)
center_text(draw, "West Avalon Showroom · Columbia Falls, MT", f_sans_sm, 270, (200,200,200), 600)

img.save(os.path.join(OUT, "email-hero-front.jpg"), quality=95)

# BACK
img = back_landscape.resize((600, int(600 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
img = img.crop((0, (img.height - 300)//2, 600, (img.height - 300)//2 + 300))

overlay = Image.new("RGBA", (600, 300), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(150):
    alpha = int(160 * (y / 150))
    draw_o.line([(0, 300 - 150 + y), (600, 300 - 150 + y)], fill=(0, 0, 0, alpha))

img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
draw = ImageDraw.Draw(img)

center_text(draw, "YOU'RE INVITED", f_sans_sm, 140, GOLD, 600)
center_text(draw, "OPEN HOUSE", f_serif_md, 165, WHITE, 600)
draw.rectangle([240, 220, 360, 223], fill=GOLD)
center_text(draw, "June 26 · 4:00 PM – 9:00 PM", f_sans_md, 240, WHITE, 600)
center_text(draw, "3585 MT Hwy 40 West, Suite C", f_sans_sm, 270, (200,200,200), 600)

img.save(os.path.join(OUT, "email-hero-back.jpg"), quality=95)

# ============================================================
# EMAIL FULL BODY (600x800)
# ============================================================
print("→ Email full body...")

# FRONT — a complete email graphic
img = Image.new("RGB", (600, 800), CREAM)
draw = ImageDraw.Draw(img)

# Top sage bar
img.paste(SAGE, (0, 0, 600, 80))
draw = ImageDraw.Draw(img)
logo_d = logo_dark.resize((70, int(70 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
img.paste(logo_d, (20, 10), logo_d)
left_text(draw, "WEST AVALON SHOWROOM", f_sans_sm, 110, 20, DARK)
left_text(draw, "Open House", f_sans_reg, 110, 42, DARK)

# Hero photo section (300px tall)
hero_email = front_hero.resize((600, int(600 * front_hero.height / front_hero.width)), Image.LANCZOS)
hero_email = hero_email.crop((0, 100, 600, 100 + 300))
img.paste(hero_email, (0, 80))

# Dark overlay on bottom of photo
overlay = Image.new("RGBA", (600, 300), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(100):
    alpha = int(140 * (y / 100))
    draw_o.line([(0, 300 - 100 + y), (600, 300 - 100 + y)], fill=(0, 0, 0, alpha))
img.paste(Image.alpha_composite(img.crop((0, 80, 600, 380)).convert("RGBA"), overlay).convert("RGB"), (0, 80))

draw = ImageDraw.Draw(img)
center_text(draw, "OPEN HOUSE", f_serif_lg, 310, WHITE, 600)

# Content area
img.paste(CREAM, (0, 380, 600, 800))
draw = ImageDraw.Draw(img)

center_text(draw, "YOU'RE INVITED", f_sans_sm, 420, GOLD, 600)
center_text(draw, "West Avalon Showroom", f_serif_md, 450, DARK, 600)
draw.rectangle([220, 510, 380, 513], fill=GOLD)

center_text(draw, "June 26, 2026", f_sans_lg, 540, DARK, 600)
center_text(draw, "4:00 PM – 9:00 PM", f_sans_md, 580, GRAY, 600)
center_text(draw, "3585 MT Hwy 40 West, Suite C", f_sans_reg, 620, GRAY, 600)
center_text(draw, "Columbia Falls, MT 59912", f_sans_reg, 645, GRAY, 600)

center_text(draw, "Stone Displays · Project Inspiration", f_sans_sm, 690, GRAY, 600)
center_text(draw, "Cocktails & Food Trucks", f_sans_sm, 715, GRAY, 600)

draw.rectangle([200, 760, 400, 763], fill=GOLD)
center_text(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_sans_xs, 780, GRAY_LIGHT, 600)

img.save(os.path.join(OUT, "email-fullbody-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (600, 800), CREAM)
draw = ImageDraw.Draw(img)

img.paste(DARK, (0, 0, 600, 80))
draw = ImageDraw.Draw(img)
logo_w = logo_white.resize((70, int(70 * logo_white.height / logo_white.width)), Image.LANCZOS)
img.paste(logo_w, (20, 10), logo_w)
left_text(draw, "WEST AVALON", f_sans_sm, 110, 20, GOLD)
left_text(draw, "Open House", f_sans_reg, 110, 42, WHITE)

# Landscape photo
land_email = back_landscape.resize((600, int(600 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
land_email = land_email.crop((0, 50, 600, 50 + 300))
img.paste(land_email, (0, 80))

overlay = Image.new("RGBA", (600, 300), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(100):
    alpha = int(140 * (y / 100))
    draw_o.line([(0, 300 - 100 + y), (600, 300 - 100 + y)], fill=(0, 0, 0, alpha))
img.paste(Image.alpha_composite(img.crop((0, 80, 600, 380)).convert("RGBA"), overlay).convert("RGB"), (0, 80))

draw = ImageDraw.Draw(img)
center_text(draw, "OPEN HOUSE", f_serif_lg, 310, WHITE, 600)

img.paste(CREAM, (0, 380, 600, 800))
draw = ImageDraw.Draw(img)

center_text(draw, "COCKTAILS + FOOD TRUCKS", f_sans_sm, 420, GOLD, 600)
center_text(draw, "No live music at this event.", f_serif_it, 455, GRAY, 600)
draw.rectangle([220, 500, 380, 503], fill=GOLD)

center_text(draw, "June 26 · 4:00 PM – 9:00 PM", f_sans_md, 530, DARK, 600)
center_text(draw, "3585 MT Hwy 40 West, Suite C", f_sans_reg, 570, GRAY, 600)
center_text(draw, "Columbia Falls, MT 59912", f_sans_reg, 595, GRAY, 600)

center_text(draw, "WEST AVALON STONE MASONRY DESIGN", f_sans_md, 640, DARK, 600)
center_text(draw, "Classy stone environments and showroom inspiration.", f_sans_sm, 670, GRAY, 600)

center_text(draw, "(406) 640-3529  ·  westavalonstone.com", f_sans_reg, 730, GRAY, 600)

draw.rectangle([200, 770, 400, 773], fill=GOLD)
center_text(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_sans_xs, 785, GRAY_LIGHT, 600)

img.save(os.path.join(OUT, "email-fullbody-back.jpg"), quality=95)

# ============================================================
# EMAIL SIGNATURE (300x100)
# ============================================================
print("→ Email signature...")

# FRONT
img = Image.new("RGB", (300, 100), WHITE)
draw = ImageDraw.Draw(img)

logo_d = logo_dark.resize((50, int(50 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
img.paste(logo_d, (15, 15), logo_d)

left_text(draw, "West Avalon", f_serif_sm, 80, 18, DARK)
left_text(draw, "Stone Masonry Design", f_sans_sm, 80, 48, GRAY)
left_text(draw, "westavalonstone.com", f_sans_xs, 80, 72, GOLD)

img.save(os.path.join(OUT, "email-signature-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (300, 100), DARK)
draw = ImageDraw.Draw(img)

logo_w = logo_white.resize((50, int(50 * logo_white.height / logo_white.width)), Image.LANCZOS)
img.paste(logo_w, (15, 15), logo_w)

left_text(draw, "West Avalon", f_serif_sm, 80, 18, WHITE)
left_text(draw, "Open House · June 26", f_sans_sm, 80, 48, GRAY_LIGHT)
left_text(draw, "westavalonstone.com", f_sans_xs, 80, 72, GOLD)

img.save(os.path.join(OUT, "email-signature-back.jpg"), quality=95)

print("\n✅ All email assets rebuilt with proper layouts!")
