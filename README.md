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

## Combat effects (v2, 19 effects, all triggered by play)
Effects fire from gameplay, not as permanent decoration.
- Portal: every 7 clean hits an orange ring opens and sweeps the row of bloat away.
- Snap: at max ×6 combo, every 9 hits all remaining bloat turns to dust.
- HUD Scan: a targeting reticle follows the stickman with a glowing weight meter.
- Lightning Strike: destroying a 6 MB+ item calls a jagged bolt from above.
- Speed Force: fast swipes leave yellow lightning trails.
- Bat-Signal: on game over a spotlight finds the defeated stickman.
- Shield Dome: the Shield power raises a green dome that slows items inside it.
- Heat Vision: a swipe longer than 320 px fires a red beam that burns items along it.
- Energy Charge: hold still to charge a ring, release for a nova that clears nearby items.
- Shadow Clones: reaching combo 10 summons three smaller clones that attack for 6 s.
- Slash Afterimage: blue-white arcs on every cut.
- Shockwave Impact: heavy hits freeze the action briefly and release a shockwave.
- Speed Lines: radial lines during Overdrive.
- Bullet Time: a Byte Shard slows time for 3 s with a green code overlay.
- Folding Reality: the screen bends briefly on level-up.
- Energy Blade: the sword glows with a colour and a rising hum.
- Reality Glitch: above 85% weight the screen flickers red with an RGB split.
- Elimination: game over shows a red ELIMINATED flash.
- Alarm Pulse: a pulsing red border above 70% weight.

Stickman: slightly larger than before. Press **C** to change suit colour (saved).

## Named moves (v3)
Each kill is credited to a named move. The banner shows the name and the effects fire with it.
- Thunderslash: swipe faster than about 1500 px/s. Yellow lightning, bolt and shockwave.
- Crusher: destroys a 6 MB+ item. Lightning Strike, Shockwave Impact, hit-stop and recoil.
- Portal Cut: every 7 clean hits. Portal ring sweeps the row.
- Snap Finisher: at ×6 combo, every 9 hits. Remaining bloat turns to dust.
- Shadow Storm: combo 10. Three clones attack for 6 seconds.
- Heat Lance: swipe longer than 320 px. Red beam burns everything along the line.
- Solar Nova: hold still to charge, release to clear the six nearest items.
- Dome Guard: Shield power. Green dome slows items inside it.
- Chrono Strike: Byte Shard. Bullet Time with a green code overlay.
- Reality Shift: level-up. The screen folds.
- Bat-Signal: game over. Spotlight, then ELIMINATED.

The stickman leans into swings, steps while moving, is knocked back by each kill and recovers.
The Guide panel lists every move.

## v4 additions
- Stickman is medium size. Its blade glows; a suit colour can be changed with C.
- Enry Sword power-up: 10 seconds invincible. Overload cannot end the run.
- Falling items enter through a portal at the top. Explosive crates blast everything nearby.
- Mjolnir Smash: a hammer falls and lands with lightning. Web Snare line on every kill.
- Frost Slash freezes the nearest items. Shield Whirl: a spinning disc crosses the field.
- Repulsor Blast and Ki Blast: tap empty space to fire a homing projectile.
- Staff Spin: draw a full circle. Sword Flurry: rapid slashes every 8th clean hit.
- Speed blur ghosts on fast swipes. Cut-in close-up on big moves.
- Rain from level 3. Smoke near the weight limit. Power-ups and crates glow.
- Credits button on the game-over card.

## Learn the techniques (v5)
- **Training** (main menu): no game over, faster power-ups. Each technique is ticked off the first time it fires.
- **Techniques** (pause menu, and the Guide): every move with its gesture.
- Progress is saved on this device under `bb.moves`.

Gestures: tap a card (Slash) · fast swipe (Thunderslash) · drag a line over 320 px (Heat Lance) · draw a circle (Staff Spin) · hold still then lift (Solar Nova) · tap empty space (Repulsor or Ki Blast; press C to switch) · combos 5, 8, 10, 15 trigger Frost, Flurry, Shadow Storm and Shield Whirl.

## Environment and motion (v6)
- Parallax city skyline with lit windows, drifting aurora ribbons behind the play field.
- Cards spring in with a small overshoot and shatter into shards when hit.
- Phone layout: the HUD and dock fit a 390 px screen without horizontal scrolling.

## Eye Laser (v7)
- Double-tap empty space: a thin red laser fires from the stickman's eyes and burns the nearest item and anything on its line.

## Combo skills (v8)
- Combo 20 unlocks Thunder Storm (key 1): bolts strike the eight heaviest items.
- Combo 30 unlocks Solar Flare (key 2): a screen-wide flash clears all bloat.
- Combo 40 unlocks Chain Cut (key 3): rapid cuts through the nearest items.
- Skills stay ready for the rest of the run. Use the keys or tap the icon at the bottom left.

## Combo skill thresholds (v9)
- Combo 5: Thunder Storm (key 1). Combo 7: Solar Flare (key 2). Combo 10: Chain Cut (key 3).

## Attack bar and loadout (v10)
- Main menu → "Attack bar": pick up to five attacks before a run. The bar shows each attack with its recharge time.
- In a run, press keys 1–5 or tap a slot to use the attack. Slots show the recharge countdown and are ready again when it reaches zero.
- Recharge times: Thunder Storm 12 s, Solar Flare 16 s, Chain Cut 10 s, Eye Laser 4 s, Ki Blast 6 s, Shield Whirl 10 s, Frost Slash 8 s, Shadow Storm 14 s, Dome Guard 15 s, Enry Sword 20 s.

## Co-op with a friend (v11)
- Main menu → "Co-op with a friend". No server: the two players connect directly.
- Host: press "Host a game" and send the code. Friend: paste it, press "Join", and send back the reply code. Host pastes the reply and presses "Connect".
- Works on the same Wi-Fi or LAN. Some networks block direct connections; those need a relay, which this build does not include.
- The host runs the game and sends the item list about 10 times a second. The friend's stickman is drawn in pink and labelled "Partner". The friend's taps remove items on the host's side.
- Limitation: the friend's score is not tracked separately, and the friend's clock does not advance on its own.


## Co-op multiplayer (updated)
- Open **Co-op multiplayer** from the main menu.
- Run **Solo connection self-test** first. It creates two local WebRTC peers in the same browser and verifies that the data channel opens and delivers a test message; no friend is needed.
- For a real match, the host creates an offer code and shares it with the guest. The guest joins with that code and sends the answer code back. The host pastes the answer code and connects.
- Co-op now uses public STUN discovery (Google and Cloudflare) and a longer ICE gathering window. Both players need internet access for STUN discovery. STUN improves cross-network connectivity but cannot guarantee connections through every restrictive NAT/firewall; those networks may require a TURN relay.
- Use a current browser on `https://` or `http://localhost` for the most reliable WebRTC permissions and storage behavior. The normal single-player game remains playable offline.
- The self-test verifies local browser WebRTC/data-channel functionality. It does **not** prove that a particular pair of external networks can connect.
