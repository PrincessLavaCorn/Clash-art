/**
 * Clash Village Canvas Renderer
 * Supports Isometric 3D Clash perspective and 2D Orthogonal Blueprint view,
 * with zoom, pan, hover inspection, depth sorting, and high-res export.
 */

class VillageCanvas {
  constructor(canvasId) {
    this.canvas = document.getElementById(canvasId);
    this.ctx = this.canvas.getContext('2d');
    this.wrapper = this.canvas.parentElement;

    this.gridSize = 44;
    this.viewMode = 'iso'; // 'iso' or '2d'
    this.activeLayer = 'all'; // 'all', 'walls', 'buildings'

    // State data
    this.walls = [];
    this.buildings = [];
    this.wallSet = new Set();
    this.buildingGrid = {}; // key: "x,y" -> building obj

    // Transform state
    this.zoom = 1.0;
    this.panX = 0;
    this.panY = 0;
    this.isDragging = false;
    this.lastMouseX = 0;
    this.lastMouseY = 0;
    this.hoverTile = null;

    // Dimensions
    this.resize();
    window.addEventListener('resize', () => this.resize());

    // Event listeners
    this.setupEvents();
    this.resetView();
  }

  resize() {
    this.width = this.wrapper.clientWidth;
    this.height = this.wrapper.clientHeight;
    this.canvas.width = this.width * window.devicePixelRatio;
    this.canvas.height = this.height * window.devicePixelRatio;
    this.ctx.scale(window.devicePixelRatio, window.devicePixelRatio);
    this.render();
  }

  setData(walls, buildings) {
    this.walls = walls || [];
    this.buildings = buildings || [];

    this.wallSet = new Set(this.walls.map(w => `${w.x},${w.y}`));
    this.buildingGrid = {};
    for (const b of this.buildings) {
      for (let dy = 0; dy < b.height; dy++) {
        for (let dx = 0; dx < b.width; dx++) {
          this.buildingGrid[`${b.x + dx},${b.y + dy}`] = b;
        }
      }
    }
    this.render();
  }

  setViewMode(mode) {
    this.viewMode = mode;
    this.resetView();
  }

  setLayer(layer) {
    this.activeLayer = layer;
    this.render();
  }

  resetView() {
    if (this.viewMode === 'iso') {
      this.zoom = 0.95;
      this.panX = this.width / 2;
      this.panY = this.height / 2 - 20;
    } else {
      this.zoom = 1.0;
      this.panX = this.width / 2;
      this.panY = this.height / 2;
    }
    this.render();
  }

  setupEvents() {
    this.canvas.addEventListener('mousedown', (e) => {
      this.isDragging = true;
      this.lastMouseX = e.clientX;
      this.lastMouseY = e.clientY;
    });

    window.addEventListener('mousemove', (e) => {
      if (this.isDragging) {
        const dx = e.clientX - this.lastMouseX;
        const dy = e.clientY - this.lastMouseY;
        this.panX += dx;
        this.panY += dy;
        this.lastMouseX = e.clientX;
        this.lastMouseY = e.clientY;
        this.render();
      } else {
        const rect = this.canvas.getBoundingClientRect();
        const mx = e.clientX - rect.left;
        const my = e.clientY - rect.top;
        this.handleHover(mx, my);
      }
    });

    window.addEventListener('mouseup', () => {
      this.isDragging = false;
    });

    this.canvas.addEventListener('wheel', (e) => {
      e.preventDefault();
      const zoomFactor = e.deltaY < 0 ? 1.12 : 0.89;
      this.zoom = Math.max(0.3, Math.min(3.5, this.zoom * zoomFactor));
      this.render();
    });
  }

  handleHover(mx, my) {
    const tile = this.screenToTile(mx, my);
    if (tile && tile.x >= 0 && tile.x < this.gridSize && tile.y >= 0 && tile.y < this.gridSize) {
      if (!this.hoverTile || this.hoverTile.x !== tile.x || this.hoverTile.y !== tile.y) {
        this.hoverTile = tile;
        this.render();
        if (this.onHoverCallback) {
          const isWall = this.wallSet.has(`${tile.x},${tile.y}`);
          const building = this.buildingGrid[`${tile.x},${tile.y}`];
          this.onHoverCallback(tile.x, tile.y, isWall, building);
        }
      }
    } else if (this.hoverTile !== null) {
      this.hoverTile = null;
      this.render();
      if (this.onHoverCallback) {
        this.onHoverCallback(null, null, false, null);
      }
    }
  }

