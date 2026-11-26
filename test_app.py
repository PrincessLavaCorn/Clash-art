"""
End-to-End Test Suite for CoC Wall & Base Crafter.
Tests Town Hall data, text-to-wall engine, builder layout engine, and HTTP API endpoints.
"""

import sys
import math
import threading
import time
import urllib.request
import json
from core.th_data import get_th_info, TOWN_HALL_DATA
from core.text_engine import generate_wall_art, get_available_fonts
from core.builder_engine import place_buildings_progress_style
from app import run_server


def test_th_data():
    print("[1/4] Testing Town Hall data...")
    for th in range(1, 18):
        info = get_th_info(th)
        assert info["th_level"] == th
        assert info["max_walls"] == TOWN_HALL_DATA[th]["walls"]
        assert len(info["building_inventory"]) > 0
    print("  ✓ All TH 1-17 configurations verified.")


def test_wall_art_engine():
    print("[2/4] Testing Text-to-Wall engine (All walls utilized)...")
    test_cases = [
        ("COC", 350, -45.0),
        ("PEKKA", 325, 0.0),
        ("TITAN", 300, 45.0),
        ("WAR", 250, -45.0),
        ("A", 175, 0.0),
    ]
    for text, target, angle in test_cases:
        res = generate_wall_art(text, target, angle=angle)
        assert res["wall_count"] == target, f"Target {target} mismatch: got {res['wall_count']}"
        assert len(res["walls"]) == target
        for w in res["walls"]:
            assert 0 <= w["x"] < 44 and 0 <= w["y"] < 44, f"Wall {w} out of 44x44 bounds"
        print(f"  ✓ Word '{text}' at {angle}°: utilized exactly {res['wall_count']}/{target} walls.")


def test_building_placement():
    print("[3/4] Testing Option A Building Placement (Corner Clumping)...")
    for th in [7, 9, 11, 14, 17]:
        for angle in [45.0, -45.0]:
            info = get_th_info(th)
            walls_res = generate_wall_art("COC", info["max_walls"], angle=angle)
            b_res = place_buildings_progress_style(th, walls_res["walls"], angle=angle)
            assert b_res["unplaced_count"] == 0, f"TH{th} at {angle}° had {b_res['unplaced_count']} unplaced buildings!"
            assert b_res["placed_count"] == b_res["total_required"]

            # Verify no collisions with walls
            wall_coords = set((w["x"], w["y"]) for w in walls_res["walls"])
            occupied_cells = set()
            
            # Verify corner clumping
            c1 = (0, 0) if angle >= 0 else (43, 0)
            c2 = (43, 43) if angle >= 0 else (0, 43)
            c1_count = 0
            c2_count = 0

            for b in b_res["buildings"]:
                bx, by, bw, bh = b["x"], b["y"], b["width"], b["height"]
                assert 0 <= bx and bx + bw <= 44, f"Building {b['name']} exceeds X bounds: {bx}+{bw}"
                assert 0 <= by and by + bh <= 44, f"Building {b['name']} exceeds Y bounds: {by}+{bh}"
                
                cx = bx + bw / 2.0
                cy = by + bh / 2.0
                d1 = math.hypot(cx - c1[0], cy - c1[1])
                d2 = math.hypot(cx - c2[0], cy - c2[1])
                if d1 < d2:
                    c1_count += 1
                else:
                    c2_count += 1

                for dy in range(bh):
                    for dx in range(bw):
                        cell = (bx + dx, by + dy)
                        assert cell not in wall_coords, f"Building {b['name']} overlaps wall at {cell}"
                        assert cell not in occupied_cells, f"Building {b['name']} overlaps another building at {cell}"
                        occupied_cells.add(cell)

            assert c1_count > 0 and c2_count > 0, f"TH{th} at {angle}°: Corner clumping failed! (C1: {c1_count}, C2: {c2_count})"
            print(f"  ✓ TH{th} at {angle}°: 100% placed ({b_res['placed_count']} buildings), Clumped: {c1_count} in Corner 1 / {c2_count} in Corner 2, 0 collisions.")


def test_http_api():
    print("[4/4] Testing HTTP Server API endpoints...")
    server_thread = threading.Thread(target=run_server, kwargs={"port": 5055, "auto_open": False}, daemon=True)
    server_thread.start()
    time.sleep(1.0)

    base_url = "http://127.0.0.1:5055"

    # Test GET /
    with urllib.request.urlopen(f"{base_url}/") as res:
        assert res.status == 200
        html = res.read().decode("utf-8")
        assert "COC WALL" in html

    # Test GET /api/fonts
    with urllib.request.urlopen(f"{base_url}/api/fonts") as res:
        assert res.status == 200
        fonts = json.loads(res.read().decode("utf-8"))
        assert len(fonts) > 0
        print(f"  ✓ Fonts endpoint returned {len(fonts)} available fonts.")

    # Test POST /api/generate
    post_data = json.dumps({"text": "CHIEF", "th_level": 15, "angle": -45.0}).encode("utf-8")
    req = urllib.request.Request(f"{base_url}/api/generate", data=post_data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as res:
        assert res.status == 200
        data = json.loads(res.read().decode("utf-8"))
        assert data["text"] == "CHIEF"
        assert data["th_level"] == 15
        assert data["wall_count"] == 325
        assert data["unplaced_count"] == 0
        print(f"  ✓ API generation returned full layout: {data['wall_count']} walls, {data['building_count']} buildings.")

    print("  ✓ All API endpoints verified.")


if __name__ == "__main__":
    print("========================================")
    print("Running Full Verification Test Suite...")
    print("========================================")
    test_th_data()
    test_wall_art_engine()
    test_building_placement()
    test_http_api()
    print("========================================")
    print("🎉 ALL TESTS PASSED SUCCESSFULLY! 🎉")
    print("========================================")
