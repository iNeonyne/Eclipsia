# Weather candidate v2 (rain + snow, integrated)

`weather_system.gd` pure logic + `weather_layer.gd` scene layer (particles,
pooled decals, mask cap/wet overlays) integrated into iso slice via
`set_weather(kind, intensity, instant)`. Atlas + masks in `assets/`
(manifest: `assets/masks/manifest.json`). Shaders `wet_ground.gdshader`,
`snow_blend.gdshader` remain the shader path; v2 proof uses baked mask
overlays driven by the same uniforms/values.
Proofs: `~/workspace/your_files/weather-v2/` (same street clear/rain/snow x
day/night 1280x720 + triptych + numbered + atlas sheet).
Tests: `test_weather_candidate.gd` 40/40, `test_weather_v2.gd` 38/38,
iso slice v3 17/17 (headless Blazium 2026-12-30).
Budgets MEDIUM rain700/snow450, pools 48/96/32, zero extra real lights.
Candidate only: Gate 0/18, final art 0, device/listening NOT RUN. No commit/push.