  screenToTile(sx, sy) {
    if (this.viewMode === 'iso') {
      const tileW = 28 * this.zoom;
      const tileH = 14 * this.zoom;
      const dx = sx - this.panX;
      const dy = sy - this.panY;
      const x = Math.floor((dx / (tileW / 2) + dy / (tileH / 2)) / 2 + this.gridSize / 2);
      const y = Math.floor((dy / (tileH / 2) - dx / (tileW / 2)) / 2 + this.gridSize / 2);
      return { x, y };
    } else {
      const cellSize = 13 * this.zoom;
      const totalSize = this.gridSize * cellSize;
      const startX = this.panX - totalSize / 2;
      const startY = this.panY - totalSize / 2;
      const x = Math.floor((sx - startX) / cellSize);
      const y = Math.floor((sy - startY) / cellSize);
      return { x, y };
    }
  }

  tileToScreen(x, y) {
    if (this.viewMode === 'iso') {
      const tileW = 28 * this.zoom;
      const tileH = 14 * this.zoom;
      const cx = x - this.gridSize / 2;
      const cy = y - this.gridSize / 2;
      const sx = this.panX + (cx - cy) * (tileW / 2);
      const sy = this.panY + (cx + cy) * (tileH / 2);
      return { sx, sy, tileW, tileH };
    } else {
      const cellSize = 13 * this.zoom;
      const totalSize = this.gridSize * cellSize;
      const startX = this.panX - totalSize / 2;
      const startY = this.panY - totalSize / 2;
      const sx = startX + x * cellSize;
      const sy = startY + y * cellSize;
      return { sx, sy, cellSize };
    }
  }

  render() {
    const ctx = this.ctx;
    ctx.clearRect(0, 0, this.width, this.height);

    if (this.viewMode === 'iso') {
      this.renderIsometric(ctx);
    } else {
      this.renderBlueprint2D(ctx);
    }
  }

  // --- Isometric View Rendering ---
  renderIsometric(ctx) {
    const tileW = 28 * this.zoom;
    const tileH = 14 * this.zoom;

    // 1. Draw base ground platform (layered diamond)
    ctx.save();
    const topPt = this.tileToScreen(0, 0);
    const rightPt = this.tileToScreen(this.gridSize, 0);
    const bottomPt = this.tileToScreen(this.gridSize, this.gridSize);
    const leftPt = this.tileToScreen(0, this.gridSize);

    // Platform base drop shadow / cliff
    ctx.beginPath();
    ctx.moveTo(leftPt.sx, leftPt.sy);
    ctx.lineTo(bottomPt.sx, bottomPt.sy);
    ctx.lineTo(bottomPt.sx, bottomPt.sy + 24 * this.zoom);
    ctx.lineTo(leftPt.sx, leftPt.sy + 24 * this.zoom);
    ctx.closePath();
    ctx.fillStyle = '#1c2430';
    ctx.fill();

    ctx.beginPath();
    ctx.moveTo(bottomPt.sx, bottomPt.sy);
    ctx.lineTo(rightPt.sx, rightPt.sy);
    ctx.lineTo(rightPt.sx, rightPt.sy + 24 * this.zoom);
    ctx.lineTo(bottomPt.sx, bottomPt.sy + 24 * this.zoom);
    ctx.closePath();
    ctx.fillStyle = '#161d27';
    ctx.fill();

    // Ground tile grid
    for (let y = 0; y < this.gridSize; y++) {
      for (let x = 0; x < this.gridSize; x++) {
        const { sx, sy } = this.tileToScreen(x, y);
        ctx.beginPath();
        ctx.moveTo(sx, sy);
        ctx.lineTo(sx + tileW / 2, sy + tileH / 2);
        ctx.lineTo(sx, sy + tileH);
        ctx.lineTo(sx - tileW / 2, sy + tileH / 2);
        ctx.closePath();

        const isEven = (x + y) % 2 === 0;
        ctx.fillStyle = isEven ? '#2d3748' : '#2b3445';
        ctx.fill();

        ctx.strokeStyle = '#222a38';
        ctx.lineWidth = 0.5;
        ctx.stroke();
      }
    }

    // Hover indicator on ground
    if (this.hoverTile && this.hoverTile.x >= 0 && this.hoverTile.x < this.gridSize && this.hoverTile.y >= 0 && this.hoverTile.y < this.gridSize) {
      const { sx, sy } = this.tileToScreen(this.hoverTile.x, this.hoverTile.y);
      ctx.beginPath();
      ctx.moveTo(sx, sy);
      ctx.lineTo(sx + tileW / 2, sy + tileH / 2);
      ctx.lineTo(sx, sy + tileH);
      ctx.lineTo(sx - tileW / 2, sy + tileH / 2);
      ctx.closePath();
      ctx.fillStyle = 'rgba(0, 210, 211, 0.45)';
      ctx.fill();
      ctx.strokeStyle = '#00d2d3';
      ctx.lineWidth = 1.5;
      ctx.stroke();
    }

    // 2. Depth-Sorted Rendering of Walls and Buildings
    // In isometric projection, elements with smaller (x + y) are drawn first
    const renderItems = [];

    // Walls
    if (this.activeLayer === 'all' || this.activeLayer === 'walls') {
      for (const w of this.walls) {
        renderItems.push({
          type: 'wall',
          x: w.x,
          y: w.y,
          depth: w.x + w.y
        });
      }
    }

    // Buildings
    if (this.activeLayer === 'all' || this.activeLayer === 'buildings') {
      for (const b of this.buildings) {
        renderItems.push({
          type: 'building',
          data: b,
          x: b.x,
          y: b.y,
          depth: (b.x + b.width - 1) + (b.y + b.height - 1) + 0.1
        });
      }
    }

    // Sort by depth
    renderItems.sort((a, b) => a.depth - b.depth);

    // Draw sorted items
    for (const item of renderItems) {
      if (item.type === 'wall') {
        this.drawIsoWall(ctx, item.x, item.y, tileW, tileH);
      } else {
        this.drawIsoBuilding(ctx, item.data, tileW, tileH);
      }
    }

    ctx.restore();
  }

