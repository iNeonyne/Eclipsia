#!/usr/bin/env python3
"""Props/env manifest validator, incl. Sunset Steps feel style gate.

Owner style decision (2026-12-31): world/env should feel like Sunset
Steps -- voxel/pixel diorama, timber houses, warm lamp pools, fog /
fake tilt-shift, dense detail, tiny sprite in a big detailed scene.
Feel reference only: own implementation, no copied scene/geometry/
brand/assets. Licence notes: studio/research/
netaart-sunset-steps-source-check.md (content CC BY 4.0, original
src/tools code MIT at pinned commit; retain notices + credit if ever
adapted, no implied endorsement).

Validator PASS = mechanics/style-manifest only. It never implies look
PASS: independent QC >=85 visual + >=85 style and owner verdict still
gate lock/show. House/tree candidates passed mechanics and failed
look (72/70, 69/66) -- that is why the style fields below are
required, not optional decoration.
"""
import json
import math
import re
import pathlib
import sys

TIERS = {'hero': 2500, 'modular': 800, 'dressing': 400,
         'scatter': 200, 'tree': 1500}
DETAIL_LAYERS = {'texture', 'trim', 'props', 'ground', 'light-life'}
DEPTH_LAYERS = {'foreground', 'subject', 'background'}
PROOF_STATES = {'day', 'sunset', 'night'}
# Bible proof reference alphas; tolerance keeps state grading tunable.
POOL_ALPHA = {'day': 0.0, 'sunset': 0.38, 'night': 0.55}
POOL_ALPHA_TOL = 0.05
PIVOT_TYPES = {'ground-centre', 'hinge', 'socket', 'axle', 'hang',
               'sway-root'}
MOTIONS = {'rotate', 'swing', 'slide', 'bob', 'spin', 'sway'}
WEATHER_STATES = {'clear', 'rain', 'snow'}
# Starting particle guardrails from weather skill; device proof decides.
PARTICLE_BUDGET = {'rain': 700, 'snow': 450}
# Per-map sunset look preset guardrails (PR24 research, candidate).
VOXEL_UNIT_RANGE = (0.0625, 0.25)
SPRITE_FLOOR_MIN = 0.35
REAL_OMNI_MAX = 4
SUNSET_REQUIRED = ('preset', 'sun_colour', 'ambient_colour', 'fog_colour',
                   'sprite_emissive_floor', 'lamp_pool_radius_m',
                   'fake_pools', 'real_omni_lights', 'post')

# --- Prop taxonomy / catalogue (owner 2026-12-31: categorize props) ---
# Axes never mix: category=what, tier=budget, tags=function,
# placement=where, status=gate. Source: studio/props/taxonomy.json
TAXONOMY_PATH = (pathlib.Path(__file__).resolve().parents[2]
                 / 'props' / 'taxonomy.json')
_ID_RE = re.compile(r'^[a-z][a-z0-9]*(_[a-z0-9]+)+$')


def load_taxonomy(path=None):
    return json.loads(pathlib.Path(path or TAXONOMY_PATH).read_text())


def _check_taxonomy_fields(pid, x, tax, errs, require_id_form=False):
    cats = tax.get('categories') or {}
    cat, sub = x.get('category'), x.get('subcategory')
    if cat not in cats:
        errs.append(pid + ' category invalid/missing: ' + str(cat))
    elif sub not in cats[cat]:
        errs.append(pid + ' subcategory invalid for ' + cat + ': '
                    + str(sub))
    tags = x.get('tags')
    if not isinstance(tags, list) or not tags:
        errs.append(pid + ' tags must be non-empty list')
    else:
        bad = [t for t in tags if t not in (tax.get('tags') or [])]
        if bad:
            errs.append(pid + ' tags unknown: ' + ','.join(map(str, bad)))
        if len(set(tags)) != len(tags):
            errs.append(pid + ' tags duplicate')
        if len(tags) > 8:
            errs.append(pid + ' tags >8 (facet cap, anti-sprawl)')
    if x.get('placement') not in (tax.get('placements') or []):
        errs.append(pid + ' placement invalid/missing')
    ctx = x.get('contexts')
    if not isinstance(ctx, list) or not ctx or \
            any(c not in (tax.get('contexts') or []) for c in ctx):
        errs.append(pid + ' contexts invalid/missing')
    if x.get('interaction') not in (tax.get('interactions') or []):
        errs.append(pid + ' interaction invalid/missing')
    if x.get('tier') == 'scatter' and x.get('interaction') not in (None, 'none'):
        errs.append(pid + ' scatter interaction must be none')
    if x.get('status') not in (tax.get('statuses') or []):
        errs.append(pid + ' status invalid/missing')
    if require_id_form and not _ID_RE.match(str(pid)):
        errs.append(pid + ' id must be lowercase snake_case')
    # Cross-axis rules: scatter never blocks/interacts.
    if x.get('tier') == 'scatter' and isinstance(tags, list) and \
            set(tags) & {'blocking', 'interactable'}:
        errs.append(pid + ' scatter cannot be blocking/interactable')
    # Gate honesty: qc-pass/locked/final need scores, locked+ owner.
    if x.get('status') in ('qc-pass', 'locked', 'final'):
        qc = x.get('qc') or {}
        if not (_num(qc.get('visual')) and qc['visual'] >= 85
                and _num(qc.get('style')) and qc['style'] >= 85):
            errs.append(pid + ' status ' + x['status']
                        + ' requires qc >=85+85')
    if x.get('status') in ('locked', 'final') \
            and x.get('owner_verdict') is not True:
        errs.append(pid + ' locked/final requires owner_verdict')


