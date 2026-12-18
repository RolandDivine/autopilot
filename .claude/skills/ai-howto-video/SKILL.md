---
name: "ai-howto-video"
description: "Turn an AI task into a 30-45s step-card how-to Reel, matching carousel and LinkedIn text, for Roland's AI-only channels."
---

# AI how-to video

Use when Roland (or the weekly batch) needs a "how to use AI to do X" piece.

## Steps
1. Pick the one task. Check the tool's current version and free tier on the day (web search). Never film from memory.
2. Write the script: spoken hook with an outcome in the first 2 seconds, then 5 step cards (one action, one on-screen sentence each), a result shot, a close with a safety or accuracy line if needed, a comment keyword and "send this to someone".
3. Length 30-45 seconds. Captions word by word.
4. Build three outputs from the same steps: the Reel/Short (render with studio/reel.py on GitHub, music mixed in from the house set), a static carousel (cover with hook, 5 steps, CTA; design in Canva), and a short LinkedIn/Facebook text version.
5. YouTube title written for searchers: plain task first, no spelled-out numbers.
6. Rules: real tests only for "best AI" claims; show how to hide personal data first; add "not legal/medical/financial advice" where it applies; AI-generated label on for synthetic voices; no real-person voice clones.
7. Queue the entry in queue/vo/posts-<UTC date>.json (fields: video, title, youtube, playlist, linkedin, facebook, reel_caption, li_text, at). Never trigger or watch posting.