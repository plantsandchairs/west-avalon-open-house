#!/usr/bin/env python3
"""Rebuild ALL assets with actual West Avalon branding from website."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = "/Users/mfdoom/west-avalon-portal"
OUT = os.path.join(BASE, "assets")
SCRAPE = "/Users/mfdoom/west-avalon-scrape"

# REAL brand colors from website + original flyer
DARK = (48, 45, 41)        # #302D29 — actual website brand color
SAGE = (197, 213, 192)     # #C5D5C0 — from original flyer
CREAM = (245, 242, 237)    # #F5F2ED — from original flyer
GOLD = (155, 139, 78)      # #9B8B4E — from original flyer
WHITE = (255, 255, 255)
GRAY = (136, 136, 136)
GRAY_LIGHT = (170, 170, 170)

# REAL fonts from website
FONT_HEAD = os.path.join(SCRAPE, "fonts/mtGm4-RGJqfMvt7P8FUr0Q1j-Hf1DuJH0iQ.ttf")  # Alegreya Sans SC Light
FONT_HEAD_R = os.path.join(SCRAPE, "fonts/mtGh4-RGJqfMvt7P8FUr0Q1j-Hf1Nk4.ttf")   # Alegreya Sans SC Regular
FONT_HEAD_M = os.path.join(SCRAPE, "fonts/mtGm4-RGJqfMvt7P8FUr0Q1j-Hf1DrpG0iQ.ttf") # Alegreya Sans SC Medium
FONT_BODY_L = os.path.join(SCRAPE, "fonts/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuOKfMZg.ttf")   # Inter Light
FONT_BODY_R = os.path.join(SCRAPE, "fonts/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuLyfMZg.ttf")   # Inter Regular
FONT_BODY_M = os.path.join(SCRAPE, "fonts/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuI6fMZg.ttf")   # Inter Medium
FONT_BODY_SB = os.path.join(SCRAPE, "fonts/UcCO3FwrK3iLTeHuS_nVMrMxCp50SjIw2boKoduKmMEVuGKYMZg.ttf")  # Inter SemiBold

def load(path, size):
    return ImageFont.truetype(path, size)

def ts(draw, text, font):
    bbox = draw.textbbox((0,0), text, font=font)
    return bbox[2]-bbox[0], bbox[3]-bbox[1]

def ct(draw, text, font, y, color, w):
    tw, th = ts(draw, text, font)
    draw.text(((w-tw)//2, y), text, font=font, fill=color)
    return tw, th

def lt(draw, text, font, x, y, color):
    draw.text((x, y), text, font=font, fill=color)
    return ts(draw, text, font)

def rt(draw, text, font, x, y, color, max_w):
    tw, th = ts(draw, text, font)
    draw.text((x + max_w - tw, y), text, font=font, fill=color)
    return tw, th

# Load fonts
fh_xl = load(FONT_HEAD, 110)
h_xl = load(FONT_HEAD_R, 110)
fh_lg = load(FONT_HEAD, 80)
h_lg = load(FONT_HEAD_R, 80)
fh_md = load(FONT_HEAD, 56)
h_md = load(FONT_HEAD_R, 56)
fh_sm = load(FONT_HEAD, 40)
h_sm = load(FONT_HEAD_R, 40)
fh_xs = load(FONT_HEAD, 28)

fb_lg = load(FONT_BODY_SB, 24)
fb_md = load(FONT_BODY_M, 18)
fb_reg = load(FONT_BODY_R, 16)
fb_sm = load(FONT_BODY_R, 14)
fb_xs = load(FONT_BODY_L, 12)

# Load REAL logos from website
logo_inline_dark = Image.open(os.path.join(SCRAPE, "logo-inline-dark.png")).convert("RGBA")
logo_inline_white = Image.open(os.path.join(SCRAPE, "logo-inline-white.png")).convert("RGBA")
logo_stacked_dark = Image.open(os.path.join(SCRAPE, "logo-stacked-dark.png")).convert("RGBA")
logo_stacked_white = Image.open(os.path.join(SCRAPE, "logo-stacked-white.png")).convert("RGBA")

# Load photos
front_hero = Image.open("/Users/mfdoom/west-avalon-inkscape/front-hero-photo.png").convert("RGB")
back_landscape = Image.open("/Users/mfdoom/west-avalon-inkscape/back-landscape-photo.png").convert("RGB")
back_left = Image.open("/Users/mfdoom/west-avalon-inkscape/back-left-photo.png").convert("RGB")
back_right = Image.open("/Users/mfdoom/west-avalon-inkscape/back-right-photo.png").convert("RGB")

def resize_logo(img, max_w):
    ratio = max_w / img.width
    return img.resize((max_w, int(img.height * ratio)), Image.LANCZOS)

def paste_logo(img, logo, x, y):
    img.paste(logo, (x, y), logo)

def dark_overlay(img, alpha_val):
    ov = Image.new("RGBA", img.size, (0,0,0,alpha_val))
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")

def gradient_bottom(img, height, max_alpha=180):
    w, h = img.size
    overlay = Image.new("RGBA", (w, h), (0,0,0,0))
    draw_o = ImageDraw.Draw(overlay)
    for y in range(height):
        a = int(max_alpha * (y / height))
        draw_o.line([(0, h-height+y), (w, h-height+y)], fill=(0,0,0,a))
    return Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")

# ============================================================
# INSTAGRAM SQUARE (1080x1080)
# ============================================================
print("→ Instagram Square...")

# FRONT: Full-bleed hero photo with centered text overlay
img = front_hero.resize((1080, int(1080 * front_hero.height / front_hero.width)), Image.LANCZOS)
# The resized height might be >1080 or <1080. Crop/pad to exactly 1080x1080
if img.height > 1080:
    y_off = (img.height - 1080) // 2
    img = img.crop((0, y_off, 1080, y_off + 1080))
else:
    bg = Image.new("RGB", (1080, 1080), DARK)
    bg.paste(img, (0, (1080 - img.height)//2))
    img = bg

img = dark_overlay(img, 110)
draw = ImageDraw.Draw(img)

# Stacked logo (white) centered at top
logo = resize_logo(logo_stacked_white, 200)
paste_logo(img, logo, (1080-logo.width)//2, 60)

ct(draw, "OPEN HOUSE", h_xl, 340, WHITE, 1080)
draw.rectangle([440, 470, 640, 473], fill=GOLD)
ct(draw, "WEST AVALON SHOWROOM", fb_md, 510, GOLD, 1080)
ct(draw, "June 26  ·  4:00 PM – 9:00 PM", fb_lg, 560, WHITE, 1080)
ct(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", fb_sm, 620, (210,210,210), 1080)
ct(draw, "PRIVATE INVITATION", fb_xs, 1010, GRAY_LIGHT, 1080)
img.save(os.path.join(OUT, "instagram-square-front.jpg"), quality=95)

# BACK: Full-bleed landscape photo
img = back_landscape.resize((1080, int(1080 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
if img.height > 1080:
    y_off = (img.height - 1080) // 2
    img = img.crop((0, y_off, 1080, y_off + 1080))
else:
    bg = Image.new("RGB", (1080, 1080), DARK)
    bg.paste(img, (0, (1080 - img.height)//2))
    img = bg

img = dark_overlay(img, 100)
draw = ImageDraw.Draw(img)

logo = resize_logo(logo_stacked_white, 180)
paste_logo(img, logo, (1080-logo.width)//2, 80)

ct(draw, "YOU'RE INVITED", fb_sm, 310, GOLD, 1080)
ct(draw, "OPEN HOUSE", h_md, 350, WHITE, 1080)
draw.rectangle([440, 440, 640, 443], fill=GOLD)
ct(draw, "June 26  ·  4:00 PM – 9:00 PM", fb_lg, 480, WHITE, 1080)
ct(draw, "3585 MT Hwy 40 West, Suite C", fb_reg, 540, (210,210,210), 1080)
ct(draw, "Columbia Falls, MT 59912", fb_reg, 570, (210,210,210), 1080)
ct(draw, "COCKTAILS + FOOD TRUCKS", fb_sm, 660, GOLD, 1080)
ct(draw, "(406) 640-3529  ·  westavalonstone.com", fb_xs, 1010, GRAY_LIGHT, 1080)
img.save(os.path.join(OUT, "instagram-square-back.jpg"), quality=95)

# ============================================================
# INSTAGRAM STORY (1080x1920)
# ============================================================
print("→ Instagram Story...")

# FRONT: Top sage bar + full photo + bottom dark bar
img = Image.new("RGB", (1080, 1920), SAGE)
draw = ImageDraw.Draw(img)

# Top bar
logo = resize_logo(logo_inline_dark, 280)
paste_logo(img, logo, (1080-logo.width)//2, 40)
ct(draw, "WEST AVALON SHOWROOM", fb_sm, 130, GOLD, 1080)
ct(draw, "OPEN HOUSE", h_lg, 165, DARK, 1080)
draw.rectangle([440, 270, 640, 273], fill=GOLD)
ct(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", fb_reg, 300, DARK, 1080)

# Photo area (y=380 to y=1320 = 940px tall)
hero_story = front_hero.resize((1080, int(1080 * front_hero.height / front_hero.width)), Image.LANCZOS)
if hero_story.height >= 940:
    y_off = (hero_story.height - 940) // 2
    hero_story = hero_story.crop((0, y_off, 1080, y_off + 940))
else:
    bg = Image.new("RGB", (1080, 940), DARK)
    bg.paste(hero_story, (0, (940 - hero_story.height)//2))
    hero_story = bg
img.paste(hero_story, (0, 380))

# Bottom dark bar (y=1320 to 1920 = 600px)
img.paste(DARK, (0, 1320, 1080, 1920))
draw = ImageDraw.Draw(img)
ct(draw, "SAVE THE DATE", fb_sm, 1380, GOLD, 1080)
ct(draw, "June 26", h_md, 1440, WHITE, 1080)
ct(draw, "4:00 PM – 9:00 PM", fb_lg, 1520, WHITE, 1080)
draw.rectangle([390, 1600, 690, 1603], fill=GOLD)
ct(draw, "3585 MT Hwy 40 West, Suite C", fb_sm, 1640, GRAY_LIGHT, 1080)
ct(draw, "Columbia Falls, MT 59912", fb_sm, 1670, GRAY_LIGHT, 1080)
ct(draw, "PRIVATE INVITATION", fb_xs, 1860, GRAY, 1080)
img.save(os.path.join(OUT, "instagram-story-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (1080, 1920), CREAM)
draw = ImageDraw.Draw(img)

logo = resize_logo(logo_inline_dark, 280)
paste_logo(img, logo, (1080-logo.width)//2, 40)
ct(draw, "YOU'RE INVITED", fb_sm, 130, GOLD, 1080)
ct(draw, "OPEN HOUSE", h_lg, 165, DARK, 1080)
draw.rectangle([440, 270, 640, 273], fill=GOLD)
ct(draw, "STONE DISPLAYS  ·  PROJECT INSPIRATION", fb_xs, 310, GRAY, 1080)
ct(draw, "COCKTAILS & FOOD TRUCKS", fb_xs, 340, GRAY, 1080)

# Landscape photo area
land_story = back_landscape.resize((1080, int(1080 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
if land_story.height >= 900:
    land_story = land_story.crop((0, 0, 1080, 900))
else:
    bg = Image.new("RGB", (1080, 900), DARK)
    bg.paste(land_story, (0, (900 - land_story.height)//2))
    land_story = bg
img.paste(land_story, (0, 400))

# Bottom dark
img.paste(DARK, (0, 1340, 1080, 1920))
draw = ImageDraw.Draw(img)
ct(draw, "COCKTAILS + FOOD TRUCKS", fb_sm, 1400, GOLD, 1080)
ct(draw, "No live music at this event.", fb_reg, 1450, (180,180,180), 1080)
draw.rectangle([390, 1520, 690, 1523], fill=GOLD)
ct(draw, "WEST AVALON STONE MASONRY DESIGN", fb_reg, 1560, WHITE, 1080)
ct(draw, "(406) 640-3529  ·  westavalonstone.com", fb_sm, 1610, GRAY_LIGHT, 1080)
ct(draw, "PRIVATE INVITATION — BY INVITATION ONLY", fb_xs, 1860, GRAY, 1080)
img.save(os.path.join(OUT, "instagram-story-back.jpg"), quality=95)

# ============================================================
# FACEBOOK (1200x630)
# ============================================================
print("→ Facebook...")

# FRONT: Split — photo left, text right
img = Image.new("RGB", (1200, 630), CREAM)
photo_w = 660

# Photo — resize full width, crop to height
hero_fb = front_hero.resize((photo_w, int(photo_w * front_hero.height / front_hero.width)), Image.LANCZOS)
if hero_fb.height >= 630:
    y_off = (hero_fb.height - 630) // 2
    hero_fb = hero_fb.crop((0, y_off, photo_w, y_off + 630))
else:
    bg = Image.new("RGB", (photo_w, 630), DARK)
    bg.paste(hero_fb, (0, (630 - hero_fb.height)//2))
    hero_fb = bg
img.paste(hero_fb, (0, 0))

draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_dark, 130)
paste_logo(img, logo, photo_w + 50, 45)

lt(draw, "YOU'RE INVITED", fb_xs, photo_w + 50, 155, GOLD)
lt(draw, "OPEN", h_md, photo_w + 50, 185, DARK)
lt(draw, "HOUSE", h_md, photo_w + 50, 255, DARK)
draw.rectangle([photo_w + 50, 335, photo_w + 250, 338], fill=GOLD)
lt(draw, "June 26, 2026", fb_reg, photo_w + 50, 370, DARK)
lt(draw, "4:00 PM – 9:00 PM", fb_sm, photo_w + 50, 405, GRAY)
lt(draw, "3585 MT Hwy 40 West, Suite C", fb_sm, photo_w + 50, 450, GRAY)
lt(draw, "Columbia Falls, MT 59912", fb_sm, photo_w + 50, 475, GRAY)
lt(draw, "PRIVATE INVITATION", fb_xs, photo_w + 50, 570, GRAY_LIGHT)
img.save(os.path.join(OUT, "facebook-post-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (1200, 630), CREAM)
land_fb = back_landscape.resize((photo_w, int(photo_w * back_landscape.height / back_landscape.width)), Image.LANCZOS)
if land_fb.height >= 630:
    y_off = (land_fb.height - 630) // 2
    land_fb = land_fb.crop((0, y_off, photo_w, y_off + 630))
else:
    bg = Image.new("RGB", (photo_w, 630), DARK)
    bg.paste(land_fb, (0, (630 - land_fb.height)//2))
    land_fb = bg
img.paste(land_fb, (0, 0))

draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_dark, 130)
paste_logo(img, logo, photo_w + 50, 45)

lt(draw, "OPEN HOUSE", fb_xs, photo_w + 50, 155, GOLD)
lt(draw, "June 26", h_sm, photo_w + 50, 185, DARK)
lt(draw, "4:00 PM – 9:00 PM", fb_reg, photo_w + 50, 250, DARK)
draw.rectangle([photo_w + 50, 295, photo_w + 250, 298], fill=GOLD)
lt(draw, "3585 MT Hwy 40 West", fb_sm, photo_w + 50, 335, GRAY)
lt(draw, "Suite C, Columbia Falls, MT", fb_sm, photo_w + 50, 360, GRAY)
lt(draw, "COCKTAILS + FOOD TRUCKS", fb_sm, photo_w + 50, 415, GOLD)
lt(draw, "(406) 640-3529", fb_sm, photo_w + 50, 455, GRAY)
lt(draw, "westavalonstone.com", fb_sm, photo_w + 50, 480, GRAY)
img.save(os.path.join(OUT, "facebook-post-back.jpg"), quality=95)

# ============================================================
# LINKEDIN (1200x627)
# ============================================================
print("→ LinkedIn...")

# FRONT
img = Image.new("RGB", (1200, 627), CREAM)
photo_w = 700

hero_li = front_hero.resize((photo_w, int(photo_w * front_hero.height / front_hero.width)), Image.LANCZOS)
if hero_li.height >= 627:
    y_off = (hero_li.height - 627) // 2
    hero_li = hero_li.crop((0, y_off, photo_w, y_off + 627))
else:
    bg = Image.new("RGB", (photo_w, 627), DARK)
    bg.paste(hero_li, (0, (627 - hero_li.height)//2))
    hero_li = bg
img.paste(hero_li, (0, 0))

# Soft edge to cream
for i in range(40):
    draw = ImageDraw.Draw(img)
    draw.line([(photo_w - 40 + i, 0), (photo_w - 40 + i, 627)], fill=CREAM)

draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_dark, 120)
paste_logo(img, logo, photo_w + 40, 40)

lt(draw, "WEST AVALON SHOWROOM", fb_xs, photo_w + 40, 140, GOLD)
lt(draw, "Open House", h_sm, photo_w + 40, 170, DARK)
draw.rectangle([photo_w + 40, 235, photo_w + 220, 238], fill=GOLD)
lt(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", fb_sm, photo_w + 40, 265, DARK)
lt(draw, "3585 MT Hwy 40 West, Suite C", fb_sm, photo_w + 40, 305, GRAY)
lt(draw, "Columbia Falls, MT 59912", fb_sm, photo_w + 40, 330, GRAY)
lt(draw, "Private Invitation Only", fb_xs, photo_w + 40, 560, GRAY_LIGHT)
img.save(os.path.join(OUT, "linkedin-post-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (1200, 627), CREAM)
land_li = back_landscape.resize((photo_w, int(photo_w * back_landscape.height / back_landscape.width)), Image.LANCZOS)
if land_li.height >= 627:
    y_off = (land_li.height - 627) // 2
    land_li = land_li.crop((0, y_off, photo_w, y_off + 627))
else:
    bg = Image.new("RGB", (photo_w, 627), DARK)
    bg.paste(land_li, (0, (627 - land_li.height)//2))
    land_li = bg
img.paste(land_li, (0, 0))

for i in range(40):
    draw = ImageDraw.Draw(img)
    draw.line([(photo_w - 40 + i, 0), (photo_w - 40 + i, 627)], fill=CREAM)

draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_dark, 120)
paste_logo(img, logo, photo_w + 40, 40)

lt(draw, "OPEN HOUSE", fb_xs, photo_w + 40, 140, GOLD)
lt(draw, "June 26  ·  4PM – 9PM", fb_reg, photo_w + 40, 170, DARK)
draw.rectangle([photo_w + 40, 215, photo_w + 220, 218], fill=GOLD)
lt(draw, "Stone Displays & Project Inspiration", fb_sm, photo_w + 40, 245, GRAY)
lt(draw, "Cocktails + Food Trucks", fb_sm, photo_w + 40, 275, GRAY)
lt(draw, "westavalonstone.com", fb_xs, photo_w + 40, 560, GRAY_LIGHT)
img.save(os.path.join(OUT, "linkedin-post-back.jpg"), quality=95)

# ============================================================
# X / TWITTER (1600x900)
# ============================================================
print("→ X/Twitter...")

# FRONT: Full-bleed hero with bottom gradient
img = front_hero.resize((1600, int(1600 * front_hero.height / front_hero.width)), Image.LANCZOS)
if img.height >= 900:
    y_off = (img.height - 900) // 2
    img = img.crop((0, y_off, 1600, y_off + 900))
else:
    bg = Image.new("RGB", (1600, 900), DARK)
    bg.paste(img, (0, (900 - img.height)//2))
    img = bg

img = gradient_bottom(img, 350, 200)
draw = ImageDraw.Draw(img)

logo = resize_logo(logo_inline_white, 160)
paste_logo(img, logo, 50, 40)

ct(draw, "OPEN HOUSE", h_xl, 560, WHITE, 1600)
draw.rectangle([720, 700, 880, 703], fill=GOLD)
ct(draw, "June 26  ·  West Avalon Showroom", fb_reg, 730, (220,220,220), 1600)
ct(draw, "4:00 PM – 9:00 PM  ·  Columbia Falls, MT", fb_sm, 770, GRAY_LIGHT, 1600)
ct(draw, "PRIVATE INVITATION", fb_xs, 860, GRAY, 1600)
img.save(os.path.join(OUT, "x-twitter-post-front.jpg"), quality=95)

# BACK
img = back_landscape.resize((1600, int(1600 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
if img.height >= 900:
    y_off = (img.height - 900) // 2
    img = img.crop((0, y_off, 1600, y_off + 900))
else:
    bg = Image.new("RGB", (1600, 900), DARK)
    bg.paste(img, (0, (900 - img.height)//2))
    img = bg

img = gradient_bottom(img, 350, 200)
draw = ImageDraw.Draw(img)

logo = resize_logo(logo_inline_white, 160)
paste_logo(img, logo, 50, 40)

ct(draw, "YOU'RE INVITED", fb_sm, 530, GOLD, 1600)
ct(draw, "OPEN HOUSE", h_md, 570, WHITE, 1600)
draw.rectangle([720, 660, 880, 663], fill=GOLD)
ct(draw, "June 26  ·  4:00 PM – 9:00 PM", fb_reg, 690, (220,220,220), 1600)
ct(draw, "3585 MT Hwy 40 West  ·  Columbia Falls, MT", fb_sm, 730, GRAY_LIGHT, 1600)
ct(draw, "westavalonstone.com", fb_xs, 860, GRAY, 1600)
img.save(os.path.join(OUT, "x-twitter-post-back.jpg"), quality=95)

# ============================================================
# SOCIAL SQUARE (1080x1080) — alternate
# ============================================================
print("→ Social Square...")

# FRONT: Split — photo top, sage bottom
img = Image.new("RGB", (1080, 1080), CREAM)
hero_sq = front_hero.resize((1080, int(1080 * front_hero.height / front_hero.width)), Image.LANCZOS)
ph = min(hero_sq.height, 540)
if hero_sq.height > 540:
    y_off = (hero_sq.height - 540) // 2
    hero_sq = hero_sq.crop((0, y_off, 1080, y_off + 540))
img.paste(hero_sq, (0, 0))

img.paste(SAGE, (0, 540, 1080, 1080))
draw = ImageDraw.Draw(img)

ct(draw, "OPEN HOUSE", h_md, 600, DARK, 1080)
draw.rectangle([440, 690, 640, 693], fill=GOLD)
ct(draw, "WEST AVALON SHOWROOM", fb_md, 730, DARK, 1080)
ct(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", fb_reg, 790, DARK, 1080)
ct(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", fb_sm, 840, (80,80,80), 1080)
ct(draw, "PRIVATE INVITATION", fb_xs, 1020, (100,100,100), 1080)
img.save(os.path.join(OUT, "social-square-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (1080, 1080), DARK)
land_sq = back_landscape.resize((1080, int(1080 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
ph = min(land_sq.height, 540)
if land_sq.height > 540:
    y_off = (land_sq.height - 540) // 2
    land_sq = land_sq.crop((0, y_off, 1080, y_off + 540))
img.paste(land_sq, (0, 0))

draw = ImageDraw.Draw(img)
ct(draw, "OPEN HOUSE", h_md, 600, WHITE, 1080)
draw.rectangle([440, 690, 640, 693], fill=GOLD)
ct(draw, "June 26  ·  4:00 PM – 9:00 PM", fb_reg, 730, WHITE, 1080)
ct(draw, "3585 MT Hwy 40 West, Suite C", fb_sm, 790, GRAY_LIGHT, 1080)
ct(draw, "Columbia Falls, MT 59912", fb_sm, 820, GRAY_LIGHT, 1080)
ct(draw, "COCKTAILS + FOOD TRUCKS", fb_sm, 900, GOLD, 1080)
ct(draw, "PRIVATE INVITATION — BY INVITATION ONLY", fb_xs, 1020, GRAY, 1080)
img.save(os.path.join(OUT, "social-square-back.jpg"), quality=95)

# ============================================================
# EMAIL HEADER (600x200)
# ============================================================
print("→ Email header...")

# FRONT
img = Image.new("RGB", (600, 200), SAGE)
draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_dark, 110)
paste_logo(img, logo, 25, 20)
lt(draw, "WEST AVALON SHOWROOM", fb_sm, 25, 105, GOLD)
lt(draw, "Open House", h_sm, 25, 130, DARK)
lt(draw, "June 26, 2026", fb_reg, 25, 170, DARK)
rt(draw, "PRIVATE INVITATION", fb_xs, 380, 170, GRAY, 200)
img.save(os.path.join(OUT, "email-header-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (600, 200), DARK)
draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_white, 110)
paste_logo(img, logo, 25, 20)
lt(draw, "WEST AVALON", fb_sm, 25, 105, GOLD)
lt(draw, "Open House", h_sm, 25, 130, WHITE)
lt(draw, "June 26 · 4PM – 9PM", fb_reg, 25, 170, GRAY_LIGHT)
rt(draw, "westavalonstone.com", fb_xs, 400, 170, GRAY, 170)
img.save(os.path.join(OUT, "email-header-back.jpg"), quality=95)

# ============================================================
# EMAIL HERO (600x300)
# ============================================================
print("→ Email hero...")

# FRONT
img = front_hero.resize((600, int(600 * front_hero.height / front_hero.width)), Image.LANCZOS)
if img.height >= 300:
    y_off = (img.height - 300) // 2
    img = img.crop((0, y_off, 600, y_off + 300))
else:
    bg = Image.new("RGB", (600, 300), DARK)
    bg.paste(img, (0, (300 - img.height)//2))
    img = bg

img = gradient_bottom(img, 140, 150)
draw = ImageDraw.Draw(img)
ct(draw, "OPEN HOUSE", h_md, 165, WHITE, 600)
draw.rectangle([240, 230, 360, 233], fill=GOLD)
ct(draw, "June 26 · 4:00 PM – 9:00 PM", fb_reg, 250, WHITE, 600)
ct(draw, "West Avalon Showroom · Columbia Falls, MT", fb_sm, 280, (200,200,200), 600)
img.save(os.path.join(OUT, "email-hero-front.jpg"), quality=95)

# BACK
img = back_landscape.resize((600, int(600 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
if img.height >= 300:
    y_off = (img.height - 300) // 2
    img = img.crop((0, y_off, 600, y_off + 300))
else:
    bg = Image.new("RGB", (600, 300), DARK)
    bg.paste(img, (0, (300 - img.height)//2))
    img = bg

img = gradient_bottom(img, 140, 150)
draw = ImageDraw.Draw(img)
ct(draw, "YOU'RE INVITED", fb_sm, 140, GOLD, 600)
ct(draw, "OPEN HOUSE", h_md, 165, WHITE, 600)
draw.rectangle([240, 230, 360, 233], fill=GOLD)
ct(draw, "June 26 · 4:00 PM – 9:00 PM", fb_reg, 250, WHITE, 600)
ct(draw, "3585 MT Hwy 40 West, Suite C", fb_sm, 280, (200,200,200), 600)
img.save(os.path.join(OUT, "email-hero-back.jpg"), quality=95)

# ============================================================
# EMAIL FULL BODY (600x800)
# ============================================================
print("→ Email full body...")

# FRONT
img = Image.new("RGB", (600, 800), CREAM)
draw = ImageDraw.Draw(img)

# Top sage bar
img.paste(SAGE, (0, 0, 600, 80))
draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_dark, 70)
paste_logo(img, logo, 20, 10)
lt(draw, "WEST AVALON SHOWROOM", fb_sm, 110, 20, DARK)
lt(draw, "Open House", fb_reg, 110, 42, DARK)

# Hero photo (300px tall)
hero_email = front_hero.resize((600, int(600 * front_hero.height / front_hero.width)), Image.LANCZOS)
if hero_email.height >= 300:
    y_off = (hero_email.height - 300) // 2
    hero_email = hero_email.crop((0, y_off, 600, y_off + 300))
else:
    bg = Image.new("RGB", (600, 300), DARK)
    bg.paste(hero_email, (0, (300 - hero_email.height)//2))
    hero_email = bg
img.paste(hero_email, (0, 80))

# Gradient on photo bottom
img = gradient_bottom(img, 100, 120)
draw = ImageDraw.Draw(img)
ct(draw, "OPEN HOUSE", h_md, 310, WHITE, 600)

# Content
img.paste(CREAM, (0, 380, 600, 800))
draw = ImageDraw.Draw(img)

ct(draw, "YOU'RE INVITED", fb_sm, 420, GOLD, 600)
ct(draw, "West Avalon Showroom", h_sm, 450, DARK, 600)
draw.rectangle([220, 510, 380, 513], fill=GOLD)
ct(draw, "June 26, 2026", fb_lg, 540, DARK, 600)
ct(draw, "4:00 PM – 9:00 PM", fb_md, 580, GRAY, 600)
ct(draw, "3585 MT Hwy 40 West, Suite C", fb_reg, 620, GRAY, 600)
ct(draw, "Columbia Falls, MT 59912", fb_reg, 645, GRAY, 600)
ct(draw, "Stone Displays · Project Inspiration", fb_sm, 690, GRAY, 600)
ct(draw, "Cocktails & Food Trucks", fb_sm, 715, GRAY, 600)
draw.rectangle([200, 760, 400, 763], fill=GOLD)
ct(draw, "PRIVATE INVITATION — BY INVITATION ONLY", fb_xs, 780, GRAY_LIGHT, 600)

img.save(os.path.join(OUT, "email-fullbody-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (600, 800), CREAM)
draw = ImageDraw.Draw(img)

img.paste(DARK, (0, 0, 600, 80))
draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_white, 70)
paste_logo(img, logo, 20, 10)
lt(draw, "WEST AVALON", fb_sm, 110, 20, GOLD)
lt(draw, "Open House", fb_reg, 110, 42, WHITE)

land_email = back_landscape.resize((600, int(600 * back_landscape.height / back_landscape.width)), Image.LANCZOS)
if land_email.height >= 300:
    y_off = (land_email.height - 300) // 2
    land_email = land_email.crop((0, y_off, 600, y_off + 300))
else:
    bg = Image.new("RGB", (600, 300), DARK)
    bg.paste(land_email, (0, (300 - land_email.height)//2))
    land_email = bg
img.paste(land_email, (0, 80))

img = gradient_bottom(img, 100, 120)
draw = ImageDraw.Draw(img)
ct(draw, "OPEN HOUSE", h_md, 310, WHITE, 600)

img.paste(CREAM, (0, 380, 600, 800))
draw = ImageDraw.Draw(img)

ct(draw, "COCKTAILS + FOOD TRUCKS", fb_sm, 420, GOLD, 600)
ct(draw, "No live music at this event.", fb_reg, 455, GRAY, 600)
draw.rectangle([220, 500, 380, 503], fill=GOLD)
ct(draw, "June 26 · 4:00 PM – 9:00 PM", fb_md, 530, DARK, 600)
ct(draw, "3585 MT Hwy 40 West, Suite C", fb_reg, 570, GRAY, 600)
ct(draw, "Columbia Falls, MT 59912", fb_reg, 595, GRAY, 600)
ct(draw, "WEST AVALON STONE MASONRY DESIGN", fb_md, 640, DARK, 600)
ct(draw, "Classy stone environments and showroom inspiration.", fb_sm, 670, GRAY, 600)
ct(draw, "(406) 640-3529  ·  westavalonstone.com", fb_reg, 730, GRAY, 600)
draw.rectangle([200, 770, 400, 773], fill=GOLD)
ct(draw, "PRIVATE INVITATION — BY INVITATION ONLY", fb_xs, 785, GRAY_LIGHT, 600)

img.save(os.path.join(OUT, "email-fullbody-back.jpg"), quality=95)

# ============================================================
# EMAIL SIGNATURE (300x100)
# ============================================================
print("→ Email signature...")

# FRONT
img = Image.new("RGB", (300, 100), WHITE)
draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_dark, 55)
paste_logo(img, logo, 12, 12)
lt(draw, "West Avalon", h_sm, 75, 16, DARK)
lt(draw, "Stone Masonry Design", fb_sm, 75, 48, GRAY)
lt(draw, "westavalonstone.com", fb_xs, 75, 74, GOLD)
img.save(os.path.join(OUT, "email-signature-front.jpg"), quality=95)

# BACK
img = Image.new("RGB", (300, 100), DARK)
draw = ImageDraw.Draw(img)
logo = resize_logo(logo_inline_white, 55)
paste_logo(img, logo, 12, 12)
lt(draw, "West Avalon", h_sm, 75, 16, WHITE)
lt(draw, "Open House · June 26", fb_sm, 75, 48, GRAY_LIGHT)
lt(draw, "westavalonstone.com", fb_xs, 75, 74, GOLD)
img.save(os.path.join(OUT, "email-signature-back.jpg"), quality=95)

print("\n✅ ALL assets rebuilt with real West Avalon branding!")
print("   • Real logos from westavalonstone.com")
print("   • Real brand color: #302D29")
print("   • Real fonts: Alegreya Sans SC + Inter")
print("   • Full photo crops — no cutoff content")
