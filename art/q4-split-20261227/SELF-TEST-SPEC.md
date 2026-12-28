# Q-4 — Elyra split self-test extension spec (maker, 2026-12-27)

Prep only: code below is ready to paste at integration, not applied live.
Goal: prove in-engine that Elyra body + white shards resolve every cell
from ≤3072 split parts at **512×768 @ 256 PPU** (the Nia pilot assertion
in `Cast256SelfTests`, extended to Elyra), with correct part mapping,
pivot, and body/shard alignment. Pixel byte-identity stays with the
python verify (`make_q4_parts.py` / splitter `--verify`) — Unity cannot
read ASTC pixels back (`isReadable: 0`), so no in-engine test can prove
cell content; it proves geometry, density, and wiring.

## Where it lives (assembly constraint, checked)

`Cast256SelfTests` is in `Eclipsia.Gameplay`; `ElyraSprite` is in
`Eclipsia.Presentation`, which references Gameplay — Gameplay cannot
reference Presentation back (circular). So **do not** extend
`Cast256SelfTests` with Elyra calls. Instead:

1. New `Assets/Presentation/ElyraSplitSelfTests.cs` (same assembly as
   `ElyraSprite`, uses its `internal TryBuildSplitFrames` seam from
   `ElyraSprite.split.patch`). Paths are hardcoded in the test on
   purpose: a stem rename must break the test, not silently follow.
2. Wrapper in `Assets/Tests/EditMode/SelfTestWrappers.cs` (Tests asmdef
   already references Presentation):
   `[Test] public void ElyraSplit() { AssertPass(ElyraSplitSelfTests.RunAll()); }`
   plus `using Eclipsia.Presentation;`.
3. Optional: `Assets/Editor/Cast256Screenshot.cs` also runs
   `ElyraSplitSelfTests.RunAll()` beside `Cast256SelfTests.RunAll()`
   so the capture pass fails loudly on a broken part.
4. `Tools/run_self_tests.sh`: **no phase-2 entry** (needs Resources +
   Unity, like Cast256 which is likewise absent headless). Phase 1
   compile-checks it automatically via `find Assets/Presentation`.

## Assertions (all 96 cells: 48 body + 48 shards)

Per layer (`CHAR_ElyraCHoodOff_Sheet_256`, `CRY_ElyraWhiteShards_Sheet_256`):
- `TryBuildSplitFrames` returns non-null (any missing/invalid part
  fails the whole layer — no partial grid, no source fallback).
- Every cell non-null; `rect` 512×768; `pixelsPerUnit` 256 (±0.01) —
  this is the density proof: capped source import would give
  256×384 @ ~128 and fail here on Android-imported assets.
- Part mapping: rows 0–3 texture name ends `_P0_256`, rows 4–7
  `_P1_256`; texture canvas exactly 3072×3072 (≤3072 both axes);
  P0/P1 are distinct texture objects.
- Rect position: `rect.x == col*512`,
  `rect.y == 3072 - ((row % 4) + 1) * 768`. Boundary cells spelled
  out: index 23 (row 3, col 5) → P0 rect (2560, 0); index 24
  (row 4, col 0) → P1 rect (0, 2304).
- Pivot/world size: `bounds.size == (2, 3)`, `bounds.min.y == -0.5`
  (128 px below foot pivot), `bounds.max.y == 2.5` (640 px above).
- Body/shard alignment: same row/col → identical rect, PPU, bounds;
  different textures (shards stay a separate layer, canon §26).

Note on exactness: rect/PPU/canvas assertions demand full-density
import. That is intended in editor/EditMode and on Android (cap 3072 =
part canvas, no downscale). The runtime proportional-PPU path remains
a safety net for hypothetical smaller caps; a device that downscaled
would fail this test loudly rather than silently ship 128 PPU — that
failure is the signal to revisit the cap/ASTC decision, not to relax
the test.

## Ready-to-paste code

