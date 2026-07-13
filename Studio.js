// StrikeStudio - 3D Game Engine
// Complete web application in a single JavaScript file

const HTML = `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>StrikeStudio - 3D Game Engine</title>
  <style>
    :root {
      --bg-primary: #0f172a;
      --bg-secondary: #111827;
      --bg-tertiary: #1f2937;
      --border-color: #334155;
      --text-primary: #f1f5f9;
      --text-secondary: #cbd5e1;
      --text-muted: #94a3b8;
      --accent: #38bdf8;
      --accent-hover: #0ea5e9;
      --success: #10b981;
      --danger: #ef4444;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      background: var(--bg-primary);
      color: var(--text-primary);
      height: 100vh;
      display: flex;
      flex-direction: column;
    }

    .topbar {
      height: 48px;
      background: linear-gradient(90deg, #004cff 0%, #1e293b 100%);
      border-bottom: 1px solid var(--border-color);
      display: flex;
      align-items: center;
      padding: 0 16px;
      gap: 16px;
      flex-shrink: 0;
    }

    .topbar-brand {
      font-weight: 700;
      font-size: 16px;
      color: var(--text-primary);
      letter-spacing: 0.5px;
    }

    .topbar-divider {
      width: 1px;
      height: 24px;
      background: var(--border-color);
    }

    .topbar-buttons {
      display: flex;
      gap: 8px;
    }

    button {
      background: var(--bg-tertiary);
      border: 1px solid var(--border-color);
      color: var(--text-primary);
      padding: 6px 12px;
      border-radius: 6px;
      cursor: pointer;
      font-size: 13px;
      transition: all 0.15s ease;
    }

    button:hover {
      background: #334155;
      border-color: #475569;
    }

    button:active {
      background: #475569;
    }

    button.primary {
      background: var(--accent);
      border-color: var(--accent);
      color: #000;
      font-weight: 600;
    }

    button.primary:hover {
      background: var(--accent-hover);
    }

    .workspace {
      display: grid;
      grid-template-columns: 280px 1fr 320px;
      gap: 0;
      flex: 1;
      min-height: 0;
    }

    .panel {
      background: var(--bg-secondary);
      border: 1px solid var(--border-color);
      margin: 8px;
      border-radius: 8px;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }

    .panel-header {
      padding: 12px;
      background: var(--bg-tertiary);
      border-bottom: 1px solid var(--border-color);
      font-weight: 600;
      font-size: 13px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      color: var(--text-primary);
    }

    .panel-content {
      flex: 1;
      overflow-y: auto;
      padding: 0;
    }

    .sidebar {
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding: 8px;
      min-height: 0;
      background: var(--bg-primary);
    }

    .sidebar.left {
      border-right: 1px solid var(--border-color);
    }

    .sidebar.right {
      border-left: 1px solid var(--border-color);
    }

    .explorer-tree {
      display: flex;
      flex-direction: column;
      gap: 2px;
    }

    .tree-item {
      padding: 8px 12px;
      background: transparent;
      border: 1px solid transparent;
      border-radius: 4px;
      cursor: pointer;
      font-size: 13px;
      transition: all 0.1s ease;
      user-select: none;
    }

    .tree-item:hover {
      background: rgba(255, 255, 255, 0.05);
    }

    .tree-item.selected {
      background: var(--accent);
      border-color: var(--accent);
      color: #000;
      font-weight: 600;
    }

    .tree-item-label {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .tree-item-type {
      font-size: 11px;
      opacity: 0.6;
      margin-left: 8px;
    }

    .property-grid {
      display: flex;
      flex-direction: column;
      gap: 10px;
      padding: 12px;
    }

    .property-row {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .property-label {
      font-size: 12px;
      font-weight: 500;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    input[type='text'],
    input[type='number'],
    select {
      background: #0f172a;
      border: 1px solid var(--border-color);
      color: var(--text-primary);
      padding: 6px 8px;
      border-radius: 4px;
      font-size: 13px;
      font-family: inherit;
    }

    input[type='text']:focus,
    input[type='number']:focus,
    select:focus {
      outline: none;
      border-color: var(--accent);
      box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.1);
    }

    #viewport {
      flex: 1;
      position: relative;
      background: radial-gradient(circle at top right, #1f2937, #030712);
      overflow: hidden;
    }

    canvas {
      display: block;
      width: 100% !important;
      height: 100% !important;
    }

    .script-editor {
      display: flex;
      flex-direction: column;
      gap: 8px;
      height: 100%;
    }

    textarea {
      flex: 1;
      background: #0f172a;
      border: 1px solid var(--border-color);
      color: #8ec07c;
      padding: 8px;
      border-radius: 4px;
      font-family: 'Courier New', monospace;
      font-size: 12px;
      line-height: 1.5;
      resize: none;
    }

    textarea:focus {
      outline: none;
      border-color: var(--accent);
    }

    .script-buttons {
      display: flex;
      gap: 8px;
    }

    .script-buttons button {
      flex: 1;
    }

    .toolbox-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      padding: 12px;
    }

    .toolbox-grid button {
      padding: 8px 6px;
      font-size: 12px;
    }

    .statusbar {
      height: 28px;
      background: var(--bg-secondary);
      border-top: 1px solid var(--border-color);
      display: flex;
      align-items: center;
      padding: 0 12px;
      font-size: 12px;
      color: var(--text-muted);
      gap: 12px;
      flex-shrink: 0;
    }

    .status-item {
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .status-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--success);
    }

    ::-webkit-scrollbar {
      width: 8px;
      height: 8px;
    }

    ::-webkit-scrollbar-track {
      background: transparent;
    }

    ::-webkit-scrollbar-thumb {
      background: var(--border-color);
      border-radius: 4px;
    }

    ::-webkit-scrollbar-thumb:hover {
      background: #475569;
    }
  </style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-brand">⚡ StrikeStudio</div>
    <div class="topbar-divider"></div>
    <div class="topbar-buttons">
      <button onclick="app.addPart('box')">+ Box</button>
      <button onclick="app.addPart('sphere')">+ Sphere</button>
      <button onclick="app.addPart('cylinder')">+ Cylinder</button>
      <button onclick="app.deletePart()">Delete</button>
      <button onclick="app.saveScene()" class="primary">Save</button>
      <button onclick="app.loadScene()">Load</button>
    </div>
  </div>

  <div class="workspace">
    <div class="sidebar left">
      <div class="panel">
        <div class="panel-header">Explorer</div>
        <div class="panel-content">
          <div class="explorer-tree" id="explorer">
            <div class="tree-item selected">
              <div class="tree-item-label">
                <span>Workspace</span>
                <span class="tree-item-type">Root</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="panel">
        <div class="panel-header">Properties</div>
        <div class="panel-content" id="propertiesPanel">
          <div style="padding: 12px; color: var(--text-muted); font-size: 12px;">
            Select an object to edit
          </div>
        </div>
      </div>
    </div>

    <div id="viewport"></div>

    <div class="sidebar right">
      <div class="panel">
        <div class="panel-header">Toolbox</div>
        <div class="panel-content">
          <div class="toolbox-grid">
            <button onclick="app.addPart('box')">Box</button>
            <button onclick="app.addPart('sphere')">Sphere</button>
            <button onclick="app.addPart('cylinder')">Cylinder</button>
            <button onclick="app.addPart('torus')">Torus</button>
            <button onclick="app.addPart('cone')">Cone</button>
            <button onclick="app.addPart('pyramid')">Pyramid</button>
          </div>
        </div>
      </div>

      <div class="panel" style="flex: 1; min-height: 0;">
        <div class="panel-header">Script Editor (Lua)</div>
        <div class="panel-content" style="flex: 1; padding: 8px;">
          <div class="script-editor">
            <textarea id="scriptEditor" placeholder="-- Write code here&#10;local part = app.objects[1]&#10;part.position.y = 5"></textarea>
            <div class="script-buttons">
              <button onclick="app.runScript()" class="primary">Run</button>
              <button onclick="app.clearScript()">Clear</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <div class="statusbar">
    <div class="status-item">
      <div class="status-dot"></div>
      <span>Ready</span>
    </div>
    <div class="status-item">
      <span id="objectCount">Objects: 0</span>
    </div>
    <div class="status-item">
      <span id="fpsCounter">FPS: 60</span>
    </div>
  </div>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"><\/script>
  <script src="https://cdn.jsdelivr.net/npm/three@r128/examples/js/controls/OrbitControls.js"><\/script>

  <script>
    const app = {
      scene: null,
      camera: null,
      renderer: null,
      controls: null,
      objects: [],
      selected: null,

      init() {
        const container = document.getElementById('viewport');

        this.scene = new THREE.Scene();
        this.scene.background = new THREE.Color(0x111827);
        this.scene.fog = new THREE.Fog(0x111827, 100, 200);

        this.camera = new THREE.PerspectiveCamera(
          50,
          container.clientWidth / container.clientHeight,
          0.1,
          10000
        );
        this.camera.position.set(20, 15, 20);

        this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
        this.renderer.setSize(container.clientWidth, container.clientHeight);
        this.renderer.setPixelRatio(window.devicePixelRatio);
        this.renderer.shadowMap.enabled = true;
        this.renderer.shadowMap.type = THREE.PCFShadowShadowMap;
        container.appendChild(this.renderer.domElement);

        const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
        this.scene.add(ambientLight);

        const directionalLight = new THREE.DirectionalLight(0xffffff, 1);
        directionalLight.position.set(20, 30, 20);
        directionalLight.castShadow = true;
        directionalLight.shadow.mapSize.width = 2048;
        directionalLight.shadow.mapSize.height = 2048;
        directionalLight.shadow.camera.far = 100;
        directionalLight.shadow.camera.left = -50;
        directionalLight.shadow.camera.right = 50;
        directionalLight.shadow.camera.top = 50;
        directionalLight.shadow.camera.bottom = -50;
        this.scene.add(directionalLight);

        const gridHelper = new THREE.GridHelper(100, 20, 0x334155, 0x1f2937);
        this.scene.add(gridHelper);

        const groundGeom = new THREE.PlaneGeometry(100, 100);
        const groundMat = new THREE.MeshStandardMaterial({
          color: 0x1f2937,
          roughness: 0.8,
        });
        const ground = new THREE.Mesh(groundGeom, groundMat);
        ground.rotation.x = -Math.PI / 2;
        ground.receiveShadow = true;
        this.scene.add(ground);

        this.controls = new THREE.OrbitControls(this.camera, this.renderer.domElement);
        this.controls.enableDamping = true;
        this.controls.dampingFactor = 0.05;
        this.controls.target.set(0, 5, 0);
        this.controls.update();

        window.raycaster = new THREE.Raycaster();
        window.mouse = new THREE.Vector2();
        this.renderer.domElement.addEventListener('click', (e) => this.onCanvasClick(e));
        window.addEventListener('resize', () => this.onWindowResize());

        this.animate();
      },

      addPart(type) {
        let geometry;
        switch (type) {
          case 'sphere':
            geometry = new THREE.SphereGeometry(1, 32, 32);
            break;
          case 'cylinder':
            geometry = new THREE.CylinderGeometry(1, 1, 2, 32);
            break;
          case 'torus':
            geometry = new THREE.TorusGeometry(1, 0.4, 16, 100);
            break;
          case 'cone':
            geometry = new THREE.ConeGeometry(1, 2, 32);
            break;
          case 'pyramid':
            geometry = new THREE.TetrahedronGeometry(1.5);
            break;
          default:
            geometry = new THREE.BoxGeometry(2, 2, 2);
        }

        const material = new THREE.MeshStandardMaterial({
          color: 0x38bdf8,
          roughness: 0.5,
          metalness: 0.2,
        });

        const mesh = new THREE.Mesh(geometry, material);
        mesh.castShadow = true;
        mesh.receiveShadow = true;
        mesh.position.set(0, 3, 0);
        mesh.userData = {
          name: \`\${type.charAt(0).toUpperCase() + type.slice(1)} \${this.objects.length + 1}\`,
          type: type,
        };

        this.scene.add(mesh);
        this.objects.push(mesh);
        this.selectPart(mesh);
        this.updateExplorer();
        this.updateStatus();
      },

      selectPart(mesh) {
        if (this.selected) {
          this.selected.material.emissive.setHex(0x000000);
        }
        this.selected = mesh;
        mesh.material.emissive.setHex(0x38bdf8);
        mesh.material.emissiveIntensity = 0.3;
        this.updateExplorer();
        this.updateProperties();
      },

      deletePart() {
        if (!this.selected) return;
        this.scene.remove(this.selected);
        this.objects = this.objects.filter((obj) => obj !== this.selected);
        this.selected = null;
        this.updateExplorer();
        this.updateProperties();
        this.updateStatus();
      },

      updateExplorer() {
        const explorer = document.getElementById('explorer');
        explorer.innerHTML = \`
          <div class="tree-item \${!this.selected ? 'selected' : ''}">
            <div class="tree-item-label">
              <span>Workspace</span>
              <span class="tree-item-type">Root</span>
            </div>
          </div>
        \`;

        this.objects.forEach((obj) => {
          const item = document.createElement('div');
          item.className = \`tree-item \${this.selected === obj ? 'selected' : ''}\`;
          item.innerHTML = \`
            <div class="tree-item-label">
              <span>\${obj.userData.name}</span>
              <span class="tree-item-type">\${obj.userData.type}</span>
            </div>
          \`;
          item.onclick = () => this.selectPart(obj);
          explorer.appendChild(item);
        });
      },

      updateProperties() {
        const panel = document.getElementById('propertiesPanel');
        if (!this.selected) {
          panel.innerHTML =
            '<div style="padding: 12px; color: var(--text-muted); font-size: 12px;">Select an object to edit</div>';
          return;
        }

        const obj = this.selected;
        const self = this;
        panel.innerHTML = \`
          <div class="property-grid">
            <div class="property-row">
              <label class="property-label">Name</label>
              <input type="text" value="\${obj.userData.name}" onchange="obj.userData.name = this.value; app.updateExplorer();" />
            </div>
            <div class="property-row">
              <label class="property-label">Position X</label>
              <input type="number" value="\${obj.position.x.toFixed(2)}" step="0.5" onchange="obj.position.x = parseFloat(this.value);" />
            </div>
            <div class="property-row">
              <label class="property-label">Position Y</label>
              <input type="number" value="\${obj.position.y.toFixed(2)}" step="0.5" onchange="obj.position.y = parseFloat(this.value);" />
            </div>
            <div class="property-row">
              <label class="property-label">Position Z</label>
              <input type="number" value="\${obj.position.z.toFixed(2)}" step="0.5" onchange="obj.position.z = parseFloat(this.value);" />
            </div>
            <div class="property-row">
              <label class="property-label">Rotation X</label>
              <input type="number" value="\${obj.rotation.x.toFixed(2)}" step="0.1" onchange="obj.rotation.x = parseFloat(this.value);" />
            </div>
            <div class="property-row">
              <label class="property-label">Rotation Y</label>
              <input type="number" value="\${obj.rotation.y.toFixed(2)}" step="0.1" onchange="obj.rotation.y = parseFloat(this.value);" />
            </div>
            <div class="property-row">
              <label class="property-label">Rotation Z</label>
              <input type="number" value="\${obj.rotation.z.toFixed(2)}" step="0.1" onchange="obj.rotation.z = parseFloat(this.value);" />
            </div>
            <div class="property-row">
              <label class="property-label">Scale</label>
              <input type="number" value="\${obj.scale.x.toFixed(2)}" step="0.5" min="0.1" onchange="obj.scale.set(parseFloat(this.value), parseFloat(this.value), parseFloat(this.value));" />
            </div>
          </div>
        \`;
      },

      updateStatus() {
        document.getElementById('objectCount').textContent = \`Objects: \${this.objects.length}\`;
      },

      runScript() {
        const code = document.getElementById('scriptEditor').value;
        try {
          eval(code);
          alert('Script executed successfully');
        } catch (err) {
          alert(\`Script error: \${err.message}\`);
        }
      },

      clearScript() {
        document.getElementById('scriptEditor').value = '';
      },

      saveScene() {
        const data = this.objects.map((obj) => ({
          name: obj.userData.name,
          type: obj.userData.type,
          position: obj.position.toArray(),
          rotation: obj.rotation.toArray(),
          scale: obj.scale.toArray(),
        }));
        localStorage.setItem('strike-studio-scene', JSON.stringify(data, null, 2));
        alert('Scene saved!');
      },

      loadScene() {
        const data = localStorage.getItem('strike-studio-scene');
        if (!data) {
          alert('No saved scene found');
          return;
        }

        const parsed = JSON.parse(data);
        this.objects.forEach((obj) => this.scene.remove(obj));
        this.objects = [];
        this.selected = null;

        parsed.forEach((item) => {
          this.addPart(item.type);
          const obj = this.objects[this.objects.length - 1];
          obj.userData.name = item.name;
          obj.position.fromArray(item.position);
          obj.rotation.fromArray(item.rotation);
          obj.scale.fromArray(item.scale);
        });

        this.updateExplorer();
        this.updateProperties();
        this.updateStatus();
        alert('Scene loaded!');
      },

      onCanvasClick(event) {
        const rect = this.renderer.domElement.getBoundingClientRect();
        window.mouse.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
        window.mouse.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;

        window.raycaster.setFromCamera(window.mouse, this.camera);
        const intersects = window.raycaster.intersectObjects(this.objects);

        if (intersects.length > 0) {
          this.selectPart(intersects[0].object);
        }
      },

      onWindowResize() {
        const container = document.getElementById('viewport');
        const width = container.clientWidth;
        const height = container.clientHeight;

        this.camera.aspect = width / height;
        this.camera.updateProjectionMatrix();
        this.renderer.setSize(width, height);
      },

      lastTime: Date.now(),

      animate: function() {
        requestAnimationFrame(() => this.animate());

        this.controls.update();
        this.renderer.render(this.scene, this.camera);

        const now = Date.now();
        const delta = now - this.lastTime;
        const fps = Math.round(1000 / delta);
        document.getElementById('fpsCounter').textContent = \`FPS: \${fps}\`;
        this.lastTime = now;
      }
    };

    window.addEventListener('DOMContentLoaded', () => app.init());
  <\/script>
</body>
</html>\`;

// Export for use in different environments
if (typeof module !== 'undefined' && module.exports) {
  module.exports = HTML;
}

// Auto-run if opened directly
if (typeof window !== 'undefined') {
  document.documentElement.innerHTML = HTML;
}`