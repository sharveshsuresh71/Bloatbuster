# Bloat Buster: Chaos Protocol — Hackathon Edition

A standalone offline arcade game for the Minimalist Hack **Track 1: The 100KB Club**.

## Run
1. Extract this ZIP.
2. Open `index.html` in Chrome, Edge, Firefox or Safari.
3. Tap/click the game area to start. Swipe or drag across pink junk cards to delete them.
4. Protect green useful-content cards. Avoid fake-close traps. Collect blue power-ups and rare golden Byte Shards.

No install, server, framework, external asset, font, API, network request or build step is required.

## Features
- Original canvas arcade gameplay with neon VFX, particles, shockwaves, trails, screen shake and overload effects.
- Four switchable visual themes: Anime Neon, Cosmic Cinema, Dark Fantasy and Synthwave.
- Procedural Web Audio sound effects with a sound toggle.
- Three modes: Classic Survival, 75-second Blitz Attack and relaxed Zen Cleanup.
- Six power-ups: Minify, Tree-shake, Lazy-load, Magnet, Nuke and Shield.
- Rare golden Byte Shards worth bonus points.
- Combo chains, score multipliers, fake-close traps and useful-content protection.
- Mission board, career archive, best scores and locally saved profile stats.
- Mouse, touch and keyboard support; responsive layout, safe-area support and reduced-motion preference.
- Pause/resume without losing a run.

## Size
Standalone `index.html`: **40,536 bytes (39.6 KiB)**.
The complete source ZIP also includes documentation and an optional Blender generator. Check the exact uncompressed package total in the ZIP before submission; the entire package is intended to remain below 100 KB.

## Optional Blender scene
With Blender 3.x/4.x installed, run:
`blender -b --python blender_scene_generator.py`
This optional script generates a stylized 3D neon boss-scene `.blend` file and a PNG render. Blender is not needed to play the game.

## Controls
- Mouse/touch: tap or swipe cards.
- Space: start from title screen.
- Escape: pause/resume or close a panel.
- Top controls: change theme, toggle sound, choose mode and pause.
- Bottom controls: missions, career stats and help.


## Cinematic VFX styles
Use the **VFX** selector in the top bar to cycle through seven original, procedural effect styles:
- Anime Impact — slash bursts, bright energy rings and high-speed sparks
- Heroic Cosmic — golden power flares and large energy shockwaves
- Comic Book — punchy impact streaks and graphic burst lines
- Speed Force — fast electric trails and kinetic streaks
- Dark Fantasy — violet arcane particles and mystical rings
- Multiverse — layered portal rings and dimensional pulses
- Sci-Fi Energy — clean cyan energy pulses and technical effects

These are genre-inspired visual treatments, not official movie, comic, anime or series assets. Effects are drawn locally with Canvas; no external assets or network access are needed.


## Performance and easier controls update
- Reduced particle counts and removed the always-running decorative starfield.
- Special effects now animate only while an effect is active.
- Reduced canvas pixel density on smaller and lower-memory devices.
- Removed expensive blur/glow rendering from frequent particle and HUD drawing.
- Made swipe hit-testing lighter by reducing the number of samples.
- Start screen now gives direct instructions: swipe red popups away and keep green items safe.