```csharp
using System.Collections.Generic;
using UnityEngine;

namespace Eclipsia.Presentation
{
    /// <summary>Q-4 split-density fixtures: Elyra body + white
    /// shards resolve all 48+48 cells from <=3072px parts at
    /// 512x768@256PPU (source sheets would import ~128 PPU on
    /// Android). Candidate art; empty failures = pass. Pixel
    /// byte-identity is proven by Tools/split_cast256_sheet.py
    /// --verify, not here (ASTC is not CPU-readable).</summary>
    public static class ElyraSplitSelfTests
    {
        private static readonly string[] Layers = {
            "Production256/CHAR_ElyraCHoodOff_Sheet_256",
            "Production256/CRY_ElyraWhiteShards_Sheet_256" };

        public static List<string> RunAll()
        {
            var failures = new List<string>();
            var grids = new Sprite[Layers.Length][,];
            for (int layer = 0; layer < Layers.Length; layer++)
            {
                string path = Layers[layer];
                Sprite[,] frames = ElyraSprite.TryBuildSplitFrames(path);
                grids[layer] = frames;
                if (frames == null)
                {
                    failures.Add(path + " split parts missing/invalid");
                    continue;
                }
                Texture2D part0 = null, part1 = null;
                for (int row = 0; row < 8; row++)
                    for (int col = 0; col < 6; col++)
                    {
                        Sprite c = frames[row, col];
                        string id = path + " cell " + row + "," + col;
                        if (c == null) { failures.Add(id + " missing"); continue; }
                        if (Mathf.Abs(c.rect.width - 512f) > 0.01f
                            || Mathf.Abs(c.rect.height - 768f) > 0.01f
                            || Mathf.Abs(c.pixelsPerUnit - 256f) > 0.01f)
                            failures.Add(id + " not 512x768@256PPU ("
                                + c.rect.width + "x" + c.rect.height
                                + "@" + c.pixelsPerUnit + ")");
                        float wantX = col * 512f;
                        float wantY = 3072f - ((row % 4) + 1) * 768f;
                        if (Mathf.Abs(c.rect.x - wantX) > 0.01f
                            || Mathf.Abs(c.rect.y - wantY) > 0.01f)
                            failures.Add(id + " rect at " + c.rect.x
                                + "," + c.rect.y + " want " + wantX
                                + "," + wantY);
                        string wantPart = row < 4 ? "_P0_256" : "_P1_256";
                        if (c.texture == null
                            || !c.texture.name.EndsWith(wantPart)
                            || c.texture.width != 3072
                            || c.texture.height != 3072)
                            failures.Add(id + " texture "
                                + (c.texture == null ? "null"
                                    : c.texture.name + " "
                                      + c.texture.width + "x"
                                      + c.texture.height)
                                + " want *" + wantPart + " 3072x3072");
                        if (row < 4) part0 = c.texture; else part1 = c.texture;
                        Bounds b = c.bounds;
                        if (Mathf.Abs(b.size.x - 2f) > 0.01f
                            || Mathf.Abs(b.size.y - 3f) > 0.01f
                            || Mathf.Abs(b.min.y + 0.5f) > 0.01f
                            || Mathf.Abs(b.max.y - 2.5f) > 0.01f)
                            failures.Add(id + " bounds " + b.size
                                + " minY " + b.min.y + " maxY "
                                + b.max.y + " want 2x3, -0.5..2.5");
                    }
                if (part0 != null && part0 == part1)
                    failures.Add(path + " P0/P1 same texture object");
            }
            // Body/shard alignment, separate layers.
            if (grids[0] != null && grids[1] != null)
                for (int row = 0; row < 8; row++)
                    for (int col = 0; col < 6; col++)
                    {
                        Sprite body = grids[0][row, col];
                        Sprite shard = grids[1][row, col];
                        if (body == null || shard == null) continue;
                        if (body.rect != shard.rect
                            || body.texture == shard.texture)
                            failures.Add("body/shard misaligned or "
                                + "shared texture at " + row + "," + col);
                    }
            return failures;
        }
    }
}
```

## Mutation / negative checks (integrator, once, on a scratch copy)

Per workflow mutation rule — prove the test can fail before trusting it:
1. Rename `CHAR_ElyraCHoodOff_Sheet_P1_256.png` away → RunAll must
   report body layer missing/invalid (and ElyraSprite LogError, no
   fallback). Restore.
2. Point one layer path at the capped source stem behaviour (simulate
   by temporarily reverting the patch) → rect/PPU assertions fail at
   256×384@128 on Android import; in editor the source imports full
   size, so this mutation only bites on device/Android-import check —
   record which environment proved it, don't claim editor proof.
3. Swap P0/P1 file contents → in-engine test still passes (names/rects
   unchanged); python `--verify` must fail. This is the documented
   boundary between the two proofs; both run at integration.

## Evidence owed at integration (NOT RUN in prep)

Frozen-tree compile; EditMode `ElyraSplit` + `Cast256` green;
screenshot pass all 8 directions body+shards at phone size;
independent QC side-by-side (identity sheet, CAST256 order: Elyra
last); device import dims/format + FPS/thermal under Neonyne APK go.
Until then: candidate, density unproven on device.
