# Rust toolchain anomaly — decision pack (2026-12-28, cycle3 docs)

> **Historical snapshot — not current direction/state.** Current: `studio/CURRENT.md` + direction lock 2026-12-28 (HD-2D, no art-QC gate, Pixel Snapper banned/Unfaker allowed, local tools Blazium+Blender+Git LFS only). Paths/tool/QC claims below may be superseded.


> Status: **QUARANTINED, NOT A ROUTE, NOT DELETED** (this cycle: no
> delete). Owner of decision: coordinator (BOUNDARIES rule 7);
> Neonyne go additionally required only if the decision is to
> unblock/run the execution-risk clones below. Ledger: D11.

## Verified facts (on disk, 2026-12-28)
- Deleted 2026-12-27 with the 2D-sprite-era tools (~813 MB then;
  APPS.md: "rust toolchain … only built deleted Rust tools").
- Present again: `tools/rust/ (machine-local, not approved)` = **1.1 GB**
  (`cargo/` + `rustup/`, `stable-x86_64-unknown-linux-gnu`,
  minimal profile per `rustup/settings.toml`), plus empty
  `tools/rust-tools/` (0 B, empty `.crates.toml`/`.crates2.json`).
- **Recent activity, provenance unrecorded:** dir mtimes
  2026-12-28 04:34–05:23 UTC (07:34–08:23 Asia/Damascus);
  cargo registry holds **450 cached crates** — something fetched/
  built with it today. No APPS.md entry, no Playbook/tool file,
  no finder route (`find_playbook.py "rust cargo pixfix"` = no
  route). Version NOT RUN (not executed while quarantined).
- Disk pressure is not a factor: 135 GB free of 150 GB (11% used);
  1.1 GB ≈ 0.8% of free space.
- **No currently approved consumer:** game is GDScript/Blazium;
  Sculta is a prebuilt musl binary (no toolchain needed);
  pixfix + spritefusion-normals are DELETED (binaries verified
  absent); Unfaker + spritefusion-pixel-snapper clones in
  `tools/hd2d/` are BLOCKED (execution-risk check 2026-12-28,
  Playbooks 120/22) — building either is exactly what would
  consume Rust, and neither may run without explicit Neonyne go.
  Tiled/SpriteTerrain/spright/pngquant likewise verified absent;
  revived LibreSprite/Laigter/Pixelorama verified present.

## Options
| Option | Effect | Cost / risk |
|---|---|---|
| **A. Keep quarantined + recorded (recommended interim)** | Stays on disk, BOUNDARIES rule 7 fence stands, APPS.md gains a quarantine entry; usable only by a named, approved Rust ticket | 1.1 GB held; precedent risk if quarantine has no expiry — mitigate with expiry below |
| B. Delete | Restores 2026-12-27 deletion intent; frees 1.1 GB; free to reinstall later | If Unfaker/Snapper is unblocked, reinstall + 450-crate refetch delay; **must first confirm no active lane is using it** (activity 08:23 today) |
| C. Adopt as approved tool | New `workflows/tools/rust.md` (tool files 31→32, full studio sync), APPS.md entry, route via Playbook 22 | Only justified by a named consumer ticket; otherwise invites Rust/GDExtension scope creep (Android risk) for zero current need |

## Recommendation
**A now, decide B-vs-C at the Unfaker/Pixel-Snapper unblock gate**
(or next docs cycle, whichever first): if Neonyne unblocks a
clone, adopt via C in the same change that names the ticket;
if not, delete via B after checking active lanes. Default until
decided: **do not route work to it, do not build the blocked
clones, do not delete** (recent activity may be a live lane).


> Correction 2026-12-28: Pixel Snapper is **banned**, Unfaker is **allowed**; local tools are Blazium+Blender+Git LFS only, Rust is not an approved route. Supersedes BLOCKED-clone wording above.
