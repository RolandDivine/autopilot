# READ FIRST (28 Dec 2026): the standard format is now `studio/cutaway/CUTAWAY.md`. It replaces every look below for new lessons and for remakes of queued ones.

# Explainer style (Roland, 27 Dec 2026): every personal-brand explainer
References (FORMAT only, never their script, topic or wording): finance_90seconds DhbRg0YNW2i, buildingatscale DhaPlloBnXC.

**The core idea: one drawing carries the whole story.** The data IS the place: a price line becomes a road, a cliff, a track; one small character lives on it. The camera travels, it never cuts to a slide. Change the camera, not the world.

- 45-65s, 1080x1920, animated in code (not the ai-reel workflow, no stock, no b-roll, no slides). Hand-inked, hatched look on our DARK background, electric green + gold; red only for loss.
- 0-3s surprising picture + hook in plain words · 3-8 twist · 8-15 "you'd think..." · 15-35 mechanism, ONE analogy a 12-year-old gets · 35-45 real number with a comparison visual · 45-55 honest caveat · 55-65 closing line that loops to the opening + either/or question.
- A guess beat ("Take a guess") before the reveal. On-screen headline 2-5 words, one word coloured. Small source line under every number.
- 130-160 words, ~150 wpm, one idea per sentence. Word-synced captions. Voice loudest, low music bed, whoosh/pop on transforms.
- AI Roland (assets/brand/profile-picture.jpg) only in the opening or closing frame.
- Caption: hook, 3 short Q&As, honest caveat, either/or question, max 5 hashtags. Verify every number and cite it. Education only.
- Send Roland the video + exact caption; post only after his yes. Ship at 80%.

## Added 27 Dec 2026 (Roland)
- **Follow + share ending, always:** spoken and on screen. "Follow me for the next story" + "send this to one person who ...". One specific person, fitted to the story.
- **Cover, always:** `studio/explainer_cover.py` (19 Dec branding: navy gradient, Roland Divine tag, white label, 3-line headline with one lime line, tilted picture). Put its path in the queue entry as `"cover"`; without one the video won't post.
- Plan: "2027 video catalog" https://claude.ai/artifact/4e5UpNeyuBFTizCmdzBuLo (40 stories, first ten in order).
- Never say "buy this now". Say what Roland is watching, why, and what would change his mind. Don't claim fiat is ending.

- Facebook covers: after posting, run facebook-admin op video_thumb with the video id and the cover.
- Roland approved the first ten in the catalog (27 Dec 2026). Each finished video still needs his yes.

# LOOK 2: BRIGHT CINEMA (Roland, 27 Dec 2026). This replaces the hatched stick-man look above for all new videos.
Not only green and yellow, not only a stick man. Same quality as "My Dog's Starbucks Wrapped" and "Drink Fits": rich realistic pictures, a different colour world every scene.
Reference build: studio/explainers/ten-giants-one-building/ (index.html = the edit engine, r.py = render, SHOTS list at the top).
- 8 to 12 pictures per video, a cut every 2-4s, 2-4 full-colour gradient cards for the big number and the guess (purple/pink, lime, orange/pink).
- One visual metaphor and one recurring hero across the video (here: a man in a coral suit, crystal giants). Vary hero, place and palette from video to video.
- Headline: Anton, 2 lines, white + one accent that changes with the scene. Coloured topic pill, progress bars, word-synced captions, white flash and punch-in on cuts.
- Depth: cut the subject out (rembg, isnet-general-use), move it faster than the background. Particles, light rays, rain, fog. No still slides.
## Image prompt (Fish Audio > Image & Video > Seedream 4.5, 9:16, 2K, 500 credits each)
"[Hero with fixed clothes, age, colour] [doing one clear action] in [surreal place that IS the metaphor], [main colour] and [contrast colour], rich saturated colour, glossy highlights, dramatic rim light, clear simple background in the top third, surreal cinematic photograph, photorealistic, high detail, no text, no logos, no symbols, no watermark, vertical 9:16"
- Repeat the hero description word for word in every prompt. Give each scene its own two colours. Check every picture for stray logos, wrong animals, bad hands; regenerate.
- Images download straight from platform.r2.fish.audio. AI video clips cost about 12,500 credits each: ask Roland first.

