---
name: audio-qc
description: "[Any engine] Use before any generated SFX, music, voice line or mix ships to a game, a website or a user: the checks that catch clipping, silence, bad lengths and loudness."
---
Example: these steps were written while making Slendy's Tendies and Dark Gloom.

# Steps
1. Run the project's audio QC script on every stem, not only on the final mix, and make a review sheet.
2. Starting fail rules:
   - clipping (peak above 0.98)
   - hiss or static (energy above 6 kHz louder than -18 dB relative)
   - more than 20 clicks
   Calibrate on 5 known-good and 5 known-bad clips before trusting the rules.
3. Use the model's default generation settings. To try new settings, run a 5-clip pilot through QC first, then the full queue only if it passes.
4. Ship only passing files, and log failures with the reason. Keep anything the user rejected in a Reject folder that is never reused.
5. If clips still fail after retries, park them as a user decision. Don't keep looping.
6. The user may accept flawed audio for rough drafts. If so, log it for the polish pass.
