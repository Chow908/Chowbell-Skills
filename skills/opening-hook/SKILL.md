---
name: opening-hook
description: "Make the first two seconds of a clip earn the rest, with an on-screen line and a matching end card. Use when a trailer or short opens slowly."
---

# Opening hook

1. Watch the clip stills and name the strongest moment. Move it, or a flash of it, to the front.
2. Write three on-screen lines under six words: a threat, a question, a plain promise. Only claim what the game does.
3. Add it: `ffmpeg -i in.mp4 -vf "drawtext=fontfile=FONT.ttf:textfile=hook.txt:fontsize=h/12:fontcolor=white:borderw=4:x=(w-tw)/2:y=h*0.28:enable='lt(t,2)'" -c:a copy out.mp4`
4. End card: title and one action (wishlist, play the demo, follow). Same pattern with `enable='gt(t,END-3)'`.

## Don't
- Don't use a font you may not redistribute.
- Don't promise features that are not in the build.

v1.0