def validate_catalogue_data(d, tax=None):
    tax = tax or load_taxonomy()
    errs, seen, aliases = [], set(), set()
    for x in d.get('entries', []):
        pid = x.get('id', '?')
        if pid in seen:
            errs.append(pid + ' duplicate catalogue id')
        seen.add(pid)
        _check_taxonomy_fields(pid, x, tax, errs, require_id_form=True)
        if x.get('tier') not in TIERS:
            errs.append(pid + ' tier invalid')
        if not x.get('kit'):
            errs.append(pid + ' kit missing (parametric family)')
        var = x.get('variants')
        if not isinstance(var, list) or not var:
            errs.append(pid + ' variants must be non-empty list')
        elif len(set(var)) != len(var):
            errs.append(pid + ' variants duplicate')
        for a in x.get('aliases') or []:
            if a in aliases or a in seen:
                errs.append(pid + ' alias collision: ' + str(a))
            aliases.add(a)
    counts = {}
    for x in d.get('entries', []):
        counts[x.get('category')] = counts.get(x.get('category'), 0) + 1
    return {'pass': not errs, 'errors': errs,
            'entries': len(d.get('entries', [])),
            'by_category': counts, 'qc_lock': 85, 'poco': 'NOT RUN'}


def validate_catalogue(p):
    return validate_catalogue_data(json.loads(pathlib.Path(p).read_text()))