  drawIsoWall(ctx, x, y, tileW, tileH) {
    const { sx, sy } = this.tileToScreen(x, y);
    const wallH = 12 * this.zoom; // wall vertical height
    const wTopY = sy - wallH;

    // Left face
    ctx.beginPath();
    ctx.moveTo(sx - tileW / 2, sy + tileH / 2);
    ctx.lineTo(sx, sy + tileH);
    ctx.lineTo(sx, sy + tileH - wallH);
    ctx.lineTo(sx - tileW / 2, sy + tileH / 2 - wallH);
    ctx.closePath();
    ctx.fillStyle = '#c68625';
    ctx.fill();
    ctx.strokeStyle = '#855512';
    ctx.lineWidth = 0.5;
    ctx.stroke();

    // Right face
    ctx.beginPath();
    ctx.moveTo(sx, sy + tileH);
    ctx.lineTo(sx + tileW / 2, sy + tileH / 2);
    ctx.lineTo(sx + tileW / 2, sy + tileH / 2 - wallH);
    ctx.lineTo(sx, sy + tileH - wallH);
    ctx.closePath();
    ctx.fillStyle = '#e69d30';
    ctx.fill();
    ctx.strokeStyle = '#855512';
    ctx.lineWidth = 0.5;
    ctx.stroke();

    // Top face (Gold/Granite Clash wall top)
    ctx.beginPath();
    ctx.moveTo(sx, wTopY);
    ctx.lineTo(sx + tileW / 2, wTopY + tileH / 2);
    ctx.lineTo(sx, wTopY + tileH);
    ctx.lineTo(sx - tileW / 2, wTopY + tileH / 2);
    ctx.closePath();
    ctx.fillStyle = '#ffd15c';
    ctx.fill();
    ctx.strokeStyle = '#ffec99';
    ctx.lineWidth = 0.8;
    ctx.stroke();
  }

