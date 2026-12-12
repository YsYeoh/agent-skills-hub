# agent-skills-hub

A curated collection of agent coding skills, organized by category.

## Purpose

Gather agent skills from around the web (GitHub repos, etc.) and group them into
clear categories so they're easy to find and reuse.

**Combining skills?** See [`STACKS.md`](STACKS.md) for six ready-made pipelines
(coding, research→writing, video, agent harness, game, design) and the two rules for
mixing skills without them fighting each other.

**Need a less flat background?** See [`DESIGN-KEYWORDS.md`](DESIGN-KEYWORDS.md) for 22 background
design keywords, each with a ready-to-paste prompt fragment, a full sample prompt,
plus grouping and pairing rules — and a link to a working HTML page for it
in [`examples/`](examples/index.html).

**Need motion, not just a surface?** See [`DESIGN-EFFECTS.md`](DESIGN-EFFECTS.md) for 10 website
effects that don't feel like AI slop (liquid cursor reveal, genie scroll, hyperspace tunnel,
agentic build…), each with the idea behind it, a ready-to-paste prompt fragment and a working HTML page
in [`examples/`](examples/index.html), plus the three rules that separate them from decorative motion.

**Not sure the motion is earning its place?** See [`UX-PRINCIPLES.md`](UX-PRINCIPLES.md) for 19
principles of UX & animation (exaggeration, Doherty threshold, Fitts's law, frequency of use,
peak-end rule…), each with its verbatim caption, its before→after labels and a live before/after rig
in [`examples/ux/`](examples/ux/index.html) whose readout measures the difference in your browser.

**Showing a product in motion?** See [`LAUNCH-PRESETS.md`](LAUNCH-PRESETS.md) for 17 launch video
presets (laptop push-in, kinetic headline, cursor tag, split-screen reveal, screen orbit…), each with
its own line, its timing recipe and a live page in [`examples/launch/`](examples/launch/index.html)
where the preset runs on a mock product UI and the readout measures it.

**Site moves cheap though it looks fine?** See [`UI-ANIMATIONS.md`](UI-ANIMATIONS.md) for 13 microinteractions (button press, tab indicator, number counter, magnetic buttons, animated undo…), each with the reel's own line and a live page in [`examples/micro/`](examples/micro/index.html).

**Same app, cheap or premium?** See [`MOTION-FIXES.md`](MOTION-FIXES.md) for 5 motion fixes (never linear / ease-out, 40 ms list stagger, button press scale 0.96, 200-300 ms, menus from the tapped button), each with the reel's own line and a live Cheap vs Premium page in [`examples/motion-fixes/`](examples/motion-fixes/index.html), plus the `motion-fixes` skill.

**Make an app look professional and different?** See [`MOBILE-APP-PROFESSIONAL.md`](MOBILE-APP-PROFESSIONAL.md), a summary of all seven design reels in this hub (22 backgrounds, 10 effects, 19 principles, 20 motion effects, 13 microinteractions, 5 motion fixes, 17 launch presets) distilled into seven layers with a professional test checklist, plus the `professional-mobile-app` skill in [`authored/professional-mobile-app`](authored/professional-mobile-app/SKILL.md).

**3D work without opening Blender?** See [`AGENT-3D-TOOLS.md`](AGENT-3D-TOOLS.md) for 7 AI-agent GitHub projects (Forma/Sculta models over MCP, Hullyeah cleans and builds collision, BoneDry rigs, Jolteon renders from the terminal, make-the-film writes its own renderer…), each with the reel's own line and a verified repo link, plus the `agent-3d-models` skill in [`authored/agent-3d-models`](authored/agent-3d-models/SKILL.md).

**Moving a single component?** See [`MOTION-EFFECTS.md`](MOTION-EFFECTS.md) for 20 motion design
effects (zoom through, pop-in, count-up, kinetic typography, light sweep, impact shake…), grouped into
transitions, arrival, surface and data, each with the reel's own "when you'd use it" line, a
ready-to-paste prompt fragment and a live page in [`examples/motion/`](examples/motion/index.html)
where the effect runs and the readout measures it.

**Building a whole site?** Start from [`authored/website-starter`](authored/website-starter/SKILL.md):
a fill-in starting prompt for building a website with an agent, plus a MUST-pass launch checklist
covering SEO, AEO, legal pages, accessibility, performance and security.

## Categories

1. **UI/UX & Frontend Design** (`skills/ui-ux-design/`)
   Interface & visual design, design systems, landing pages, redesigns, image→code, frontend taste/anti-slop, brand kits.