def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _check_style(d, errs):
    s = d.get('style')
    if not isinstance(s, dict):
        errs.append('style missing (sunset-steps-feel block required)')
        return
    if s.get('preset') != 'sunset-steps-feel':
        errs.append('style.preset != sunset-steps-feel')
    # Own implementation only; copied scene/assets/brand never ship.
    if s.get('own_implementation') is not True:
        errs.append('style.own_implementation must be true')
    if s.get('copied_scene_assets'):
        errs.append('style.copied_scene_assets forbidden')
    if 'attribution' not in s:
        errs.append('style.attribution missing (empty = own, no adaptation)')
    if s.get('adapted_source') and not s.get('attribution'):
        errs.append('style.adapted_source requires attribution/notice')
    if not s.get('bible_version'):
        errs.append('style.bible_version missing')
    # Parametric variants, no hand-drawn one-offs (owner 2026-12-31).
    if s.get('parametric') is not True:
        errs.append('style.parametric must be true (seed/param variants)')
    if s.get('hand_drawn'):
        errs.append('style.hand_drawn forbidden')
    # Voxel/pixel diorama module: chunky masses on a declared module.
    mod = s.get('voxel_module_m')
    if not _num(mod) or not 0.05 <= mod <= 0.5:
        errs.append('style.voxel_module_m outside 0.05-0.5')
    if set(s.get('detail_layers') or []) != DETAIL_LAYERS:
        errs.append('style.detail_layers must be all 5 layers')
    if not DEPTH_LAYERS.issubset(set(s.get('depth_layers') or [])):
        errs.append('style.depth_layers needs foreground/subject/background')
    if s.get('flat_horizon'):
        errs.append('style.flat_horizon defect (layered horizon required)')
    # Warm lamp pools are data + radial falloff, not light nodes.
    pools = s.get('lamp_pools')
    if not isinstance(pools, dict):
        errs.append('style.lamp_pools missing')
    else:
        if pools.get('mode') != 'fake-radial':
            errs.append('lamp_pools.mode != fake-radial (no light nodes)')
        if pools.get('falloff') != 'radial-gradient':
            errs.append('lamp_pools.falloff != radial-gradient '
                        '(hard rectangular pools are a defect)')
        rim = pools.get('rim_alpha')
        if not _num(rim) or rim > 0.02:
            errs.append('lamp_pools.rim_alpha must be <=0.02')
        if pools.get('cue_shared_pane_spill') is not True:
            errs.append('lamp_pools cue must drive pane+spill together')
        if pools.get('sprite_tint_from_pool') is not True:
            errs.append('lamp_pools.sprite_tint_from_pool must be true')
        alpha = pools.get('alpha') or {}
        for state, ref in POOL_ALPHA.items():
            v = alpha.get(state)
            if not _num(v) or abs(v - ref) > POOL_ALPHA_TOL:
                errs.append('lamp_pools.alpha.%s off reference %.2f'
                            % (state, ref))
    # Fog state-coloured; fake tilt-shift before real DOF (POCO proof).
    fog = s.get('fog') or {}
    if fog.get('mode') != 'state-coloured' or fog.get('grey'):
        errs.append('style.fog must be state-coloured, never grey')
    dof = s.get('dof') or {}
    if dof.get('mode') == 'real' and not dof.get('poco_proof'):
        errs.append('style.dof real DOF gated on POCO proof (NOT RUN)')
    elif dof.get('mode') not in ('fake-tilt-shift', 'real', 'off'):
        errs.append('style.dof.mode must be fake-tilt-shift/real/off')
    # Sunset wash defect: sky gradient + capped orange.
    sunset = s.get('sunset') or {}
    if sunset.get('sky_gradient') is not True:
        errs.append('style.sunset.sky_gradient must be true')
    orange = sunset.get('orange_scale')
    if not _num(orange) or orange > 0.6:
        errs.append('style.sunset.orange_scale must be <=0.6 (-40% wash fix)')
    # Tiny sprite = tiny vs diorama masses, never below standard/floor.
    sprite = s.get('sprite') or {}
    if sprite.get('height_px') != 128:
        errs.append('style.sprite.height_px must be 128 (standard)')
    floor = sprite.get('readability_luminance_floor')
    if not _num(floor) or floor < 0.85:
        errs.append('style.sprite readability floor must be >=0.85')
    if sprite.get('in_scene_proof') is not True:
        errs.append('style.sprite.in_scene_proof must be true')
    _check_weather(s, errs)
    if set(s.get('proof_states') or []) != PROOF_STATES:
        errs.append('style.proof_states must be day/sunset/night')


def validate_sunset(s, errs):
    """Optional per-map look preset block (water/lighting, PR24)."""
    if not isinstance(s, dict):
        errs.append('sunset not object')
        return
    for k in SUNSET_REQUIRED:
        if k not in s:
            errs.append('sunset missing ' + k)
    floor = s.get('sprite_emissive_floor')
    if _num(floor) and not SPRITE_FLOOR_MIN <= floor <= 1.0:
        errs.append('sunset sprite floor below readability min')
    omni = s.get('real_omni_lights')
    if _num(omni) and omni > REAL_OMNI_MAX:
        errs.append('sunset too many real omni lights (fake pools)')
    if s.get('fake_pools') is not True:
        errs.append('sunset fake_pools must be true (fake-first)')
    post = s.get('post') or {}
    for k in ('dof', 'glow'):
        if post.get(k) not in (None, 'off', 'ab-test'):
            errs.append('sunset post %s must be off|ab-test until POCO' % k)
    if post.get('volumetric_fog'):
        errs.append('sunset volumetric fog not in Mobile renderer')
    pool = s.get('lamp_pool_radius_m')
    if _num(pool) and not 1.0 <= pool <= 6.0:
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
            if w.get('mode') not in ('fake-streaks', 'banded-shader',
                                     'ab-test'):
                errs.append('sunset water mode invalid')
            if w.get('screen_reflection'):
                errs.append('sunset water screen reflection forbidden; '
                            'fake streaks')
            if w.get('lamp_streaks') is not True:
                errs.append('sunset water needs lamp streaks')
            if w.get('temporal_proof') is not True:
                errs.append('sunset water needs temporal proof')