  drawIsoBuilding(ctx, b, tileW, tileH) {
    const bw = b.width;
    const bh = b.height;
    const bHeight = Math.min(28, (bw + bh) * 3) * this.zoom;

    // Corner screen coords on ground
    const pTop = this.tileToScreen(b.x, b.y);
    const pRight = this.tileToScreen(b.x + bw, b.y);
    const pBottom = this.tileToScreen(b.x + bw, b.y + bh);
    const pLeft = this.tileToScreen(b.x, b.y + bh);

    // Ground footprint
    ctx.beginPath();
    ctx.moveTo(pTop.sx, pTop.sy);
    ctx.lineTo(pRight.sx, pRight.sy);
    ctx.lineTo(pBottom.sx, pBottom.sy);
    ctx.lineTo(pLeft.sx, pLeft.sy);
    ctx.closePath();
    ctx.fillStyle = 'rgba(0, 0, 0, 0.4)';
    ctx.fill();

    // 3D Box Raised Faces
    const topY_Bottom = pBottom.sy - bHeight;
    const topY_Left = pLeft.sy - bHeight;
    const topY_Right = pRight.sy - bHeight;
    const topY_Top = pTop.sy - bHeight;

    // Left shaded face
    ctx.beginPath();
    ctx.moveTo(pLeft.sx, pLeft.sy);
    ctx.lineTo(pBottom.sx, pBottom.sy);
    ctx.lineTo(pBottom.sx, topY_Bottom);
    ctx.lineTo(pLeft.sx, topY_Left);
    ctx.closePath();
    ctx.fillStyle = this.adjustColor(b.color || '#3498db', -40);
    ctx.fill();
    ctx.strokeStyle = '#10141a';
    ctx.lineWidth = 1;
    ctx.stroke();

    // Right shaded face
    ctx.beginPath();
    ctx.moveTo(pBottom.sx, pBottom.sy);
    ctx.lineTo(pRight.sx, pRight.sy);
    ctx.lineTo(pRight.sx, topY_Right);
    ctx.lineTo(pBottom.sx, topY_Bottom);
    ctx.closePath();
    ctx.fillStyle = this.adjustColor(b.color || '#3498db', -20);
    ctx.fill();
    ctx.strokeStyle = '#10141a';
    ctx.lineWidth = 1;
    ctx.stroke();

    // Top face
    ctx.beginPath();
    ctx.moveTo(pTop.sx, topY_Top);
    ctx.lineTo(pRight.sx, topY_Right);
    ctx.lineTo(pBottom.sx, topY_Bottom);
    ctx.lineTo(pLeft.sx, topY_Left);
    ctx.closePath();
    ctx.fillStyle = b.color || '#3498db';
    ctx.fill();
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 1;
    ctx.stroke();

    // Label on top
    const centerX = pTop.sx;
    const centerY = (topY_Top + topY_Bottom) / 2;
    ctx.fillStyle = '#ffffff';
    ctx.font = `bold ${Math.max(8, Math.round(10 * this.zoom))}px sans-serif`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.shadowColor = 'rgba(0,0,0,0.8)';
    ctx.shadowBlur = 4;
    ctx.fillText(b.code || b.name, centerX, centerY);
    ctx.shadowBlur = 0;
  }