## Lessons from the first numbers (27 Dec 2026)
- Viewers watched about 20s of a 59s video, with 0 saves and 0 shares. So: 42-45s, script 105-125 words, speak to "you" in the first second, headline visible on frame 1.
- Every video ends its lesson with a numbered checklist card worth saving ("SAVE THIS"), then follow + send to one person.
- Reusable engine: studio/explainers/engine (cfg.js holds each video's shots; words + pictures are the only new parts).
- Fish safety: check the button says "1 image will cost 500 credits" before EVERY click. It can stay in Video mode (12,488).

## Posting and format (Roland, 27 Dec 2026, 22:41)
- **One video a day.** Give each 24 hours of reach before the next.
- **Real animation, not moving pictures.** Story 1 worked because things moved. Characters act, camera travels, worlds change; keep the bright colours.
- Facebook: facebook-sync copies every Instagram post by itself. Do NOT also post the video by hand (it doubled story 1).
- **LOOK 3: BRIGHT 3D ANIMATION (use this).** Reference build: studio/explainers/the-missing-step (w.js = 3D world, posable characters with faces, run/sit/fall/jump; cfg.js = shots, sky colours, text). Cartoon-shaded, dark outline, a new sky colour per scene, sound for every step, crash and landing. Fish not needed. About 0.2s per frame.

## Schedule and the four walls (Roland, 27 Dec 2026, 23:33; from the Passlora reel he sent, Dhb6ePXosAx)
One a day, 17:00 Lagos (at "16:00" UTC), on Instagram, YouTube, LinkedIn; facebook-sync copies to Facebook. Order: 28 Missing step, 29 Ten giants, 30 Confident stranger, 31 Coin that stands still, 1 Jan Grandpa's newspaper (needs voice note; else He has been here before), 2 He has been here before, 3 Melting banknote, 4 Tomato, 5 Borrowed ladder, 8 Jan reshare Missing step. All need Roland's yes; then set "approved": true. Old how-tos (scamcheck, voiceclone, goals) are skipped. Ten giants, Confident stranger and Coin must be rebuilt in LOOK 3 animation first.
Every video: name the viewer in line one (100 wall) · open on the biggest moment (1K) · about 40s, one number on screen that keeps moving, 1.07x pace (10K) · one person to send it to (100K).

## Standing approval (Roland, 27 Dec 2026, 23:56)
"Try not to be asking me for approval on anything. Just go ahead with everything. Pick the best." So story videos in this format post on schedule once they pass the checks (facts sourced, stills looked at, voice transcribed to the last word). Set "approved": true yourself. This replaces the ask-first rule for these videos only. Still never: promised income, buy/sell calls, made-up facts, deleting posts, spending on AI video clips.
Plan: one video a day to 23 January 2027. Discipline (tough, thorough), crypto and money (a lesson to use), AI (real value), business, fundraising and study growth. Controversial questions are welcome ("Could Bitcoin go to zero?") when both sides are told straight. Don't talk about Roland's own businesses. No Grandpa story.

## Story kit (28 Dec 2026): how the daily videos are made
studio/kit turns one JSON story into a finished 3D video: `KIT.md` = format, actions and props. Copy the folder to a workspace, link node_modules (three, esbuild), then:
`cat core.part.js eng.part.js > w.js && npx esbuild w.js --bundle --format=iife --minify --outfile=b.js` · put the voice in vo/<date>.mp3 · `python3 build.py still <json>` (look at V/<date>/sheet.jpg) · `python3 build.py all <json>` (about 3 minutes on 2 cores) · `python3 covers.py MM-DD=<second>` · `python3 ship.py <date>` (transcribes the result, writes cover, caption and queue entry). build.py uses /home/claude/week/music.py and /home/claude/df2/mixit.py for sound (copies are in the kit folder).
Voices: 28 Dec to 8 Jan = ElevenLabs "Roland Divine" (zO8OPXqkC9J2RPOw9Pqy). 9 to 23 Jan = Fish "Documentary Narrator", model S2.1 Pro, because ElevenLabs credits ran out until 8 Jan. Several scripts fit in one Fish take; split.py cuts them apart.

YouTube playlists (28 Dec 2026): every video gets one: Crypto & Money Explained, AI Explained, Build a Business, Discipline & Growth. Set the exact name in the queue entry's "playlist".
