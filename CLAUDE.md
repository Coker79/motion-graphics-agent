# Motion graphics agent — The Efficiency Edge

Start every video request with the `motion-graphics` skill and follow its **"Channel defaults — LOCKED"** section exactly.

Locked essentials (do not deviate unless the user explicitly asks):
- **Long videos open with the reusable Phil intro clip** (`assets/phil/phil-intro.mp4`); George narrates everything after it.
- **Shorts (from 25 Nov 2026): NO Phil intro.** Open on the strongest hook in the first second (George + moving scene), big bold pop captions (white, yellow active word, green numbers), new visual every 1–2 s, 3.6 s end card with the CTA (standing order, 30 Nov 2026): Phil photo + "LIKE & SUBSCRIBE for more case files like this" + animated Like and Subscribe buttons, with George saying "Like and subscribe for more case files like this." (reusable `assets/cta/cta.mp3`; added to the .srt). Every video, long and Short, ends with this CTA. Convert pages with `tools/hookfirst.py`. Descriptions open with a curiosity question ("Did you know…?"), sources + disclaimer at the bottom.
- **Never ask the user to generate new Phil/avatar clips.**
- **Shorts-first phase (from 24 Nov 2026):** post one 9:16 Short (30–45 s) **every day** at 3 pm NY to rebuild traction. Long 16:9 videos are paused until the user says to resume (then: long first, Short 1–2 days later, linked in Studio). Every video ends with the like-and-subscribe CTA; descriptions end with "Like and subscribe for more case files."
- **All videos are generated HERE, nowhere else** (locked 28 Nov 2026). No video/avatar generation on ElevenLabs, vidIQ or any other platform. The only outside input is George's narration audio (the agreed default voice, voiceId `JBFqnCBsd6RMkjVDRZzb`, fetched via the proxy). Don't bring up voice credits or alternative voices; the voice is settled.
- **Art direction (1 Dec 2026):** everything stays code-drawn here (no AI image/video generation) until the user funds an image service. Direction is the original cartoon cast (Fenwick the fox banker, beaver workers, Olive the owl, gold-acorn money) with shading, camera moves, character animation and wipes — reference build `videos/cast-test/` (v2). Keep pushing detail within code.
- House style: stickman characters (B1 hand-drawn) acting inside the documentary "case file" world (aged paper, clippings, stamps, red-string maps), tense score with voice 14–16 dB above music, word captions, `.srt` subtitles.
- **Standard route:** code-drawn hybrid style rendered here (minutes, no extra credits). No Blender/make-short or paid video generation unless the user explicitly asks for it.
- User approves the script, the rendered videos, and the final upload details. Publish via `tools/yt.py` at 3 pm New York time.
