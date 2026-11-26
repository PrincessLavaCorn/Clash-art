"""
Aesthetic Progress-Base Building Placement Engine for Clash of Clans.
Places remaining buildings in compact, balanced CORNER CLUSTERS (Option A),
leaving the custom wall text art standing completely unobstructed as the centerpiece.
"""

import math
from typing import List, Dict, Set, Tuple, Optional
from core.th_data import GRID_SIZE, get_th_info, BUILDING_DEFINITIONS


def can_place(grid: List[List[bool]], x: int, y: int, w: int, h: int) -> bool:
    """Checks if a building of size w x h can fit at (x, y) without colliding."""
    if x < 0 or y < 0 or x + w > GRID_SIZE or y + h > GRID_SIZE:
        return False
    for dy in range(h):
        for dx in range(w):
            if grid[y + dy][x + dx]:
                return False
    return True


def mark_grid(grid: List[List[bool]], x: int, y: int, w: int, h: int, val: bool = True):
    """Marks cells as occupied/free."""
    for dy in range(h):
        for dx in range(w):
            grid[y + dy][x + dx] = val


def place_buildings_progress_style(
    th_level: int,
    walls: List[Dict[str, int]],
    angle: float = 45.0,
    wall_buffer: int = 3
) -> Dict:
    """
    Arranges all buildings of the chosen Town Hall tightly clumped in the opposite CORNERS,
    ensuring the custom text is the centerpiece with a wide, generous clearance around it.
    """
    th_info = get_th_info(th_level)
    building_list = th_info["building_inventory"].copy()

    # 44x44 occupancy grid
    grid = [[False for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

    # 1. Mark walls
    wall_set = set((w["x"], w["y"]) for w in walls)
    for wx, wy in wall_set:
        if 0 <= wx < GRID_SIZE and 0 <= wy < GRID_SIZE:
            grid[wy][wx] = True

    # 2. Generous corridor buffer around walls so text is completely isolated in center
    buf = max(2, wall_buffer)
    buffer_grid = [row.copy() for row in grid]
    for wx, wy in wall_set:
        for dy in range(-buf, buf + 1):
            for dx in range(-buf, buf + 1):
                nx, ny = wx + dx, wy + dy
                if 0 <= nx < GRID_SIZE and 0 <= ny < GRID_SIZE:
                    buffer_grid[ny][nx] = True

    # 3. Determine the two opposite corners perpendicular to the text diagonal
    # For angle >= 0 (+45°, 0°): Corner 1 is Top-Left (0, 0), Corner 2 is Bottom-Right (43, 43)
    # For angle < 0 (-45°): Corner 1 is Top-Right (43, 0), Corner 2 is Bottom-Left (0, 43)
    if angle >= 0:
        c1 = (0, 0)
        c2 = (GRID_SIZE - 1, GRID_SIZE - 1)
    else:
        c1 = (GRID_SIZE - 1, 0)
        c2 = (0, GRID_SIZE - 1)

    # 4. Pre-generate candidate slots ordered by distance from the respective corner vertex
    # Ascending distance ensures buildings pack tightly into the corner first!
    slot_cache = {}
    for size in [(5, 5), (4, 4), (3, 3), (2, 2), (1, 1)]:
        w, h = size
        s1 = []
        s2 = []
        for y in range(0, GRID_SIZE - h + 1):
            for x in range(0, GRID_SIZE - w + 1):
                d1 = math.hypot((x + w / 2.0) - c1[0], (y + h / 2.0) - c1[1])
                d2 = math.hypot((x + w / 2.0) - c2[0], (y + h / 2.0) - c2[1])
                s1.append((x, y, d1))
                s2.append((x, y, d2))
        s1.sort(key=lambda s: s[2])
        s2.sort(key=lambda s: s[2])
        slot_cache[size] = (s1, s2)

    # 5. Sort buildings by priority (Core/Heroes first, then Defenses/Army, Storages, Traps)
    def sort_key(b):
        cat_prio = {
            "core": 1,
            "hero": 2,
            "army": 3,
            "defense": 4,
            "resource": 5,
            "trap": 6
        }
        area = b["width"] * b["height"]
        return (cat_prio.get(b["category"], 9), -area, b["code"])

    building_list.sort(key=sort_key)

    placed_buildings = []
    unplaced_buildings = []

    # Separate Town Hall to give it the crowning position at the apex of Corner 1
    th_building = None
    other_buildings = []
    for b in building_list:
        if b["code"] == "TH" and th_building is None:
            th_building = b
        else:
            other_buildings.append(b)

    # Place Town Hall in Corner 1
    if th_building:
        w, h = th_building["width"], th_building["height"]
        s1, _ = slot_cache.get((w, h), slot_cache[(4, 4)])
        th_placed = False
        for sx, sy, _ in s1:
            if can_place(buffer_grid, sx, sy, w, h):
                mark_grid(buffer_grid, sx, sy, w, h, True)
                mark_grid(grid, sx, sy, w, h, True)
                b_copy = th_building.copy()
                b_copy["x"] = sx
                b_copy["y"] = sy
                placed_buildings.append(b_copy)
                th_placed = True
                break
        if not th_placed:
            other_buildings.insert(0, th_building)

    # 6. Symmetrically balance all remaining buildings between Corner 1 and Corner 2
    # Group by (category, code, width, height)
    from collections import defaultdict
    grouped = defaultdict(list)
    for b in other_buildings:
        grouped[(b["category"], b["code"], b["width"], b["height"])].append(b)

    corner_toggle = 0

    for (cat, code, w, h), items in grouped.items():
        s1, s2 = slot_cache.get((w, h), slot_cache[(3, 3)])

        while items:
            b = items.pop(0)
            placed = False

            # Alternate target corner to keep both corner clusters evenly balanced
            target_corner = 1 if (corner_toggle % 2 == 0) else 2
            corner_toggle += 1

            p_slots = s1 if target_corner == 1 else s2
            s_slots = s2 if target_corner == 1 else s1

            # Try primary corner with generous buffer
            for sx, sy, _ in p_slots:
                if can_place(buffer_grid, sx, sy, w, h):
                    mark_grid(buffer_grid, sx, sy, w, h, True)
                    mark_grid(grid, sx, sy, w, h, True)
                    b_copy = b.copy()
                    b_copy["x"] = sx
                    b_copy["y"] = sy
                    placed_buildings.append(b_copy)
                    placed = True
                    break

            # Try secondary corner with generous buffer
            if not placed:
                for sx, sy, _ in s_slots:
                    if can_place(buffer_grid, sx, sy, w, h):
                        mark_grid(buffer_grid, sx, sy, w, h, True)
                        mark_grid(grid, sx, sy, w, h, True)
                        b_copy = b.copy()
                        b_copy["x"] = sx
                        b_copy["y"] = sy
                        placed_buildings.append(b_copy)
                        placed = True
                        break

            # Fallback with tighter buffer (directly outside text)
            if not placed:
                for sx, sy, _ in p_slots + s_slots:
                    if can_place(grid, sx, sy, w, h):
                        mark_grid(grid, sx, sy, w, h, True)
                        mark_grid(buffer_grid, sx, sy, w, h, True)
                        b_copy = b.copy()
                        b_copy["x"] = sx
                        b_copy["y"] = sy
                        placed_buildings.append(b_copy)
                        placed = True
                        break

            # Boundary absolute fallback
            if not placed:
                for y in range(0, GRID_SIZE - h + 1):
                    for x in range(0, GRID_SIZE - w + 1):
                        if can_place(grid, x, y, w, h):
                            mark_grid(grid, x, y, w, h, True)
                            mark_grid(buffer_grid, x, y, w, h, True)
                            b_copy = b.copy()
                            b_copy["x"] = x
                            b_copy["y"] = y
                            placed_buildings.append(b_copy)
                            placed = True
                            break
                    if placed:
                        break

            if not placed:
                unplaced_buildings.append(b)

    return {
        "th_level": th_level,
        "angle": angle,
        "total_required": len(th_info["building_inventory"]),
        "placed_count": len(placed_buildings),
        "unplaced_count": len(unplaced_buildings),
        "buildings": placed_buildings,
        "unplaced": unplaced_buildings,
    }
