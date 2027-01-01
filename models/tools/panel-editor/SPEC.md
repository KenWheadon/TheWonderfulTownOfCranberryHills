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
