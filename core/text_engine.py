"""
Text-to-Wall Generation Engine for Clash of Clans.
Converts arbitrary text into optimal wall placements on a 44x44 grid,
auto-scaling and adjusting density to utilize ALL walls available for the selected Town Hall.
"""

import os
import math
from typing import List, Dict, Tuple, Set, Optional
from PIL import Image, ImageDraw, ImageFont

GRID_SIZE = 44
FONTS_DIR = os.path.join(os.path.dirname(__file__), "fonts")


def get_available_fonts() -> List[Dict[str, str]]:
    """Returns list of bundled fonts and custom uploaded fonts."""
    fonts = []
    if os.path.exists(FONTS_DIR):
        for fname in os.listdir(FONTS_DIR):
            if fname.lower().endswith((".ttf", ".otf")):
                name = os.path.splitext(fname)[0].replace("_", " ")
                fonts.append({
                    "id": fname,
                    "name": name,
                    "path": os.path.join(FONTS_DIR, fname)
                })
    # If no fonts found, provide system fallback
    if not fonts:
        for sys_path, name in [
            ("C:\\Windows\\Fonts\\impact.ttf", "Impact"),
            ("C:\\Windows\\Fonts\\ariblk.ttf", "Arial Black"),
        ]:
            if os.path.exists(sys_path):
                fonts.append({"id": name, "name": name, "path": sys_path})
    return fonts


def resolve_font_path(font_id_or_path: str) -> str:
    """Finds the font file path from id or filename."""
    if os.path.isabs(font_id_or_path) and os.path.exists(font_id_or_path):
        return font_id_or_path
    
    cand = os.path.join(FONTS_DIR, font_id_or_path)
    if os.path.exists(cand):
        return cand
    
    # Try with .ttf
    cand_ttf = os.path.join(FONTS_DIR, f"{font_id_or_path}.ttf")
    if os.path.exists(cand_ttf):
        return cand_ttf

    # Fallback to Supercell-Magic or first available
    avail = get_available_fonts()
    for f in avail:
        if "supercell" in f["name"].lower():
            return f["path"]
    return avail[0]["path"] if avail else "arial.ttf"


