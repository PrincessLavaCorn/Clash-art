"""
Town Hall database containing official wall counts, building inventories, and footprints
for Clash of Clans (TH1 - TH17) updated from official game data.
Grid dimensions: 44 x 44 tiles.
"""

GRID_SIZE = 44

BUILDING_DEFINITIONS = {
    "TH": {
        "name": "Town Hall",
        "size": [
            4,
            4
        ],
        "category": "core",
        "color": "#E67E22"
    },
    "CC": {
        "name": "Clan Castle",
        "size": [
            3,
            3
        ],
        "category": "core",
        "color": "#BDC3C7"
    },
    "CAMP": {
        "name": "Army Camp",
        "size": [
            4,
            4
        ],
        "category": "army",
        "color": "#E74C3C"
    },
    "BAR": {
        "name": "Barracks",
        "size": [
            3,
            3
        ],
        "category": "army",
        "color": "#C0392B"
    },
    "SBAR": {
        "name": "Squad Barracks",
        "size": [
            3,
            3
        ],
        "category": "army",
        "color": "#C0392B"
    },
    "DBAR": {
        "name": "Dark Barracks",
        "size": [
            3,
            3
        ],
        "category": "army",
        "color": "#8E44AD"
    },
    "LAB": {
        "name": "Laboratory",
        "size": [
            3,
            3
        ],
        "category": "army",
        "color": "#9B59B6"
    },
    "SF": {
        "name": "Spell Factory",
        "size": [
            3,
            3
        ],
        "category": "army",
        "color": "#3498DB"
    },
    "DSF": {
        "name": "Dark Spell Factory",
        "size": [
            3,
            3
        ],
        "category": "army",
        "color": "#2980B9"
    },
    "SMITH": {
        "name": "Blacksmith",
        "size": [
            3,
            3
        ],
        "category": "army",
        "color": "#D35400"
    },
    "PET": {
        "name": "Pet House",
        "size": [
            3,
            3
        ],
        "category": "army",
        "color": "#16A085"
    },
    "WORK": {
        "name": "Workshop",
        "size": [
            4,
            4
        ],
        "category": "army",
        "color": "#E67E22"
    },
    "BK": {
        "name": "Barbarian King",
        "size": [
            2,
            2
        ],
        "category": "hero",
        "color": "#F39C12"
    },
    "AQ": {
        "name": "Archer Queen",
        "size": [
            2,
            2
        ],
        "category": "hero",
        "color": "#9B59B6"
    },
    "GW": {
        "name": "Grand Warden",
        "size": [
            2,
            2
        ],
        "category": "hero",
        "color": "#3498DB"
    },
    "RC": {
        "name": "Royal Champion",
        "size": [
            2,
            2
        ],
        "category": "hero",
        "color": "#1ABC9C"
    },
    "MP": {
        "name": "Minion Prince",
        "size": [
            2,
            2
        ],
        "category": "hero",
        "color": "#8E44AD"
    },
    "DD": {
        "name": "Dragon Duke",
        "size": [
            2,
            2
        ],
        "category": "hero",
        "color": "#E67E22"
    },
    "HH": {
        "name": "Hero Hall",
        "size": [
            4,
            4
        ],
        "category": "hero",
        "color": "#8E44AD"
    },
    "GOLD_STO": {
        "name": "Gold Storage",
        "size": [
            3,
            3
        ],
        "category": "resource",
        "color": "#F1C40F"
    },
    "ELX_STO": {
        "name": "Elixir Storage",
        "size": [
            3,
            3
        ],
        "category": "resource",
        "color": "#E056FD"
    },
    "DE_STO": {
        "name": "Dark Elixir Storage",
        "size": [
            3,
            3
        ],
        "category": "resource",
        "color": "#34495E"
    },
    "GOLD_MINE": {
        "name": "Gold Mine",
        "size": [
            3,
            3
        ],
        "category": "resource",
        "color": "#F39C12"
    },
    "ELX_COLL": {
        "name": "Elixir Collector",
        "size": [
            3,
            3
        ],
        "category": "resource",
        "color": "#BE2EDD"
    },
    "DE_DRILL": {
        "name": "Dark Elixir Drill",
        "size": [
            3,
            3
        ],
        "category": "resource",
        "color": "#2C3E50"
    },
    "HHUT": {
        "name": "Helper Hut",
        "size": [
            3,
            3
        ],
        "category": "resource",
        "color": "#795548",
    },
    "HUT": {
        "name": "Builder's Hut",
        "size": [
            2,
            2
        ],
        "category": "defense",
        "color": "#795548"
    },
    "CANNON": {
        "name": "Cannon",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#7F8C8D"
    },
    "ARCH_TWR": {
        "name": "Archer Tower",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#27AE60"
    },
    "MORTAR": {
        "name": "Mortar",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#95A5A6"
    },
    "AIR_DEF": {
        "name": "Air Defense",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#C0392B"
    },
    "WIZ_TWR": {
        "name": "Wizard Tower",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#8E44AD"
    },
    "AIR_SWP": {
        "name": "Air Sweeper",
        "size": [
            2,
            2
        ],
        "category": "defense",
        "color": "#1ABC9C"
    },
    "TESLA": {
        "name": "Hidden Tesla",
        "size": [
            2,
            2
        ],
        "category": "defense",
        "color": "#3498DB"
    },
    "BOMB_TWR": {
        "name": "Bomb Tower",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#D35400"
    },
    "XBOW": {
        "name": "X-Bow",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#E67E22"
    },
    "INFERNO": {
        "name": "Inferno Tower",
        "size": [
            2,
            2
        ],
        "category": "defense",
        "color": "#E74C3C"
    },
    "EAGLE": {
        "name": "Eagle Artillery",
        "size": [
            4,
            4
        ],
        "category": "defense",
        "color": "#F39C12"
    },
    "SCATTER": {
        "name": "Scattershot",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#A29BFE"
    },
    "SPELL_TWR": {
        "name": "Spell Tower",
        "size": [
            2,
            2
        ],
        "category": "defense",
        "color": "#6C5CE7"
    },
    "MONOLITH": {
        "name": "Monolith",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#2D3436"
    },
    "RICOCHET": {
        "name": "Ricochet Cannon",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#636E72"
    },
    "MULTI_ARCH": {
        "name": "Multi-Archer Tower",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#00B894"
    },
    "FIRESPITTER": {
        "name": "Firespitter",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#E17055"
    },
    "CD": {
        "name": "Craftted Defense",
        "size": [
            3,
            3
        ],
        "category": "defense",
        "color": "#E17055"
    },
    "TRAP_BOMB": {
        "name": "Bomb",
        "size": [
            1,
            1
        ],
        "category": "trap",
        "color": "#636E72"
    },
    "TRAP_SPRING": {
        "name": "Spring Trap",
        "size": [
            1,
            1
        ],
        "category": "trap",
        "color": "#B2BEC3"
    },
    "TRAP_AIRBOMB": {
        "name": "Air Bomb",
        "size": [
            1,
            1
        ],
        "category": "trap",
        "color": "#D63031"
    },
    "TRAP_GIANT": {
        "name": "Giant Bomb",
        "size": [
            2,
            2
        ],
        "category": "trap",
        "color": "#2D3436"
    },
    "TRAP_SAM": {
        "name": "Seeking Air Mine",
        "size": [
            1,
            1
        ],
        "category": "trap",
        "color": "#1E272E"
    },
    "TRAP_SKEL": {
        "name": "Skeleton Trap",
        "size": [
            1,
            1
        ],
        "category": "trap",
        "color": "#DFE6E9"
    },
    "TRAP_TORNADO": {
        "name": "Tornado Trap",
        "size": [
            1,
            1
        ],
        "category": "trap",
        "color": "#74B9FF"
    }
}

