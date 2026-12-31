import math
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from config import IMAGES_DIR, RECEIPTS_DIR
from data.components import COMPONENTS, CATEGORIES
from data.currencies import format_price

BRAND_COLORS = {
    "Intel": (0, 125, 255),
    "AMD": (237, 28, 36),
    "NVIDIA": (118, 185, 0),
    "ASUS": (220, 40, 60),
    "MSI": (230, 30, 45),
    "Gigabyte": (255, 115, 0),
    "Kingston": (215, 30, 45),
    "Corsair": (245, 195, 20),
    "G.Skill": (235, 50, 50),
    "Samsung": (30, 110, 240),
    "WD": (40, 140, 255),
    "DeepCool": (0, 190, 175),
    "be quiet!": (255, 130, 0),
    "Seasonic": (30, 144, 255),
    "NZXT": (155, 80, 255),
    "Lian Li": (200, 210, 230),
    "HYTE": (255, 85, 130),
    "Thermalright": (255, 140, 40),
    "Arctic": (60, 175, 255),
    "AOC": (225, 45, 55),
    "LG": (200, 30, 80),
}


def _load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/DejaVuSans-Bold.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/DejaVuSans.ttf"]
    )
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def _draw_fan(draw: ImageDraw.ImageDraw, cx: int, cy: int, radius: int, accent: tuple[int, int, int], blades: int = 9):
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=(14, 17, 24), outline=(55, 65, 88), width=3)
    draw.ellipse([cx - radius + 5, cy - radius + 5, cx + radius - 5, cy + radius - 5], outline=accent, width=2)
    for i in range(blades):
        angle = (2 * math.pi / blades) * i
        x1 = cx + int(math.cos(angle) * (radius * 0.25))
        y1 = cy + int(math.sin(angle) * (radius * 0.25))
        x2 = cx + int(math.cos(angle + 0.35) * (radius * 0.85))
        y2 = cy + int(math.sin(angle + 0.35) * (radius * 0.85))
        draw.line([x1, y1, x2, y2], fill=(42, 50, 68), width=max(4, radius // 8))
    hub = max(10, radius // 4)
    draw.ellipse([cx - hub, cy - hub, cx + hub, cy + hub], fill=(30, 36, 48), outline=accent, width=2)
    draw.ellipse([cx - hub // 2, cy - hub // 2, cx + hub // 2, cy + hub // 2], fill=accent)


def _draw_studio_hardware(img: Image.Image, comp: dict, accent: tuple[int, int, int]):
    w, h = img.size
    cx, cy = w // 2, h // 2

    # Soft radial ambient glow behind product
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(glow)
    r, g, b = accent
    gdraw.ellipse([cx - 240, cy - 180, cx + 240, cy + 180], fill=(r, g, b, 55))
    glow = glow.filter(ImageFilter.GaussianBlur(55))
    img.paste(glow, (0, 0), glow)

    draw = ImageDraw.Draw(img)
    cat = comp["category"]
    dark_metal = (28, 33, 45)
    mid_metal = (48, 56, 74)
    silver = (195, 205, 220)
    gold = (225, 185, 70)

    if cat == "cpu":
        # Green/Teal PCB
        draw.rounded_rectangle([cx - 145, cy - 145, cx + 145, cy + 145], radius=18, fill=(20, 88, 68), outline=accent, width=3)
        # Gold contact pads around perimeter
        for i in range(-120, 125, 16):
            draw.rectangle([cx + i - 4, cy - 138, cx + i + 4, cy - 126], fill=gold)
            draw.rectangle([cx + i - 4, cy + 126, cx + i + 4, cy + 138], fill=gold)
            draw.rectangle([cx - 138, cy + i - 4, cx - 126, cy + i + 4], fill=gold)
            draw.rectangle([cx + 126, cy + i - 4, cx + 138, cy + i + 4], fill=gold)
        # Metallic IHS
        draw.rounded_rectangle([cx - 105, cy - 105, cx + 105, cy + 105], radius=16, fill=silver, outline=(240, 245, 255), width=3)
        draw.rounded_rectangle([cx - 75, cy - 75, cx + 75, cy + 75], radius=10, fill=(165, 175, 192))
        f = _load_font(28, bold=True)
        draw.text((cx - 58, cy - 18), comp["brand"].upper(), font=f, fill=(40, 48, 62))

    elif cat == "gpu":
        # Backplate / Shroud
        draw.rounded_rectangle([cx - 250, cy - 95, cx + 250, cy + 95], radius=18, fill=dark_metal, outline=accent, width=3)
        # RGB accent strip
        draw.rounded_rectangle([cx - 235, cy - 82, cx + 235, cy - 72], radius=4, fill=accent)
        # Triple axial fans
        for fx in (cx - 145, cx, cx + 145):
            _draw_fan(draw, fx, cy + 8, 56, accent)
        # PCIe gold fingers
        draw.rectangle([cx - 140, cy + 95, cx + 40, cy + 112], fill=gold)
        draw.rectangle([cx - 210, cy + 95, cx - 165, cy + 112], fill=gold)

    elif cat == "motherboard":
        draw.rounded_rectangle([cx - 145, cy - 165, cx + 145, cy + 165], radius=12, fill=(22, 26, 36), outline=accent, width=3)
        # I/O Shroud + VRM heatsink
        draw.rounded_rectangle([cx - 130, cy - 148, cx - 78, cy + 10], radius=6, fill=mid_metal, outline=accent, width=2)
        draw.rounded_rectangle([cx - 68, cy - 150, cx + 45, cy - 115], radius=6, fill=mid_metal)
        # CPU Socket
        draw.rounded_rectangle([cx - 62, cy - 95, cx + 32, cy - 2], radius=8, fill=(38, 45, 60), outline=silver, width=2)
        # 4x RAM slots
        for rx in range(cx + 52, cx + 124, 16):
            draw.rectangle([rx, cy - 115, rx + 8, cy + 15], fill=accent if (rx // 16) % 2 == 0 else (75, 85, 108))
        # M.2 Heatsink
        draw.rounded_rectangle([cx - 110, cy + 25, cx + 45, cy + 52], radius=5, fill=mid_metal, outline=accent, width=1)
        # PCIe x16 armored slot
        draw.rectangle([cx - 110, cy + 68, cx + 55, cy + 82], fill=silver)
        draw.rectangle([cx - 110, cy + 105, cx + 55, cy + 117], fill=(70, 80, 100))
        # Chipset Heatsink
        draw.rounded_rectangle([cx + 62, cy + 60, cx + 128, cy + 135], radius=8, fill=mid_metal, outline=accent, width=2)

    elif cat == "ram":
        for offset in (-58, 58):
            # Heatsink body
            draw.rounded_rectangle([cx + offset - 36, cy - 145, cx + offset + 36, cy + 125], radius=8, fill=dark_metal, outline=(75, 88, 115), width=2)
            # Diagonal metallic lines
            draw.line([cx + offset - 30, cy - 40, cx + offset + 30, cy + 20], fill=mid_metal, width=6)
            # Top RGB diffuser bar
            draw.rounded_rectangle([cx + offset - 36, cy - 145, cx + offset + 36, cy - 110], radius=6, fill=accent)
            # Gold pins
            draw.rectangle([cx + offset - 30, cy + 125, cx + offset + 30, cy + 142], fill=gold)

    elif cat == "storage":
        # M.2 NVMe SSD
        draw.rounded_rectangle([cx - 210, cy - 62, cx + 210, cy + 62], radius=10, fill=(20, 24, 34), outline=accent, width=3)
        # Copper/Graphene label
        draw.rounded_rectangle([cx - 150, cy - 46, cx + 95, cy + 46], radius=6, fill=(35, 42, 58), outline=silver, width=1)
        draw.rectangle([cx + 115, cy - 38, cx + 185, cy + 38], fill=accent)
        # M-key gold pins
        draw.rectangle([cx - 226, cy - 34, cx - 210, cy + 34], fill=gold)

    elif cat == "psu":
        draw.rounded_rectangle([cx - 165, cy - 120, cx + 165, cy + 120], radius=14, fill=dark_metal, outline=accent, width=3)
        _draw_fan(draw, cx, cy, 92, accent, blades=11)

    elif cat == "case":
        draw.rounded_rectangle([cx - 125, cy - 165, cx + 125, cy + 165], radius=14, fill=dark_metal, outline=accent, width=3)
        # Glass interior
        draw.rounded_rectangle([cx - 102, cy - 140, cx + 58, cy + 140], radius=8, fill=(16, 21, 32), outline=(88, 105, 138), width=2)
        # RGB front fans
        for fy in (-90, 0, 90):
            _draw_fan(draw, cx + 88, cy + fy, 26, accent, blades=7)
        # Interior AIO glow
        draw.rounded_rectangle([cx - 75, cy - 60, cx - 15, cy], radius=10, fill=accent)

    elif cat == "cooler":
        # Radiator + Dual/Triple fans
        draw.rounded_rectangle([cx - 210, cy - 88, cx + 210, cy + 88], radius=12, fill=dark_metal, outline=accent, width=3)
        for fx in (cx - 115, cx, cx + 115):
            _draw_fan(draw, fx, cy, 52, accent)

    else:  # monitor
        draw.rounded_rectangle([cx - 225, cy - 135, cx + 225, cy + 90], radius=12, fill=(14, 18, 28), outline=accent, width=3)
        # Screen gradient
        draw.rectangle([cx - 210, cy - 120, cx + 210, cy + 75], fill=(24, 34, 56))
        draw.polygon([(cx - 210, cy + 75), (cx + 210, cy - 120), (cx + 210, cy + 75)], fill=(32, 46, 74))
        # Stand
        draw.rectangle([cx - 18, cy + 90, cx + 18, cy + 142], fill=mid_metal)
        draw.rounded_rectangle([cx - 85, cy + 138, cx + 85, cy + 155], radius=6, fill=accent)


def generate_component_image(comp: dict, force: bool = False) -> Path:
    out_path = IMAGES_DIR / f"{comp['id']}.png"
    if out_path.exists() and not force:
        return out_path

    w, h = 720, 480
    img = Image.new("RGB", (w, h), (13, 17, 26))
    accent = BRAND_COLORS.get(comp["brand"], (56, 189, 248))
    _draw_studio_hardware(img, comp, accent)

    # Subtle bottom accent line
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, h - 5, w, h], fill=accent)
    img.save(out_path, "PNG")
    return out_path


def ensure_all_component_images(force: bool = False):
    for comp in COMPONENTS:
        generate_component_image(comp, force=force)


def generate_build_receipt(user_id: int, analysis: dict, currency: str) -> Path:
    """Generate a high-res PNG PC Build Spec Sheet / Receipt."""
    parts = analysis["parts"]
    w = 960
    row_h = 54
    h = 260 + len(CATEGORIES) * row_h + 150

    img = Image.new("RGB", (w, h), (13, 17, 27))
    draw = ImageDraw.Draw(img)

    f_header = _load_font(34, bold=True)
    f_sub = _load_font(19, bold=False)
    f_row_cat = _load_font(19, bold=True)
    f_row_name = _load_font(19, bold=False)
    f_total = _load_font(30, bold=True)

    draw.rectangle([0, 0, w, 110], fill=(22, 30, 48))
    draw.rectangle([0, 108, w, 112], fill=(56, 189, 248))
    draw.text((40, 24), "PC BUILDER PRO — SPEC SHEET", font=f_header, fill=(255, 255, 255))
    draw.text((40, 68), f"User ID: {user_id}   |   Currency: {currency}   |   Est. Power: {analysis['total_tdp']}W", font=f_sub, fill=(148, 163, 184))

    y = 140
    for idx, cat_info in enumerate(CATEGORIES):
        cat_id = cat_info["id"]
        bg = (20, 25, 38) if idx % 2 == 0 else (25, 31, 46)
        draw.rounded_rectangle([32, y, w - 32, y + row_h - 6], radius=8, fill=bg)
        draw.text((50, y + 12), cat_id.upper(), font=f_row_cat, fill=(56, 189, 248))

        comp = parts.get(cat_id)
        if comp:
            name_txt = comp["name"][:44]
            price_txt = format_price(comp["price_usd"], currency)
            draw.text((225, y + 12), name_txt, font=f_row_name, fill=(241, 245, 249))
            draw.text((w - 230, y + 12), price_txt, font=f_row_cat, fill=(74, 222, 128))
        else:
            draw.text((225, y + 12), "— Not Selected —", font=f_row_name, fill=(100, 116, 139))
            draw.text((w - 230, y + 12), "—", font=f_row_cat, fill=(100, 116, 139))
        y += row_h

    y += 20
    compat_color = (34, 197, 94) if analysis["is_compatible"] else (239, 68, 68)
    compat_text = "COMPATIBILITY: 100% OK" if analysis["is_compatible"] else "COMPATIBILITY: WARNINGS"
    draw.rounded_rectangle([32, y, w - 32, y + 125], radius=14, fill=(22, 30, 48), outline=(56, 189, 248), width=2)
    draw.text((55, y + 20), f"TOTAL: {format_price(analysis['total_usd'], currency)}", font=f_total, fill=(74, 222, 128))
    draw.text((55, y + 72), compat_text, font=f_row_cat, fill=compat_color)

    if analysis.get("fps"):
        fps = analysis["fps"]
        draw.text(
            (460, y + 72),
            f"CS2: ~{fps['cs2_1080p']} FPS  |  Cyberpunk 2K: ~{fps['cyberpunk_1440p']} FPS",
            font=f_sub,
            fill=(203, 213, 225),
        )

    out_path = RECEIPTS_DIR / f"receipt_{user_id}.png"
    img.save(out_path, "PNG")
    return out_path
