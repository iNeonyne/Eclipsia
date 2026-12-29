# Mobile UI proof 2026-12-29
Pixel UI Kit purchased free, but no local Unity package cache found; purple/gold pixel UI recreated locally, no purchase/download.
Arena: safe-area HUD, HP panel, pause, joystick bottom-left, ATK/DASH/SKL/USE bottom-right. Joystick drives ArenaPlayer walk pose/position; dash burst; other buttons proof status (no weapon/VFX yet).
Home: safe-area touch bar overlay; existing menu untouched.
Compile/render Unity 7000.0.0b2 exit 0, MOBILE_UI_OK. Device touch NOT RUN. Candidate only.
QC fix: ArenaPlayer consumes MobileHud.MoveInput (single touch owner, raw touch-drag removed), joystick pointer-id/deadzone/knob travel, static reset on destroy, decorative panels raycast off. Device/notch/wide aspect still NOT RUN.
