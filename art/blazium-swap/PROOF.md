# Blazium proof 2026-12-27
Engine: Blazium 0.9.149.release (4.8.dev.blazium).60a2daaec, official cdn.blazium.app, SHA256 editor bbdf9493…fb1 OK, android_debug 59f15d79…395 OK, android_release af57eef8…a6c OK. MIT, no account/royalty.
Install: ~/workspace/tools/blazium/blazium; templates ~/.local/share/blazium/export_templates/0.9.149.release/ (android debug+release only, not 1.55GB tpz).
Headless import exit0; autotest 17/17 PASS.
APK: your_files/eclipsia-blazium/Eclipsia-Blazium-debug.apk 36MB sha256 da6246f74e30408b97f7acb53157f4447f3cb48bb40ed9b360ef3f1b4fcb41bd, apksigner OK, com.eclipsia.game, BlaziumApp activity. Local only, not sent/published/installed. Device/FPS/touch/visual NOT RUN. Gate1A 0/2, Ch1 not ready.
Trap found: /tmp 100% full broke APK align/unzip; cleaned godot-tpz etc.
Deleted: tools/godot + godot-toolchain (~1.6GB) after proof; debug keystore moved tools/blazium/keystores/.
Risks vs Godot: smaller fork/community, 4.8.dev base, faster churn (0.9.83-142 Android launch bug fixed 149), extra modules/APK +6MB, docs/skills thinner, project.blazium conversion locks out stock Godot (not converted, project.godot kept), templates must match exactly.
