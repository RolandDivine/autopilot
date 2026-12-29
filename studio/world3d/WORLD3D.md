# 3D world explainer (second storytelling style; alternates with studio/cutaway)
Reference for FORMAT only, never its drawings, script, logos or topic: instagram.com/reel/Dhh7SbOTSdk (studied 29 Dec 2026).

What was measured: 106 s, zero cuts, 60 fps, 338 words (191 a minute), first word at 0.0 s, sentences of about 9 words, short pauses of 0.4-0.7 s between ideas, a new object about every 2-3 s, loudness -14.2 LUFS with an even level all the way through.

How it holds attention
1. Starts mid-action on the most impressive view: the building already cut open and floating in layers. The name and the claim land in the first 3 s.
2. One world, one camera, no cuts. Everything arrives in the same place: falls, slides, stacks, bursts out, collapses.
3. Every number becomes an object: money = piles, area = a grid of pitches, share = a thin slab beside a tower.
4. A question every 15-25 s, a scale jump in the middle, then a one-look recap on a table, the catch, and a fair two-sided question.
5. Captions: 2-5 words at the top, thin, with one key word in italics and highlighted.

Ours: different subject, different palette per topic, lime highlight, no real logos or faked signs, Follow line at the end.

Build: Blender (pip install bpy) + Cycles. scene_test.py is an original test scene. Speed on 2 cores: about 22 s a frame at 720x1280, 12 samples. A 45 s film at 24 fps is about 1,080 frames, so roughly 3-4 hours at 540x960 (then upscale) or 6-7 hours at 720x1280. Send a low-quality preview before the long render.