2. **Motion & Animation** (`skills/motion-animation/`)
   Web animation, React Native/Expo animation, gestures/haptics, animation audit/lookup, 'where to animate'.

3. **Video & Motion Video** (`skills/video-motion/`)
   Editing, from-HTML/video generation, templated short-form marketing video (e.g. hyperframe-style 'HTML → video'), video compositing.

4. **Coding & Language Guidance** (`skills/coding-language/`)
   Language-specific best-practices (Swift, etc.), code review, architecture, testing patterns.

5. **Coding Harness & Agent Orchestration** (`skills/coding-harness/`)
   Sub-agent delegation, messaging, context/compaction, goals, memory, skills, heartbeats, evals/environments.

6. **Content & Media Generation** (`skills/content-media/`)
   Image generation for web/mobile, marketing visuals, brand boards.

7. **Research & Web** (`skills/research-web/`)
   Web search, scraping, data gathering.

8. **General / Meta Skills** (`skills/general/`)
   Skill creation, output enforcement, workflow automation, reusable tactics.

9. **Game Development** (`skills/game-development/`)
   Game studio structure, design and production workflows, engine-specific agents, QA and release gates.

10. **Tools (not skills)** (`tools/`)
    Direct libraries, CLIs and frameworks an agent installs and drives: video, audio, media, dev tools —
    tool calls, not SKILL.md procedures. Includes a write-up of how the video tools chain into one stack.

11. **Authored in this hub** (`authored/`)
    Skills written and kept here in full as installable `SKILL.md` folders, not links. Starts with
    `website-starter`: a fill-in starting prompt for building a site with an agent, plus the MUST-pass launch checklist.

## Layout

Skills are grouped under these category folders, each holding a `LINKS.md` index of the
links collected there:

```
skills/
├── ui-ux-design/        # UI/UX & Frontend Design   (LINKS.md)
├── motion-animation/    # Motion & Animation          (LINKS.md)
├── video-motion/        # Video & Motion Video        (LINKS.md)
├── coding-language/     # Coding & Language Guidance  (LINKS.md)
├── coding-harness/      # Coding Harness & Agent Orchestration (LINKS.md)
├── content-media/       # Content & Media Generation  (LINKS.md)
├── research-web/        # Research & Web              (LINKS.md)
├── game-development/    # Game Development            (LINKS.md)
└── general/             # General / Meta Skills       (LINKS.md)

tools/
└── LINKS.md             # Tools (not skills): direct libraries/CLIs + video stack write-up

authored/
└── website-starter/     # Authored in this hub: SKILL.md + checklist.md + legal-pages.md
```

## How it works

This hub is an **index, not a copy**: each skill is recorded as a linked entry under its
category, pointing back to the source repo. We don't clone repos in — links keep the hub
small and always current with the original.

The exception is `authored/`: skills written in this hub are kept there in full.

## Skill index

_Entries get added as skills are gathered. Format: `name` — one-line summary (source)._

