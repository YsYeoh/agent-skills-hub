---
name: agent-3d-models
description: Build 3D models without Blender using the 7 AI-agent GitHub projects from the reel (Forma/Sculta for modeling, Hullyeah for cleaning and collision, BoneDry for rigging, Jolteon for rendering, make-the-film for short films, BlendRelay MCP and FreeCAD MCP as bridges). Use when an agent needs 3D assets, previews or a short film and should not open a GUI.
license: MIT
---

# Agent 3D Models

Use the 7 projects in `AGENT-3D-TOOLS.md` to build 3D work without Blender. Recorded from the reel "Your AI agent can build entire 3D models without Blender" (nicksaraevhq, 2026-12-10).

## When to use

- An agent needs a hard-surface part, prop, game-ready asset, render preview or short film.
- Blender would be the default, but nobody should open a window.
- Do not use for website backgrounds (`DESIGN-KEYWORDS.md`), hero effects (`DESIGN-EFFECTS.md`) or web motion (`MOTION-EFFECTS.md`, `UI-ANIMATIONS.md`).

## Steps

1. Pick only the stages the task needs. A bolt needs Model only. A game asset needs Model, Clean and Rig. A preview needs Render. A film needs make-the-film.
2. Model with Forma, now Sculta (wrong-nebula/sculta): pure-Rust headless engine, CLI and MCP, primitives, booleans and bevels from a text script. Export GLB and read the file back.
3. Clean with Hullyeah (wrong-nebula/hullyeah): condition messy scan or GenAI meshes into watertight, UV-packed assets with collision hulls. Do not hand-fix in a GUI.
4. Rig with BoneDry (wrong-nebula/bonedry): headless rigging and procedural animation, export game-engine-ready.
5. Render with Jolteon (wrong-nebula/jolteon): zero-dependency headless renderer, preview PNG straight from the terminal.
6. Film with make-the-film (JamesDimachkie/make-the-film): a 57-line skill, install with `npx skills add JamesDimachkie/make-the-film`. The agent writes its own renderer and synthesized stereo score from scratch, synced picture and sound, no Blender, no video model, no templates.
7. Only if the task genuinely needs the desktop app, drive it over MCP: BlendRelay MCP for Blender (shefq/blendrelay-mcp) or FreeCAD MCP (neka-nat/freecad-mcp).

## Rules

- CLI and MCP in, files out. The agent reads back the .glb, .obj, .stl or PNG the tool wrote, never a viewport.
- Small tools in a pipeline, not one big app. Run only the stages the task needs.
- The reel says 13 projects and names 7. Record only the 7 it shows; do not invent the other six.
- Star counts and repo names drift (Forma already renamed to Sculta). Verify the repo URL live before installing anything.
