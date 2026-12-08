# Style Copy One V2.0

**Open-source AI video style analysis, comparison, and fusion Skill.**

Turn one or more YouTube, Instagram, TikTok, or uploaded videos into evidence-based Style Maps, a side-by-side comparison, an editable fusion preset, and a scene-by-scene production blueprint.

## What's new in V2.0

- Multi-reference analysis: independently analyze multiple videos.
- Style comparison matrix: compare typography, motion, color, transitions, pacing, framing, audio, and narrative.
- Style fusion engine: assign source roles, define influence weights, resolve conflicts, and create unified Style DNA.
- Expanded editable JSON preset: separate source observations, comparison, fusion, brand overrides, and content variables.
- Scene blueprint schema: timed shot plan with camera, lighting, text animation, transitions, audio, and continuity.
- Stronger evidence labels, confidence notes, and originality guardrails.

## Quick start

```text
REFERENCE A: https://www.youtube.com/shorts/VIDEO_A
REFERENCE B: https://www.instagram.com/reel/VIDEO_B/

compare these styles, then fuse them into one original style.
My video topic: [YOUR TOPIC]
My brand: [YOUR BRAND]
Target format: 9:16 vertical short

Analyze each source independently. Build the comparison matrix, explain the fusion choices,
create an editable JSON preset, and write a timed scene-by-scene production blueprint.
```

## Commands

- `copy this style` — one reference analysis + preset.
- `compare these styles` — independent maps + comparison matrix.
- `fuse these styles` — comparison + coherent hybrid Style DNA + fusion preset.
- `apply my brand` — replace brand variables while preserving transferable techniques.
- `make a scene blueprint` — timed shot plan.
- `make text-to-video prompts` — global and per-scene prompts.
- `make an editor preset` — map to the named editor's controls.

## Repository structure

```text
style-copy-one/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── references/
│   ├── commands.md
│   ├── style-map-schema.md
│   ├── style-comparison-matrix.md
│   ├── style-fusion-method.md
│   ├── scene-blueprint-schema.md
│   └── visual-language-guide.md
├── templates/style-preset.json
├── examples/sample-style-map.md
└── scripts/validate_skill.py
```

## Install

1. Download the release ZIP.
2. In Claude, open Settings and find the Skills section (availability and labels may vary by plan/workspace).
3. Upload the ZIP as a custom Skill if enabled for your account.
4. Enable Style Copy One and start with a video link plus one of the commands above.

For Claude Code or another Agent Skills-compatible environment, place the `style-copy-one/` folder in its supported skills directory.

## Important limitations

This is an instruction Skill, not a video downloader, editor, or renderer. Source inspection depends on the AI environment's access and tools. If a platform blocks access, upload the video or representative frames. The assistant must disclose partial inspection and must never claim to have watched inaccessible footage.

## License and attribution

MIT. Independent community project; not affiliated with Anthropic, YouTube, Instagram, TikTok, Adobe, or any video-generation provider. See [LICENSE](LICENSE).
