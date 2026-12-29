# Procedural sound effects

Example: names of games, maps and characters in this note are from one project. Use the method on your own Unreal game. Do not treat that project as yours.

> Shared by Chowbell Games (https://chowbellgames.com). Written while making two Unreal games. Paths, project names and numbers are examples from those games: replace them with yours. Use the method on your own game. Verify against your own engine version.

# Procedural audio for placeholders

Free, instant, tweakable stand-ins so nothing ships silent, until real takes replace them. 35 sounds covered a whole day's content (fishing, crows, water, mosquitoes, shed and pump, creaks, wind, fire, turtles). Script: `scripts/reusable/make_sfx_today.py` (numpy only, 44.1 kHz mono 16-bit).

## Recipes (all band-limited so they pass the QC hiss rule)
- Helper kit: `noise`, FFT `bp(x, lo, hi)` band-pass, `env(t, attack, decay)`, `damped(freq, dur, decay)`, `place(buf, snd, at, gain)`, `periodic_noise` (random phases on FFT bins → a perfectly seamless loop).
- **Whoosh**: band-passed noise, centre sweeping up while a sine-shaped envelope swells. **Reel click**: 3 short damped 2.3 kHz ticks 55 ms apart.
- **Caw**: harmonic stack (13 partials, 1/h^0.8) on a gliding fundamental 560→430 Hz with 18 Hz vibrato, through a 350-3600 Hz band, hold-then-decay envelope; 2-3 caw variants. **Wing flap**: 90-1100 Hz noise puffs, two per clip.
- **Plip / plop**: sine with a fast downward chirp + a little filtered noise; turtle plop lower and longer.
- **Metal** (chain, padlock, pump): damped sines at 800 / 1150 / 2350 Hz plus a noise tick; chain = 14 ticks at random times.
- **Creak**: sawtooth stack with an 8-14 Hz amplitude wobble and a frequency sweep through a 220-3500 Hz band.
- **Loops** (seamless): lapping = periodic noise 90-800 Hz with slow swell; wind in corn = two periodic noise bands under gust curves; fire crackle = periodic bed + ~55 random band-limited pops placed away from the loop edges; lamp hum = 120 Hz + harmonics with whole cycles in the loop; mosquito buzz = two FM carriers (590 and 640 Hz) with 4/7 Hz wobble.
- Peak-normalise to 0.8 (0.4-0.6 for quiet beds), 4 ms fade on one-shots.

## QC (`audio-qc`)
`scripts/reusable/sfx_qc.py`: fail if peak > 0.98, energy above 6 kHz louder than -18 dB (relative), or > 20 clicks. Calibrate on known-good clips: the project's own engine loop fails the HF rule (-12.8 dB), so the rule is conservative for noisy sounds; band-limit instead of arguing with it. Fire crackle and tiny ticks failed first; narrowing their bands fixed them.

## Import and mix (`sfx_import.py`)
- Import WAVs with `AssetImportTask` into one folder (`Audio/Today`), set `looping` for `*_Loop`, `sound_class_object` (SFX class for one-shots, ambience class for loops so the settings sliders work), `attenuation_settings`.
- Make attenuation assets from three presets: close (inner 150, falloff 1200 cm), mid, far (crows: inner 500, falloff 6000); small buzzers get a tight radius (80 / 900).
- Volumes live in two places: the `Play(path, loc, vol, pitch)` call (one-shots) and the `volume_multiplier` on the loop actor. Mix by ear later.

## Wiring patterns
- **One-shots in C++**: `UGameplayStatics::PlaySoundAtLocation(world, sound, loc, vol, pitch)`; keep a `PlayAt(Name, loc, vol, pitch)` helper that builds the asset path from a name, and random-pick between variants. Gate by distance to the camera so a distant site never spams.
- **Loops**: `AmbientSound` actors placed by script (`sound_place.py`), one per source (mosquito swarm, lamp, drips, shore, field, fire).
- **Occasional sounds** (creaks every 9-26 s): a placed site actor with a `Creaks` kind and a random timer; `Aux.X` picks the clip.
- **Inspect sounds**: an `InspectSfx:<asset path>` tag on the same actor as the `Inspect:` line; `DoInspect` plays it.
- Cooked builds: sounds loaded by path string need their folder in the cook (`+DirectoriesToAlwaysCook`) or a hard reference; check this when packaging.

## Verify
`log LogAudio VeryVerbose` then grep the log for each asset name while exercising the feature; `is_playing()` on loops. State plainly that nobody has listened yet.

## Replace later
Log the stand-ins for the polish pass; real takes can come from free libraries, a local audio model (see `local-ai-art-tools`), or recording; keep the same asset names so the wiring never changes.
