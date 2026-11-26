import json

def update():
    with open('core/coc_official_data.json', 'r', encoding='utf-8') as f:
        raw = json.load(f)

    code_map = {
        'town-hall': ('TH', 'core', '#E67E22'),
        'clan-castle': ('CC', 'core', '#BDC3C7'),
        'army-camp': ('CAMP', 'army', '#E74C3C'),
        'barracks': ('BAR', 'army', '#C0392B'),
        'squad-barracks': ('SBAR', 'army', '#C0392B'),
        'dark-barracks': ('DBAR', 'army', '#8E44AD'),
        'laboratory': ('LAB', 'army', '#9B59B6'),
        'spell-factory': ('SF', 'army', '#3498DB'),
        'dark-spell-factory': ('DSF', 'army', '#2980B9'),
        'blacksmith': ('SMITH', 'army', '#D35400'),
        'pet-house': ('PET', 'army', '#16A085'),
        'workshop': ('WORK', 'army', '#E67E22'),
        'barbarian-king': ('BK', 'hero', '#F39C12'),
        'archer-queen': ('AQ', 'hero', '#9B59B6'),
        'grand-warden': ('GW', 'hero', '#3498DB'),
        'royal-champion': ('RC', 'hero', '#1ABC9C'),
        'minion-prince': ('MP', 'hero', '#8E44AD'),
        'dragon-duke': ('DD', 'hero', '#E67E22'),
        'hero-hall': ('HH', 'hero', '#8E44AD'),
        'gold-storage': ('GOLD_STO', 'resource', '#F1C40F'),
        'elixir-storage': ('ELX_STO', 'resource', '#E056FD'),
        'dark-elixir-storage': ('DE_STO', 'resource', '#34495E'),
        'gold-mine': ('GOLD_MINE', 'resource', '#F39C12'),
        'elixir-collector': ('ELX_COLL', 'resource', '#BE2EDD'),
        'dark-elixir-drill': ('DE_DRILL', 'resource', '#2C3E50'),
        'builders-hut': ('HUT', 'defense', '#795548'),
        'cannon': ('CANNON', 'defense', '#7F8C8D'),
        'archer-tower': ('ARCH_TWR', 'defense', '#27AE60'),
        'mortar': ('MORTAR', 'defense', '#95A5A6'),
        'air-defense': ('AIR_DEF', 'defense', '#C0392B'),
        'wizard-tower': ('WIZ_TWR', 'defense', '#8E44AD'),
        'air-sweeper': ('AIR_SWP', 'defense', '#1ABC9C'),
        'hidden-tesla': ('TESLA', 'defense', '#3498DB'),
        'bomb-tower': ('BOMB_TWR', 'defense', '#D35400'),
        'x-bow': ('XBOW', 'defense', '#E67E22'),
        'inferno-tower': ('INFERNO', 'defense', '#E74C3C'),
        'eagle-artillery': ('EAGLE', 'defense', '#F39C12'),
        'scattershot': ('SCATTER', 'defense', '#A29BFE'),
        'spell-tower': ('SPELL_TWR', 'defense', '#6C5CE7'),
        'monolith': ('MONOLITH', 'defense', '#2D3436'),
        'ricochet-cannon': ('RICOCHET', 'defense', '#636E72'),
        'multi-archer-tower': ('MULTI_ARCH', 'defense', '#00B894'),
        'firespitter': ('FIRESPITTER', 'defense', '#E17055'),
        'bomb': ('TRAP_BOMB', 'trap', '#636E72'),
        'spring-trap': ('TRAP_SPRING', 'trap', '#B2BEC3'),
        'air-bomb': ('TRAP_AIRBOMB', 'trap', '#D63031'),
        'giant-bomb': ('TRAP_GIANT', 'trap', '#2D3436'),
        'seeking-air-mine': ('TRAP_SAM', 'trap', '#1E272E'),
        'skeleton-trap': ('TRAP_SKEL', 'trap', '#DFE6E9'),
        'tornado-trap': ('TRAP_TORNADO', 'trap', '#74B9FF'),
    }

    custom_names = {
        'SBAR': 'Squad Barracks',
        'DD': 'Dragon Duke',
        'HH': 'Hero Hall',
        'TH': 'Town Hall',
    }

    defs = {}
    for k, (code, cat, color) in code_map.items():
        v = raw.get(k, {})
        name = custom_names.get(code, v.get('name', code))
        size_str = v.get('size')
        if code in ['TH', 'HH', 'WORK']:
            w, h = 4, 4
        elif code == 'CAMP':
            w, h = 4, 4
        elif code == 'SBAR':
            w, h = 3, 3
        elif size_str:
            w, h = map(int, size_str.split('x'))
        elif cat == 'hero':
            w, h = 2, 2
        else:
            w, h = 3, 3
        defs[code] = {'name': name, 'size': [w, h], 'category': cat, 'color': color}

    wall_counts = {}
    for entry in raw.get('wall', {}).get('availablePerTownHall', []):
        wall_counts[entry['townHallLevel']] = entry.get('count', 0)
    if 17 in wall_counts and wall_counts[17] < 350:
        wall_counts[17] = 350

    th_data = {}
    for th in range(1, 18):
        walls = wall_counts.get(th, 0)
        b_dict = {'TH': 1}
        for k, (code, cat, color) in code_map.items():
            if cat == 'hero':
                if k == 'barbarian-king' and th >= 7: b_dict[code] = 1
                elif k == 'archer-queen' and th >= 9: b_dict[code] = 1
                elif k == 'minion-prince' and th >= 9: b_dict[code] = 1
                elif k == 'grand-warden' and th >= 11: b_dict[code] = 1
                elif k == 'royal-champion' and th >= 13: b_dict[code] = 1
                elif k == 'dragon-duke' and th >= 15: b_dict[code] = 1
                elif k == 'hero-hall' and th >= 4: b_dict[code] = 1
            elif code == 'SBAR':
                if th >= 8: b_dict['SBAR'] = 1
            elif code != 'TH':
                for entry in raw.get(k, {}).get('availablePerTownHall', []):
                    if entry['townHallLevel'] == th:
                        cnt = entry.get('countAfterMerges', entry.get('count', 0))
                        if cnt > 0:
                            b_dict[code] = cnt
        th_data[th] = {'walls': walls, 'buildings': b_dict}

    int_th_data = "{\n"
    for th in range(1, 18):
        int_th_data += f"    {th}: {json.dumps(th_data[th], indent=8).strip()},\n"
    int_th_data += "}"

    content = f'''"""
Town Hall database containing official wall counts, building inventories, and footprints
for Clash of Clans (TH1 - TH17) updated from official game data.
Grid dimensions: 44 x 44 tiles.
"""

GRID_SIZE = 44

BUILDING_DEFINITIONS = {json.dumps(defs, indent=4)}

TOWN_HALL_DATA = {int_th_data}


def get_th_info(th_level: int):
    th = max(1, min(17, int(th_level)))
    data = TOWN_HALL_DATA.get(th, TOWN_HALL_DATA[17])
    
    building_list = []
    for code, count in data["buildings"].items():
        meta = BUILDING_DEFINITIONS.get(code, {{"name": code, "size": [3, 3], "category": "defense", "color": "#888"}})
        for i in range(count):
            building_list.append({{
                "id": f"{{code}}_{{i+1}}",
                "code": code,
                "name": meta["name"],
                "width": meta["size"][0],
                "height": meta["size"][1],
                "category": meta["category"],
                "color": meta["color"],
            }})
    
    category_order = {{"core": 1, "hero": 2, "army": 3, "defense": 4, "resource": 5, "trap": 6}}
    building_list.sort(key=lambda b: (category_order.get(b["category"], 9), -(b["width"] * b["height"]), b["code"]))
    
    return {{
        "th_level": th,
        "max_walls": data["walls"],
        "total_buildings": len(building_list),
        "building_inventory": building_list,
    }}
'''
    with open('core/th_data.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully written core/th_data.py!")

if __name__ == '__main__':
    update()