TOWN_HALL_DATA = {
    1: {
        "walls": 0,
        "buildings": {
                "TH": 1,
                # "CC": 1,
                "CAMP": 1,
                "BAR": 1,
                "GOLD_STO": 1,
                "ELX_STO": 1,
                "GOLD_MINE": 1,
                "ELX_COLL": 1,
                "HUT": 5,
                "CANNON": 1
        }
},
    2: {
        "walls": 25,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 1,
                "BAR": 1,
                "GOLD_STO": 1,
                "ELX_STO": 1,
                "GOLD_MINE": 2,
                "ELX_COLL": 2,
                "HUT": 5,
                "CANNON": 2,
                "ARCH_TWR": 1
        }
},
    3: {
        "walls": 50,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 2,
                "BAR": 1,
                "LAB": 1,
                "GOLD_STO": 2,
                "ELX_STO": 2,
                "GOLD_MINE": 3,
                "ELX_COLL": 3,
                "HUT": 5,
                "CANNON": 2,
                "ARCH_TWR": 1,
                "MORTAR": 1,
                "TRAP_BOMB": 2
        }
},
    4: {
        "walls": 75,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 2,
                "BAR": 1,
                "LAB": 1,
                "HH": 1,
                "GOLD_STO": 2,
                "ELX_STO": 2,
                "GOLD_MINE": 4,
                "ELX_COLL": 4,
                "HUT": 5,
                "CANNON": 2,
                "ARCH_TWR": 2,
                "MORTAR": 1,
                "AIR_DEF": 1,
                "TRAP_BOMB": 2,
                "TRAP_SPRING": 2
        }
},
    5: {
        "walls": 100,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 3,
                "BAR": 1,
                "LAB": 1,
                "SF": 1,
                "HH": 1,
                "GOLD_STO": 2,
                "ELX_STO": 2,
                "GOLD_MINE": 5,
                "ELX_COLL": 5,
                "HUT": 5,
                "CANNON": 3,
                "ARCH_TWR": 3,
                "MORTAR": 1,
                "AIR_DEF": 1,
                "WIZ_TWR": 1,
                "TRAP_BOMB": 4,
                "TRAP_SPRING": 2,
                "TRAP_AIRBOMB": 2
        }
},
    6: {
        "walls": 125,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 3,
                "BAR": 1,
                "LAB": 1,
                "SF": 1,
                "HH": 1,
                "GOLD_STO": 2,
                "ELX_STO": 2,
                "GOLD_MINE": 6,
                "ELX_COLL": 6,
                "HUT": 5,
                "CANNON": 3,
                "ARCH_TWR": 3,
                "MORTAR": 2,
                "AIR_DEF": 2,
                "WIZ_TWR": 2,
                "AIR_SWP": 1,
                "TRAP_BOMB": 4,
                "TRAP_SPRING": 4,
                "TRAP_AIRBOMB": 2,
                "TRAP_GIANT": 1
        }
},
    7: {
        "walls": 175,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "BK": 1,
                "HH": 1,
                "GOLD_STO": 2,
                "ELX_STO": 2,
                "DE_STO": 1,
                "GOLD_MINE": 6,
                "ELX_COLL": 6,
                "DE_DRILL": 1,
                "HUT": 5,
                "CANNON": 5,
                "ARCH_TWR": 4,
                "MORTAR": 3,
                "AIR_DEF": 3,
                "WIZ_TWR": 2,
                "AIR_SWP": 1,
                "TESLA": 2,
                "TRAP_BOMB": 6,
                "TRAP_SPRING": 4,
                "TRAP_AIRBOMB": 2,
                "TRAP_GIANT": 2,
                "TRAP_SAM": 1
        }
},
    8: {
        "walls": 225,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "BK": 1,
                "HH": 1,
                "GOLD_STO": 3,
                "ELX_STO": 3,
                "DE_STO": 1,
                "GOLD_MINE": 6,
                "ELX_COLL": 6,
                "DE_DRILL": 2,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 5,
                "ARCH_TWR": 5,
                "MORTAR": 4,
                "AIR_DEF": 3,
                "WIZ_TWR": 3,
                "AIR_SWP": 1,
                "TESLA": 3,
                "BOMB_TWR": 1,
                "TRAP_BOMB": 6,
                "TRAP_SPRING": 6,
                "TRAP_AIRBOMB": 4,
                "TRAP_GIANT": 3,
                "TRAP_SAM": 2,
                "TRAP_SKEL": 2
        }
},
    9: {
        "walls": 250,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "BK": 1,
                "AQ": 1,
                # "MP": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 5,
                "ARCH_TWR": 6,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 4,
                "AIR_SWP": 2,
                "TESLA": 4,
                "BOMB_TWR": 1,
                "XBOW": 2,
                "TRAP_BOMB": 6,
                "TRAP_SPRING": 6,
                "TRAP_AIRBOMB": 4,
                "TRAP_GIANT": 4,
                "TRAP_SAM": 4,
                "TRAP_SKEL": 2
        }
},
    10: {
        "walls": 275,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "BK": 1,
                "AQ": 1,
                # "MP": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 6,
                "ARCH_TWR": 7,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 4,
                "AIR_SWP": 2,
                "TESLA": 4,
                "BOMB_TWR": 2,
                "XBOW": 3,
                "INFERNO": 2,
                "TRAP_BOMB": 6,
                "TRAP_SPRING": 6,
                "TRAP_AIRBOMB": 5,
                "TRAP_GIANT": 5,
                "TRAP_SAM": 5,
                "TRAP_SKEL": 3
        }
},
    11: {
        "walls": 300,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "BK": 1,
                "AQ": 1,
                "GW": 1,
                # "MP": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 7,
                "ARCH_TWR": 8,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 5,
                "AIR_SWP": 2,
                "TESLA": 4,
                "BOMB_TWR": 2,
                "XBOW": 4,
                "INFERNO": 2,
                "EAGLE": 1,
                "CD": 1,
                "TRAP_BOMB": 6,
                "TRAP_SPRING": 6,
                "TRAP_AIRBOMB": 5,
                "TRAP_GIANT": 5,
                "TRAP_SAM": 5,
                "TRAP_SKEL": 3,
                "TRAP_TORNADO": 1
        }
},
    12: {
        "walls": 300,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "WORK": 1,
                "BK": 1,
                "AQ": 1,
                "GW": 1,
                "MP": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 7,
                "ARCH_TWR": 8,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 5,
                "AIR_SWP": 2,
                "TESLA": 5,
                "BOMB_TWR": 2,
                "XBOW": 4,
                "INFERNO": 3,
                "EAGLE": 1,
                "CD": 1,
                "TRAP_BOMB": 6,
                "TRAP_SPRING": 8,
                "TRAP_AIRBOMB": 6,
                "TRAP_GIANT": 6,
                "TRAP_SAM": 6,
                "TRAP_SKEL": 3,
                "TRAP_TORNADO": 1
        }
},
    13: {
        "walls": 300,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "WORK": 1,
                "BK": 1,
                "AQ": 1,
                "GW": 1,
                "RC": 1,
                "MP": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 7,
                "ARCH_TWR": 8,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 5,
                "AIR_SWP": 2,
                "TESLA": 5,
                "BOMB_TWR": 2,
                "XBOW": 4,
                "INFERNO": 3,
                "EAGLE": 1,
                "SCATTER": 2,
                "CD": 1,
                "TRAP_BOMB": 7,
                "TRAP_SPRING": 9,
                "TRAP_AIRBOMB": 6,
                "TRAP_GIANT": 6,
                "TRAP_SAM": 7,
                "TRAP_SKEL": 3,
                "TRAP_TORNADO": 1
        }
},
    14: {
        "walls": 325,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "PET": 1,
                "WORK": 1,
                "BK": 1,
                "AQ": 1,
                "GW": 1,
                "RC": 1,
                "MP": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 7,
                "ARCH_TWR": 8,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 5,
                "AIR_SWP": 2,
                "TESLA": 5,
                "BOMB_TWR": 2,
                "XBOW": 4,
                "INFERNO": 3,
                "EAGLE": 1,
                "SCATTER": 2,
                "MONOLITH": 1,
                "CD": 1,
                "TRAP_BOMB": 8,
                "TRAP_SPRING": 9,
                "TRAP_AIRBOMB": 7,
                "TRAP_GIANT": 7,
                "TRAP_SAM": 8,
                "TRAP_SKEL": 4,
                "TRAP_TORNADO": 1
        }
},
    15: {
        "walls": 325,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "PET": 1,
                "WORK": 1,
                "BK": 1,
                "AQ": 1,
                "GW": 1,
                "RC": 1,
                "MP": 1,
                "DD": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 7,
                "ARCH_TWR": 8,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 5,
                "AIR_SWP": 2,
                "TESLA": 5,
                "BOMB_TWR": 2,
                "XBOW": 4,
                "INFERNO": 3,
                "EAGLE": 1,
                "SCATTER": 2,
                "SPELL_TWR": 2,
                "MONOLITH": 1,
                "CD": 1,
                "TRAP_BOMB": 8,
                "TRAP_SPRING": 9,
                "TRAP_AIRBOMB": 7,
                "TRAP_GIANT": 7,
                "TRAP_SAM": 8,
                "TRAP_SKEL": 4,
                "TRAP_TORNADO": 1
        }
},
    16: {
        "walls": 325,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "PET": 1,
                "WORK": 1,
                "BK": 1,
                "AQ": 1,
                "GW": 1,
                "RC": 1,
                "MP": 1,
                "DD": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "CANNON": 3,
                "ARCH_TWR": 4,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 5,
                "AIR_SWP": 2,
                "TESLA": 5,
                "BOMB_TWR": 2,
                "XBOW": 4,
                "INFERNO": 3,
                "EAGLE": 1,
                "SCATTER": 2,
                "SPELL_TWR": 2,
                "MONOLITH": 1,
                "RICOCHET": 2,
                "MULTI_ARCH": 2,
                "CD": 1,
                "TRAP_BOMB": 8,
                "TRAP_SPRING": 9,
                "TRAP_AIRBOMB": 7,
                "TRAP_GIANT": 7,
                "TRAP_SAM": 8,
                "TRAP_SKEL": 4,
                "TRAP_TORNADO": 1
        }
},
    17: {
        "walls": 350,
        "buildings": {
                "TH": 1,
                "CC": 1,
                "CAMP": 4,
                "BAR": 1,
                "SBAR": 1,
                "DBAR": 1,
                "LAB": 1,
                "SF": 1,
                "DSF": 1,
                "SMITH": 1,
                "PET": 1,
                "WORK": 1,
                "BK": 1,
                "AQ": 1,
                "GW": 1,
                "RC": 1,
                "MP": 1,
                "DD": 1,
                "HH": 1,
                "GOLD_STO": 4,
                "ELX_STO": 4,
                "DE_STO": 1,
                "GOLD_MINE": 7,
                "ELX_COLL": 7,
                "DE_DRILL": 3,
                "HHUT" : 1,
                "HUT": 5,
                "ARCH_TWR": 2,
                "MORTAR": 4,
                "AIR_DEF": 4,
                "WIZ_TWR": 5,
                "AIR_SWP": 2,
                "TESLA": 5,
                "BOMB_TWR": 2,
                "XBOW": 4,
                "INFERNO": 3,
                "SCATTER": 2,
                "SPELL_TWR": 2,
                "MONOLITH": 1,
                "RICOCHET": 3,
                "MULTI_ARCH": 3,
                "FIRESPITTER": 2,
                "CD": 1,
                "TRAP_BOMB": 8,
                "TRAP_SPRING": 9,
                "TRAP_AIRBOMB": 7,
                "TRAP_GIANT": 8,
                "TRAP_SAM": 9,
                "TRAP_SKEL": 4,
                "TRAP_TORNADO": 1
        }
},
}


def get_th_info(th_level: int):
    th = max(1, min(17, int(th_level)))
    data = TOWN_HALL_DATA.get(th, TOWN_HALL_DATA[17])
    
    building_list = []
    for code, count in data["buildings"].items():
        meta = BUILDING_DEFINITIONS.get(code, {"name": code, "size": [3, 3], "category": "defense", "color": "#888"})
        for i in range(count):
            building_list.append({
                "id": f"{code}_{i+1}",
                "code": code,
                "name": meta["name"],
                "width": meta["size"][0],
                "height": meta["size"][1],
                "category": meta["category"],
                "color": meta["color"],
            })
    
    category_order = {"core": 1, "hero": 2, "army": 3, "defense": 4, "resource": 5, "trap": 6}
    building_list.sort(key=lambda b: (category_order.get(b["category"], 9), -(b["width"] * b["height"]), b["code"]))
    
    return {
        "th_level": th,
        "max_walls": data["walls"],
        "total_buildings": len(building_list),
        "building_inventory": building_list,
    }
