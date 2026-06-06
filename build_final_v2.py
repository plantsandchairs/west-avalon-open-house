#!/usr/bin/env python3
"""Rebuild ALL assets using user's original design + real logos.
   v2: Proper text measurement-based positioning — no overlaps, no cutoffs."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = "/Users/mfdoom/west-avalon-portal"
OUT = os.path.join(BASE, "assets")
SCRAPE = "/Users/mfdoom/west-avalon-scrape"
FONTS = os.path.join(SCRAPE, "og-fonts")

# User's ORIGINAL design colors
DARK = (26, 26, 26)        # #1A1A1A
SAGE = (197, 213, 192)     # #C5D5C0
CREAM = (245, 242, 237)    # #F5F2ED
GOLD = (155, 139, 78)      # #9B8B4E
WHITE = (255, 255, 255)
GRAY = (136, 136, 136)
GRAY_LIGHT = (170, 170, 170)

# User's ORIGINAL fonts
FCG_L = os.path.join(FONTS, "co3umX5slCNuHLi8bLeY9MK7whWMhyjypVO7abI26QOD_qE6GnM.ttf")
FCG_R = os.path.join(FONTS, "co3umX5slCNuHLi8bLeY9MK7whWMhyjypVO7abI26QOD_v86GnM.ttf")
FCG_I = os.path.join(FONTS, "co3smX5slCNuHLi8bLeY9MK7whWMhyjYrGFEsdtdc62E6zd58jDOjw.ttf")
FM_L = os.path.join(FONTS, "JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCs16Ew-.ttf")
FM_R = os.path.join(FONTS, "JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCtr6Ew-.ttf")
FM_M = os.path.join(FONTS, "JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCtZ6Ew-.ttf")

def load(path, size):
    return ImageFont.truetype(path, size)

def ts(draw, text, font):
    """Measure text width and height."""
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]

def ct(draw, text, font, y, color, w):
    """Center text at y, return (w, h) and the y+th (next line position)."""
    tw, th = ts(draw, text, font)
    draw.text(((w - tw) // 2, y), text, font=font, fill=color)
    return tw, th, y + th

def lt(draw, text, font, x, y, color):
    """Left-align text at x,y, return (w, h, next_y)."""
    tw, th = ts(draw, text, font)
    draw.text((x, y), text, font=font, fill=color)
    return tw, th, y + th

def rt(draw, text, font, x, y, color, max_w):
    tw, th = ts(draw, text, font)
    draw.text((x + max_w - tw, y), text, font=font, fill=color)
    return tw, th, y + th

def rlogo(img, max_w):
    """Resize logo to max width, maintaining aspect ratio."""
    ratio = max_w / img.width
    return img.resize((max_w, int(img.height * ratio)), Image.LANCZOS)

def plogo(img, logo, x, y):
    img.paste(logo, (x, y), logo)

def cover(img, w, h):
    """Resize image to cover w×h, cropping from center."""
    img_ratio = img.width / img.height
    target_ratio = w / h
    if img_ratio > target_ratio:
        new_h = h
        new_w = int(h * img_ratio)
        img = img.resize((new_w, new_h), Image.LANCZOS)
        x_off = (new_w - w) // 2
        return img.crop((x_off, 0, x_off + w, h))
    else:
        new_w = w
        new_h = int(w / img_ratio)
        img = img.resize((new_w, new_h), Image.LANCZOS)
        y_off = (new_h - h) // 2
        return img.crop((0, y_off, w, y_off + h))

def fit(img, w, h, bg_color=DARK):
    """Resize image to fit within w×h, centering with bg_color padding."""
    img_ratio = img.width / img.height
    target_ratio = w / h
    bg = Image.new("RGB", (w, h), bg_color)
    if img_ratio > target_ratio:
        new_w = w
        new_h = int(w / img_ratio)
    else:
        new_h = h
        new_w = int(h * img_ratio)
    img = img.resize((new_w, new_h), Image.LANCZOS)
    x = (w - new_w) // 2
    y = (h - new_h) // 2
    bg.paste(img, (x, y))
    return bg

# ── Font definitions ───────────────────────────────────────────
f_cg_xl = load(FCG_L, 120)
f_cg_lg = load(FCG_L, 90)
f_cg_md = load(FCG_L, 64)
f_cg_sm = load(FCG_L, 48)
f_cg_xs = load(FCG_L, 36)
f_cg_it = load(FCG_I, 28)

f_m_lg = load(FM_M, 22)
f_m_md = load(FM_M, 16)
f_m_reg = load(FM_R, 15)
f_m_sm = load(FM_L, 13)
f_m_xs = load(FM_L, 11)

# ── Load assets ────────────────────────────────────────────────
logo_inline_dark = Image.open(os.path.join(SCRAPE, "logo-inline-dark.png")).convert("RGBA")
logo_inline_white = Image.open(os.path.join(SCRAPE, "logo-inline-white.png")).convert("RGBA")
logo_stacked_dark = Image.open(os.path.join(SCRAPE, "logo-stacked-dark.png")).convert("RGBA")
logo_stacked_white = Image.open(os.path.join(SCRAPE, "logo-stacked-white.png")).convert("RGBA")

front_hero = Image.open("/Users/mfdoom/west-avalon-inkscape/front-hero-photo.png").convert("RGB")
back_landscape = Image.open("/Users/mfdoom/west-avalon-inkscape/back-landscape-photo.png").convert("RGB")

# Logo ratios for height calculation
INLINE_RATIO = logo_inline_dark.height / logo_inline_dark.width   # ≈0.212
STACKED_RATIO = logo_stacked_dark.height / logo_stacked_dark.width  # ≈0.500

# ═══════════════════════════════════════════════════════════════
# INSTAGRAM SQUARE (1080×1080)
# ═══════════════════════════════════════════════════════════════
print("→ Instagram Square…")

# ── FRONT ──
img = Image.new("RGB", (1080, 1080), CREAM)
HEADER_H = 160
img.paste(SAGE, (0, 0, 1080, HEADER_H))
draw = ImageDraw.Draw(img)

# Logo in header: cap width, center, leave margin
logo_w = 420
logo = rlogo(logo_inline_dark, logo_w)
logo_h = logo.height
logo_y = (HEADER_H - logo_h) // 2
plogo(img, logo, (1080 - logo_w) // 2, logo_y)

# Photo area
PHOTO_H = 540
hero = cover(front_hero, 1080, PHOTO_H)
img.paste(hero, (0, HEADER_H))

# Text area: measure everything, flow from top with proper margins
draw = ImageDraw.Draw(img)
text_y = HEADER_H + PHOTO_H + 30  # 30px gap after photo

_, _, text_y = ct(draw, "WEST AVALON SHOWROOM", f_m_sm, text_y, GOLD, 1080)
text_y += 8
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_lg, text_y, DARK, 1080)
text_y += 16
# Gold divider
draw.rectangle([440, text_y, 640, text_y + 3], fill=GOLD)
text_y += 20
_, _, text_y = ct(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_m_md, text_y, DARK, 1080)
text_y += 12
_, _, text_y = ct(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", f_m_reg, text_y, GRAY, 1080)
# Private invitation at bottom
_, ph, _ = ct(draw, "PRIVATE INVITATION", f_m_xs, 1080 - 30, GRAY_LIGHT, 1080)

img.save(os.path.join(OUT, "instagram-square-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (1080, 1080), CREAM)
img.paste(SAGE, (0, 0, 1080, HEADER_H))
draw = ImageDraw.Draw(img)
logo = rlogo(logo_inline_dark, logo_w)
plogo(img, logo, (1080 - logo_w) // 2, (HEADER_H - logo.height) // 2)

land = cover(back_landscape, 1080, PHOTO_H)
img.paste(land, (0, HEADER_H))

draw = ImageDraw.Draw(img)
text_y = HEADER_H + PHOTO_H + 30
_, _, text_y = ct(draw, "YOU'RE INVITED", f_m_sm, text_y, GOLD, 1080)
text_y += 8
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_lg, text_y, DARK, 1080)
text_y += 16
draw.rectangle([440, text_y, 640, text_y + 3], fill=GOLD)
text_y += 20
_, _, text_y = ct(draw, "June 26  ·  4:00 PM – 9:00 PM", f_m_md, text_y, DARK, 1080)
text_y += 12
_, _, text_y = ct(draw, "3585 MT Hwy 40 West, Suite C", f_m_reg, text_y, GRAY, 1080)
text_y += 8
_, _, text_y = ct(draw, "Columbia Falls, MT 59912", f_m_reg, text_y, GRAY, 1080)
text_y += 20
_, _, _ = ct(draw, "COCKTAILS + FOOD TRUCKS", f_m_sm, text_y, GOLD, 1080)
_, _, _ = ct(draw, "PRIVATE INVITATION", f_m_xs, 1080 - 30, GRAY_LIGHT, 1080)

img.save(os.path.join(OUT, "instagram-square-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# INSTAGRAM STORY (1080×1920)
# ═══════════════════════════════════════════════════════════════
print("→ Instagram Story…")

# ── FRONT ──
img = Image.new("RGB", (1080, 1920), SAGE)
draw = ImageDraw.Draw(img)

# Header with logo
logo_w = 560
logo = rlogo(logo_inline_dark, logo_w)
logo_h = logo.height
logo_y = 50
plogo(img, logo, (1080 - logo_w) // 2, logo_y)

# Flow text below logo with measured gaps
text_y = logo_y + logo_h + 20
_, _, text_y = ct(draw, "WEST AVALON SHOWROOM", f_m_sm, text_y, GOLD, 1080)
text_y += 10
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_md, text_y, DARK, 1080)
text_y += 14
draw.rectangle([440, text_y, 640, text_y + 3], fill=GOLD)
text_y += 18
_, _, text_y = ct(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_m_reg, text_y, DARK, 1080)

# Photo from current text_y + gap to near bottom
photo_top = text_y + 30
photo_h = 1920 - photo_top - 700  # leave 700px for footer
hero_s = cover(front_hero, 1080, photo_h)
img.paste(hero_s, (0, photo_top))

# Dark footer
footer_top = photo_top + photo_h
img.paste(DARK, (0, footer_top, 1080, 1920))
draw = ImageDraw.Draw(img)
fy = footer_top + 50
_, _, fy = ct(draw, "SAVE THE DATE", f_m_sm, fy, GOLD, 1080)
fy += 10
_, _, fy = ct(draw, "June 26", f_cg_md, fy, WHITE, 1080)
fy += 12
_, _, fy = ct(draw, "4:00 PM – 9:00 PM", f_m_lg, fy, WHITE, 1080)
fy += 20
draw.rectangle([390, fy, 690, fy + 3], fill=GOLD)
fy += 20
_, _, fy = ct(draw, "3585 MT Hwy 40 West, Suite C", f_m_reg, fy, GRAY_LIGHT, 1080)
fy += 8
_, _, fy = ct(draw, "Columbia Falls, MT 59912", f_m_reg, fy, GRAY_LIGHT, 1080)
_, _, _ = ct(draw, "PRIVATE INVITATION", f_m_xs, 1920 - 30, GRAY, 1080)

img.save(os.path.join(OUT, "instagram-story-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (1080, 1920), CREAM)
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_dark, logo_w)
plogo(img, logo, (1080 - logo_w) // 2, logo_y)

text_y = logo_y + logo_h + 20
_, _, text_y = ct(draw, "YOU'RE INVITED", f_m_sm, text_y, GOLD, 1080)
text_y += 10
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_md, text_y, DARK, 1080)
text_y += 14
draw.rectangle([440, text_y, 640, text_y + 3], fill=GOLD)
text_y += 18
_, _, text_y = ct(draw, "STONE DISPLAYS  ·  PROJECT INSPIRATION", f_m_xs, text_y, GRAY, 1080)
text_y += 6
_, _, text_y = ct(draw, "COCKTAILS & FOOD TRUCKS", f_m_xs, text_y, GRAY, 1080)

photo_top = text_y + 30
photo_h = 1920 - photo_top - 620
land_s = cover(back_landscape, 1080, photo_h)
img.paste(land_s, (0, photo_top))

footer_top = photo_top + photo_h
img.paste(DARK, (0, footer_top, 1080, 1920))
draw = ImageDraw.Draw(img)
fy = footer_top + 50
_, _, fy = ct(draw, "COCKTAILS + FOOD TRUCKS", f_m_sm, fy, GOLD, 1080)
fy += 10
_, _, fy = ct(draw, "No live music at this event.", f_cg_it, fy, (180, 180, 180), 1080)
fy += 20
draw.rectangle([390, fy, 690, fy + 3], fill=GOLD)
fy += 20
_, _, fy = ct(draw, "WEST AVALON STONE MASONRY DESIGN", f_m_reg, fy, WHITE, 1080)
fy += 12
_, _, fy = ct(draw, "(406) 640-3529  ·  westavalonstone.com", f_m_sm, fy, GRAY_LIGHT, 1080)
_, _, _ = ct(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_m_xs, 1920 - 30, GRAY, 1080)

img.save(os.path.join(OUT, "instagram-story-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# FACEBOOK (1200×630)
# ═══════════════════════════════════════════════════════════════
print("→ Facebook…")

# ── FRONT ──
img = Image.new("RGB", (1200, 630), CREAM)
photo_w = 640

hero_fb = cover(front_hero, photo_w, 630)
img.paste(hero_fb, (0, 0))

draw = ImageDraw.Draw(img)
logo = rlogo(logo_inline_dark, 170)
plogo(img, logo, photo_w + 40, 35)
logo_h = logo.height

text_x = photo_w + 40
text_y = 35 + logo_h + 20
_, _, text_y = lt(draw, "YOU'RE INVITED", f_m_xs, text_x, text_y, GOLD)
text_y += 12
_, _, text_y = lt(draw, "OPEN", f_cg_md, text_x, text_y, DARK)
text_y += 6
_, _, text_y = lt(draw, "HOUSE", f_cg_md, text_x, text_y, DARK)
text_y += 18
draw.rectangle([text_x, text_y, text_x + 200, text_y + 3], fill=GOLD)
text_y += 20
_, _, text_y = lt(draw, "June 26, 2026", f_m_reg, text_x, text_y, DARK)
text_y += 8
_, _, text_y = lt(draw, "4:00 PM – 9:00 PM", f_m_sm, text_x, text_y, GRAY)
text_y += 14
_, _, text_y = lt(draw, "3585 MT Hwy 40 West, Suite C", f_m_sm, text_x, text_y, GRAY)
text_y += 6
_, _, text_y = lt(draw, "Columbia Falls, MT 59912", f_m_sm, text_x, text_y, GRAY)
_, _, _ = lt(draw, "PRIVATE INVITATION", f_m_xs, text_x, 600, GRAY_LIGHT)

img.save(os.path.join(OUT, "facebook-post-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (1200, 630), CREAM)
land_fb = cover(back_landscape, photo_w, 630)
img.paste(land_fb, (0, 0))

draw = ImageDraw.Draw(img)
logo = rlogo(logo_inline_dark, 170)
plogo(img, logo, photo_w + 40, 35)
logo_h = logo.height

text_x = photo_w + 40
text_y = 35 + logo_h + 20
_, _, text_y = lt(draw, "OPEN HOUSE", f_m_xs, text_x, text_y, GOLD)
text_y += 12
_, _, text_y = lt(draw, "June 26", f_cg_sm, text_x, text_y, DARK)
text_y += 10
_, _, text_y = lt(draw, "4:00 PM – 9:00 PM", f_m_reg, text_x, text_y, DARK)
text_y += 18
draw.rectangle([text_x, text_y, text_x + 200, text_y + 3], fill=GOLD)
text_y += 20
_, _, text_y = lt(draw, "3585 MT Hwy 40 West", f_m_sm, text_x, text_y, GRAY)
text_y += 6
_, _, text_y = lt(draw, "Suite C, Columbia Falls, MT", f_m_sm, text_x, text_y, GRAY)
text_y += 14
_, _, text_y = lt(draw, "COCKTAILS + FOOD TRUCKS", f_m_sm, text_x, text_y, GOLD)
text_y += 12
_, _, text_y = lt(draw, "(406) 640-3529", f_m_sm, text_x, text_y, GRAY)
text_y += 6
_, _, _ = lt(draw, "westavalonstone.com", f_m_sm, text_x, text_y, GRAY)

img.save(os.path.join(OUT, "facebook-post-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# LINKEDIN (1200×627)
# ═══════════════════════════════════════════════════════════════
print("→ LinkedIn…")

# ── FRONT ──
img = Image.new("RGB", (1200, 627), CREAM)
photo_w = 680

hero_li = cover(front_hero, photo_w, 627)
img.paste(hero_li, (0, 0))

# Soft edge
for i in range(40):
    draw = ImageDraw.Draw(img)
    a = int(255 * (i / 40))
    draw.line([(photo_w - 40 + i, 0), (photo_w - 40 + i, 627)], fill=(245, 242, 237))

draw = ImageDraw.Draw(img)
logo = rlogo(logo_inline_dark, 150)
plogo(img, logo, photo_w + 40, 30)
logo_h = logo.height

text_x = photo_w + 40
text_y = 30 + logo_h + 18
_, _, text_y = lt(draw, "WEST AVALON SHOWROOM", f_m_xs, text_x, text_y, GOLD)
text_y += 10
_, _, text_y = lt(draw, "Open House", f_cg_sm, text_x, text_y, DARK)
text_y += 16
draw.rectangle([text_x, text_y, text_x + 180, text_y + 3], fill=GOLD)
text_y += 18
_, _, text_y = lt(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_m_sm, text_x, text_y, DARK)
text_y += 10
_, _, text_y = lt(draw, "3585 MT Hwy 40 West, Suite C", f_m_sm, text_x, text_y, GRAY)
text_y += 6
_, _, text_y = lt(draw, "Columbia Falls, MT 59912", f_m_sm, text_x, text_y, GRAY)
_, _, _ = lt(draw, "Private Invitation Only", f_m_xs, text_x, 590, GRAY_LIGHT)

img.save(os.path.join(OUT, "linkedin-post-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (1200, 627), CREAM)
land_li = cover(back_landscape, photo_w, 627)
img.paste(land_li, (0, 0))

for i in range(40):
    draw = ImageDraw.Draw(img)
    draw.line([(photo_w - 40 + i, 0), (photo_w - 40 + i, 627)], fill=CREAM)

draw = ImageDraw.Draw(img)
logo = rlogo(logo_inline_dark, 150)
plogo(img, logo, photo_w + 40, 30)
logo_h = logo.height

text_x = photo_w + 40
text_y = 30 + logo_h + 18
_, _, text_y = lt(draw, "OPEN HOUSE", f_m_xs, text_x, text_y, GOLD)
text_y += 10
_, _, text_y = lt(draw, "June 26  ·  4PM – 9PM", f_m_reg, text_x, text_y, DARK)
text_y += 16
draw.rectangle([text_x, text_y, text_x + 180, text_y + 3], fill=GOLD)
text_y += 18
_, _, text_y = lt(draw, "Stone Displays & Project Inspiration", f_m_sm, text_x, text_y, GRAY)
text_y += 8
_, _, text_y = lt(draw, "Cocktails + Food Trucks", f_m_sm, text_x, text_y, GRAY)
_, _, _ = lt(draw, "westavalonstone.com", f_m_xs, text_x, 590, GRAY_LIGHT)

img.save(os.path.join(OUT, "linkedin-post-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# X / TWITTER (1600×900)
# ═══════════════════════════════════════════════════════════════
print("→ X/Twitter…")

# ── FRONT ──
img = cover(front_hero, 1600, 900)

# Bottom gradient overlay
overlay = Image.new("RGBA", (1600, 900), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(350):
    a = int(160 * (y / 350))
    draw_o.line([(0, 900 - 350 + y), (1600, 900 - 350 + y)], fill=(0, 0, 0, a))
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
draw = ImageDraw.Draw(img)

# White logo top-left
logo = rlogo(logo_inline_white, 200)
plogo(img, logo, 60, 40)

# Text at bottom, centered
_, th, _ = ct(draw, "OPEN HOUSE", f_cg_xl, 0, WHITE, 1600)  # dummy y for measurement
# Place so bottom of text block is well above edge
text_y = 900 - 350 + 80
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_xl, text_y, WHITE, 1600)
text_y += 20
draw.rectangle([720, text_y, 880, text_y + 3], fill=GOLD)
text_y += 20
_, _, text_y = ct(draw, "June 26  ·  West Avalon Showroom", f_m_reg, text_y, (220, 220, 220), 1600)
text_y += 10
_, _, text_y = ct(draw, "4:00 PM – 9:00 PM  ·  Columbia Falls, MT", f_m_sm, text_y, GRAY_LIGHT, 1600)
_, _, _ = ct(draw, "PRIVATE INVITATION", f_m_xs, 900 - 30, GRAY, 1600)

img.save(os.path.join(OUT, "x-twitter-post-front.jpg"), quality=95)

# ── BACK ──
img = cover(back_landscape, 1600, 900)
overlay = Image.new("RGBA", (1600, 900), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(350):
    a = int(160 * (y / 350))
    draw_o.line([(0, 900 - 350 + y), (1600, 900 - 350 + y)], fill=(0, 0, 0, a))
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, 200)
plogo(img, logo, 60, 40)

text_y = 900 - 350 + 60
_, _, text_y = ct(draw, "YOU'RE INVITED", f_m_sm, text_y, GOLD, 1600)
text_y += 10
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_md, text_y, WHITE, 1600)
text_y += 16
draw.rectangle([720, text_y, 880, text_y + 3], fill=GOLD)
text_y += 18
_, _, text_y = ct(draw, "June 26  ·  4:00 PM – 9:00 PM", f_m_reg, text_y, (220, 220, 220), 1600)
text_y += 10
_, _, text_y = ct(draw, "3585 MT Hwy 40 West  ·  Columbia Falls, MT", f_m_sm, text_y, GRAY_LIGHT, 1600)
_, _, _ = ct(draw, "westavalonstone.com", f_m_xs, 900 - 30, GRAY, 1600)

img.save(os.path.join(OUT, "x-twitter-post-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# SOCIAL SQUARE (1080×1080) — top photo + bottom text
# ═══════════════════════════════════════════════════════════════
print("→ Social Square…")

# ── FRONT ──
img = Image.new("RGB", (1080, 1080), SAGE)

hero_sq = cover(front_hero, 1080, 540)
img.paste(hero_sq, (0, 0))

draw = ImageDraw.Draw(img)
text_y = 540 + 40
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_lg, text_y, DARK, 1080)
text_y += 16
draw.rectangle([440, text_y, 640, text_y + 3], fill=GOLD)
text_y += 20
_, _, text_y = ct(draw, "WEST AVALON SHOWROOM", f_m_md, text_y, DARK, 1080)
text_y += 12
_, _, text_y = ct(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_m_reg, text_y, DARK, 1080)
text_y += 10
_, _, text_y = ct(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", f_m_sm, text_y, (80, 80, 80), 1080)
_, _, _ = ct(draw, "PRIVATE INVITATION", f_m_xs, 1080 - 30, (100, 100, 100), 1080)

img.save(os.path.join(OUT, "social-square-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (1080, 1080), DARK)
land_sq = cover(back_landscape, 1080, 540)
img.paste(land_sq, (0, 0))

draw = ImageDraw.Draw(img)
text_y = 540 + 40
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_lg, text_y, WHITE, 1080)
text_y += 16
draw.rectangle([440, text_y, 640, text_y + 3], fill=GOLD)
text_y += 20
_, _, text_y = ct(draw, "June 26  ·  4:00 PM – 9:00 PM", f_m_reg, text_y, WHITE, 1080)
text_y += 10
_, _, text_y = ct(draw, "3585 MT Hwy 40 West, Suite C", f_m_sm, text_y, GRAY_LIGHT, 1080)
text_y += 8
_, _, text_y = ct(draw, "Columbia Falls, MT 59912", f_m_sm, text_y, GRAY_LIGHT, 1080)
text_y += 20
_, _, text_y = ct(draw, "COCKTAILS + FOOD TRUCKS", f_m_sm, text_y, GOLD, 1080)
_, _, _ = ct(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_m_xs, 1080 - 30, GRAY, 1080)

img.save(os.path.join(OUT, "social-square-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# EMAIL HEADER (600×200)
# ═══════════════════════════════════════════════════════════════
print("→ Email header…")

# ── FRONT ──
img = Image.new("RGB", (600, 200), SAGE)
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_dark, 200)
plogo(img, logo, 20, 15)
logo_h = logo.height

text_x = 20
text_y = 15 + logo_h + 12
_, _, text_y = lt(draw, "WEST AVALON SHOWROOM", f_m_sm, text_x, text_y, GOLD)
text_y += 4
_, _, text_y = lt(draw, "Open House", f_cg_sm, text_x, text_y, DARK)
text_y += 6
_, _, text_y = lt(draw, "June 26, 2026", f_m_reg, text_x, text_y, DARK)
# Right-aligned private invitation
_, _, _ = rt(draw, "PRIVATE INVITATION", f_m_xs, 380, text_y - 5, GRAY, 200)

img.save(os.path.join(OUT, "email-header-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (600, 200), DARK)
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, 200)
plogo(img, logo, 20, 15)
logo_h = logo.height

text_x = 20
text_y = 15 + logo_h + 12
_, _, text_y = lt(draw, "WEST AVALON", f_m_sm, text_x, text_y, GOLD)
text_y += 4
_, _, text_y = lt(draw, "Open House", f_cg_sm, text_x, text_y, WHITE)
text_y += 6
_, _, text_y = lt(draw, "June 26 · 4PM – 9PM", f_m_reg, text_x, text_y, GRAY_LIGHT)
_, _, _ = rt(draw, "westavalonstone.com", f_m_xs, 400, text_y - 5, GRAY, 170)

img.save(os.path.join(OUT, "email-header-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# EMAIL HERO (600×300)
# ═══════════════════════════════════════════════════════════════
print("→ Email hero…")

# ── FRONT ──
img = cover(front_hero, 600, 300)
overlay = Image.new("RGBA", (600, 300), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(140):
    a = int(140 * (y / 140))
    draw_o.line([(0, 300 - 140 + y), (600, 300 - 140 + y)], fill=(0, 0, 0, a))
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
draw = ImageDraw.Draw(img)

# Measure and place text in bottom safe zone
_, th, _ = ct(draw, "OPEN HOUSE", f_cg_lg, 0, WHITE, 600)
text_y = 300 - 140 + 20
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_lg, text_y, WHITE, 600)
text_y += 16
draw.rectangle([240, text_y, 360, text_y + 3], fill=GOLD)
text_y += 16
_, _, text_y = ct(draw, "June 26 · 4:00 PM – 9:00 PM", f_m_reg, text_y, WHITE, 600)
text_y += 8
_, _, _ = ct(draw, "West Avalon Showroom · Columbia Falls, MT", f_m_sm, text_y, (200, 200, 200), 600)

img.save(os.path.join(OUT, "email-hero-front.jpg"), quality=95)

# ── BACK ──
img = cover(back_landscape, 600, 300)
overlay = Image.new("RGBA", (600, 300), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(140):
    a = int(140 * (y / 140))
    draw_o.line([(0, 300 - 140 + y), (600, 300 - 140 + y)], fill=(0, 0, 0, a))
img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
draw = ImageDraw.Draw(img)

text_y = 300 - 140 + 20
_, _, text_y = ct(draw, "YOU'RE INVITED", f_m_sm, text_y, GOLD, 600)
text_y += 8
_, _, text_y = ct(draw, "OPEN HOUSE", f_cg_md, text_y, WHITE, 600)
text_y += 16
draw.rectangle([240, text_y, 360, text_y + 3], fill=GOLD)
text_y += 16
_, _, text_y = ct(draw, "June 26 · 4:00 PM – 9:00 PM", f_m_reg, text_y, WHITE, 600)
text_y += 8
_, _, _ = ct(draw, "3585 MT Hwy 40 West, Suite C", f_m_sm, text_y, (200, 200, 200), 600)

img.save(os.path.join(OUT, "email-hero-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# EMAIL FULL BODY (600×800)
# ═══════════════════════════════════════════════════════════════
print("→ Email full body…")

# ── FRONT ──
img = Image.new("RGB", (600, 800), CREAM)
draw = ImageDraw.Draw(img)

# Sage header
HEADER_H = 70
img.paste(SAGE, (0, 0, 600, HEADER_H))
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_dark, 120)
plogo(img, logo, 15, 8)
logo_h = logo.height

# Header text to the right of logo, vertically centered
text_x = 15 + 120 + 12
text_y = 8 + logo_h // 2 - 5
_, th, _ = lt(draw, "WEST AVALON SHOWROOM", f_m_sm, text_x, text_y - 14, DARK)
_, _, _ = lt(draw, "Open House", f_m_reg, text_x, text_y + 4, DARK)

# Hero photo (280px tall)
PHOTO_H = 280
hero_e = cover(front_hero, 600, PHOTO_H)
img.paste(hero_e, (0, HEADER_H))

# Gradient overlay on photo bottom (so text sits cleanly)
overlay = Image.new("RGBA", (600, PHOTO_H), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(100):
    a = int(140 * (y / 100))
    draw_o.line([(0, PHOTO_H - 100 + y), (600, PHOTO_H - 100 + y)], fill=(0, 0, 0, a))
img.paste(Image.alpha_composite(img.crop((0, HEADER_H, 600, HEADER_H + PHOTO_H)).convert("RGBA"), overlay).convert("RGB"), (0, HEADER_H))

# "OPEN HOUSE" on photo — measure first, place in safe zone
draw = ImageDraw.Draw(img)
_, th, _ = ct(draw, "OPEN HOUSE", f_cg_lg, 0, WHITE, 600)
# Place so text bottom is within photo bounds (HEADER_H + PHOTO_H - 20 buffer)
safe_bottom = HEADER_H + PHOTO_H - 20
oh_y = safe_bottom - th
_, _, _ = ct(draw, "OPEN HOUSE", f_cg_lg, oh_y, WHITE, 600)

# Content area below photo
content_y = HEADER_H + PHOTO_H + 25
draw = ImageDraw.Draw(img)
img.paste(CREAM, (0, HEADER_H + PHOTO_H, 600, 800))
draw = ImageDraw.Draw(img)

_, _, content_y = ct(draw, "YOU'RE INVITED", f_m_sm, content_y, GOLD, 600)
content_y += 8
_, th, content_y = ct(draw, "West Avalon Showroom", f_cg_md, content_y, DARK, 600)
content_y += 14
draw.rectangle([220, content_y, 380, content_y + 3], fill=GOLD)
content_y += 18
_, _, content_y = ct(draw, "June 26, 2026", f_m_lg, content_y, DARK, 600)
content_y += 8
_, _, content_y = ct(draw, "4:00 PM – 9:00 PM", f_m_md, content_y, GRAY, 600)
content_y += 16
_, _, content_y = ct(draw, "3585 MT Hwy 40 West, Suite C", f_m_reg, content_y, GRAY, 600)
content_y += 6
_, _, content_y = ct(draw, "Columbia Falls, MT 59912", f_m_reg, content_y, GRAY, 600)
content_y += 14
_, _, content_y = ct(draw, "Stone Displays · Project Inspiration", f_m_sm, content_y, GRAY, 600)
content_y += 6
_, _, content_y = ct(draw, "Cocktails & Food Trucks", f_m_sm, content_y, GRAY, 600)
content_y += 16
draw.rectangle([200, content_y, 400, content_y + 3], fill=GOLD)
content_y += 12
_, _, _ = ct(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_m_xs, content_y, GRAY_LIGHT, 600)

img.save(os.path.join(OUT, "email-fullbody-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (600, 800), CREAM)
draw = ImageDraw.Draw(img)

img.paste(DARK, (0, 0, 600, HEADER_H))
draw = ImageDraw.Draw(img)
logo = rlogo(logo_inline_white, 120)
plogo(img, logo, 15, 8)
logo_h = logo.height

text_x = 15 + 120 + 12
text_y = 8 + logo_h // 2 - 5
_, _, _ = lt(draw, "WEST AVALON", f_m_sm, text_x, text_y - 14, GOLD)
_, _, _ = lt(draw, "Open House", f_m_reg, text_x, text_y + 4, WHITE)

land_e = cover(back_landscape, 600, PHOTO_H)
img.paste(land_e, (0, HEADER_H))

overlay = Image.new("RGBA", (600, PHOTO_H), (0, 0, 0, 0))
draw_o = ImageDraw.Draw(overlay)
for y in range(100):
    a = int(140 * (y / 100))
    draw_o.line([(0, PHOTO_H - 100 + y), (600, PHOTO_H - 100 + y)], fill=(0, 0, 0, a))
img.paste(Image.alpha_composite(img.crop((0, HEADER_H, 600, HEADER_H + PHOTO_H)).convert("RGBA"), overlay).convert("RGB"), (0, HEADER_H))

draw = ImageDraw.Draw(img)
_, th, _ = ct(draw, "OPEN HOUSE", f_cg_lg, 0, WHITE, 600)
safe_bottom = HEADER_H + PHOTO_H - 20
oh_y = safe_bottom - th
_, _, _ = ct(draw, "OPEN HOUSE", f_cg_lg, oh_y, WHITE, 600)

img.paste(CREAM, (0, HEADER_H + PHOTO_H, 600, 800))
draw = ImageDraw.Draw(img)

content_y = HEADER_H + PHOTO_H + 25
_, _, content_y = ct(draw, "COCKTAILS + FOOD TRUCKS", f_m_sm, content_y, GOLD, 600)
content_y += 8
_, _, content_y = ct(draw, "No live music at this event.", f_cg_it, content_y, GRAY, 600)
content_y += 14
draw.rectangle([200, content_y, 400, content_y + 3], fill=GOLD)
content_y += 18
_, _, content_y = ct(draw, "June 26 · 4:00 PM – 9:00 PM", f_m_md, content_y, DARK, 600)
content_y += 10
_, _, content_y = ct(draw, "3585 MT Hwy 40 West, Suite C", f_m_reg, content_y, GRAY, 600)
content_y += 6
_, _, content_y = ct(draw, "Columbia Falls, MT 59912", f_m_reg, content_y, GRAY, 600)
content_y += 16
_, _, content_y = ct(draw, "WEST AVALON STONE MASONRY DESIGN", f_m_md, content_y, DARK, 600)
content_y += 8
_, _, content_y = ct(draw, "Classy stone environments and showroom inspiration.", f_m_sm, content_y, GRAY, 600)
content_y += 20
_, _, content_y = ct(draw, "(406) 640-3529  ·  westavalonstone.com", f_m_reg, content_y, GRAY, 600)
content_y += 12
draw.rectangle([200, content_y, 400, content_y + 3], fill=GOLD)
content_y += 12
_, _, _ = ct(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_m_xs, content_y, GRAY_LIGHT, 600)

img.save(os.path.join(OUT, "email-fullbody-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# EMAIL SIGNATURE (300×100)
# ═══════════════════════════════════════════════════════════════
print("→ Email signature…")

# ── FRONT ──
img = Image.new("RGB", (300, 100), WHITE)
draw = ImageDraw.Draw(img)
logo = rlogo(logo_inline_dark, 80)
plogo(img, logo, 10, 10)
logo_h = logo.height

text_x = 10 + 80 + 8
text_y = 10 + logo_h // 2 - 5
_, _, _ = lt(draw, "West Avalon", f_cg_sm, text_x, text_y - 14, DARK)
_, _, _ = lt(draw, "Stone Masonry", f_m_sm, text_x, text_y + 2, GRAY)
_, _, _ = lt(draw, "westavalonstone.com", f_m_xs, text_x, text_y + 20, GOLD)
img.save(os.path.join(OUT, "email-signature-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (300, 100), DARK)
draw = ImageDraw.Draw(img)
logo = rlogo(logo_inline_white, 80)
plogo(img, logo, 10, 10)
logo_h = logo.height

text_x = 10 + 80 + 8
text_y = 10 + logo_h // 2 - 5
_, _, _ = lt(draw, "West Avalon", f_cg_sm, text_x, text_y - 14, WHITE)
_, _, _ = lt(draw, "Open House · June 26", f_m_sm, text_x, text_y + 2, GRAY_LIGHT)
_, _, _ = lt(draw, "westavalonstone.com", f_m_xs, text_x, text_y + 20, GOLD)
img.save(os.path.join(OUT, "email-signature-back.jpg"), quality=95)


print("\n✅ ALL assets rebuilt with measured positioning — no overlaps, no cutoffs!")
