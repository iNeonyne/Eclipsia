#!/usr/bin/env python3
"""Props/env validator incl. Sunset voxel-diorama checks (2026-12-31).

Backward compatible: old manifests (layout/texel/props) still validate.
New optional blocks:
  sunset: per-map look preset (fake-first post, sprite readability floor)
  prop fields: voxel_unit_m, contact_ao, merged, draws, silhouette_id_px
Research: studio/research/sunset-voxel-diorama-2026-12-31.md
"""
import json, sys, pathlib

TIERS = {'hero': 2500, 'modular': 800, 'dressing': 400, 'scatter': 200, 'tree': 1500}
# Sunset diorama guardrails (owner-changeable decisions, device proof decides)
VOXEL_UNIT_RANGE = (0.0625, 0.25)   # 1/16..1/4 m; sprite 80px/m, env 64px/m
MAX_DRAWS_PER_PROP = 30             # merged-per-material target (house lesson)
SPRITE_FLOOR_MIN = 0.35             # emissive/readability floor at dusk
REAL_OMNI_MAX = 4                   # fake pools for the rest (mobile)
SUNSET_REQUIRED = ('preset', 'sun_colour', 'ambient_colour', 'fog_colour',
                   'sprite_emissive_floor', 'lamp_pool_radius_m',
                   'fake_pools', 'real_omni_lights', 'post')


def _is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate_sunset(s, errs):
    if not isinstance(s, dict):
        errs.append('sunset not object'); return
    for k in SUNSET_REQUIRED:
        if k not in s:
            errs.append(f'sunset missing {k}')
    floor = s.get('sprite_emissive_floor')
    if _is_num(floor) and not (SPRITE_FLOOR_MIN <= floor <= 1.0):
        errs.append('sunset sprite floor below readability min')
    omni = s.get('real_omni_lights')
    if _is_num(omni) and omni > REAL_OMNI_MAX:
        errs.append('sunset too many real omni lights (fake pools instead)')
    if s.get('fake_pools') is not True:
        errs.append('sunset fake_pools must be true (fake-first)')
    post = s.get('post') or {}
    # Real DOF/glow only as measured A/B toggles, never default-on
    for k in ('dof', 'glow'):
        if post.get(k) not in (None, 'off', 'ab-test'):
            errs.append(f'sunset post {k} must be off|ab-test until POCO proof')
    if post.get('volumetric_fog'):
        errs.append('sunset volumetric fog not in Mobile renderer')
    pool = s.get('lamp_pool_radius_m')
    if _is_num(pool) and not (1.0 <= pool <= 6.0):
        errs.append('sunset lamp pool radius out of range')
    if s.get('sprite_tint_from_pools') is not True:
        errs.append('sunset sprite must tint from same pool field')
    if s.get('contact_ao') is not True:
        errs.append('sunset contact AO required (grounding)')
    w = s.get('water')
    if w is not None:
        if not isinstance(w, dict):
            errs.append('sunset water not object')
        else:
            if w.get('mode') not in ('fake-streaks', 'banded-shader', 'ab-test'):
                errs.append('sunset water mode fake-streaks|banded-shader|ab-test')
            if w.get('screen_reflection'):
                errs.append('sunset water screen reflection breaks tile sub-passes; fake streaks')
            if w.get('lamp_streaks') is not True:
                errs.append('sunset water needs lamp streaks')
            if w.get('temporal_proof') is not True:
                errs.append('sunset water needs temporal proof')


def validate(p):
    d = json.loads(pathlib.Path(p).read_text()); errs = []; draws = 0
    for x in d.get('props', []):
        if x['tier'] not in TIERS:
            errs.append(x['id'] + ' tier')
        elif x['tris'] > TIERS[x['tier']]:
            errs.append(x['id'] + ' tris')
        if x.get('floating'):
            errs.append(x['id'] + ' floating')
        if x.get('blocks_path') or x.get('blocks_door'):
            errs.append(x['id'] + ' blocks')
        if not x.get('palette64'):
            errs.append(x['id'] + ' palette')
        if x['tier'] == 'scatter' and x.get('collision'):
            errs.append(x['id'] + ' scatter collision')
        vu = x.get('voxel_unit_m')
        if vu is not None and not (_is_num(vu) and VOXEL_UNIT_RANGE[0] <= vu <= VOXEL_UNIT_RANGE[1]):
            errs.append(x['id'] + ' voxel unit out of range')
        pd = x.get('draws')
        if _is_num(pd) and pd > MAX_DRAWS_PER_PROP:
            errs.append(x['id'] + ' draws>30 merge per material')
        if x.get('sunset') and x.get('contact_ao') is not True:
            errs.append(x['id'] + ' sunset prop needs contact_ao')
        draws += 0 if x.get('instanced') else 1
    if d.get('texel_env_px_m') != 64:
        errs.append('texel')
    if d.get('layout') != 'map-planner':
        errs.append('layout')
    if 'sunset' in d:
        validate_sunset(d['sunset'], errs)
    return {'pass': not errs, 'errors': errs, 'props': len(d.get('props', [])),
            'draw_estimate': draws, 'qc_lock': 85, 'poco': 'NOT RUN'}


if __name__ == '__main__':
    print(json.dumps(validate(sys.argv[1]), indent=2))