  // --- 2D Orthogonal Blueprint Rendering ---
  renderBlueprint2D(ctx) {
    const cellSize = 13 * this.zoom;
    const totalSize = this.gridSize * cellSize;
    const startX = this.panX - totalSize / 2;
    const startY = this.panY - totalSize / 2;

    ctx.save();

    // 1. Blueprint Board Background
    ctx.fillStyle = '#0f172a';
    ctx.fillRect(startX, startY, totalSize, totalSize);

    // 2. Grid lines
    for (let i = 0; i <= this.gridSize; i++) {
      const pos = i * cellSize;
      const isMajor = i % 11 === 0 || i === this.gridSize;
      
      // Vertical line
      ctx.beginPath();
      ctx.moveTo(startX + pos, startY);
      ctx.lineTo(startX + pos, startY + totalSize);
      ctx.strokeStyle = isMajor ? 'rgba(56, 189, 248, 0.6)' : 'rgba(71, 85, 105, 0.4)';
      ctx.lineWidth = isMajor ? 1.5 : 0.6;
      ctx.stroke();

      // Horizontal line
      ctx.beginPath();
      ctx.moveTo(startX, startY + pos);
      ctx.lineTo(startX + totalSize, startY + pos);
      ctx.strokeStyle = isMajor ? 'rgba(56, 189, 248, 0.6)' : 'rgba(71, 85, 105, 0.4)';
      ctx.lineWidth = isMajor ? 1.5 : 0.6;
      ctx.stroke();

      // Coordinate Numbers along Top and Left
      if (i > 0 && (i % 5 === 0 || i === this.gridSize || i === 1)) {
        ctx.fillStyle = '#94a3b8';
        ctx.font = `bold ${Math.max(8, Math.round(9 * this.zoom))}px monospace`;
        ctx.textAlign = 'center';
        ctx.fillText(`${i}`, startX + (i - 0.5) * cellSize, startY - 6);
        ctx.textAlign = 'right';
        ctx.fillText(`${i}`, startX - 6, startY + (i - 0.5) * cellSize + 3);
      }
    }

    // 3. Buildings
    if (this.activeLayer === 'all' || this.activeLayer === 'buildings') {
      for (const b of this.buildings) {
        const bx = startX + b.x * cellSize;
        const by = startY + b.y * cellSize;
        const bw = b.width * cellSize;
        const bh = b.height * cellSize;

        ctx.fillStyle = b.color || '#3b82f6';
        ctx.fillRect(bx + 1, by + 1, bw - 2, bh - 2);

        ctx.strokeStyle = 'rgba(255, 255, 255, 0.4)';
        ctx.lineWidth = 1;
        ctx.strokeRect(bx + 1, by + 1, bw - 2, bh - 2);

        // Building Label
        ctx.fillStyle = '#ffffff';
        ctx.font = `bold ${Math.max(7, Math.round(9 * this.zoom))}px sans-serif`;
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(b.code, bx + bw / 2, by + bh / 2);
      }
    }

    // 4. Walls
    if (this.activeLayer === 'all' || this.activeLayer === 'walls') {
      ctx.fillStyle = '#f59e0b';
      ctx.strokeStyle = '#d97706';
      ctx.lineWidth = 1;

      for (const w of this.walls) {
        const wx = startX + w.x * cellSize;
        const wy = startY + w.y * cellSize;
        ctx.fillRect(wx + 0.5, wy + 0.5, cellSize - 1, cellSize - 1);
        ctx.strokeRect(wx + 0.5, wy + 0.5, cellSize - 1, cellSize - 1);
      }
    }

    // 5. Hover Indicator
    if (this.hoverTile && this.hoverTile.x >= 0 && this.hoverTile.x < this.gridSize && this.hoverTile.y >= 0 && this.hoverTile.y < this.gridSize) {
      const hx = startX + this.hoverTile.x * cellSize;
      const hy = startY + this.hoverTile.y * cellSize;
      ctx.fillStyle = 'rgba(0, 210, 211, 0.4)';
      ctx.fillRect(hx, hy, cellSize, cellSize);
      ctx.strokeStyle = '#00d2d3';
      ctx.lineWidth = 2;
      ctx.strokeRect(hx, hy, cellSize, cellSize);
    }

    ctx.restore();
  }

  adjustColor(col, amt) {
    let usePound = false;
    if (col[0] === '#') {
      col = col.slice(1);
      usePound = true;
    }
    const num = parseInt(col, 16);
    let r = (num >> 16) + amt;
    if (r > 255) r = 255; else if (r < 0) r = 0;
    let b = ((num >> 8) & 0x00FF) + amt;
    if (b > 255) b = 255; else if (b < 0) b = 0;
    let g = (num & 0x0000FF) + amt;
    if (g > 255) g = 255; else if (g < 0) g = 0;
    return (usePound ? '#' : '') + (g | (b << 8) | (r << 16)).toString(16).padStart(6, '0');
  }

