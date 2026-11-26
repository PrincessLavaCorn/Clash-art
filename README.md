# Clash of Clans Wall & Base Crafter

A custom base and wall design application for Clash of Clans, inspired by CoC Wall Crafter.

![Screenshot](web/screenshot_placeholder.png)

## ✨ Key Features

1. **"Use All Walls" Text Engine**:
   - Automatically adapts font scale, stroke thickness, and density so that **100% of your Town Hall's walls are utilized**.
   - Includes authentic **Supercell-Magic (Clash)** font, **Impact**, and **Arial Black** presets.
   - **Upload Custom Font**: Supports any `.ttf` or `.otf` font file on your machine.
   - **Rotation**: Full support for diagonal isometric alignment (`-45°` / `+45°`), horizontal (`0°`), and vertical (`90°`).

2. **Town Hall Database (TH 1 to TH 17)**:
   - Contains official maximum wall counts and authentic building inventories and dimensions for every Town Hall level.

3. **Premium Builder Layout (Option A - Progress Base)**:
   - Symmetrically arranges all remaining buildings (Town Hall, Army Camps 5x5, Clan Castle, Heroes, Defenses, Storages, Traps) neatly outside your custom wall art.
   - Guaranteed collision-free with dedicated buffer spacing so your text stands out in the spotlight.

4. **Visual Build Guide & Interactive Canvas**:
   - **3D Isometric View**: Displays the battlefield in authentic Clash isometric projection with 3D raised structures and golden wall pillars.
   - **2D Blueprint Grid View**: Displays an orthogonal 44x44 grid with quadrant marks and 1–44 coordinates along both axes.
   - **Live Tile Inspector**: Hover over any tile to see its exact in-game coordinate `(X, Y)` and what building or wall is placed there.
   - **Layer Toggles**: View `[ALL]`, `[WALLS ONLY]`, or `[BUILDINGS ONLY]`.
   - **High-Res Blueprint Export (PNG)**: One-click export of a crisp 2000x2000 PNG with marked coordinates and legend for easy building in-game.
   - **Coordinates Export (TXT)**: Export a clean list of all wall and building tile positions.

---

## 🚀 How to Run

### Method 1: Double-Click
Double-click **`run.bat`** in the project folder.

### Method 2: Command Line
```powershell
python main.py
```
Or with specific port / no auto-browser:
```powershell
python app.py 5000
```
Then open [http://localhost:5000](http://localhost:5000) in your browser.

---

## 📁 Project Structure

```
Clash-art/
├── app.py                # Lightweight Python HTTP server & API
├── main.py               # Application launcher
├── run.bat               # Windows 1-click launcher
├── test_app.py           # Verification test suite
├── core/
│   ├── th_data.py        # Town Hall database (TH1-TH17), footprints & counts
│   ├── text_engine.py    # Text-to-wall auto-fitting & rasterization engine
│   ├── builder_engine.py # Option A symmetrical progress base placement engine
│   └── fonts/            # Built-in fonts (Supercell-Magic, Impact, etc.)
└── web/
    ├── index.html        # Clash-themed user interface
    ├── style.css         # Dark volcanic / gold styling
    ├── canvas.js         # Isometric 3D & 2D Blueprint canvas renderer
    └── app.js            # Frontend logic and API integration
```
