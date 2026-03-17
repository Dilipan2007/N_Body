import numpy as np
import json
import os

def generate_html(history, filename="nbody_animation.html"):
    """
    history: np.array of shape (frames, N, 2, 3) or (frames, N, 3)
    filename: the name of the output HTML file
    """
    # 1. Prepare the data
    # If shape is (frames, N, 2, 3), we strip velocities and keep positions
    if history.ndim == 4 and history.shape[2] == 2:
        # Extract only the 'ri' component: [frames, particles, 0, xyz]
        clean_data = history[:, :, 0, :].tolist()
    else:
        clean_data = history.tolist()

    # Convert to JSON string for the HTML template
    json_data = json.dumps(clean_data)

    # 2. The HTML Template (incorporating your UI and Void style)
    html_template = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <title>N-Particle Void</title>
    <meta charset="utf-8">
    <style>
        body {{ margin: 0; overflow: hidden; background-color: #000; }}
        #controls {{
            position: absolute; bottom: 20px; left: 50%; transform: translateX(-50%);
            background: rgba(30, 30, 30, 0.8); padding: 15px; border-radius: 30px;
            font-family: sans-serif; color: white; display: flex; gap: 15px; align-items: center;
        }}
        button {{ background: #555; color: white; border: none; padding: 8px 15px; border-radius: 20px; cursor: pointer; }}
    </style>
</head>
<body>
    <div id="controls">
        <button id="playBtn">Pause</button>
        <input type="range" id="speed" min="0" max="5" value="1" step="0.1">
        <span id="txt">Frame: 0</span>
    </div>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js"></script>
    <script>
        const rawData = {json_data};
        
        let scene, camera, renderer, controls;
        let meshes = [];
        let curFrame = 0;
        let paused = false;
        let speed = 1.0;

        function init() {{
            scene = new THREE.Scene();
            camera = new THREE.PerspectiveCamera(75, window.innerWidth/window.innerHeight, 0.1, 1000);
            camera.position.set(15, 15, 15);
            
            renderer = new THREE.WebGLRenderer({{ antialias: true }});
            renderer.setSize(window.innerWidth, window.innerHeight);
            document.body.appendChild(renderer.domElement);

            controls = new THREE.OrbitControls(camera, renderer.domElement);
            controls.enableDamping = true;

            // Create spheres
            const geo = new THREE.SphereGeometry(0.2, 16, 16);
            const mat = new THREE.MeshBasicMaterial({{ color: 0x00ffff }});
            
            for(let i=0; i<rawData[0].length; i++) {{
                const m = new THREE.Mesh(geo, mat);
                meshes.push(m);
                scene.add(m);
            }}

            document.getElementById('playBtn').onclick = (e) => {{
                paused = !paused; e.target.textContent = paused ? 'Play' : 'Pause';
            }};
            document.getElementById('speed').oninput = (e) => speed = parseFloat(e.target.value);

            animate();
        }}

        function animate() {{
            requestAnimationFrame(animate);
            if(!paused) {{
                const idx = Math.floor(curFrame);
                for(let i=0; i<meshes.length; i++) {{
                    const p = rawData[idx][i];
                    meshes[i].position.set(p[0], p[1], p[2]);
                }}
                document.getElementById('txt').textContent = "Frame: " + idx;
                curFrame = (curFrame + speed) % rawData.length;
            }}
            controls.update();
            renderer.render(scene, camera);
        }}
        init();
    </script>
</body>
</html>
"""
    # 3. Write to file
    with open(filename, "w") as f:
        f.write(html_template)
    print(f"Success! Animation saved to {{os.path.abspath(filename)}}")

# --- Example Usage ---
if __name__ == "__main__":
    # Simulate some dummy data: 100 frames, 3 particles
    # Shape: (Frames, N, 2, 3) -> [pos, vel]
    dummy_history = np.random.randn(100, 3, 2, 3) 
    generate_html(dummy_history)