  // --- High-Resolution Blueprint PNG Export ---
  exportBlueprint(thLevel, text) {
    const exportCanvas = document.createElement('canvas');
    const size = 2000;
    exportCanvas.width = size;
    exportCanvas.height = size;
    const eCtx = exportCanvas.getContext('2d');

    // Dark Clash Blueprint theme
    eCtx.fillStyle = '#0a0e17';
    eCtx.fillRect(0, 0, size, size);

    // Title banner
    eCtx.fillStyle = '#f5a623';
    eCtx.font = 'bold 44px sans-serif';
    eCtx.textAlign = 'center';
    eCtx.fillText(`CLASH OF CLANS - CUSTOM BASE BLUEPRINT`, size / 2, 70);

    eCtx.fillStyle = '#94a3b8';
    eCtx.font = '26px sans-serif';
    eCtx.fillText(`Town Hall ${thLevel} • Wall Art: "${text}" • 44x44 Village Grid`, size / 2, 115);

    // Grid area
    const margin = 140;
    const gridPx = size - margin * 2;
    const cellPx = gridPx / this.gridSize;

    // Background of grid
    eCtx.fillStyle = '#111827';
    eCtx.fillRect(margin, margin, gridPx, gridPx);

    // Grid lines
    for (let i = 0; i <= this.gridSize; i++) {
      const p = margin + i * cellPx;
      const isMaj = i % 11 === 0 || i === this.gridSize;
      eCtx.beginPath();
      eCtx.moveTo(p, margin);
      eCtx.lineTo(p, margin + gridPx);
      eCtx.strokeStyle = isMaj ? 'rgba(56, 189, 248, 0.8)' : 'rgba(51, 65, 85, 0.5)';
      eCtx.lineWidth = isMaj ? 2.5 : 1;
      eCtx.stroke();

      eCtx.beginPath();
      eCtx.moveTo(margin, p);
      eCtx.lineTo(margin + gridPx, p);
      eCtx.strokeStyle = isMaj ? 'rgba(56, 189, 248, 0.8)' : 'rgba(51, 65, 85, 0.5)';
      eCtx.lineWidth = isMaj ? 2.5 : 1;
      eCtx.stroke();

      if (i > 0 && (i % 5 === 0 || i === this.gridSize || i === 1)) {
        eCtx.fillStyle = '#38bdf8';
        eCtx.font = 'bold 18px monospace';
        eCtx.textAlign = 'center';
        eCtx.fillText(`${i}`, margin + (i - 0.5) * cellPx, margin - 12);
        eCtx.textAlign = 'right';
        eCtx.fillText(`${i}`, margin - 12, margin + (i - 0.5) * cellPx + 6);
      }
    }

    // Draw Buildings
    for (const b of this.buildings) {
      const bx = margin + b.x * cellPx;
      const by = margin + b.y * cellPx;
      const bw = b.width * cellPx;
      const bh = b.height * cellPx;

      eCtx.fillStyle = b.color || '#3b82f6';
      eCtx.fillRect(bx + 2, by + 2, bw - 4, bh - 4);
      eCtx.strokeStyle = '#ffffff';
      eCtx.lineWidth = 1.5;
      eCtx.strokeRect(bx + 2, by + 2, bw - 4, bh - 4);

      eCtx.fillStyle = '#ffffff';
      eCtx.font = `bold ${Math.max(12, Math.round(14 * (bw / cellPx) / 3))}px sans-serif`;
      eCtx.textAlign = 'center';
      eCtx.textBaseline = 'middle';
      eCtx.fillText(b.code, bx + bw / 2, by + bh / 2);
    }

    // Draw Walls
    eCtx.fillStyle = '#f59e0b';
    eCtx.strokeStyle = '#b45309';
    eCtx.lineWidth = 1;
    for (const w of this.walls) {
      const wx = margin + w.x * cellPx;
      const wy = margin + w.y * cellPx;
      eCtx.fillRect(wx + 1, wy + 1, cellPx - 2, cellPx - 2);
      eCtx.strokeRect(wx + 1, wy + 1, cellPx - 2, cellPx - 2);
    }

    // Legend & stats at bottom
    eCtx.fillStyle = '#f5a623';
    eCtx.font = 'bold 22px sans-serif';
    eCtx.textAlign = 'left';
    eCtx.fillText(`■ Walls: ${this.walls.length}`, margin, size - 45);

    eCtx.fillStyle = '#38bdf8';
    eCtx.fillText(`■ Buildings: ${this.buildings.length} (Option A Progress Layout)`, margin + 280, size - 45);

    eCtx.fillStyle = '#94a3b8';
    eCtx.textAlign = 'right';
    eCtx.fillText(`Generated with CoC Wall & Base Crafter`, size - margin, size - 45);

    // Download trigger
    const link = document.createElement('a');
    link.download = `coc_blueprint_th${thLevel}_${text.toLowerCase().replace(/[^a-z0-9]/g, '_')}.png`;
    link.href = exportCanvas.toDataURL('image/png');
    link.click();
  }
}

window.VillageCanvas = VillageCanvas;