def _check_weather(s, errs):
    """Rain/snow/etc prepared in every kit, activation gated.

    Kits ship weather-ready (wet/snow-cap/wind hooks + particle
    budgets) so weather can switch on without reworking props;
    turning rain/snow on in Chapter 1 still needs slice + POCO
    proof. Weather never washes out sprite/telegraph readability.
    """
    w = s.get('weather')
    if not isinstance(w, dict):
        errs.append('style.weather missing (rain/snow ready required)')
        return
    if set(w.get('states') or []) != WEATHER_STATES:
        errs.append('weather.states must be clear/rain/snow')
    budgets = w.get('particle_budgets') or {}
    for state, cap in PARTICLE_BUDGET.items():
        v = budgets.get(state)
        if not _num(v) or v <= 0 or v > cap:
            errs.append('weather.particle_budgets.%s outside 1-%d'
                        % (state, cap))
    if w.get('pixel_sized_particles') is not True:
        errs.append('weather particles must be pixel-sized')
    if w.get('splash_ripples') is not True:
        errs.append('weather.splash_ripples must be true (rain read)')
    if w.get('wet_darkening') is not True:
        errs.append('weather.wet_darkening must be true')
    if w.get('snow_caps') is not True:
        errs.append('weather.snow_caps must be true (roof/ground caps)')
    if w.get('wind_sway') is not True:
        errs.append('weather.wind_sway must be true (stepped sway)')
    alpha = w.get('overlay_alpha_cap')
    if not _num(alpha) or alpha > 0.35:
        errs.append('weather.overlay_alpha_cap must be <=0.35 '
                    '(readability floor)')
    if w.get('temporal_proof') is not True:
        errs.append('weather.temporal_proof must be true '
                    '(contact sheet, not one still)')
    if w.get('activation') not in ('prepared', 'slice', 'live'):
        errs.append('weather.activation must be prepared/slice/live')
    if w.get('activation') == 'live' and not w.get('poco_proof'):
        errs.append('weather live gated on POCO proof (NOT RUN)')


def _check_pivot(pid, pivot, errs, label='pivot'):
    if not isinstance(pivot, dict):
        errs.append(pid + ' ' + label + ' missing')
        return
    if pivot.get('type') not in PIVOT_TYPES:
        errs.append(pid + ' ' + label + '.type invalid')
    axis = pivot.get('axis')
    if pivot.get('type') in ('hinge', 'axle', 'hang', 'sway-root') \
            and axis is None:
        errs.append(pid + ' ' + label + '.axis required for '
                    + str(pivot.get('type')))
    if axis is not None:
        if (not isinstance(axis, list) or len(axis) != 3
                or not all(_num(a) for a in axis)
                or all(a == 0 for a in axis)):
            errs.append(pid + ' ' + label + '.axis must be non-zero xyz')
        elif abs(math.sqrt(sum(a * a for a in axis)) - 1) > 0.01:
            errs.append(pid + ' ' + label + '.axis must be unit length')
    origin = pivot.get('origin_m')
    if origin is None:
        errs.append(pid + ' ' + label + '.origin_m required')
    elif (not isinstance(origin, list) or len(origin) != 3
            or not all(_num(a) for a in origin)):
        errs.append(pid + ' ' + label + '.origin_m must be xyz metres')
    if pivot.get('type') == 'socket' and not pivot.get('name'):
        errs.append(pid + ' ' + label + '.name required for socket')


def _check_moving(pid, x, errs):
    for part in x.get('moving_parts') or []:
        name = pid + '.' + str(part.get('name', '?'))
        _check_pivot(name, part.get('pivot'), errs, 'moving pivot')
        motion = part.get('motion')
        if motion not in MOTIONS:
            errs.append(name + ' motion invalid')
        period = part.get('period_s')
        if not _num(period) or period <= 0:
            errs.append(name + ' period_s must be >0')
        if motion in ('swing', 'sway', 'rotate'):
            rng = part.get('range_deg')
            if not _num(rng) or not 0 < rng <= 180:
                errs.append(name + ' range_deg outside 1-180')
        if motion in ('slide', 'bob'):
            rng = part.get('range_m')
            if not _num(rng) or not 0 < rng <= 2:
                errs.append(name + ' range_m outside 0-2')
        if not isinstance(part.get('collision_follows'), bool):
            errs.append(name + ' collision_follows must be bool')
        if not isinstance(part.get('phase_seed'), int) \
                or isinstance(part.get('phase_seed'), bool):
            errs.append(name + ' phase_seed int required '
                        '(no in-sync street motion)')
        if motion == 'spin':
            rpm = part.get('rpm')
            if not _num(rpm) or not 0 < rpm <= 30:
                errs.append(name + ' rpm outside 1-30')
        if motion == 'sway':
            rng = part.get('range_deg')
            if _num(rng) and rng > 15:
                errs.append(name + ' sway range_deg >15 (ambient cap)')
        if part.get('temporal_proof') is not True:
            errs.append(name + ' temporal_proof must be true')


