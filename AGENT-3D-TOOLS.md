# Build 3D Models Without Blender: 7 AI-Agent Projects

A working list of **GitHub projects that let an AI agent model, clean, rig, render and film 3D work without opening Blender**: the companion to [`DESIGN-EFFECTS.md`](DESIGN-EFFECTS.md), [`MOTION-EFFECTS.md`](MOTION-EFFECTS.md) and [`UI-ANIMATIONS.md`](UI-ANIMATIONS.md). Recorded from the Instagram reel ["Your AI agent can build entire 3D models without Blender"](https://www.instagram.com/reel/DguWteXu9t6/) by nicksaraevhq, downloaded, transcribed and frame-checked 2026-12-10.

55 seconds. The reel opens on the title card "Build 3D models without Blender" and says "Your AI agent can build entire 3D models without Blender if you use these 13 GitHub projects." It then claims the biggest one "just passed 11,000 stars, and it only took four days." The video details five projects in a Model, Clean, Rig, Render, Film pipeline, then adds two MCP bridges for people who still want Blender or FreeCAD. It closes "Follow for more AI news every single day."

A note on the count, because accuracy matters here: the reel's title card says 13 projects, but the video names only 7 on screen (Forma, Hullyeah, BoneDry, Jolteon, make-the-film, BlendRelay MCP, FreeCAD MCP). The other six are not enumerated in the audio, the frames or the caption, so this doc records the 7 the reel actually shows and does not invent the rest.

## The design idea

The reel's argument is that Blender is a GUI problem for agents, not a geometry problem. An agent does not need a window, a viewport or a 953 MB desktop stack, it needs a small binary it can call from a terminal or over MCP, with a text output it can read back. Three habits fall out of the seven:

1. **A pipeline of small tools, not one big app.** Model (Forma), Clean (Hullyeah), Rig (BoneDry), Render (Jolteon), Film (make-the-film). Each stage is a separate repo with one job, so an agent can run only the stages a task needs, for example a bolt needs Model only, a game-ready character needs Model, Clean and Rig.
2. **CLI and MCP in, files out.** Every tool here is driven from a terminal or an MCP server and writes .glb, .obj, .stl or PNG files. The agent never has to "see" a viewport, it reads the file the tool wrote.
3. **Generated or messy in, production-ready out.** Hullyeah exists because agent and scanner output is messy. The point of the stack is that the asset that comes out is watertight, UV-packed and collision-ready without manual fixes in a GUI.

## The 7 at a glance

| # | Project | The reel's line | Stage | Verified repo |
|---|---------|-----------------|-------|---------------|
| 1 | Forma (now Sculta) | Lets your agent build hard surface parts and props over MCP, so you don't need heavy software just to model a bolt. | Model | [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) |
| 2 | Hullyeah | Cleans up messy 3D models and builds collision shapes in the background, so assets are ready for real projects without manual fixes. | Clean | [wrong-nebula/hullyeah](https://github.com/wrong-nebula/hullyeah) |
| 3 | BoneDry | Handles rigging and automatic animation without forcing you to open a single window, so your agent can prep static models straight for a game engine. | Rig | [wrong-nebula/bonedry](https://github.com/wrong-nebula/bonedry) |
| 4 | Jolteon | Renders out your 3D scenes with nothing extra to install, so you can generate visual previews straight from your terminal instead of having to launch Blender. | Render | [wrong-nebula/jolteon](https://github.com/wrong-nebula/jolteon) |
| 5 | make-the-film | A 57-line skill where your agent writes its own renderer directly from scratch, so it can literally produce a short film with no Blender and no video model. | Film | [JamesDimachkie/make-the-film](https://github.com/JamesDimachkie/make-the-film) |
| 6 | BlendRelay MCP | If you still need Blender, BlendRelay lets your agent drive it for you. | Bridge | [shefq/blendrelay-mcp](https://github.com/shefq/blendrelay-mcp) |
| 7 | FreeCAD MCP | If you still need FreeCAD, FreeCAD MCP lets your agent drive it for you. | Bridge | [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp) |

Frame details kept from the reel: the opening title card reads "Build 3D models without Blender, 01 Model, Primitives, booleans, bevels and a steel material, written as a Forma-Pipe script." The star card shows 10,958 counting to 11,000 GitHub stars "IN ONLY 4 DAYS." The BoneDry card lists Rigging, Auto animation, No window to open. The Jolteon card shows a terminal rendering "jolteon renders a preview to hand.png" with Model, Build, Clean, Rig, Render stages. The make-the-film card reads "57 LINE SKILL" and the reel's myth/fact card reads "Myth: Films need Blender or a video model. Fact: make-the-film: no Blender, no video model."

## Model

**Forma, now Sculta.** The reel's line: "The first is Forma, which lets your agent build hard surface parts and props over MCP. So now you don't need heavy software just to model a bolt." On screen: "THE FIRST ONE, Forma, Rust 3D engine, Parts, Props, MCP." Verified 2026-12-10: the repo at wrong-nebula/forma now redirects to wrong-nebula/sculta, described as "A 1.2 MB pure-Rust 3D modeling engine for AI agents, an independent alternative to headless Blender: B-rep modeling, CLI, and MCP server," with 16,489 stars at the time of checking, up from the reel's 11,000. Prompt fragment: Model hard-surface parts and props with a pure-Rust headless engine over MCP, primitives, booleans and bevels from a text script, export GLB.

## Clean

**Hullyeah.** The reel's line: "The second is Hullyeah, which cleans up messy 3D models and builds collision shapes in the background. That way, your assets are actually ready for real projects without manual fixes." The transcript renders the name as "HullYa"; the repo and the caption use Hullyeah. On screen: "03 / CLEAN, Ready." Verified: wrong-nebula/hullyeah, "Zero-dependency pure-Rust/WASM headless 3D scan and GenAI mesh conditioner, QEM decimator, UV atlas, LOD and convex collision hull engine for AI agents," 53 stars at checking. Prompt fragment: Condition a messy scan or GenAI mesh into a watertight, UV-packed asset with collision hulls, no GUI, no manual fixes.

## Rig

**BoneDry.** The reel's line: "The third is BoneDry, which handles rigging and automatic animation without forcing you to open a single window. Now your agent can prep static models straight for a game engine." On screen: "BoneDry 0/3 to 2/3, Rigging, Auto animation, No window to open." Verified: wrong-nebula/bonedry, "Pure-Rust headless rigging, kinematics and procedural animation engine for AI agents, game engines, and robotics," 90 stars at checking. Prompt fragment: Rig a static model and apply procedural animation headlessly, export game-engine-ready, no window to open.

## Render

**Jolteon.** The reel's line: "The fourth is Jolteon, which renders out your 3D scenes with nothing extra to install, which allows you to generate visual previews straight from your terminal instead of having to launch Blender." On screen: a Blender versus Jolteon comparison, "INSTALL, Blender-app" against "Nothing extra to install, From terminal," plus the terminal preview. Verified: wrong-nebula/jolteon, "Pure-Rust/WASM zero-dependency headless 3D renderer," 190 stars at checking. Prompt fragment: Render a 3D scene preview to PNG from the terminal with a zero-dependency headless renderer, nothing extra to install.

## Film

**make-the-film.** The reel's line: "And finally, there's Make the Film, which is a 57-line skill where your agent writes its own render directly from scratch. Now it can literally produce a short film with no Blender and no video model." On screen: "57 LINE SKILL, make-the-film." Verified: JamesDimachkie/make-the-film, "Agent skill for coding agents making short films and motion pieces with synced picture and sound from an open brief," 752 stars at checking, installable with `npx skills add JamesDimachkie/make-the-film`. Prompt fragment: Write your own renderer and synthesized stereo score from scratch for a short film, synced picture and sound, no Blender, no video model, no templates.

## Bridges

**BlendRelay MCP and FreeCAD MCP.** The reel's line: "Plus, if you still need Blender or FreeCAD for characters, you can use BlendRelay and FreeCAD MCP to let your agent drive them for you." On screen: "Agent drives them 1/2 to 2/2, BlendRelay MCP, FreeCAD MCP." Verified: shefq/blendrelay-mcp (78 stars) provides a Blender AI add-on and MCP server for prompt-based modeling, and neka-nat/freecad-mcp (3,684 stars) is an MCP server for FreeCAD. Prompt fragment: Drive Blender or FreeCAD over MCP from the agent instead of learning a headless engine, when the task genuinely needs the desktop app.

## How to use this with an agent

Pick the stages the task needs, not the whole stack. A prop needs Model only. A game asset needs Model, Clean and Rig. A preview needs Render. A film needs make-the-film. Paste the prompt fragment for the stage you want into your build prompt, with the reel's line as the requirement. Example: "Model: build hard-surface parts and props over MCP so the agent does not need heavy software just to model a bolt."

The skill in [`authored/agent-3d-models`](authored/agent-3d-models/SKILL.md) packages this as a procedure an agent can follow: which stage, which tool, CLI or MCP, what file to read back.

## Credits

Names and lines are the reel's own, verified against transcription and frame OCR 2026-12-10. GitHub URLs, descriptions and star counts were verified live the same day and will drift; the reel's 11,000-star figure is its own claim at recording time. The reel says 13 projects and names 7; the unnamed six are not recorded here.