def rasterize_text(
    text: str,
    font_path: str,
    font_size: int,
    stroke_width: int,
    angle: float,
    threshold: int = 100
) -> Set[Tuple[int, int]]:
    """
    Renders text to a high-res buffer, rotates, and downsamples to 44x44 grid.
    """
    canvas_size = 440
    img = Image.new("L", (canvas_size, canvas_size), 0)
    draw = ImageDraw.Draw(img)
    
    try:
        font = ImageFont.truetype(font_path, font_size)
    except Exception:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    
    tx = (canvas_size - tw) // 2 - bbox[0]
    ty = (canvas_size - th) // 2 - bbox[1]

    draw.text(
        (tx, ty),
        text,
        font=font,
        fill=255,
        stroke_width=stroke_width,
        stroke_fill=255
    )

    if angle != 0:
        img = img.rotate(angle, resample=Image.Resampling.BICUBIC, center=(canvas_size // 2, canvas_size // 2))

    small = img.resize((GRID_SIZE, GRID_SIZE), resample=Image.Resampling.BOX)
    pixels = small.load()

    walls = set()
    for y in range(GRID_SIZE):
        for x in range(GRID_SIZE):
            if pixels[x, y] > threshold:
                walls.add((x, y))

    return walls


def add_aesthetic_accents(walls: Set[Tuple[int, int]], needed: int) -> Set[Tuple[int, int]]:
    """
    Symmetrically adds decorative Clash-style underline, pedestals, or corner brackets
    to reach the exact target wall count.
    """
    result = set(walls)
    if needed <= 0:
        return result

    # Find text bounds
    if not walls:
        min_x, max_x, min_y, max_y = 10, 33, 15, 28
    else:
        min_x = min(x for x, y in walls)
        max_x = max(x for x, y in walls)
        min_y = min(y for x, y in walls)
        max_y = max(y for x, y in walls)

    candidates = []

    # 1. Underline pedestal bar below text
    bar_y1 = min(GRID_SIZE - 3, max_y + 2)
    center_x = (min_x + max_x) // 2
    for offset in range(GRID_SIZE):
        for sign in [0, 1, -1]:
            cx = center_x + (offset * sign)
            if 2 <= cx < GRID_SIZE - 2:
                if (cx, bar_y1) not in result and (cx, bar_y1) not in candidates:
                    candidates.append((cx, bar_y1))

    # 2. Overline bar above text
    bar_y0 = max(2, min_y - 2)
    for offset in range(GRID_SIZE):
        for sign in [0, 1, -1]:
            cx = center_x + (offset * sign)
            if 2 <= cx < GRID_SIZE - 2:
                if (cx, bar_y0) not in result and (cx, bar_y0) not in candidates:
                    candidates.append((cx, bar_y0))

    # 3. Flanking side accents (left and right brackets)
    for y in range(max(2, min_y - 1), min(GRID_SIZE - 2, max_y + 2)):
        left_x = max(2, min_x - 2)
        right_x = min(GRID_SIZE - 3, max_x + 2)
        if (left_x, y) not in result and (left_x, y) not in candidates:
            candidates.append((left_x, y))
        if (right_x, y) not in result and (right_x, y) not in candidates:
            candidates.append((right_x, y))

    # 4. Outer decorative diamond / border ring
    for d in range(GRID_SIZE):
        for y in range(2, GRID_SIZE - 2):
            for x in range(2, GRID_SIZE - 2):
                if (x, y) not in result and (x, y) not in candidates:
                    candidates.append((x, y))

    # Add exactly the needed number
    for pt in candidates:
        if len(result) >= len(walls) + needed:
            break
        result.add(pt)

    return result


def trim_walls_to_target(walls: Set[Tuple[int, int]], target: int) -> Set[Tuple[int, int]]:
    """
    If a layout exceeds the target by a few walls, trims the least critical
    boundary walls symmetrically to hit the exact target.
    """
    if len(walls) <= target:
        return walls

    # Sort tiles by distance from center so outer fringe is trimmed first
    center = (GRID_SIZE - 1) / 2.0
    sorted_tiles = sorted(
        list(walls),
        key=lambda pt: ((pt[0] - center)**2 + (pt[1] - center)**2),
        reverse=True
    )
    
    keep_count = target
    return set(sorted_tiles[-keep_count:])


def generate_wall_art(
    text: str,
    target_walls: int,
    font_id_or_path: str = "Supercell-Magic.ttf",
    angle: float = 45.0,
    fill_gap: bool = True
) -> Dict:
    """
    Generates wall coordinates optimizing to use ALL available walls for the Town Hall.
    """
    text = (text or "COC").strip().upper()
    font_path = resolve_font_path(font_id_or_path)
    
    if target_walls <= 0:
        return {
            "walls": [],
            "wall_count": 0,
            "target_walls": 0,
            "text": text,
            "angle": angle,
            "font_name": os.path.basename(font_path)
        }

    # Auto-scale search loop:
    # We test font sizes and strokes to find the best representation that fits within target_walls
    best_walls: Set[Tuple[int, int]] = set()
    best_diff = 999999

    # Adapt search range based on text length
    text_len = max(1, len(text))
    max_fs = min(170, max(40, int(420 / math.sqrt(text_len))))
    min_fs = max(20, int(80 / text_len))

    for fs in range(max_fs, min_fs, -3):
        for stroke in [0, 2, 4, 6, 8]:
            for thresh in [90, 115, 140]:
                walls = rasterize_text(text, font_path, fs, stroke, angle, thresh)
                count = len(walls)
                
                # Check bounds
                if not walls:
                    continue
                min_x = min(x for x, y in walls)
                max_x = max(x for x, y in walls)
                min_y = min(y for x, y in walls)
                max_y = max(y for x, y in walls)
                
                # Ensure at least 1 tile border around the edge
                if min_x < 1 or max_x >= GRID_SIZE - 1 or min_y < 1 or max_y >= GRID_SIZE - 1:
                    continue

                if count <= target_walls:
                    diff = target_walls - count
                    if diff < best_diff:
                        best_diff = diff
                        best_walls = walls
                        if diff == 0:
                            break
            if best_diff == 0:
                break
        if best_diff == 0:
            break

    # If nothing fit without overflowing, fall back to a smaller size
    if not best_walls:
        best_walls = rasterize_text(text, font_path, 30, 0, angle, 120)

    # To fulfill "ALWAYS USE ALL OF THE WALLS":
    # If the text design uses fewer walls than target_walls, add aesthetic Clash accents
    final_walls = set(best_walls)
    remaining = target_walls - len(final_walls)
    
    if fill_gap and remaining > 0:
        final_walls = add_aesthetic_accents(final_walls, remaining)

    # If slightly over target, trim down to exact target
    if len(final_walls) > target_walls:
        final_walls = trim_walls_to_target(final_walls, target_walls)

    wall_list = [{"x": x, "y": y} for x, y in sorted(list(final_walls))]

    # Calculate bounding box
    if wall_list:
        xs = [w["x"] for w in wall_list]
        ys = [w["y"] for w in wall_list]
        bbox = {"min_x": min(xs), "max_x": max(xs), "min_y": min(ys), "max_y": max(ys)}
    else:
        bbox = {"min_x": 0, "max_x": 0, "min_y": 0, "max_y": 0}

    return {
        "text": text,
        "angle": angle,
        "font_name": os.path.basename(font_path),
        "target_walls": target_walls,
        "wall_count": len(wall_list),
        "walls": wall_list,
        "bounding_box": bbox,
    }
