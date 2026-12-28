#!/usr/bin/env bash
# Hash cycle16 claim paths (read-only). Caller redirects stdout.
cd ~/workspace/Eclipsia || exit 2
{
  find studio/evidence/elyra-final-cycle16 studio/evidence/elyra-idlefix-cycle16 \
       studio/evidence/ui-cycle16 studio/evidence/audio-cycle16 \
       studio/evidence/gate1a-cycle16 studio/evidence/budget-cycle16 -type f
  printf '%s\n' \
    game/scripts/ui/service_screen.gd game/scripts/ui/front_end_flow.gd \
    game/scripts/ui/pause_settings_panel.gd game/scripts/ui/safe_area_layout.gd \
    game/scripts/main_3d.gd game/scripts/sanctuary.gd \
    game/tools/capture_ui_cycle16.gd \
    game/tests/gdscript/test_ui_cycle16_20261228.gd \
    game/scripts/audio/audio_wiring.gd game/scripts/audio/audio_event_registry.gd \
    game/assets/audio/REGISTRY.json \
    game/assets/audio/sfx/sfx_boss_telegraph_signature.wav \
    game/assets/audio/sfx/sfx_boss_signature_strike.wav \
    game/tests/gdscript/test_audio05_cycle16.gd \
    game/tests/gdscript/test_gate1a_cycle16.gd \
    game/tools/residency_audit.py game/tools/cast_residency_model.py \
    game/tools/page_split.py game/tools/residency_adopt_dryrun.py \
    game/scripts/world/cast_residency.gd \
    tools/studio/sprite_validator.py
} | sort -u | while IFS= read -r f; do sha256sum "$f"; done
