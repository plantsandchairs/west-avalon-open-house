#!/usr/bin/env python3
"""
West Avalon Open House — Social & Email Asset Builder v3
Art-directed rebuild: black-header DNA, full-bleed photos, gradient scrims,
consistent logo treatment, generous negative space, no sage bands.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = "/Users/mfdoom/west-avalon-portal"
OUT = os.path.join(BASE, "assets")
SCRAPE = "/Users/mfdoom/west-avalon-scrape"
FONTS = os.path.join(SCRAPE, "og-fonts")

# ── Colors ──
DARK = (26, 26, 26)
SAGE = (197, 213, 192)
CREAM = (245, 242, 237)
GOLD = (155, 139, 78)
WHITE = (255, 255, 255)
GRAY = (136, 136, 136)
GRAY_LIGHT = (180, 180, 180)

# ── Fonts ──
FCG_L = os.path.join(FONTS, "co3umX5slCNuHLi8bLeY9MK7whWMhyjypVO7abI26QOD_qE6GnM.ttf")
FCG_R = os.path.join(FONTS, "co3umX5slCNuHLi8bLeY9MK7whWMhyjypVO7abI26QOD_v86GnM.ttf")
FCG_I = os.path.join(FONTS, "co3smX5slCNuHLi8bLeY9MK7whWMhyjYrGFEsdtdc62E6zd58jDOjw.ttf")
FM_L = os.path.join(FONTS, "JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCs16Ew-.ttf")
FM_R = os.path.join(FONTS, "JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCtr6Ew-.ttf")
FM_M = os.path.join(FONTS, "JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCtZ6Ew-.ttf")

def load(path, size):
    return ImageFont.truetype(path, size)

# ── Font scale system ──
# Using Perfect Fourth ratio (1.333) for hierarchy
f_display = load(FCG_L, 96)      # XL headlines
f_h1      = load(FCG_L, 72)      # Large headlines
f_h2      = load(FCG_L, 54)      # Medium headlines
f_h3      = load(FCG_L, 40)      # Small headlines
f_body    = load(FM_R, 18)       # Body text
f_sm      = load(FM_L, 15)       # Small text
f_xs      = load(FM_L, 12)       # Extra small
f_caption = load(FM_M, 11)       # Captions
f_label   = load(FM_M, 13)       # Labels (tracked small caps)

# ── Load assets ──
logo_inline_dark  = Image.open(os.path.join(SCRAPE, "logo-inline-dark.png")).convert("RGBA")
logo_inline_white = Image.open(os.path.join(SCRAPE, "logo-inline-white.png")).convert("RGBA")
logo_stacked_dark = Image.open(os.path.join(SCRAPE, "logo-stacked-dark.png")).convert("RGBA")
logo_stacked_white = Image.open(os.path.join(SCRAPE, "logo-stacked-white.png")).convert("RGBA")

front_hero = Image.open("/Users/mfdoom/west-avalon-inkscape/front-hero-photo.png").convert("RGB")
back_landscape = Image.open("/Users/mfdoom/west-avalon-inkscape/back-landscape-photo.png").convert("RGB")

# ── Core utilities ──

def text_size(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]

def rlogo(img, max_w):
    """Resize logo maintaining aspect ratio."""
    ratio = max_w / img.width
    return img.resize((max_w, int(img.height * ratio)), Image.LANCZOS)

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

def scrim_bottom(img, scrim_h, max_alpha=180):
    """Add a black gradient scrim from bottom. Returns new RGBA image."""
    w, h = img.size
    base = img.convert("RGBA")
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for y in range(scrim_h):
        a = int(max_alpha * (y / scrim_h))
        draw.line([(0, h - scrim_h + y), (w, h - scrim_h + y)], fill=(0, 0, 0, a))
    return Image.alpha_composite(base, overlay)

def scrim_top(img, scrim_h, max_alpha=120):
    """Add a black gradient scrim from top."""
    w, h = img.size
    base = img.convert("RGBA")
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for y in range(scrim_h):
        a = int(max_alpha * (y / scrim_h))
        draw.line([(0, y), (w, y)], fill=(0, 0, 0, a))
    return Image.alpha_composite(base, overlay)

def paste_logo(img, logo_img, x, y):
    img.paste(logo_img, (x, y), logo_img)

def draw_centered(draw, text, font, y, color, w):
    tw, th = text_size(draw, text, font)
    draw.text(((w - tw) // 2, y), text, font=font, fill=color)
    return tw, th

def draw_left(draw, text, font, x, y, color):
    tw, th = text_size(draw, text, font)
    draw.text((x, y), text, font=font, fill=color)
    return tw, th

def draw_right(draw, text, font, x, y, color, container_w):
    tw, th = text_size(draw, text, font)
    draw.text((x + container_w - tw, y), text, font=font, fill=color)
    return tw, th

# ── Design Constants ──
LOGO_PCT = 0.10          # Logo = 10% of canvas width
MARGIN_PCT = 0.08        # 8% margin from edges
GOLD_LINE_H = 3          # Gold accent line thickness

# ═══════════════════════════════════════════════════════════════
# INSTAGRAM SQUARE (1080×1080)
# Full-bleed photo + bottom scrim + logo top-left + text in scrim
# ═══════════════════════════════════════════════════════════════
print("→ Instagram Square…")

W, H = 1080, 1080
margin = int(W * MARGIN_PCT)      # 86px
logo_w = int(W * LOGO_PCT)        # 108px
scrim_h = int(H * 0.38)           # 410px scrim

# ── FRONT ──
img = cover(front_hero, W, H)
img = scrim_bottom(img, scrim_h, max_alpha=160).convert("RGB")
draw = ImageDraw.Draw(img)

# Logo top-left
logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, margin, margin)

# Text block in scrim area — bottom-aligned with margin
# Start from bottom and work up
bottom_y = H - margin

# Address (smallest, at very bottom)
_, th = text_size(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", f_xs)
bottom_y -= th
draw_centered(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", f_xs, bottom_y, WHITE, W)

bottom_y -= 10

# Date/time
_, th = text_size(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_sm)
bottom_y -= th
draw_centered(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_sm, bottom_y, WHITE, W)

bottom_y -= 18

# Gold line
draw.rectangle([(W - 180) // 2, bottom_y, (W + 180) // 2, bottom_y + GOLD_LINE_H], fill=GOLD)
bottom_y -= 22

# OPEN HOUSE headline
_, th = text_size(draw, "OPEN HOUSE", f_h1)
bottom_y -= th
draw_centered(draw, "OPEN HOUSE", f_h1, bottom_y, WHITE, W)

bottom_y -= 10

# Label
_, th = text_size(draw, "WEST AVALON SHOWROOM", f_label)
bottom_y -= th
draw_centered(draw, "WEST AVALON SHOWROOM", f_label, bottom_y, GOLD, W)

img.save(os.path.join(OUT, "instagram-square-front.jpg"), quality=95)

# ── BACK ──
img = cover(back_landscape, W, H)
img = scrim_bottom(img, scrim_h, max_alpha=160).convert("RGB")
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, margin, margin)

bottom_y = H - margin

_, th = text_size(draw, "Columbia Falls, MT 59912", f_xs)
bottom_y -= th
draw_centered(draw, "Columbia Falls, MT 59912", f_xs, bottom_y, WHITE, W)

bottom_y -= 6
_, th = text_size(draw, "3585 MT Hwy 40 West, Suite C", f_xs)
bottom_y -= th
draw_centered(draw, "3585 MT Hwy 40 West, Suite C", f_xs, bottom_y, WHITE, W)

bottom_y -= 12
_, th = text_size(draw, "June 26  ·  4:00 PM – 9:00 PM", f_sm)
bottom_y -= th
draw_centered(draw, "June 26  ·  4:00 PM – 9:00 PM", f_sm, bottom_y, WHITE, W)

bottom_y -= 18
draw.rectangle([(W - 180) // 2, bottom_y, (W + 180) // 2, bottom_y + GOLD_LINE_H], fill=GOLD)
bottom_y -= 22

_, th = text_size(draw, "OPEN HOUSE", f_h1)
bottom_y -= th
draw_centered(draw, "OPEN HOUSE", f_h1, bottom_y, WHITE, W)

bottom_y -= 10
_, th = text_size(draw, "YOU'RE INVITED", f_label)
bottom_y -= th
draw_centered(draw, "YOU'RE INVITED", f_label, bottom_y, GOLD, W)

img.save(os.path.join(OUT, "instagram-square-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# INSTAGRAM STORY (1080×1920)
# Full-bleed vertical photo + top logo + bottom scrim with details
# ═══════════════════════════════════════════════════════════════
print("→ Instagram Story…")

W, H = 1080, 1920
margin = int(W * MARGIN_PCT)       # 86px
logo_w = int(W * LOGO_PCT)         # 108px
scrim_h = int(H * 0.42)            # 806px scrim

# ── FRONT ──
img = cover(front_hero, W, H)
img = scrim_bottom(img, scrim_h, max_alpha=170).convert("RGB")
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, margin, margin)

# Text in bottom scrim
bottom_y = H - margin

# Private invitation at very bottom
_, th = text_size(draw, "PRIVATE INVITATION", f_xs)
bottom_y -= th
draw_centered(draw, "PRIVATE INVITATION", f_xs, bottom_y, GRAY_LIGHT, W)

bottom_y -= 30

# Address
_, th = text_size(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", f_sm)
bottom_y -= th
draw_centered(draw, "3585 MT Hwy 40 West, Suite C  ·  Columbia Falls, MT", f_sm, bottom_y, WHITE, W)

bottom_y -= 10
# Date/time
_, th = text_size(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_body)
bottom_y -= th
draw_centered(draw, "June 26, 2026  ·  4:00 PM – 9:00 PM", f_body, bottom_y, WHITE, W)

bottom_y -= 22
draw.rectangle([(W - 220) // 2, bottom_y, (W + 220) // 2, bottom_y + GOLD_LINE_H], fill=GOLD)
bottom_y -= 26

# OPEN HOUSE
_, th = text_size(draw, "OPEN HOUSE", f_display)
bottom_y -= th
draw_centered(draw, "OPEN HOUSE", f_display, bottom_y, WHITE, W)

bottom_y -= 12
_, th = text_size(draw, "WEST AVALON SHOWROOM", f_label)
bottom_y -= th
draw_centered(draw, "WEST AVALON SHOWROOM", f_label, bottom_y, GOLD, W)

img.save(os.path.join(OUT, "instagram-story-front.jpg"), quality=95)

# ── BACK ──
img = cover(back_landscape, W, H)
img = scrim_bottom(img, scrim_h, max_alpha=170).convert("RGB")
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, margin, margin)

bottom_y = H - margin

_, th = text_size(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_xs)
bottom_y -= th
draw_centered(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_xs, bottom_y, GRAY_LIGHT, W)

bottom_y -= 24

_, th = text_size(draw, "westavalonstone.com", f_sm)
bottom_y -= th
draw_centered(draw, "westavalonstone.com", f_sm, bottom_y, WHITE, W)

bottom_y -= 8
_, th = text_size(draw, "(406) 640-3529", f_sm)
bottom_y -= th
draw_centered(draw, "(406) 640-3529", f_sm, bottom_y, WHITE, W)

bottom_y -= 22
draw.rectangle([(W - 220) // 2, bottom_y, (W + 220) // 2, bottom_y + GOLD_LINE_H], fill=GOLD)
bottom_y -= 26

_, th = text_size(draw, "OPEN HOUSE", f_display)
bottom_y -= th
draw_centered(draw, "OPEN HOUSE", f_display, bottom_y, WHITE, W)

bottom_y -= 12
_, th = text_size(draw, "COCKTAILS + FOOD TRUCKS", f_label)
bottom_y -= th
draw_centered(draw, "COCKTAILS + FOOD TRUCKS", f_label, bottom_y, GOLD, W)

img.save(os.path.join(OUT, "instagram-story-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# FACEBOOK (1200×630)
# 60% photo + gold seam + 40% black panel with white text
# ═══════════════════════════════════════════════════════════════
print("→ Facebook…")

W, H = 1200, 630
photo_w = int(W * 0.60)            # 720px
panel_w = W - photo_w              # 480px
margin = 50
logo_w = 130
seam_w = 3

# ── FRONT ──
img = Image.new("RGB", (W, H), DARK)

# Photo left
photo = cover(front_hero, photo_w, H)
img.paste(photo, (0, 0))

# Gold seam
draw = ImageDraw.Draw(img)
draw.rectangle([photo_w, 0, photo_w + seam_w, H], fill=GOLD)

# White logo in panel
logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, photo_w + seam_w + margin, margin)

# Text in black panel
draw = ImageDraw.Draw(img)
text_x = photo_w + seam_w + margin

# Start below logo
logo_h = logo.height
text_y = margin + logo_h + 35

# Label
text_y += draw_left(draw, "YOU'RE INVITED", f_label, text_x, text_y, GOLD)[1] + 16

# OPEN HOUSE (stacked for impact)
text_y += draw_left(draw, "OPEN", f_h2, text_x, text_y, WHITE)[1] + 2
text_y += draw_left(draw, "HOUSE", f_h2, text_x, text_y, WHITE)[1] + 24

# Gold line
draw.rectangle([text_x, text_y, text_x + 160, text_y + GOLD_LINE_H], fill=GOLD)
text_y += 22

# Details
text_y += draw_left(draw, "June 26, 2026", f_body, text_x, text_y, WHITE)[1] + 8
text_y += draw_left(draw, "4:00 PM – 9:00 PM", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 18
text_y += draw_left(draw, "3585 MT Hwy 40 West", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 4
text_y += draw_left(draw, "Suite C, Columbia Falls, MT", f_sm, text_x, text_y, GRAY_LIGHT)[1]

img.save(os.path.join(OUT, "facebook-post-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (W, H), DARK)
photo = cover(back_landscape, photo_w, H)
img.paste(photo, (0, 0))

draw = ImageDraw.Draw(img)
draw.rectangle([photo_w, 0, photo_w + seam_w, H], fill=GOLD)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, photo_w + seam_w + margin, margin)

draw = ImageDraw.Draw(img)
text_x = photo_w + seam_w + margin
text_y = margin + logo_h + 35

text_y += draw_left(draw, "OPEN HOUSE", f_label, text_x, text_y, GOLD)[1] + 16

text_y += draw_left(draw, "June 26", f_h2, text_x, text_y, WHITE)[1] + 2
text_y += draw_left(draw, "4:00 PM – 9:00 PM", f_h3, text_x, text_y, WHITE)[1] + 24

draw.rectangle([text_x, text_y, text_x + 160, text_y + GOLD_LINE_H], fill=GOLD)
text_y += 22

text_y += draw_left(draw, "3585 MT Hwy 40 West", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 4
text_y += draw_left(draw, "Suite C, Columbia Falls, MT", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 18
text_y += draw_left(draw, "COCKTAILS + FOOD TRUCKS", f_label, text_x, text_y, GOLD)[1] + 12
text_y += draw_left(draw, "(406) 640-3529", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 4
text_y += draw_left(draw, "westavalonstone.com", f_sm, text_x, text_y, GRAY_LIGHT)[1]

img.save(os.path.join(OUT, "facebook-post-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# LINKEDIN (1200×627)
# Same 60/40 split as Facebook, more restrained/professional
# ═══════════════════════════════════════════════════════════════
print("→ LinkedIn…")

W, H = 1200, 627
photo_w = int(W * 0.58)            # 696px
panel_w = W - photo_w              # 504px
margin = 50
logo_w = 120
seam_w = 3

# ── FRONT ──
img = Image.new("RGB", (W, H), DARK)
photo = cover(front_hero, photo_w, H)
img.paste(photo, (0, 0))

draw = ImageDraw.Draw(img)
draw.rectangle([photo_w, 0, photo_w + seam_w, H], fill=GOLD)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, photo_w + seam_w + margin, margin)

draw = ImageDraw.Draw(img)
text_x = photo_w + seam_w + margin
logo_h = logo.height
text_y = margin + logo_h + 35

text_y += draw_left(draw, "WEST AVALON SHOWROOM", f_label, text_x, text_y, GOLD)[1] + 14

text_y += draw_left(draw, "Open House", f_h2, text_x, text_y, WHITE)[1] + 24

draw.rectangle([text_x, text_y, text_x + 140, text_y + GOLD_LINE_H], fill=GOLD)
text_y += 20

text_y += draw_left(draw, "June 26, 2026", f_body, text_x, text_y, WHITE)[1] + 8
text_y += draw_left(draw, "4:00 PM – 9:00 PM", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 14
text_y += draw_left(draw, "3585 MT Hwy 40 West, Suite C", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 4
text_y += draw_left(draw, "Columbia Falls, MT 59912", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 18
text_y += draw_left(draw, "Private Invitation Only", f_xs, text_x, text_y, GRAY)[1]

img.save(os.path.join(OUT, "linkedin-post-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (W, H), DARK)
photo = cover(back_landscape, photo_w, H)
img.paste(photo, (0, 0))

draw = ImageDraw.Draw(img)
draw.rectangle([photo_w, 0, photo_w + seam_w, H], fill=GOLD)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, photo_w + seam_w + margin, margin)

draw = ImageDraw.Draw(img)
text_x = photo_w + seam_w + margin
text_y = margin + logo_h + 35

text_y += draw_left(draw, "OPEN HOUSE", f_label, text_x, text_y, GOLD)[1] + 14

text_y += draw_left(draw, "June 26  ·  4PM – 9PM", f_body, text_x, text_y, WHITE)[1] + 20

draw.rectangle([text_x, text_y, text_x + 140, text_y + GOLD_LINE_H], fill=GOLD)
text_y += 20

text_y += draw_left(draw, "Stone Displays & Project Inspiration", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 6
text_y += draw_left(draw, "Cocktails + Food Trucks", f_sm, text_x, text_y, GRAY_LIGHT)[1] + 18
text_y += draw_left(draw, "westavalonstone.com", f_xs, text_x, text_y, GRAY)[1]

img.save(os.path.join(OUT, "linkedin-post-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# X / TWITTER (1600×900)
# Full-bleed + bottom scrim + ONE headline + logo top-left
# ═══════════════════════════════════════════════════════════════
print("→ X/Twitter…")

W, H = 1600, 900
margin = int(W * MARGIN_PCT)       # 128px
logo_w = int(W * LOGO_PCT)         # 160px
scrim_h = int(H * 0.40)            # 360px

# ── FRONT ──
img = cover(front_hero, W, H)
img = scrim_bottom(img, scrim_h, max_alpha=150).convert("RGB")
draw = ImageDraw.Draw(img)

# Logo top-left
logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, margin, margin)

# Text in bottom scrim — start from bottom
bottom_y = H - margin

# Private invitation
_, th = text_size(draw, "PRIVATE INVITATION", f_xs)
bottom_y -= th
draw_centered(draw, "PRIVATE INVITATION", f_xs, bottom_y, GRAY, W)

bottom_y -= 25

# Location/time
_, th = text_size(draw, "4:00 PM – 9:00 PM  ·  Columbia Falls, MT", f_sm)
bottom_y -= th
draw_centered(draw, "4:00 PM – 9:00 PM  ·  Columbia Falls, MT", f_sm, bottom_y, GRAY_LIGHT, W)

bottom_y -= 8
_, th = text_size(draw, "June 26  ·  West Avalon Showroom", f_body)
bottom_y -= th
draw_centered(draw, "June 26  ·  West Avalon Showroom", f_body, bottom_y, WHITE, W)

bottom_y -= 22
draw.rectangle([(W - 200) // 2, bottom_y, (W + 200) // 2, bottom_y + GOLD_LINE_H], fill=GOLD)
bottom_y -= 28

# ONE headline only
_, th = text_size(draw, "OPEN HOUSE", f_display)
bottom_y -= th
draw_centered(draw, "OPEN HOUSE", f_display, bottom_y, WHITE, W)

img.save(os.path.join(OUT, "x-twitter-post-front.jpg"), quality=95)

# ── BACK ──
img = cover(back_landscape, W, H)
img = scrim_bottom(img, scrim_h, max_alpha=150).convert("RGB")
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, margin, margin)

bottom_y = H - margin

_, th = text_size(draw, "westavalonstone.com", f_xs)
bottom_y -= th
draw_centered(draw, "westavalonstone.com", f_xs, bottom_y, GRAY, W)

bottom_y -= 20

_, th = text_size(draw, "3585 MT Hwy 40 West  ·  Columbia Falls, MT", f_sm)
bottom_y -= th
draw_centered(draw, "3585 MT Hwy 40 West  ·  Columbia Falls, MT", f_sm, bottom_y, GRAY_LIGHT, W)

bottom_y -= 8
_, th = text_size(draw, "June 26  ·  4:00 PM – 9:00 PM", f_body)
bottom_y -= th
draw_centered(draw, "June 26  ·  4:00 PM – 9:00 PM", f_body, bottom_y, WHITE, W)

bottom_y -= 22
draw.rectangle([(W - 200) // 2, bottom_y, (W + 200) // 2, bottom_y + GOLD_LINE_H], fill=GOLD)
bottom_y -= 28

_, th = text_size(draw, "OPEN HOUSE", f_h1)
bottom_y -= th
draw_centered(draw, "OPEN HOUSE", f_h1, bottom_y, WHITE, W)

bottom_y -= 12
_, th = text_size(draw, "YOU'RE INVITED", f_label)
bottom_y -= th
draw_centered(draw, "YOU'RE INVITED", f_label, bottom_y, GOLD, W)

img.save(os.path.join(OUT, "x-twitter-post-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# SOCIAL SQUARE (1080×1080)
# Full-bleed photo + black footer band with logo + text
# ═══════════════════════════════════════════════════════════════
print("→ Social Square…")

W, H = 1080, 1080
margin = int(W * MARGIN_PCT)
logo_w = int(W * LOGO_PCT)
band_h = int(H * 0.22)             # 238px black band

# ── FRONT ──
img = cover(front_hero, W, H - band_h)
# Black footer band
footer = Image.new("RGB", (W, band_h), DARK)
full = Image.new("RGB", (W, H))
full.paste(img, (0, 0))
full.paste(footer, (0, H - band_h))
img = full
draw = ImageDraw.Draw(img)

# Logo in footer, left side
logo = rlogo(logo_inline_white, logo_w)
logo_h = logo.height
ly = (H - band_h) + (band_h - logo_h) // 2
paste_logo(img, logo, margin, ly)

# Text in footer, to the right of logo
text_x = margin + logo_w + 30
text_y = (H - band_h) + (band_h - 90) // 2

text_y += draw_left(draw, "OPEN HOUSE", f_h2, text_x, text_y, WHITE)[1] + 10
draw_left(draw, "June 26  ·  4:00 PM – 9:00 PM", f_sm, text_x, text_y, GRAY_LIGHT)

img.save(os.path.join(OUT, "social-square-front.jpg"), quality=95)

# ── BACK ──
img = cover(back_landscape, W, H - band_h)
footer = Image.new("RGB", (W, band_h), DARK)
full = Image.new("RGB", (W, H))
full.paste(img, (0, 0))
full.paste(footer, (0, H - band_h))
img = full
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
logo_h = logo.height
ly = (H - band_h) + (band_h - logo_h) // 2
paste_logo(img, logo, margin, ly)

text_x = margin + logo_w + 30
text_y = (H - band_h) + (band_h - 90) // 2

text_y += draw_left(draw, "OPEN HOUSE", f_h2, text_x, text_y, WHITE)[1] + 10
draw_left(draw, "June 26  ·  4:00 PM – 9:00 PM", f_sm, text_x, text_y, GRAY_LIGHT)

img.save(os.path.join(OUT, "social-square-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# EMAIL HEADER (600×200)
# Black background + white logo + clean letterhead typography
# ═══════════════════════════════════════════════════════════════
print("→ Email header…")

W, H = 600, 200
margin = 30
logo_w = 110

# ── FRONT ──
img = Image.new("RGB", (W, H), DARK)
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
logo_h = logo.height
ly = (H - logo_h) // 2
paste_logo(img, logo, margin, ly)

# Text to the right of logo, vertically centered
text_x = margin + logo_w + 25
text_block_h = 90  # approximate total text height
text_y = (H - text_block_h) // 2

text_y += draw_left(draw, "WEST AVALON SHOWROOM", f_label, text_x, text_y, GOLD)[1] + 8
text_y += draw_left(draw, "Open House", f_h3, text_x, text_y, WHITE)[1] + 8
text_y += draw_left(draw, "June 26, 2026", f_sm, text_x, text_y, GRAY_LIGHT)[1]

# Right side: private invitation
_, th = draw_right(draw, "PRIVATE INVITATION", f_xs, margin, (H - 16) // 2, GRAY, W - margin * 2)

img.save(os.path.join(OUT, "email-header-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (W, H), DARK)
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
ly = (H - logo_h) // 2
paste_logo(img, logo, margin, ly)

text_x = margin + logo_w + 25
text_y = (H - text_block_h) // 2

text_y += draw_left(draw, "WEST AVALON", f_label, text_x, text_y, GOLD)[1] + 8
text_y += draw_left(draw, "Open House", f_h3, text_x, text_y, WHITE)[1] + 8
text_y += draw_left(draw, "June 26 · 4PM – 9PM", f_sm, text_x, text_y, GRAY_LIGHT)[1]

_, th = draw_right(draw, "westavalonstone.com", f_xs, margin, (H - 16) // 2, GRAY, W - margin * 2)

img.save(os.path.join(OUT, "email-header-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# EMAIL HERO (600×300)
# Full-bleed photo + bottom scrim + ONE headline + logo
# ═══════════════════════════════════════════════════════════════
print("→ Email hero…")

W, H = 600, 300
margin = 30
logo_w = 90
scrim_h = int(H * 0.45)            # 135px

# ── FRONT ──
img = cover(front_hero, W, H)
img = scrim_bottom(img, scrim_h, max_alpha=140).convert("RGB")
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, margin, margin)

# Text in scrim
bottom_y = H - margin

_, th = text_size(draw, "West Avalon Showroom · Columbia Falls, MT", f_xs)
bottom_y -= th
draw_centered(draw, "West Avalon Showroom · Columbia Falls, MT", f_xs, bottom_y, GRAY_LIGHT, W)

bottom_y -= 8
_, th = text_size(draw, "June 26 · 4:00 PM – 9:00 PM", f_sm)
bottom_y -= th
draw_centered(draw, "June 26 · 4:00 PM – 9:00 PM", f_sm, bottom_y, WHITE, W)

bottom_y -= 18
draw.rectangle([(W - 140) // 2, bottom_y, (W + 140) // 2, bottom_y + GOLD_LINE_H], fill=GOLD)
bottom_y -= 22

_, th = text_size(draw, "OPEN HOUSE", f_h1)
bottom_y -= th
draw_centered(draw, "OPEN HOUSE", f_h1, bottom_y, WHITE, W)

img.save(os.path.join(OUT, "email-hero-front.jpg"), quality=95)

# ── BACK ──
img = cover(back_landscape, W, H)
img = scrim_bottom(img, scrim_h, max_alpha=140).convert("RGB")
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
paste_logo(img, logo, margin, margin)

bottom_y = H - margin

_, th = text_size(draw, "3585 MT Hwy 40 West, Suite C", f_xs)
bottom_y -= th
draw_centered(draw, "3585 MT Hwy 40 West, Suite C", f_xs, bottom_y, GRAY_LIGHT, W)

bottom_y -= 8
_, th = text_size(draw, "June 26 · 4:00 PM – 9:00 PM", f_sm)
bottom_y -= th
draw_centered(draw, "June 26 · 4:00 PM – 9:00 PM", f_sm, bottom_y, WHITE, W)

bottom_y -= 18
draw.rectangle([(W - 140) // 2, bottom_y, (W + 140) // 2, bottom_y + GOLD_LINE_H], fill=GOLD)
bottom_y -= 22

_, th = text_size(draw, "OPEN HOUSE", f_h2)
bottom_y -= th
draw_centered(draw, "OPEN HOUSE", f_h2, bottom_y, WHITE, W)

bottom_y -= 10
_, th = text_size(draw, "YOU'RE INVITED", f_label)
bottom_y -= th
draw_centered(draw, "YOU'RE INVITED", f_label, bottom_y, GOLD, W)

img.save(os.path.join(OUT, "email-hero-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# EMAIL FULL BODY (600×800)
# Black header + full photo + cream body with generous padding
# ═══════════════════════════════════════════════════════════════
print("→ Email full body…")

W, H = 600, 800
margin = 40
header_h = 70
logo_w = 110
photo_h = 280
body_start = header_h + photo_h     # 350

# ── FRONT ──
img = Image.new("RGB", (W, H), CREAM)

# Black header
draw = ImageDraw.Draw(img)
draw.rectangle([0, 0, W, header_h], fill=DARK)

# Logo in header
logo = rlogo(logo_inline_white, logo_w)
logo_h = logo.height
ly = (header_h - logo_h) // 2
paste_logo(img, logo, margin, ly)

# Header text
draw = ImageDraw.Draw(img)
text_x = margin + logo_w + 20
text_y = (header_h - 50) // 2
text_y += draw_left(draw, "WEST AVALON SHOWROOM", f_xs, text_x, text_y, GOLD)[1] + 4
text_y += draw_left(draw, "Open House", f_sm, text_x, text_y, WHITE)[1]

# Full-width photo
photo = cover(front_hero, W, photo_h)
img.paste(photo, (0, header_h))

# Cream body section
draw = ImageDraw.Draw(img)
text_y = body_start + margin + 10

# Label
text_y += draw_centered(draw, "YOU'RE INVITED", f_label, text_y, GOLD, W)[1] + 14

# Headline
text_y += draw_centered(draw, "OPEN HOUSE", f_h2, text_y, DARK, W)[1] + 18

# Gold line
draw.rectangle([(W - 160) // 2, text_y, (W + 160) // 2, text_y + GOLD_LINE_H], fill=GOLD)
text_y += 20

# Date block — large
text_y += draw_centered(draw, "June 26, 2026", f_body, text_y, DARK, W)[1] + 6
text_y += draw_centered(draw, "4:00 PM – 9:00 PM", f_sm, text_y, GRAY, W)[1] + 22

# Address
text_y += draw_centered(draw, "3585 MT Hwy 40 West, Suite C", f_sm, text_y, GRAY, W)[1] + 4
text_y += draw_centered(draw, "Columbia Falls, MT 59912", f_sm, text_y, GRAY, W)[1] + 22

# Details
text_y += draw_centered(draw, "Stone Displays · Project Inspiration", f_xs, text_y, GRAY, W)[1] + 4
text_y += draw_centered(draw, "Cocktails & Food Trucks", f_xs, text_y, GRAY, W)[1] + 28

# Bottom gold line
draw.rectangle([(W - 180) // 2, text_y, (W + 180) // 2, text_y + GOLD_LINE_H], fill=GOLD)
text_y += 16

# Footer text
draw_centered(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_xs, text_y, GRAY_LIGHT, W)

img.save(os.path.join(OUT, "email-fullbody-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (W, H), CREAM)
draw = ImageDraw.Draw(img)
draw.rectangle([0, 0, W, header_h], fill=DARK)

logo = rlogo(logo_inline_white, logo_w)
ly = (header_h - logo_h) // 2
paste_logo(img, logo, margin, ly)

draw = ImageDraw.Draw(img)
text_x = margin + logo_w + 20
text_y = (header_h - 50) // 2
text_y += draw_left(draw, "WEST AVALON", f_xs, text_x, text_y, GOLD)[1] + 4
text_y += draw_left(draw, "Open House", f_sm, text_x, text_y, WHITE)[1]

photo = cover(back_landscape, W, photo_h)
img.paste(photo, (0, header_h))

draw = ImageDraw.Draw(img)
text_y = body_start + margin + 10

text_y += draw_centered(draw, "COCKTAILS + FOOD TRUCKS", f_label, text_y, GOLD, W)[1] + 14

text_y += draw_centered(draw, "OPEN HOUSE", f_h2, text_y, DARK, W)[1] + 18

draw.rectangle([(W - 160) // 2, text_y, (W + 160) // 2, text_y + GOLD_LINE_H], fill=GOLD)
text_y += 20

text_y += draw_centered(draw, "June 26 · 4:00 PM – 9:00 PM", f_body, text_y, DARK, W)[1] + 6
text_y += draw_centered(draw, "3585 MT Hwy 40 West, Suite C", f_sm, text_y, GRAY, W)[1] + 4
text_y += draw_centered(draw, "Columbia Falls, MT 59912", f_sm, text_y, GRAY, W)[1] + 22

text_y += draw_centered(draw, "WEST AVALON STONE MASONRY DESIGN", f_sm, text_y, DARK, W)[1] + 6
text_y += draw_centered(draw, "Classy stone environments and showroom inspiration.", f_xs, text_y, GRAY, W)[1] + 4
text_y += draw_centered(draw, "(406) 640-3529  ·  westavalonstone.com", f_sm, text_y, GRAY, W)[1] + 22

draw.rectangle([(W - 180) // 2, text_y, (W + 180) // 2, text_y + GOLD_LINE_H], fill=GOLD)
text_y += 16

draw_centered(draw, "PRIVATE INVITATION — BY INVITATION ONLY", f_xs, text_y, GRAY_LIGHT, W)

img.save(os.path.join(OUT, "email-fullbody-back.jpg"), quality=95)


# ═══════════════════════════════════════════════════════════════
# EMAIL SIGNATURE (300×100)
# Clean black or white strip with logo + name + website
# ═══════════════════════════════════════════════════════════════
print("→ Email signature…")

W, H = 300, 100
margin = 15
logo_w = 70

# ── FRONT ──
img = Image.new("RGB", (W, H), WHITE)
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_dark, logo_w)
logo_h = logo.height
ly = (H - logo_h) // 2
paste_logo(img, logo, margin, ly)

text_x = margin + logo_w + 12
text_y = (H - 56) // 2
text_y += draw_left(draw, "West Avalon", f_h3, text_x, text_y, DARK)[1] + 4
text_y += draw_left(draw, "Stone Masonry Design", f_xs, text_x, text_y, GRAY)[1] + 4
draw_left(draw, "westavalonstone.com", f_xs, text_x, text_y, GOLD)

img.save(os.path.join(OUT, "email-signature-front.jpg"), quality=95)

# ── BACK ──
img = Image.new("RGB", (W, H), DARK)
draw = ImageDraw.Draw(img)

logo = rlogo(logo_inline_white, logo_w)
ly = (H - logo_h) // 2
paste_logo(img, logo, margin, ly)

text_x = margin + logo_w + 12
text_y = (H - 56) // 2
text_y += draw_left(draw, "West Avalon", f_h3, text_x, text_y, WHITE)[1] + 4
text_y += draw_left(draw, "Open House · June 26", f_xs, text_x, text_y, GRAY_LIGHT)[1] + 4
draw_left(draw, "westavalonstone.com", f_xs, text_x, text_y, GOLD)

img.save(os.path.join(OUT, "email-signature-back.jpg"), quality=95)


print("\n✅ v3 assets built — black-header DNA, full-bleed photos, gradient scrims, consistent logos")
