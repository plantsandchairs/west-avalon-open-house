#!/usr/bin/env python3
"""Build optimized social media + email posts from scratch."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = "/Users/mfdoom/west-avalon-portal"
ASSETS = os.path.join(BASE, "assets")
OUT = os.path.join(BASE, "assets")

# Brand colors
SAGE = (197, 213, 192)
CREAM = (245, 242, 237)
GOLD = (155, 139, 78)
DARK = (26, 26, 26)
WHITE = (255, 255, 255)
GRAY = (136, 136, 136)
GRAY_LIGHT = (170, 170, 170)

# System fonts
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

# Load fonts at various sizes
f_serif_xl = load_font(FONT_SERIF, 140)
f_serif_lg = load_font(FONT_SERIF, 100)
f_serif_md = load_font(FONT_SERIF, 72)
f_serif_sm = load_font(FONT_SERIF, 52)
f_serif_xs = load_font(FONT_SERIF, 40)
f_serif_it = load_font(FONT_SERIF_IT, 32)

f_sans_lg = load_font(FONT_SANS, 26)
f_sans_md = load_font(FONT_SANS, 20)
f_sans_reg = load_font(FONT_SANS, 18)
f_sans_sm = load_font(FONT_SANS, 15)
f_sans_xs = load_font(FONT_SANS, 13)

# Load photos
front_hero = Image.open("/Users/mfdoom/west-avalon-inkscape/front-hero-photo.png").convert("RGB")
back_landscape = Image.open("/Users/mfdoom/west-avalon-inkscape/back-landscape-photo.png").convert("RGB")
logo_dark = Image.open("/Users/mfdoom/west-avalon-logos/logo-dark.png").convert("RGBA")
logo_white = Image.open("/Users/mfdoom/west-avalon-logos/logo-white.png").convert("RGBA")

# ============================================================
# 1. INSTAGRAM SQUARE (1080x1080)
# ============================================================
print("→ Instagram Square...")

# FRONT
img = Image.new("RGB", (1080, 1080), CREAM)
hero_sq = front_hero.crop((0, 350, 2550, 2550-350))
hero_sq = hero_sq.resize((1080, 1080), Image.LANCZOS)
img.paste(hero_sq)

# Dark overlay
dark_overlay = Image.new("RGBA", (1080, 1080), (0, 0, 0, 130))
img = Image.alpha_composite(img.convert("RGBA"), dark_overlay).convert("RGB")
draw = ImageDraw.Draw(img)

# White logo at top
logo_w = logo_white.resize((170, int(170 * logo_white.height / logo_white.width)), Image.LANCZOS)
lx = (1080 - logo_w.width) // 2
img.paste(logo_w, (lx, 70), logo_w)

# Headline
center_text(draw, "OPEN HOUSE", f_serif_xl, 300, WHITE, 1080)

# Gold line
draw.rectangle([430, 465, 650, 468], fill=GOLD)

# Subhead
center_text(draw, "WEST AVALON SHOWROOM", f_sans_md, 510, GOLD, 1080)

# Date
center_text(draw, "June 26  ·  4:00 PM – 9:00 PM", f_sans_lg, 570, WHITE, 1080)

# Address
center_text(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", f_sans_sm, 630, (200,200,200), 1080)

# Tag
center_text(draw, "PRIVATE INVITATION", f_sans_xs, 1000, GRAY_LIGHT, 1080)

img.save(os.path.join(OUT, "instagram-square-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (1080, 1080), DARK)
land_sq = back_landscape.resize((1080, int(1080 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
y_off = (land_sq.height - 1080) // 2 if land_sq.height > 1080 else 0
land_sq = land_sq.crop((0, y_off, 1080, y_off + 1080))
img.paste(land_sq)

dark_overlay = Image.new("RGBA", (1080, 1080), (0, 0, 0, 110))
img = Image.alpha_composite(img.convert("RGBA"), dark_overlay).convert("RGB")
draw = ImageDraw.Draw(img)

logo_w = logo_white.resize((150, int(150 * logo_white.height / logo_white.width)), Image.LANCZOS)
lx = (1080 - logo_w.width) // 2
img.paste(logo_w, (lx, 90), logo_w)

center_text(draw, "YOU'RE INVITED", f_sans_sm, 290, GOLD, 1080)
center_text(draw, "OPEN HOUSE", f_serif_md, 330, WHITE, 1080)
draw.rectangle([430, 430, 650, 433], fill=GOLD)
center_text(draw, "June 26  ·  4:00 PM – 9:00 PM", f_sans_lg, 470, WHITE, 1080)
center_text(draw, "3585 MT Hwy 40 West, Suite C", f_sans_reg, 530, (200,200,200), 1080)
center_text(draw, "Columbia Falls, MT 59912", f_sans_reg, 560, (200,200,200), 1080)
center_text(draw, "COCKTAILS + FOOD TRUCKS", f_sans_sm, 650, GOLD, 1080)
center_text(draw, "(406) 640-3529  ·  westavalonstone.com", f_sans_xs, 1000, GRAY_LIGHT, 1080)

img.save(os.path.join(OUT, "instagram-square-back.jpg"), quality=95)

# ============================================================
# 2. INSTAGRAM STORY (1080x1920)
# ============================================================
print("→ Instagram Story...")

# FRONT
img = Image.new("RGB", (1080, 1920), SAGE)
draw = ImageDraw.Draw(img)

# Top section
logo_d = logo_dark.resize((190, int(190 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
lx = (1080 - logo_d.width) // 2
img.paste(logo_d, (lx, 50), logo_d)

center_text(draw, "WEST AVALON SHOWROOM", f_sans_sm, 170, GOLD, 1080)
center_text(draw, "OPEN HOUSE", f_serif_md, 210, DARK, 1080)
draw.rectangle([440, 320, 640, 323], fill=GOLD)
center_text(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_sans_reg, 350, DARK, 1080)

# Middle: photo
hero_story = front_hero.resize((1080, int(1080 * front_hero.height / front_hero.width)), Image.LANCZOS)
hero_story = hero_story.crop((0, 180, 1080, 180 + 920))
img.paste(hero_story, (0, 420))

# Bottom: dark
img.paste(DARK, (0, 1340, 1080, 1920))
draw = ImageDraw.Draw(img)

center_text(draw, "SAVE THE DATE", f_sans_sm, 1400, GOLD, 1080)
center_text(draw, "June 26", f_serif_sm, 1460, WHITE, 1080)
center_text(draw, "4:00 PM – 9:00 PM", f_sans_lg, 1550, WHITE, 1080)
draw.rectangle([390, 1630, 690, 1633], fill=GOLD)
center_text(draw, "3585 MT Hwy 40 West, Suite C", f_sans_sm, 1670, GRAY_LIGHT, 1080)
center_text(draw, "Columbia Falls, MT 59912", f_sans_sm, 1705, GRAY_LIGHT, 1080)
center_text(draw, "PRIVATE INVITATION", f_sans_xs, 1840, GRAY, 1080)

img.save(os.path.join(OUT, "instagram-story-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (1080, 1920), CREAM)
draw = ImageDraw.Draw(img)

logo_d = logo_dark.resize((190, int(190 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
lx = (1080 - logo_d.width) // 2
img.paste(logo_d, (lx, 50), logo_d)

center_text(draw, "YOU'RE INVITED", f_sans_sm, 170, GOLD, 1080)
center_text(draw, "OPEN HOUSE", f_serif_md, 210, DARK, 1080)
draw.rectangle([440, 320, 640, 323], fill=GOLD)
center_text(draw, "STONE DISPLAYS  ·  PROJECT INSPIRATION", f_sans_xs, 360, GRAY, 1080)
center_text(draw, "COCKTAILS & FOOD TRUCKS", f_sans_xs, 390, GRAY, 1080)

# Photo
land_story = back_landscape.resize((1080, int(1080 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
land_story = land_story.crop((0, 0, 1080, 900))
img.paste(land_story, (0, 450))

# Dark bottom
img.paste(DARK, (0, 1400, 1080, 1920))
draw = ImageDraw.Draw(img)

center_text(draw, "COCKTAILS + FOOD TRUCKS", f_sans_sm, 1460, GOLD, 1080)
center_text(draw, "No live music at this event.", f_serif_it, 1520, (180,180,180), 1080)
draw.rectangle([390, 1610, 690, 1613], fill=GOLD)
center_text(draw, "WEST AVALON STONE MASONRY DESIGN", f_sans_reg, 1660, WHITE, 1080)
center_text(draw, "(406) 640-3529  ·  westavalonstone.com", f_sans_sm, 1710, GRAY_LIGHT, 1080)
center_text(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_sans_xs, 1840, GRAY, 1080)

img.save(os.path.join(OUT, "instagram-story-back.jpg"), quality=95)

# ============================================================
# 3. FACEBOOK POST (1200x630)
# ============================================================
print("→ Facebook...")

# FRONT
img = Image.new("RGB", (1200, 630), CREAM)

# Left 55% photo
photo_w = 660
hero_fb = front_hero.resize((photo_w, int(photo_w * front_hero.height / front_hero.width)), Image.LANCZOS)
hero_fb = hero_fb.crop((0, (hero_fb.height - 630)//2, photo_w, (hero_fb.height - 630)//2 + 630))
img.paste(hero_fb, (0, 0))

# Right text area
draw = ImageDraw.Draw(img)

# Logo
logo_d = logo_dark.resize((130, int(130 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
img.paste(logo_d, (photo_w + 50, 45), logo_d)

left_text(draw, "YOU'RE INVITED", f_sans_xs, photo_w + 50, 155, GOLD)
left_text(draw, "OPEN", f_serif_md, photo_w + 50, 185, DARK)
left_text(draw, "HOUSE", f_serif_md, photo_w + 50, 260, DARK)
draw.rectangle([photo_w + 50, 340, photo_w + 250, 343], fill=GOLD)
left_text(draw, "June 26, 2026", f_sans_reg, photo_w + 50, 375, DARK)
left_text(draw, "4:00 PM – 9:00 PM", f_sans_sm, photo_w + 50, 410, GRAY)
left_text(draw, "3585 MT Hwy 40 West, Suite C", f_sans_sm, photo_w + 50, 455, GRAY)
left_text(draw, "Columbia Falls, MT 59912", f_sans_sm, photo_w + 50, 480, GRAY)
left_text(draw, "PRIVATE INVITATION", f_sans_xs, photo_w + 50, 570, GRAY_LIGHT)

img.save(os.path.join(OUT, "facebook-post-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (1200, 630), CREAM)
land_fb = back_landscape.resize((photo_w, int(photo_w * back_landscape.height / back_landscape.width)), Image.LANCZOS)
land_fb = land_fb.crop((0, (land_fb.height - 630)//2, photo_w, (land_fb.height - 630)//2 + 630))
img.paste(land_fb, (0, 0))

draw = ImageDraw.Draw(img)
logo_d = logo_dark.resize((130, int(130 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
img.paste(logo_d, (photo_w + 50, 45), logo_d)

left_text(draw, "OPEN HOUSE", f_sans_xs, photo_w + 50, 155, GOLD)
left_text(draw, "June 26", f_serif_sm, photo_w + 50, 185, DARK)
left_text(draw, "4:00 PM – 9:00 PM", f_sans_reg, photo_w + 50, 255, DARK)
draw.rectangle([photo_w + 50, 305, photo_w + 250, 308], fill=GOLD)
left_text(draw, "3585 MT Hwy 40 West", f_sans_sm, photo_w + 50, 345, GRAY)
left_text(draw, "Suite C, Columbia Falls, MT", f_sans_sm, photo_w + 50, 370, GRAY)
left_text(draw, "COCKTAILS + FOOD TRUCKS", f_sans_sm, photo_w + 50, 425, GOLD)
left_text(draw, "(406) 640-3529", f_sans_sm, photo_w + 50, 465, GRAY)
left_text(draw, "westavalonstone.com", f_sans_sm, photo_w + 50, 490, GRAY)

img.save(os.path.join(OUT, "facebook-post-back.jpg"), quality=95)

# ============================================================
# 4. LINKEDIN POST (1200x627)
# ============================================================
print("→ LinkedIn...")

# FRONT
img = Image.new("RGB", (1200, 627), CREAM)

# Left 58% photo
photo_w = 696
hero_li = front_hero.resize((photo_w, int(photo_w * front_hero.height / front_hero.width)), Image.LANCZOS)
hero_li = hero_li.crop((0, (hero_li.height - 627)//2, photo_w, (hero_li.height - 627)//2 + 627))
img.paste(hero_li, (0, 0))

# Gradient on right edge
for i in range(50):
    color = (CREAM[0], CREAM[1], CREAM[2])
    draw = ImageDraw.Draw(img)
    draw.line([(photo_w - 50 + i, 0), (photo_w - 50 + i, 627)], fill=color)

draw = ImageDraw.Draw(img)
logo_d = logo_dark.resize((120, int(120 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
img.paste(logo_d, (photo_w + 40, 45), logo_d)

left_text(draw, "WEST AVALON SHOWROOM", f_sans_xs, photo_w + 40, 145, GOLD)
left_text(draw, "Open House", f_serif_sm, photo_w + 40, 175, DARK)
draw.rectangle([photo_w + 40, 240, photo_w + 220, 243], fill=GOLD)
left_text(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_sans_sm, photo_w + 40, 270, DARK)
left_text(draw, "3585 MT Hwy 40 West, Suite C", f_sans_sm, photo_w + 40, 310, GRAY)
left_text(draw, "Columbia Falls, MT 59912", f_sans_sm, photo_w + 40, 335, GRAY)
left_text(draw, "Private Invitation Only", f_sans_xs, photo_w + 40, 560, GRAY_LIGHT)

img.save(os.path.join(OUT, "linkedin-post-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (1200, 627), CREAM)
land_li = back_landscape.resize((photo_w, int(photo_w * back_landscape.height / back_landscape.width)), Image.LANCZOS)
land_li = land_li.crop((0, (land_li.height - 627)//2, photo_w, (land_li.height - 627)//2 + 627))
img.paste(land_li, (0, 0))

for i in range(50):
    color = (CREAM[0], CREAM[1], CREAM[2])
    draw = ImageDraw.Draw(img)
    draw.line([(photo_w - 50 + i, 0), (photo_w - 50 + i, 627)], fill=color)

draw = ImageDraw.Draw(img)
logo_d = logo_dark.resize((120, int(120 * logo_dark.height / logo_dark.width)), Image.LANCZOS)
img.paste(logo_d, (photo_w + 40, 45), logo_d)

left_text(draw, "OPEN HOUSE", f_sans_xs, photo_w + 40, 145, GOLD)
left_text(draw, "June 26  ·  4PM – 9PM", f_sans_reg, photo_w + 40, 175, DARK)
draw.rectangle([photo_w + 40, 220, photo_w + 220, 223], fill=GOLD)
left_text(draw, "Stone Displays & Project Inspiration", f_sans_sm, photo_w + 40, 250, GRAY)
left_text(draw, "Cocktails + Food Trucks", f_sans_sm, photo_w + 40, 280, GRAY)
left_text(draw, "westavalonstone.com", f_sans_xs, photo_w + 40, 560, GRAY_LIGHT)

img.save(os.path.join(OUT, "linkedin-post-back.jpg"), quality=95)

# ============================================================
# 5. X / TWITTER POST (1600x900)
# ============================================================
print("→ X/Twitter...")

# FRONT
img = front_hero.resize((1600, int(1600 * front_hero.height / front_hero.width)), Image.LANCZOS)
img = img.crop((0, (img.height - 900)//2, 1600, (img.height - 900)//2 + 900))

# Dark gradient from bottom
overlay = Image.new("RGBA", (1600, 900), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(380):
    alpha = int(200 * (y / 380))
    draw_o.line([(0, 900 - 380 + y), (1600, 900 - 380 + y)], fill=(0, 0, 0, alpha))

img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
draw = ImageDraw.Draw(img)

# Logo top left
logo_w_small = logo_white.resize((150, int(150 * logo_white.height / logo_white.width)), Image.LANCZOS)
img.paste(logo_w_small, (50, 40), logo_w_small)

# Big centered text
center_text(draw, "OPEN HOUSE", f_serif_xl, 560, WHITE, 1600)
draw.rectangle([720, 710, 880, 713], fill=GOLD)
center_text(draw, "June 26  ·  West Avalon Showroom", f_sans_reg, 740, (220,220,220), 1600)
center_text(draw, "4:00 PM – 9:00 PM  ·  Columbia Falls, MT", f_sans_sm, 780, GRAY_LIGHT, 1600)
center_text(draw, "PRIVATE INVITATION", f_sans_xs, 860, GRAY, 1600)

img.save(os.path.join(OUT, "x-twitter-post-front.jpg"), quality=95)

# BACK
img = back_landscape.resize((1600, int(1600 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
img = img.crop((0, (img.height - 900)//2, 1600, (img.height - 900)//2 + 900))

overlay = Image.new("RGBA", (1600, 900), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(380):
    alpha = int(200 * (y / 380))
    draw_o.line([(0, 900 - 380 + y), (1600, 900 - 380 + y)], fill=(0, 0, 0, alpha))

img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
draw = ImageDraw.Draw(img)

logo_w_small = logo_white.resize((150, int(150 * logo_white.height / logo_white.width)), Image.LANCZOS)
img.paste(logo_w_small, (50, 40), logo_w_small)

center_text(draw, "YOU'RE INVITED", f_sans_sm, 530, GOLD, 1600)
center_text(draw, "OPEN HOUSE", f_serif_md, 570, WHITE, 1600)
draw.rectangle([720, 670, 880, 673], fill=GOLD)
center_text(draw, "June 26  ·  4:00 PM – 9:00 PM", f_sans_reg, 700, (220,220,220), 1600)
center_text(draw, "3585 MT Hwy 40 West  ·  Columbia Falls, MT", f_sans_sm, 740, GRAY_LIGHT, 1600)
center_text(draw, "westavalonstone.com", f_sans_xs, 860, GRAY, 1600)

img.save(os.path.join(OUT, "x-twitter-post-back.jpg"), quality=95)

# ============================================================
# 6. GENERAL SQUARE SOCIAL (1080x1080)
# ============================================================
print("→ Social Square variants...")

# FRONT — split design
img = Image.new("RGB", (1080, 1080), CREAM)

# Top half: photo
hero_sq2 = front_hero.crop((0, 400, 2550, 2550-400))
hero_sq2 = hero_sq2.resize((1080, 540), Image.LANCZOS)
img.paste(hero_sq2, (0, 0))

# Bottom half: sage with text
img.paste(SAGE, (0, 540, 1080, 1080))
draw = ImageDraw.Draw(img)

center_text(draw, "OPEN HOUSE", f_serif_md, 600, DARK, 1080)
draw.rectangle([440, 690, 640, 693], fill=GOLD)
center_text(draw, "WEST AVALON SHOWROOM", f_sans_md, 730, DARK, 1080)
center_text(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_sans_reg, 790, DARK, 1080)
center_text(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", f_sans_sm, 840, (80,80,80), 1080)
center_text(draw, "PRIVATE INVITATION", f_sans_xs, 1020, (100,100,100), 1080)

img.save(os.path.join(OUT, "social-square-front.jpg"), quality=95)

# BACK — split with landscape
img = Image.new("RGB", (1080, 1080), DARK)
land_sq2 = back_landscape.resize((1080, 540), Image.LANCZOS)
img.paste(land_sq2, (0, 0))

draw = ImageDraw.Draw(img)
center_text(draw, "OPEN HOUSE", f_serif_md, 600, WHITE, 1080)
draw.rectangle([440, 690, 640, 693], fill=GOLD)
center_text(draw, "June 26  ·  4:00 PM – 9:00 PM", f_sans_reg, 730, WHITE, 1080)
center_text(draw, "3585 MT Hwy 40 West, Suite C", f_sans_sm, 790, GRAY_LIGHT, 1080)
center_text(draw, "Columbia Falls, MT 59912", f_sans_sm, 820, GRAY_LIGHT, 1080)
center_text(draw, "COCKTAILS + FOOD TRUCKS", f_sans_sm, 900, GOLD, 1080)
center_text(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_sans_xs, 1020, GRAY, 1080)

img.save(os.path.join(OUT, "social-square-back.jpg"), quality=95)

print("\n✅ All social posts rebuilt with proper layouts!")
