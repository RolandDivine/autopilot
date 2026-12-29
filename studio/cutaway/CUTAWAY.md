# Cutaway explainer: THE standard format (Roland, 28 Dec 2026)
"This storytelling format is perfect for all the crypto lessons, the discipline lessons, everything." Use it for every lesson: crypto, money, AI, business, discipline. Reference for FORMAT only (never copy its drawings or script): instagram.com/reel/DhcMU2kxkHD.

## The format
- **One place, cut open.** The whole lesson happens inside ONE big drawing (building, machine, ship, body, bank). The camera never cuts away: it dives, pans and pulls out.
- **Problem -> fix -> the fix makes a new problem -> next fix.** 4 to 6 links, each harder than the last, with one real shock in the middle (here the power cut).
- **Name every fix** in giant lime letters with a pointer to the thing ("THE HOT AISLE", "THE COLD PLATE").
- Opens on a person with a question; ends on the same person with the answer. Last line: Follow me for the next one + send this to someone who ...
- 75 to 95 s. Moving gauges, counters, arrows, flowing pipes, people reacting. Something moves in every frame.
- Metaphors for non-machine topics: exchange = a bank vault cut open; leverage = a tower on borrowed floors; discipline = the control room inside a person's day; startup = a ship with leaks.
- Facts sourced and in the caption. Education only, no income promises, no buy/sell calls. No weapons, no real logos or characters.

## Sound (Roland rejected the first mix: "very terrible"). Never go back to these: Kokoro or any stand-in voice, sine-wave music, beeps.
- Voice: Fish "Documentary Narrator" S2.1 Pro, or ElevenLabs "Roland Divine" when credits exist. Existing recordings in studio/explainers/<slug>/ can be reused. No real voice = don't post.
- Music and effects: `orchestra.py` plays REAL recorded instruments (VSCO 2 CE, CC0). Clone command is in the file. The score changes with the story: light, tense, dark, drive, final chord.
- Mix: voice about 13 dB above everything else while speaking, slow gentle duck, -14 LUFS, peak under -1 dB, no distortion on the voice, brighten a dark voice.

## Build
1. Voice mp3 -> `t.py` (word timings) -> `fishvo.py` + `fishvo44.py` (line gaps, full-quality vo44.wav; edit the file id and first two words of each line).
2. `npm i @napi-rs/canvas` next to world.js. Copy inside-the-ai-building/film.js as the start: T = moments taken from the spoken words, st() = state of the world, Q = camera path, label() = names.
3. `node film.js times > T.json` · `node film.js still 1,5,9` (look at them) · `node film.js go 0 2` and `go 1 2` (about 4 minutes) · `node film.js cover`.
4. Copy mix_ai_building.py per video, change mode() and the effects; run it; join with ffmpeg.
5. Check: contact sheet of 20 frames, transcribe the final file to the last word, loudness.

## The fast engine (28 Dec 2026): one short story file = one finished video in about 75 seconds
`studio/cutaway/engine`: `props.js` = 80 drawn props, `cut.js` = rooms, people, camera, labels, captions, cover, `score.py` = music and sound that follow the story (needs orchestra.py + the VSCO clone), `stories.js`/`s2.js`/`s3.js` = the 27 stories of 4-10 January as examples.
Story: shell (house, tower, phone, head, castle, box, book, card, theatre, shop, stadium), cast, 6-9 rooms with props and people, shots [phrase, room, zoom, x, y, LABEL, LABEL2], nums, mood, cover. Timing comes from phrases copied word for word from the script.
Steps: voice mp3 + word json in studio/scripts/voice -> prep.py -> `bash sheets.sh name slug` (LOOK at the sheet) -> `./one.sh slug` -> `python3 qc.py slug` (words, loudness, frozen or dark parts).

## Live balance counter (29 Dec 2026)
For money stories, add `hud` to the story: a counter that stays on screen and changes with the voice (`v` for one number, `two:[in,out]` for two, `bad:1` for red, `hide:1` to clear). Example: `engine/s4.js` (i-made-8000-and-lost-it). Open on the biggest picture of the story, never an empty room.
