# Panel Editor — spec for a future build

Ken's idea, 2027-01-01. Not built yet; build when tweak round-trips become the pain
(likely: multiple series, several hours a day). This doc is the starting point for
whoever builds it (Claude, Muse, or Ken).

## Problem
Every small adjustment (move a character 20%, nudge camera, fix a bubble tail)
currently round-trips through an agent: describe -> interpret -> render -> check ->
repeat. Slow, and regeneration causes regressions. Big changes are faster via agent;
small tweaks should be direct manipulation.

## Principle
Panels are data, not renders. A panel = camera transform + character
transforms/poses/expressions + props + lettering. The editor reads/writes that data;
the existing Blender scene code renders from it, unchanged. Editing state, never
regenerating it, is what kills regressions.

## Scope: tweaking tool, not creation tool
In scope v1:
- Page view: panel grid, drag to rearrange/resize panels, split/merge
- Panel view: drag characters (position, scale, rotation), orbit/pan/zoom camera,
  rough angle setting by eye instead of by description
- Character palette: add any registered character/prop to a panel by click/search
- Lettering: drag bubbles, edit text, tails auto-point at the speaker character
  (fixes the #1 recurring review-note class), SFX placement
- Per-panel "ask agent" box: natural-language edit applied to panel data
  (e.g. "add Finley, angry"), result visible immediately
- Live preview render per panel (low-res) + full chapter render on demand
- Undo history per panel; diff view vs last agent build

Out of scope v1 (agent territory):
- Pose/expression authoring beyond picking from existing presets
- New character/prop modelling
- Story/script writing

## Architecture sketch
- Data layer: JSON per chapter (pages -> panels -> entities), versioned in repo.
  Existing film19-30 scene code refactored to consume panel JSON where practical;
  editor writes the same JSON. Migration can be chapter-by-chapter.
- Character proxies: simplified meshes exported from the Blender builders, loaded in
  three.js for the viewport. Proxy transforms must map 1:1 to Blender transforms
  (metres, Z-up converted at the boundary; people face -Y).
- Frontend: local web app (runs on Ken's computer, phone-readable for review).
  three.js viewport + 2D page layout. No cloud dependency.
- Render bridge: headless Blender (bpy) worker; request panel/page/chapter render,
  stream back PNG. Cache by panel-data hash so unchanged panels never re-render.
- Agent bridge: the ask-agent box sends panel JSON + instruction to a model,
  receives edited JSON, validates against schema + panel-guide checklist before apply.

## Build phases
1. Panel JSON schema + exporter from one existing chapter; renderer consumes it.
2. Read-only page/panel viewer with live previews.
3. Direct manipulation: transforms, camera, panel layout, lettering.
4. Character palette + presets (pose/expression pickers).
5. Ask-agent box + validation + undo/diff.
6. Multi-series: character/prop registries per series, shared editor.

## Success test
Ken's tweak pass on a chapter rough takes minutes, not a notes round; review notes
shrink to story-level items; zero regressions from regeneration.

## Pipeline quick wins (before/independent of the editor)

Already lightweight (code-built scenes, no .blend bloat, low-DPI roughs), but:

### Rendering
- **Cache unchanged panels:** hash panel scene data, re-render only changed panels.
  Biggest single win on notes rounds (20 of 200 panels touched = ~10x).
- **Parallel renders:** panels are independent; render across processes/cores.
- **Two-tier preview:** ultra-low-res/fast pass for layout checks (positions, tails,
  counts); full render only once layout is approved.
- **Warm Blender process:** one persistent bpy process per chapter, no cold start
  per panel.

### Adjustments
- **Panel data as JSON** (editor phase 1): agents editing data instead of code is
  faster and regression-proof even without the editor UI.
- **Checklist validation script:** machine-checkable panel-guide rules (tail targets,
  bullet counts, caption order, known-info repeats) run before Ken sees a rough.
- **Diff renders:** side-by-side old/new panels in review PDFs for at-a-glance
  fix verification.

### Building scenes
- **Character/prop registry with presets:** named poses/expressions/outfits
  (e.g. "Finley: businessman, grey kart"); character sheets made machine-readable.
- **Template panels:** parameterized common stagings (two-shot dialogue,
  over-shoulder, splash, establishing); agents compose instead of inventing staging,
  reducing repeated-staging notes.

## Panel render caching — detailed spec

Inspected 2027-01-01 against chapters 25–30 (`models/manga/source/film25–30`),
`source/film/comic.py`, `ink.py`, `trim.py`, and `book-3/build/`.

### How it renders now
- Unit of work is the **panel** (id like `1a`, `24a`), defined in `panels.py` via
  `p(id, scene, at, look, lens, fn=..., **tone)`; page layout (`page/two/three/full`)
  assigns each panel its pixel `box`/`res` on the 2138×3075 (300 dpi) page.
- `render.sh PANEL..` fans out with `xargs -P${W:-3} -n${N:-4}`: 3 workers, 4 panels
  per process. Each worker cold-starts Python + bpy + the whole film module chain,
  runs `comic.py` then `ink.py` for its batch. Blender threads fixed at 2.
- `comic.py` builds the scene per panel and renders **two passes**: `_b.exr`
  (light/colour, Cycles 8 spp at 0.45× panel res) and `_g.exr` (geometry/index
  passes, 1 spp at 2×), packed by `pack.py` into `PANEL.npz` + `PANEL.json`
  (fg/rim object lists, projected points, material/object index maps).
- `ink.py` turns npz+json into the final panel PNG at 2× panel res (ink lines,
  flat tones, screentone; chapter-specific material rules keyed by BOOK).
- Lettering (`letters.py`, dict `L` per panel id) is applied later at page
  assembly, not baked into panel art. Pages assemble into `~/w/roughpagesNN/`,
  then `review.py` builds the phone PDF; book build (`book-3/build/`) consumes
  finished pages, rough PDF pages only as fallback.
- Resolution tiers: `SC=1` print (300 dpi geometry, output `~/w/artNN/`),
  `SC=.4` rough (`~/w/roughNN/`, 8 spp, looser ink thresholds).
- **Existing cache:** `comic.py` skips a panel if `PANEL.npz` exists and `SC==1`
  (override `FORCE=1`). Existence only — no invalidation. Editing a scene,
  camera, or builder silently reuses stale art unless a human remembers FORCE
  or deletes files. Rough tier never skips. This is the gap to fix.

### Dependencies (what a panel's pixels actually depend on)
Transitive and wide: `panels.py` (camera, tone dicts, layout res/box),
`scenes.py` (scene builders), `film.py` chain (chapter inherits previous
chapters' film/scenes/letters as `filmNNb.py`, plus copied builder modules —
`sale25.py`, `mother27.py`, `frogid.py`, town/shrimp/frogs/folk, etc. per
`setup.sh`), `comic.py`/`ink.py`/`pack.py` themselves, `trim.py` constants,
env (`SC`, `BLUE`, `FILM_VO`), bpy/Blender version, and panel kwargs
(`hide`, `nofg`, `flat`, `cuts`, `exp`, `spp`, `roll`, `flip`, lambdas in
`fn`/`extra` — closures, not serializable data).
Lettering depends only on `letters.py` + panel `box/res` + projected points
in `PANEL.json`; it must not invalidate art.

### Cache design
Three layers, each content-addressed, checked before spawning workers:
1. **Passes** (`npz`+`json`): key = hash of (panel id, chapter source-closure
   hash, panel res, SC tier, env flags, bpy version, comic.py/pack.py hash).
2. **Inked panel PNG**: key = hash of (passes key, ink.py hash, BOOK rules,
   panel tone/flat/cuts kwargs). Tone-only tweaks re-ink without re-rendering.
3. **Lettered page**: key = hash of (inked panel keys on page, letters.py
   entries for those panels, layout geometry, trim.py hash). Dialogue edits
   re-letter only, seconds not minutes.

- **Source-closure hash:** hash every `.py` in the chapter workspace (`~/w/filmNN/`)
  that the panel import graph can reach; v1 simply hashes all workspace `.py`
  files (conservative: any builder edit invalidates the chapter — correct, if
  coarse). v2 refinement: per-panel AST segment of the `p(...)` call + the
  scene function's source + imported builder modules, so editing one scene
  invalidates only its panels. Closures/lambdas are hashed by source text,
  never by value.
- **Manifest:** `~/w/cacheNN/manifest.json` maps panel id -> {passes key,
  ink key, page key, timestamps, render seconds}. `render.sh` consults it and
  passes only stale panels to xargs; `--force` and `--panel` overrides kept.
- **Store:** content-addressed files `~/w/cacheNN/<key>.npz|.json|.png`,
  hardlinked/copied into `artNN/`/`roughNN/` on hit. Atomic write (tmp+rename)
  + per-panel lockfile so parallel workers never read a half-packed npz.
- **Invalidation rules:** scene/camera/builder/comic change -> layer 1;
  ink.py/tone/flat change -> layer 2 only; letters/layout/trim change ->
  layer 3 only; SC tier and bpy version are part of every key (rough and
  print never share entries); deleted/renamed panel ids orphan entries,
  pruned by manifest sweep, never reused by a different panel with same id
  unless the full key matches.
- **Storage:** inked print panels in repo (`print-art/chapter-18`) average
  ~205 KB, ~105 files/22 MB per chapter; npz passes are the bulk (measure on
  first run; budget 0.5–2 GB per chapter across both tiers). Cache lives in
  `~/w/` (not git), LRU-prune rough tier first, keep print tier for the
  current book. Repo keeps only final print-art PNGs as now.
- **Parallel fit:** unchanged fan-out (W=3, N=4, 2 Blender threads); cache
  check is a pre-pass in `render.sh`, so hits cost no worker spawn. Warm-process
  work (separate quick win) composes: fewer cold starts for the panels that do
  render. Report hit/miss + seconds saved in the render log summary.

### Rollout
1. Manifest + layer-1 key (whole-workspace hash), replace existence skip.
2. Layer 2/3 keys; letters-only and tone-only fast paths.
3. Per-panel AST hashing (v2 granularity) once manifest proves trustworthy.
Success: a notes round touching 20 panels re-renders ~20 panels, dialogue-only
rounds render none, and no stale panel ever ships because FORCE was forgotten.