| Category | Skill | Source |
|----------|-------|--------|
| UI/UX & Frontend Design | [Impeccable](https://github.com/pbakaus/impeccable) | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) v4.4.0 |
| Motion & Animation / UI/UX | [emilkowalski/skills](https://github.com/emilkowalski/skills) | 13 skills by Emil Kowalski (aiforui.dev): 6 Motion & Animation + 5 UI/UX & Frontend + 2 Coding/Language. Per-skill links in each category's LINKS.md. |
| Video & Motion Video / Motion | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | Umbrella index of 16 packs / 53 motion-video skills (Remotion, Manim, GSAP/SVG, WebGL, canvas). Packs indexed under Video & Motion Video (6), Motion & Animation (9), General (1). |
| UI/UX & Frontend Design | [mattpocock/skills](https://github.com/mattpocock/skills) | Real-engineer skills: code review, TDD, debugging, architecture, domain modeling, research. ~28 skills. |
| Coding & Language Guidance | [superpowers](https://github.com/obra/superpowers) | Dev methodology for coding agents: TDD, debugging, planning, code review, subagents, git worktrees (14 skills). |
| Coding & Language Guidance | [ponytail](https://github.com/dietrichgebert/ponytail) | The 'lazy senior dev' — minimal one-line fixes (6 skills). |
| Coding & Language Guidance | [autoresearch](https://github.com/karpathy/autoresearch) | Autonomous overnight LLM experimentation agent. ML research project. |
| Coding & Language Guidance | [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | Single CLAUDE.md fixing Karpathy's LLM coding pitfalls. |
| Coding & Language Guidance | [garrytan/gstack](https://github.com/garrytan/gstack) | Ship like a team of 20: design/review/QA/ship for solo builders (~60 skills). Cross-cuts UI/UX + eng. |
| Motion & Animation | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | Official GSAP skills: core, timeline, ScrollTrigger, plugins, React/Vue, performance, utils (8). |
| Video & Motion Video | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Write HTML, render video (shorts, captions, talking-head, Remotion, Figma). ~20 skills. |
| UI/UX & Frontend Design | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Great UI/UX skill + CLI: design, brand, design-system, ui-styling, slides. |
| Content & Media Generation | [tt-a1i/archify](https://github.com/tt-a1i/archify) | Turn any idea/plan into an interactive HTML visual (archify + archify-review). |
| General / Meta Skills | [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | Curated index of 1497+ official agent skills across all categories. |
| Coding Harness & Agent Orchestration | [walkinglabs/learn-harness-engineering](https://github.com/walkinglabs/learn-harness-engineering) | Builds/audits harnesses that make AI coding agents reliable: AGENTS.md/CLAUDE.md, verification gates, scope boundaries, session handoff, memory, context budgets, tool-permission safety, multi-agent coordination. (1 skill) |
| Video & Motion Video | [latent-spaces/brag](https://github.com/latent-spaces/brag) | "You built it. Now brag." Turns a just-built project (or a website URL) into a 15–25s shareable launch video with music, motion and share copy — `/brag` (Hyperframes workflow) and `/brag-slim` (single-file, model-built). (2 skills) |
| General / Meta / Coding & Language / Coding Harness | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Terse 'caveman' voice + token-efficiency toolchain for coding agents: /caveman, /ultracave, /megacave output voices, memory/log compression, code-mode Blocks, token-cost analytics — plus lean work patterns (investigate-first, surgical-patch, verify-and-stop…). (22 skills) |
| Video & Motion Video / Motion / Coding Harness | [calesthio/OpenMontage](https://github.com/calesthio/OpenMontage) | Agentic video production studio: 12 production pipelines (93 stage-director skills), 100+ tools, 60+ providers, 91 Agent Skills covering video/image/TTS/motion/Three.js/GSAP/HyperFrames. AGPL-3.0. |
| Research & Web | [d-research-skill](https://github.com/d-init-d/d-research-skill) | Production research workflow for agents: search, browser automation, APIs, archives, extraction, evidence ledgers, citation resolution and reproducible evals. (CC BY-NC 4.0) |
| Research & Web | [scraping-skills](https://github.com/thirdwatch-dev/scraping-skills) | Web scraping playbook for coding agents: anti-bot guidance (Cloudflare, DataDome, PerimeterX, Akamai), build-vs-buy decision tree, and ready-made scrapers for jobs, e-commerce, reviews, real estate and social. |
| Research & Web | [scrapling](https://github.com/D4Vinci/Scrapling) | Official agent skill of the Scrapling stealth-scraping framework: undetected browser automation, Cloudflare/anti-bot bypass, adaptive selectors, structured extraction. Ships SKILL.md plus an MCP server. |
| Research & Web | [last30days](https://github.com/mvanhorn/last30days-skill) | Research any topic across Reddit, X, YouTube, Hacker News, Polymarket and the web over the last 30 days, then synthesize a grounded brief with sources. |
| Research & Web | [agent-reach](https://github.com/Panniantong/Agent-Reach) | One CLI that gives agents eyes on the internet: read and search Twitter/X, Reddit, YouTube, GitHub, Bilibili, Xiaohongshu and Google - no API keys or paid tiers. |
| UI/UX & Frontend Design | [taste-skill](https://github.com/Leonxlnx/taste-skill) | Anti-slop design skill: art direction, real reference photographs instead of generic defaults, and a browser self-check against the rendered result. Plugin packaging for Claude Code and Codex. (1 skill) |
| UI/UX & Frontend Design | [frontend-design](https://github.com/anthropics/claude-code) | Anthropic's official `frontend-design` plugin skill inside Claude Code: distinctive visual design, deliberate layout/typography decisions, anti-templated defaults. |
| UI/UX & Frontend Design | [tasteskill](https://github.com/tasteskill/tasteskill) | The Anti-Slop Frontend Framework for AI agents: layout, typography and motion primitives, plus image-generation skills for building reference boards before coding. |
| UI/UX & Frontend Design | [unslop](https://github.com/heydamir/unslop) | Turn vibecoded, AI-looking UI into a designed interface: audit the slop, set a direction from your product, then fix pass by pass (Claude Code + Codex; works on a live site from a link). (CC BY 4.0) |
| Content & Media Generation | [image](https://github.com/coreyhaines31/marketingskills) | `image` skill for AI image generation: blog hero images, social graphics, product mockups and ad banners (repo also carries CRO, copywriting, SEO, analytics and growth skills). |
| Content & Media Generation | [brand-design-skill](https://github.com/ziguishian/brand-design-skill) | Image-first brand identity: Socratic intake, logo exploration, VI systems, industry style guidance and HTML brand manuals. Works in Codex and Claude Code. |
| Content & Media Generation | [social-media-skills](https://github.com/social-media-skills/skills) | 106 social-media skills incl. `design-and-templates` (brand kit + reusable on-brand template system), plus strategy, writing, video, publishing and analytics. |
| Content & Media Generation | [diagram-design](https://github.com/cathrynlavery/diagram-design) | Editorial diagram design for coding agents: 45 diagram types rendered as self-contained HTML+SVG - no Mermaid defaults, no dependency sprawl. |
| Coding Harness & Agent Orchestration | [pydantic-ai-harness](https://github.com/pydantic/skills) | Pydantic's official plugins for Claude Code, Codex and Cursor: `pydantic-ai-harness` (sub-agents, memory, context compaction, guardrails, spend limits), building agents with Pydantic AI, data validation, and Logfire observability. |
| Coding Harness & Agent Orchestration | [langchain-skills](https://github.com/langchain-ai/langchain-skills) | 22 skills for LangChain, LangGraph and Deep Agents: deep-agents-core (planning, sub-agent delegation, long-term memory, skills middleware), human-in-the-loop, persistence, decision models, eval engineering. Early development. |
| Coding Harness & Agent Orchestration | [agents-best-practices](https://github.com/DenisSergeevitch/agents-best-practices) | Provider-neutral agent-skill for Codex, Claude Code and friends: harness design patterns - agent loops, tool design, permissions, context management and evals. |
| Coding Harness & Agent Orchestration | [understand-anything](https://github.com/Egonex-AI/Understand-Anything) | Turn any codebase into an interactive knowledge graph: guided tours, search, and diff impact analysis - understand before you change. |
| Coding Harness & Agent Orchestration | [rea](https://github.com/morluto/rea) | Reverse-engineer anything with agents: app behaviour down to native binaries, JS/Electron bundles and .NET assemblies, with an evidence trail for every claim. |
| Coding Harness & Agent Orchestration | [headroom](https://github.com/headroomlabs-ai/headroom) | Compress tool outputs, logs, files and RAG chunks before they reach the LLM: 20%+ fewer tokens for coding agents with the answers left intact. |
| General / Meta Skills | [agentskills-spec](https://github.com/agentskills/agentskills) | The Agent Skills open specification and documentation: the SKILL.md format, progressive disclosure, reference implementations. The standard this hub indexes against. |
| General / Meta Skills | [anthropics-skills](https://github.com/anthropics/skills) | Anthropic's official public Agent Skills repository: document generation, design assets, web testing, MCP-server generation and more. |
| General / Meta Skills | [agent-skills-creator](https://github.com/mblode/agent-skills) | 28 skills led by `agent-skills-creator` (write, audit and merge skills with a validator), plus `agents-md`, UI/typography/dx audits, PR and release skills - "nobody ships AI slop on purpose". |
| General / Meta Skills | [agent-skills-catalog](https://github.com/magnus919/agent-skills) | 189 skills in the Agent Skills format for Hermes and other frameworks, incl. the `agent-skills` meta skill for creating/reviewing skills, plus evals, governance, production ops and multi-agent patterns. |
| Video & Motion Video | [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | Launch films and feature demos with one continuous take — no cuts, continuity oracle scores every boundary, ~38 camera moves, deterministic 4K60. |
| Motion & Animation | [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase) | Animate hand-painted cartoons (Clawd, 31 emotions) in p5.js + p5.brush: storyboard → contact-sheet self-check → mp4, with ANIMATION_GUIDE.md. |
| Video & Motion Video | [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll) | ~5s voiceover line → editorial halftone paper-collage B-roll clip (9:16) via Gemini Omni Flash first/last-frame video; metaphor → still → video approval gates. |
| Coding & Language Guidance | [elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Google's design-then-review workflow: an "elephant" agent drafts the spec with full project context, fresh zero-context "goldfish" subagents review it cold to expose unstated assumptions. Skills: brainstorm, draft, resolve, bootstrap, review, review-loop, drift-report. Apache 2.0. |
| UI/UX & Frontend Design | [stageshow](https://github.com/benjitaylor/skills/blob/main/stageshow/SKILL.md) | Build faux product UI that looks like the real thing: stills, feature cards, cursor demos and bento grids in React, with composition/motion guidance and tools that film the result so the agent can check its own work. |
| General / Meta Skills | [hex-personal-commands](https://github.com/anomalyco/hex/blob/main/skills/hex-personal-commands/SKILL.md) | Configure Hex's personal deterministic transcript transformations in `~/.config/hex/hex.config.ts`, verified with `hex commands check`. |
| Game Development | [claude-code-game-studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | Turn Claude Code into a full game dev studio: 49 agents in three tiers (directors → department leads → specialists), 74 workflow skills (`/design-system`, `/create-epics`, `/dev-story`, `/qa-plan`, `/release-checklist`, `/team-*`), 15 validation hooks, 14 path-scoped coding rules and 62 document templates. Engine sets for Godot 4, Unity and Unreal 5. |
| Authored in this hub | [website-starter](authored/website-starter/SKILL.md) | Written in this hub: a fill-in starting prompt for building a website with an agent, plus a MUST-pass launch checklist (SEO, AEO, legal pages, accessibility, performance, security) and legal-page outlines. |
| Authored in this hub | [microinteractions](authored/microinteractions/SKILL.md) | Written in this hub: the 13 small UI animations from the microinteractions reel, when to use each and which limits to respect. |
| Authored in this hub | [agent-3d-models](authored/agent-3d-models/SKILL.md) | Written in this hub: build 3D models without Blender using 7 AI-agent GitHub projects (Forma/Sculta, Hullyeah, BoneDry, Jolteon, make-the-film, BlendRelay, FreeCAD MCP). (5 skills) |
| Authored in this hub | [motion-fixes](authored/motion-fixes/SKILL.md) | Written in this hub: the 5 Cheap vs Premium motion fixes (ease-out, 40 ms stagger, press scale 0.96, 200-300 ms, menu from the tapped button) as app-wide defaults. |
| Authored in this hub | [professional-mobile-app](authored/professional-mobile-app/SKILL.md) | Written in this hub: all seven design reels distilled into a seven-layer rulebook for making a mobile app look professional and different. |

## Tools index

_Direct tools an agent calls rather than skills it follows. Format: `name` — one-line summary (source)._

| Category | Tool | Source |
|----------|------|--------|
| Tools (video stack) | [zulko/moviepy](https://github.com/zulko/moviepy) | Python video editing library (v2.0): cuts, concatenation, text overlays, compositing / non-linear editing and custom effects across common formats. |
| Tools (video stack) | [wyattblue/auto-editor](https://github.com/wyattblue/auto-editor) | Effort-free CLI editor: first-pass removal of silence and dead space by audio loudness or motion threshold, with margin padding. Ships an installable skill (`npx skills add WyattBlue/auto-editor`). |
| Tools (video stack) | [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | Make videos programmatically with React — animated asset design systems, batch rendering on your own infra, agent-driven video creation; ships Agent Skills docs and templates. |
| Tools (video stack) | [m-bain/whisperx](https://github.com/m-bain/whisperx) | Automatic speech recognition at 70x realtime with word-level timestamps, wav2vec2 alignment, VAD and pyannote speaker diarization — the transcription layer for captions. |
| Tools (input) | [anomalyco/hex](https://github.com/anomalyco/hex) | Local voice dictation for macOS, Windows and Linux: hold a key, speak, it pastes. Transcribes on device, nothing leaves the machine. Rust app with a TypeScript SDK and an MCP server for meetings. MIT. |
| Tools (research) | [scrapling](https://github.com/D4Vinci/Scrapling) | The Python scraping framework behind the Scrapling agent skill: stealth browser, JavaScript rendering, Cloudflare handling, adaptive selectors, proxy rotation, concurrent spiders. Usable from Python, the CLI, or an agent over MCP. |

See [`tools/LINKS.md`](tools/LINKS.md) for full notes plus how these chain into pipelines: the video
chain is `auto-editor` → `whisperx` → `moviepy` → `remotion`, with Scrapling as the research arm and
Hex as the spoken-input layer.
