/**
 * App Controller
 * Handles user input, API communication, and updates UI & Canvas.
 */

document.addEventListener('DOMContentLoaded', () => {
  const canvas = new VillageCanvas('villageCanvas');

  // UI Elements
  const inputText = document.getElementById('inputText');
  const btnGenerate = document.getElementById('btnGenerate');
  const selectTH = document.getElementById('selectTH');
  const selectFont = document.getElementById('selectFont');
  const btnUploadFont = document.getElementById('btnUploadFont');
  const fontFileInput = document.getElementById('fontFileInput');
  const rotButtons = document.querySelectorAll('.rot-btn');
  const layerPills = document.querySelectorAll('.layer-pill');
  
  const btnViewIso = document.getElementById('btnViewIso');
  const btnView2D = document.getElementById('btnView2D');
  const quickToggleView = document.getElementById('quickToggleView');
  const btnZoomIn = document.getElementById('btnZoomIn');
  const btnZoomOut = document.getElementById('btnZoomOut');
  const btnResetView = document.getElementById('btnResetView');
  
  const thBadge = document.getElementById('thBadge');
  const wallBadge = document.getElementById('wallBadge');
  const coordsHover = document.getElementById('coordsHover');
  const hoverTileText = document.getElementById('hoverTileText');
  const hoverBuildingText = document.getElementById('hoverBuildingText');
  const wallStatText = document.getElementById('wallStatText');
  const buildingCountStatus = document.getElementById('buildingCountStatus');
  
  const btnDownloadBlueprint = document.getElementById('btnDownloadBlueprint');
  const btnExportJSON = document.getElementById('btnExportJSON');

  let currentAngle = 45;
  let currentBaseData = null;

  // Hover Inspector Callback
  canvas.onHoverCallback = (x, y, isWall, building) => {
    if (x === null || y === null) {
      coordsHover.textContent = 'Tile: (--, --)';
      hoverTileText.textContent = 'Move cursor over grid';
      hoverBuildingText.textContent = 'None';
      return;
    }

    // CoC in-game 1-indexed coordinates
    const inGameX = x + 1;
    const inGameY = y + 1;
    coordsHover.textContent = `Tile: (${inGameX}, ${inGameY})`;
    hoverTileText.textContent = `Tile (${inGameX}, ${inGameY})`;

    if (isWall) {
      hoverBuildingText.textContent = `Wall Segment [1x1]`;
    } else if (building) {
      hoverBuildingText.textContent = `${building.name} [${building.width}x${building.height}] at (${building.x + 1}, ${building.y + 1})`;
    } else {
      hoverBuildingText.textContent = `Empty Grassland`;
    }
  };

  // Fetch and update base
  async function generateBase() {
    const text = inputText.value.trim() || 'COC';
    const thLevel = parseInt(selectTH.value, 10);
    const fontId = selectFont.value;

    btnGenerate.style.transform = 'rotate(180deg)';
    setTimeout(() => { btnGenerate.style.transform = 'none'; }, 200);

    try {
      const response = await fetch('/api/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          text: text,
          th_level: thLevel,
          font: fontId,
          angle: currentAngle,
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to generate base layout');
      }

      const data = await response.json();
      currentBaseData = data;

      // Update badges & stats
      thBadge.textContent = `TH ${data.th_level}`;
      wallBadge.textContent = `${data.wall_count} / ${data.target_walls} WALLS`;
      wallStatText.textContent = `${data.wall_count} / ${data.target_walls} (100% Used)`;
      buildingCountStatus.textContent = `${data.building_count} Buildings`;

      // Update Canvas
      canvas.setData(data.walls, data.buildings);

    } catch (err) {
      console.error(err);
      alert('Error generating base layout: ' + err.message);
    }
  }

  // Load available fonts from server
  async function loadFonts() {
    try {
      const res = await fetch('/api/fonts');
      if (res.ok) {
        const fonts = await res.json();
        const currentVal = selectFont.value;
        selectFont.innerHTML = '';
        fonts.forEach(f => {
          const opt = document.createElement('option');
          opt.value = f.id;
          opt.textContent = f.name;
          if (f.id === currentVal || f.id.toLowerCase().includes('supercell')) {
            opt.selected = true;
          }
          selectFont.appendChild(opt);
        });
      }
    } catch (err) {
      console.warn('Could not load fonts dynamically:', err);
    }
  }

  // Upload custom font
  btnUploadFont.addEventListener('click', () => {
    fontFileInput.click();
  });

  fontFileInput.addEventListener('change', async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append('font', file);

    try {
      const res = await fetch('/api/upload_font', {
        method: 'POST',
        body: formData,
      });

      if (res.ok) {
        const data = await res.json();
        await loadFonts();
        selectFont.value = data.font_id;
        generateBase();
      } else {
        alert('Failed to upload font.');
      }
    } catch (err) {
      alert('Upload error: ' + err.message);
    }
  });

  // Event Listeners
  btnGenerate.addEventListener('click', generateBase);
  inputText.addEventListener('keyup', (e) => {
    if (e.key === 'Enter') generateBase();
  });

  selectTH.addEventListener('change', generateBase);
  selectFont.addEventListener('change', generateBase);

  // Rotation Buttons
  rotButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      rotButtons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      currentAngle = parseFloat(btn.dataset.angle);
      generateBase();
    });
  });

  // Layer Pills
  layerPills.forEach(pill => {
    pill.addEventListener('click', () => {
      layerPills.forEach(p => p.classList.remove('active'));
      pill.classList.add('active');
      canvas.setLayer(pill.dataset.layer);
    });
  });

  // View Switchers
  btnViewIso.addEventListener('click', () => {
    btnViewIso.classList.add('active');
    btnView2D.classList.remove('active');
    canvas.setViewMode('iso');
  });

  btnView2D.addEventListener('click', () => {
    btnView2D.classList.add('active');
    btnViewIso.classList.remove('active');
    canvas.setViewMode('2d');
  });

  quickToggleView.addEventListener('click', () => {
    if (canvas.viewMode === 'iso') {
      btnView2D.click();
      quickToggleView.textContent = '3D ISO VIEW';
    } else {
      btnViewIso.click();
      quickToggleView.textContent = 'BLUEPRINT VIEW';
    }
  });

  // Zoom / Pan
  btnZoomIn.addEventListener('click', () => {
    canvas.zoom = Math.min(3.5, canvas.zoom * 1.15);
    canvas.render();
  });

  btnZoomOut.addEventListener('click', () => {
    canvas.zoom = Math.max(0.3, canvas.zoom * 0.85);
    canvas.render();
  });

  btnResetView.addEventListener('click', () => {
    canvas.resetView();
  });

  // Export Blueprint PNG
  btnDownloadBlueprint.addEventListener('click', () => {
    if (!currentBaseData) return;
    canvas.exportBlueprint(selectTH.value, inputText.value.trim() || 'COC');
  });

  // Export Coordinates TXT
  btnExportJSON.addEventListener('click', () => {
    if (!currentBaseData) return;
    let txt = `====================================================\n`;
    txt += ` CLASH OF CLANS BASE BLUEPRINT COORDINATES\n`;
    txt += ` Town Hall Level: ${currentBaseData.th_level}\n`;
    txt += ` Custom Wall Art: "${currentBaseData.text}"\n`;
    txt += ` Total Walls: ${currentBaseData.wall_count} / ${currentBaseData.target_walls}\n`;
    txt += ` Total Buildings: ${currentBaseData.building_count}\n`;
    txt += ` Coordinates are 1-indexed (1 to 44) matching CoC tiles.\n`;
    txt += `====================================================\n\n`;

    txt += `--- WALL SEGMENTS (${currentBaseData.walls.length}) ---\n`;
    currentBaseData.walls.forEach((w, i) => {
      txt += `Wall #${i + 1}: (${w.x + 1}, ${w.y + 1})\n`;
    });

    txt += `\n--- BUILDINGS (${currentBaseData.buildings.length}) ---\n`;
    currentBaseData.buildings.forEach((b) => {
      txt += `${b.name} [${b.width}x${b.height}]: Position (${b.x + 1}, ${b.y + 1})\n`;
    });

    const blob = new Blob([txt], { type: 'text/plain;charset=utf-8' });
    const link = document.createElement('a');
    link.download = `coc_coords_th${selectTH.value}_${(inputText.value || 'coc').toLowerCase()}.txt`;
    link.href = URL.createObjectURL(blob);
    link.click();
  });

  // Initial load
  loadFonts();
  generateBase();
});
