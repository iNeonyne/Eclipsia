# Living World Demo
Real Blazium renderer (Xvfb + opengl3, 1280x720), existing Eclipsia art.
Wind sway shader on trees/grass/banners, weather particles (pollen/leaves + rain), 12s demo day cycle (CanvasModulate + moving PointLight2D sun), Elyra PixelLab v2 idle + orbiting shards.
Files: living_world_screenshot.png (midday), living_world_demo.gif (640px, 66 frames), living_world_demo.mp4 (1280x720).
Scene: Eclipsia-Godot/scenes/demo_living_world.tscn, scripts/demo/living_world_demo.gd, shaders/wind_sway.gdshader, tools/capture_living_world.gd
Proof: import PASS, LIVING CAPTURE PASS frames=66. Limits: demo composition, particles subtle at this size, shards small, device NOT RUN.