def _check_prop_weather(pid, x, errs):
    w = x.get('weather')
    if w is None:
        if x.get('tier') in ('hero', 'modular'):
            errs.append(pid + ' weather hooks required (hero/modular)')
        return
    if w.get('wet') not in ('darken', 'none', 'sheltered'):
        errs.append(pid + ' weather.wet invalid')
    cap = w.get('snow_cap')
    if cap is not None and (not _num(cap) or not 0 <= cap <= 1):
        errs.append(pid + ' weather.snow_cap outside 0-1')
    sway = w.get('wind_sway')
    if sway is not None and (not _num(sway) or not 0 <= sway <= 1):
        errs.append(pid + ' weather.wind_sway outside 0-1')


def _check_prop(x, errs):
    pid = x.get('id', '?')
    tier = x.get('tier')
    if tier not in TIERS:
        errs.append(pid + ' tier')
    elif not _num(x.get('tris')) or x['tris'] > TIERS[tier]:
        errs.append(pid + ' tris')
    if x.get('floating'):
        errs.append(pid + ' floating')
    if x.get('blocks_path') or x.get('blocks_door'):
        errs.append(pid + ' blocks')
    if not x.get('palette64'):
        errs.append(pid + ' palette')
    if tier == 'scatter' and x.get('collision'):
        errs.append(pid + ' scatter collision')
    # Every prop declares its pivot; moving/weather hooks validated.
    _check_pivot(pid, x.get('pivot'), errs)
    try:
        _check_taxonomy_fields(pid, x, load_taxonomy(), errs)
    except Exception as exc:  # taxonomy file missing = fail loud
        errs.append(pid + ' taxonomy load failed: ' + str(exc))
    _check_moving(pid, x, errs)
    _check_prop_weather(pid, x, errs)
    # Optional measured fields: validated when a kit declares them.
    # Thresholds are the house/tree FAIL fix orders, candidate until
    # independent QC confirms them on a passing proof.
    if 'canopy_clusters' in x and not 18 <= x['canopy_clusters'] <= 30:
        errs.append(pid + ' canopy_clusters outside 18-30 (blob defect)')
    if 'cluster_radius_m' in x and not 0.35 <= x['cluster_radius_m'] <= 0.60:
        errs.append(pid + ' cluster_radius_m outside 0.35-0.60')
    if 'root_spread_ratio' in x and x['root_spread_ratio'] > 1.6:
        errs.append(pid + ' root_spread_ratio >1.6 (root disc defect)')
    if 'dapple_pct' in x and not 18 <= x['dapple_pct'] <= 28:
        errs.append(pid + ' dapple_pct outside 18-28')
    if 'smoke_alpha' in x and x['smoke_alpha'] > 0.25:
        errs.append(pid + ' smoke_alpha >0.25 (grey rock defect)')
    if 'door_clear_width_m' in x and x['door_clear_width_m'] < 1.0:
        errs.append(pid + ' door_clear_width_m <1.0')
    if 'riser_m' in x and x['riser_m'] > 0.24:
        errs.append(pid + ' riser_m >0.24')
    if 'draws' in x and x['draws'] > 30:
        errs.append(pid + ' draws >30 (merge/MultiMesh first)')
    vu = x.get('voxel_unit_m')
    if vu is not None and not (_num(vu)
                               and VOXEL_UNIT_RANGE[0] <= vu
                               <= VOXEL_UNIT_RANGE[1]):
        errs.append(pid + ' voxel unit out of range')
    if x.get('sunset') and x.get('contact_ao') is not True:
        errs.append(pid + ' sunset prop needs contact_ao')


def validate_data(d):
    errs = []
    draws = 0
    for x in d.get('props', []):
        _check_prop(x, errs)
        draws += 0 if x.get('instanced') else 1
    if d.get('texel_env_px_m') != 64:
        errs.append('texel')
    if d.get('layout') != 'map-planner':
        errs.append('layout')
    _check_style(d, errs)
    if 'sunset' in d:
        validate_sunset(d['sunset'], errs)
    return {'pass': not errs, 'errors': errs,
            'props': len(d.get('props', [])),
            'draw_estimate': draws, 'qc_lock': 85, 'poco': 'NOT RUN',
            'style_preset': (d.get('style') or {}).get('preset')}


def validate(p):
    return validate_data(json.loads(pathlib.Path(p).read_text()))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--catalogue':
        result = validate_catalogue(sys.argv[2])
    else:
        result = validate(sys.argv[1])
    print(json.dumps(result, indent=2))
    sys.exit(0 if result['pass'] else 1)
