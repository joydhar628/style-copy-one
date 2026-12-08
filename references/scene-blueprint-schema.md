# Scene Blueprint Schema

Use one row per shot or coherent visual beat. Split a scene when the camera, action, text treatment, or narrative purpose changes materially.

| Field | Required detail |
|---|---|
| Scene ID | Stable ID such as S01 |
| Time range / duration | Start-end timecode and seconds; mark estimates |
| Purpose | Hook, context, proof, benefit, payoff, CTA |
| Shot / framing | Wide, medium, close-up, macro, POV, etc. |
| Subject / action | What is visible and what changes |
| Environment | Location, background, props, atmosphere |
| Lighting | Direction, softness, contrast, color temperature |
| Camera | Static, push-in, pan, tracking, handheld, etc. |
| Composition | Subject placement, negative space, focal point |
| On-screen text | Exact original copy, hierarchy, placement |
| Text animation | Entrance, emphasis, hold, exit, easing |
| Transition | Entry and exit transition, duration estimate |
| Audio | Voiceover, music energy, ambience, SFX |
| Continuity locks | Subject, wardrobe, product, location, palette |
| Production notes | Practical filming/generation/editing guidance |

## Prompt construction

Write a global prompt for consistent art direction, then a separate prompt for each scene. Repeat critical continuity constraints in each scene prompt because many generators do not preserve context reliably. Put exact copy, logos, subtitles, and UI into post-production instructions if the generator may distort text.
