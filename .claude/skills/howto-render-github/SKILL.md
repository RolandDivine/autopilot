---
name: "howto-render-github"
description: "Build the spec for a step-card how-to video, render it on GitHub with the reel engine, check frames and queue it for posting."
---

# Render a how-to video on GitHub

Repo: RolandDivine/autopilot. Use after the script exists (see ai-howto-video).

## Steps
1. Write the spec: a Python module in studio/reels/ (copy the how-to template) with the hook line, 5 step cards (number, one-sentence action, screen-recording clip path), result shot, closing line, comment keyword, voiceover audio and word timings, and a track from the house music set at 18-22 dB under the voice.
2. Voice: Fish "Documentary Narrator" via the fish.audio website for AI explainers, or Laura for business; synthetic voices carry the AI label; no real-person voice clones.
3. Render with the render-reels workflow on GitHub (1080x1920, 30 fps). Do not render large files on the laptop.
4. Check 4-6 preview frames (hook, a middle step, the result, the closing card): text inside the safe area, no overlap, captions on the right words.
5. Queue the entry in queue/vo/posts-<UTC date>.json (video, title, youtube, playlist, linkedin, facebook, reel_caption, li_text, at). YouTube title written for searchers.
6. Never trigger or watch posting. Never delete posts. Log hand-posted items before the next run.
7. Commit with the usual attribution lines and push when the user has asked for it.