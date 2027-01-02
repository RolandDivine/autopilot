# THE 2027 PLAN (Roland, 30 Dec 2026): replaces "one a day", "X is off" and every older LinkedIn rule below
Plan doc: https://claude.ai/artifact/9TLGh74UwCtnvDVMyJpgtS. Research and story lists: `studio/plan2027/`.
- **Goal:** followers and subscribers only. Every video and caption ends with follow or subscribe, like, share.
- **Videos:** 2 a day, 13:00 and 19:00 UTC, on Instagram, YouTube and Facebook. Queued to 25 Jan, two every day. Never miss a day. The car films: Car build Sat 2 Jan 19:00, Last Minute Sat 9 Jan 19:00 (UTC).
- **Opening test, 3 to 8 January (Roland said yes, 1 Jan 2027).** NEW 1.5-2.5 s opening: 3, 5, 6 Jan 13:00 UTC and 4, 7, 8 Jan 19:00 UTC. LEFT ALONE: 4, 7, 8 Jan 13:00 and 3, 5, 6 Jan 19:00. Don't swap, retitle or recut these twelve (fix only a wrong fact). Each evening log skip, stayed and % watched beside NEW or LEFT. On 10 January compare the two groups: median skip (target under 30%) and YouTube stayed (target 75%). If NEW wins, give the other January stories an opening with `studio/cutaway/engine/hooks.js` + `hook.py`.
- **Instagram carousels: ONE a day from 2 January (Roland, 1 Jan 2027), replaces five.** The others are off with `"held"` in the queue file. Never turn a held one back on beside another. LinkedIn, X and the two daily videos are unchanged.
- **X: THREE posts a day (Roland, 2 Jan 2027), replaces 3-4 text posts plus both videos.** (1) one ranking video at 1800 Lagos (`queue/<date>/1800.json`, made with `studio/race/race2.js` + `score_race2.py`, public data only, source on screen, ends with a question people disagree about); ready for 2-8 January. (2) the 14:00 story video (`x_text`). (3) ONE text post with a strong opinion. Everything else has `held` or `x_text_held`: leave it off. Don't write extra X text posts. On 9 January compare ranking videos with the others (impressions, replies, quotes, follows). If their median is at least 3 times higher, make one a day; if not, say so and stop. Never reply to strangers by app or script (X doesn't allow it): Roland sends those himself.
- **The two numbers (Roland, 1 Jan 2027; guide: youtu.be/-TWgV77eiWo).** For every video log (1) who stayed past the start and (2) % watched. YouTube: `{"op":"scores","days":28}` in youtube-admin. Instagram: `skip` in instagram-check. Stay low: fix the first 3 seconds. Watch time low: cut the slow parts. Both good but no views: pick a bigger topic. Change one thing at a time; never blame hashtags or posting time first.
- **First 3 seconds:** a strange picture that makes people ask why, and a NEW scene before second 3. A headline alone doesn't do it. Our data, 105 Reels: skip under 40% = median 790 views; over 70% = 17.
- **Niche 1, storytelling:** business and discipline, applied AI, trading and investing (`curriculum_*.md`). Peak moment first, then the start, who we are, the story, the lesson.
- **Niche 2, Roland's own voice:** investing and trading from his course, money, Gen 12, themes for 2030, AI video and building with AI. Finance teaching uses his real voice, never an AI presenter posing as an expert.
- **Sunday:** one full 10 to 15 minute YouTube story from 10 Jan, cut into 4 or 5 clips that point to it.
- **Everything to 30 January is queued** (30 Dec 2026): 2 videos, 1 LinkedIn post, 1 Instagram carousel, and 3 to 7 X posts a day. Nothing needs building before 31 January. Instagram carousels are made with `python studio/igcards.py <from> <to>`.
- **Klærus: 11 to 30 January, one post a day at 1300 Lagos** (`studio/klaerus/posts-january.json`, made with `studio/klaerus/klaerus.py`), from Roland's build journey document. A personal project he builds with a team. Real build dates, past tense, "we". Call it testnet, never a demo or play money, and say no real money is involved (Roland, 31 Dec 2026). The public cannot try it yet: never invite people to use it until he says so. Never: web address, names, how the engine works, formulas, fees, multipliers, limits, launch dates, promise of profit, blockchain, licensed, audited, real users.
- **Contact for paid work:** rolanddivine15@gmail.com. Win first: consulting on AI and products, speaking, teaching AI video making.
- **LinkedIn (Roland, 31 Dec 2026, replaces 5 a day): ONE post a day at 1300 Lagos that helps the reader.** Follow `studio/plan2027/linkedin_path_365.md`: 365 lessons for someone growing from nothing toward $1 million a year (a direction, never a promise). "The users don't want to know anything concerning me. It's how to help them." His story is only the way in: chaos to glory or glory to chaos, then the lesson, then 2 to 5 steps, then one question. Never a post that is only about him or his past projects. Blockchain, AI and security supply the examples. Short paragraphs, first line stops the scroll, real facts only; never add feelings, events or results he didn't give. No "follow and share" ending. His photos (`assets/photos/roland`) about once a week; never hint that the background is a named event. File: `studio/plan2027/linkedin-daily.json`, queued with `python studio/plan2027/linkedin_one_a_day.py`. Written to 10 January; 11 to 30 January holds Klaerus posts as cover, to be replaced on four days a week by lessons (keep Tue, Thu, Sat for Klaerus). The other slots' carousels still go to Instagram.
- **X** (@RolandDivine2), credits $10 in total (30 Dec 2026: $5 bought, $5 free; about $0.015 a post, must last to the end of February): January: the 2 new videos (14:00, 20:00 Lagos, `x_text`), 2 older videos (1100, 2200, to 18 Jan) and 3 or 4 text or picture posts (0900, 1200, 1700, 1930). From 19 January: 2 videos and 3 text posts. Each post makes one clear point; picture sets of up to 4 cards twice a week. Never above 9 a day. No links ($0.20). Older videos that asked for comments were trimmed (assets/reels/x). Replies only with Roland's yes, no deletes for now (Roland, 30 Dec 2026). Every X post goes out from this queue. Never use Typefully for anything (Roland, 31 Dec 2026).
- **Purpose of X and LinkedIn: paid work** (speaking, consulting, CTO and developer roles, partnerships, in Nigeria and abroad). Win first: consulting on AI and products, speaking, teaching AI video making. Contact by email. Mix: building companies with AI and AI video most, then markets and money, discipline and Gen 12, proof and invitations. About 1 in 6 invites people to hire him.
- **Every daily Instagram and YouTube video also goes to X** with its own statement (`x_text` in the queue entry, posted by x-admin.yml). Never to LinkedIn unless it is about business.
- **Text posts:** `python studio/plan2027/queue_text.py <file>.json` checks and queues them. Playbook: `studio/plan2027/linkedin_x_playbook.md`.
- Never say publicly: fundraising, Klærus launch dates, earnings or yields, or what the 12 in Gen 12 means, until Roland gives the words. He has now described who Gen 12 is for (31 Dec 2026, `studio/story_bank.md`): that part may be used.
- Every curriculum number needs a second source before recording. Anything marked UNVERIFIED stays out.

## STATUS (1 Jan 2027, daily check): no failures or missed slots; no stuck runs. 2 Jan: S&P 500 top-10 share in the 1100 X post updated from 38% to 39% (Oct 2026, Slickcharts via cryptodaily/Motley Fool); the-bridge-before-the-hole retitled for "how to keep New Year's resolutions" searches. LinkedIn lessons already in for 11/13/15/17 Jan. X credit about $9.57 of $10. Stock: videos, LinkedIn and X text to 30 Jan.

## STATUS (31 Dec 2026, daily check): one-call (16:00) went out 2x on Instagram and 3x on X: the new ubuntu-latest image has no ffprobe, so the story step crashed after posting and the cut-off log hid the Instagram success, so each 45-min retry re-posted. Fixed: videos.yml installs ffmpeg when missing, video_runner logs "ig": true from the full output, one-call set skip (its story and YouTube Short never posted). 1 Jan had 13 X posts (cap 9): 0900/1200/1700 moved to 9/8/10 Jan 1930, 2100 held. LinkedIn lessons written for 11, 13, 15, 17 Jan (Klærus covers replaced; Klærus intro now starts Tue 12). Stock: videos and X text to 30 Jan.

# ONE A DAY (Roland, 29 Dec 2026): this replaces every older note about four a day
"I don't think posting 4 every day... let one be perfectly good." One video a day at 13:00 UTC (2pm Lagos). Finished videos are lined up one a day in queue/vo to mid-February; a stronger new video takes the next slot and pushes the rest back. Alternate two styles: cutaway (studio/cutaway) and 3D world (studio/world3d). Do not refill to four.

## STATUS (29 Dec 2026, daily check): 53 days of finished, approved videos queued (30 Dec to 20 Feb, no gaps). Tomorrow (Part 2, $8,000): title, first caption line and hashtags sharpened for "lost money on memecoins" / revenge-trading searches; no time-sensitive facts in it. Old Dec-7 post/videos runs still sit 'queued' on GitHub (not checkout-stuck in_progress, left alone).

# Nightly build (runs in Roland's Claude conversation at 7:10 PM Lagos)

Platforms: LinkedIn (RolandDivine2) and Instagram (@defi_ring_master) both post automatically from the queue (`instagram_autopost` is true). X is off: always set `"x": {"enabled": false}`. Never post anything directly.

> **READ `studio/BRAND_LOCK.md` and `studio/EXPLAINER_STYLE.md` FIRST (Roland, 27 Dec 2026). It overrides every topic, audience, look and auto-posting rule below.**
> **Standing approval (Roland, 27 Dec 2026, 23:56): don't ask him to approve posts. Pick the best and go.** Set `"approved": true` once facts, stills and voice are checked.
> Never build with the ai-reel workflow (Kokoro voice, MusicGen, library images): Roland rejected that look. If the proper voice and images can't be made, build nothing and say so in the evening message.
> howto-scamcheck, howto-voiceclone and howto-goals (27-29 Dec) are on hold: old format, off brand.

> **Read `studio/STORY_GUIDE.md` first (Roland, 24 Oct 2026).** Every piece is designed with ABC (Act, Believe, Care) and delivered with STORY (Stage, Tension, Opportunity, Resolution, Yes), selling the audience's real desire. Run its checklist before anything ships.

## POSTING (Roland, 3 Nov 2026: back on GitHub's timer, Claude out of the loop)
clock.yml (a self-renewing Action, ~5h40m per run, restarted hourly by cron if the chain breaks) dispatches post.yml and videos.yml every 5 minutes, exactly on time; their own GitHub cron is a backup. post.yml and videos.yml run, 06:00-22:00 UTC, at off-peak minutes. Each run posts only what is due
and not yet logged, so a late or dropped GitHub tick is covered by the next one. overdue.yml (hourly) opens an "action-needed" issue
if anything is >40 min late. No Claude session triggers or watches posting any more (that cost far too many tokens). The nightly
build does NOT dispatch post.yml/videos.yml except to post something it built for a time that has already passed.
Token rules: keep the nightly run short. Build, check, commit, push, then stop. Don't read images unless you have to. Don't poll in loops. No chat messages unless something needs Roland.

## STATUS (28 Dec 2026, late): the 27 cutaway videos for 4-10 January are rendered, checked and queued. Finished videos run to 10 January at four a day. Next needed: scripts and videos from 11 January.

## STORIES ON (Roland, 28 Dec 2026): every video also goes to the Instagram story by itself, split if over 60 s. Set "story": false to skip one.

## FOUR A DAY (Roland, 28 Dec 2026, 19:42): post 4 videos a day at 10:00, 13:00, 16:00 and 20:00 UTC, all formats mixed, at least one AI. LinkedIn only gets the 16:00 one. This replaces "one a day" everywhere.

## NEW STANDARD (Roland, 28 Dec 2026, evening): every lesson uses the cutaway format, `studio/cutaway/CUTAWAY.md`
The queued stories from 31 Dec to 23 Jan are the FALLBACK. Remake them one at a time in the cutaway format, nearest date first, reusing the checked facts; swap the queue entry only when the remake passes every check. If one can't be made well, leave the old one to post.

## STATUS (28 Dec 2026): animated stories are made and queued one a day at 16:00 UTC from 28 Dec to 23 Jan (queue/vo/posts-<date>.json). Don't build new videos for those days. The daily task checks results and facts and sharpens tomorrow's title, first caption line and hashtags. Next batch (from 24 Jan) uses studio/kit (one JSON per video, see KIT.md).

## STATUS (27 Dec 2026 nightly): nothing built. New videos need Bright Cinema images + voice from fish.audio in the built-in browser, which a cloud run can't reach (brand lock: build nothing rather than use the ai-reel look). 27-29 Dec howto entries stay on hold (approved false); Notion rows set to Skipped. 26 Dec howto-cv already reconciled (IG posted, YouTube failed). Ten giants, one building is rendered and waits for Roland's yes. Next: build the next catalog video when Roland's computer is online.

## STATUS (26 Dec 2026 nightly): built 28 + 29 Dec: howto-voiceclone (36 s, keyword SAFE) and howto-goals (39 s, keyword GOALS), 13:00 UTC, ai-reel workflow (Kokoro, library images). 26 Dec howto-cv: IG Reel + story + Facebook posted, YouTube FAILED (sign-in expired, invalid_grant): Roland must run youtube-connect; 27 Dec YouTube will fail until then. Notion updated. Next: build 30 + 31 Dec at the 28 Dec nightly.

## STATUS (25 Dec 2026 nightly): nothing built; queue runs to 27 Dec (howto-cv 26 Dec, howto-scamcheck 27 Dec, 13:00 UTC). 25 Dec week-hustle posted (IG Reel + story + YouTube), no failures; Notion updated. Next: build 28 + 29 Dec at the 26 Dec nightly (needs new how-to specs + voice).

## STATUS (24 Dec 2026 nightly): built 26 + 27 Dec: howto-cv (39 s) and howto-scamcheck (34 s), 13:00 UTC, made with the ai-reel workflow (Kokoro voice, MusicGen, library images in assets/gen; Fish needs the browser, not reachable from the cloud). Keywords JOB and MONEY already in config/keyword_replies.json. 24 Dec week-future posted (IG + YouTube), Notion updated. Next: build 28 + 29 Dec at the 26 Dec nightly at the latest (no unvoiced how-to specs left in studio/reels/howto.py).

## STATUS (23 Dec 2026 nightly): nothing built; queue runs to 25 Dec (one AI Reel a day, 13:00 UTC). 23 Dec week-agent posted to Instagram, YouTube and Facebook, no failures; Notion updated. Next: build 26 + 27 Dec at the 24 Dec nightly (queue must stay 2 days ahead).

## STATUS (22 Dec 2026 nightly): nothing built; queue runs to 25 Dec (one AI Reel a day, 13:00 UTC). 22 Dec week-xmas posted to Instagram, YouTube and Facebook, no failures; Notion updated. Next: build from 26 Dec, due by the 24 Dec nightly.

## STATUS (21 Dec 2026 nightly): nothing built; queue still runs to 25 Dec (one AI Reel a day, 13:00 UTC). 20 Dec week-astra and 21 Dec week-banana both posted to Instagram, YouTube and Facebook, no failures; Notion updated. Next: build from 26 Dec, due by the 24 Dec nightly.

## STATUS (20 Dec 2026 nightly): nothing built; queue runs to 25 Dec (one AI Reel a day, 13:00 UTC). life-wrapped went to LinkedIn by hand on 19 Dec 17:46 UTC: do not re-post. Hand posts of 19-20 Dec added to Notion. drink-fits-2 is on YouTube only (no Instagram Reel run found); asked Roland. Next: build from 26 Dec, due by the 24 Dec nightly.

## STATUS (19 Dec 2026 nightly): nothing built. One AI how-to Reel a day is queued 20–25 Dec at 13:00 UTC (week-astra, banana, xmas, agent, future, hustle; 43–51 s, over the 30–40 s target). No slot/story files exist after 10 Nov: Roland dropped the old daily queue in Dec (AI-only content), so don't rebuild it from the crypto rules below. life-wrapped (19 Dec) failed on LinkedIn only (expired sign-in, since renewed); not re-posted, asked Roland. Next: build from 26 Dec.

## STATUS (7 Nov 2026 nightly): Mon 9 + Tue 10 built (studio/days/week46b.py). Mon: LinkedIn builder post (Autopilot double-post + claim-line fix, IG off), ex11 hallucination Reel 36 s 10:00 UTC, stories. Tue: IG carousel + LinkedIn PDF from the unused 5 Nov ai-agent-wallet X carousel (week 46 IG carousel 1 of 2), ex12 LLM Reel 39 s 10:00 UTC, stories. Next: Wed 11 + Thu 12 (Wed = AI/crypto explainer with Roland's take; Thu = native video clip). Reel bank next: ex13 CrowdStrike, ex16 business. Trend Reels on 9–10 Nov are already queued (07/13/19 UTC).

## STATUS (6 Nov 2026 nightly): Sun 8 built (studio/days/week46a.py): stories + new ex19 inflation Reel (36 s, 10:00 UTC). ex08 moved to 10:00 UTC on Sat 7 (3 h from trend Reels). Next: Mon 9 + Tue 10 (week 46: LinkedIn Mon–Fri, 2 IG carousels allowed). Reel bank next: ex11, ex12, ex13, ex16. Most trend Reels are 24–30 s (under the 30 s floor). trump-swan (6 Nov 01:00) logged ok:false: story, Facebook and YouTube posted; the Reel result is unclear.

## STATUS (4 Nov 2026 nightly): Fri 6 + Sat 7 Nov built (studio/days/week45d.py): Fri LinkedIn Paystack/Moniepoint (IG off), ex06 Mt Gox + ex08 ETF Reels (40/38 s), stories both days. Sat has no slot file (no LinkedIn on weekends, IG carousel cap) — only stories + Reel. Next: Sun 8 + Mon 9 (week 46: 2 new IG carousels allowed). Reel bank next: ex19, ex11, ex12, ex13, ex16. video_runner now pushes a claim line before posting (ex15 was double-posted on 4 Nov by two overlapping runs).

## STATUS (5 Nov 2026 nightly): Fri 6 + Sat 7 already built (week45d.py); nothing built tonight. Next: Sun 8 stories (no slots on weekends' LinkedIn) + Mon 9 slots/stories. Trend Reels queued 8 Nov–7 Dec; trend-aibot (8 Nov) is 27 s, under the 30 s floor. 4 Nov ex15 Reel posted twice (11:06 + 11:11 UTC) before the claim lock.

## STATUS (3 Nov 2026 nightly): Wed 4 + Thu 5 Nov built (studio/days/week45c.py). Next: build Fri 6 + Sat 7. Week 45 already has its 2 IG carousels (Tue, Wed). Reel bank next: ex06 Mt Gox, ex08 ETF, ex19, ex11, ex12, ex13, ex16; cut each to 30-40 s with `studio/splice.py` before rendering.

## STATUS (28 Oct 2026, 19:40 Lagos nightly): Wed 28 Oct – Mon 2 Nov are fully built and pushed
Do NOT rebuild queue/2026-10-29..2026-11-02 or queue/vo/posts-2026-10-29..2026-11-02.json (built by studio/days/week44.py and
studio/days/week45.py). Next nightly: reconcile, then build Tue 3 Nov (+ Wed 4). Reels left in the Fish ELITE bank for the 12:00 slot,
in order: ex15 passkeys, ex07 gas fees, ex06 Mt Gox, ex08 ETF, ex19 inflation, ex11 hallucination, ex12 LLM, ex13 CrowdStrike,
ex16 business, howto-* clips. Kobo Season 2 is finished (kobo15 on Sun 1 Nov), so the 18:00 video slot is free from Mon 2 Nov.
Carousels: Tue 3 Nov can be the LinkedIn PDF day (reuse a week-45 Instagram carousel; none built yet). **Never skip (Roland, 28 Oct 2026: "don't skip anything... push as much as possible"):** slots and stories now post up to
24 h late (config slot_grace_minutes / story_grace_minutes = 1440) and videos.yml also retries yesterday's file. Every nightly:
if anything due today is still missing from log/posted.jsonl or log/videos.jsonl, dispatch post.yml (dry_run false) or
videos.yml right away. Instagram can answer HTTP 500 and still publish: check recent media before re-posting.

## Content direction (Roland, 15 Oct 2026: full rebuild after a week of near-zero reach)
Old approach is retired: no curriculum lessons, no basic explainers (what is a wallet, how to use a wallet), no daily news card, no terminal-style PDFs on LinkedIn. Those got 2–31 reach per post.
- **Topics come from tonight's search demand, nothing else.** Categories: AI, crypto, business, tech infrastructure (data centers, cloud, chips, cybersecurity). Audience is worldwide English speakers.
- **Every post makes someone's life better:** a how-to, a where-to, a tool they can use tonight, a myth corrected with real numbers. Practical and specific, real product names, real steps, what it costs, the catch.
- **Psychology on every post:** a hook that opens a curiosity gap or challenges a belief ("Does every ChatGPT chat drink a bottle of water?"), "you" language, specific numbers, and a clear payoff on the last slide. On LinkedIn end with one specific question people can answer from their own experience (never "thoughts?" or "agree?").
- Build-in-public only when there is something real and new. Klærus stays on hold (below).

## Instagram rules (Roland, 21 Oct 2026, after the Instagram review: 0 shares and 1 save in 39 posts, reach per post falling as volume rose)
- **Two lanes on Instagram only:** crypto safety & money, and AI tools. Off-lane topics (small-business how-tos, Google Maps, careers) go to LinkedIn only.
- **Per day on Instagram: 1 carousel + 1 Reel + 3–4 stories.** The 0800 slot is the Instagram carousel; set `instagram.enabled = false` on 1300 and 1900 (they stay on LinkedIn). The 9 PM "Do you know…?" teaser is a **story only** (2100.json has Instagram off; keep s2100 in stories.json).
- **Videos:** EVERY video goes to Instagram Reels, including every Kobo part (Roland, 31 Oct: "also post it on reels. People need to see there"). Never set `"instagram_reel": false`. Stories (auto-split), LinkedIn and YouTube (if crypto) as well.
- **First seconds = ONE clean text hook (upgraded 28 Oct 2026):** every Reel opens on its hook, never on "Hey, Kobo here". After rendering, run `python3 studio/hookcut.py <in.mp4> <in>-hook.mp4 <seconds where the first real sentence starts> "Hook line|payoff line"` and post the -hook file. For the first 2 s the frame is blurred so only the hook shows (white line + yellow payoff line, auto-sized). ≤7 words. Write 3 versions per Reel in `queue/hooks.json` (style tags: stake, mistake, number, myth, warning, curiosity, nigeria), cut the strongest, and make each `reel_caption` start with that entry's `caption_start`. Rotate styles; the Sunday research file's `hook_scoreboard` ranks styles by average watch time: after 3–4 weeks, drop the weak styles.
- **Search-first captions:** the first sentence starts with the words people search ("How to revoke token approvals…", "Bitcoin halving explained:"), then the hook. 3–5 hashtags.
- **Alt text:** every Instagram image gets alt text (`instagram.alt` = one line per image: what it shows + the slide's words). ig_client sends it and falls back if Instagram rejects it.
- **Real Roland beats everything:** his voice-note stories (no camera needed) become Reels with captions; build one whenever he sends a recording.

## Reel formula (data, 24 Oct 2026: Roland asked "6 views, how? analyze it, retarget")
Evidence: address poisoning Reel = 1,410 views, 1,182 reach, 19 saves, 9 shares, **16.3 s average watch**. Every other Reel = 6–34 views with **3–6 s average watch** (people swipe in the first 3 seconds). Carousels = 1–7 reach each.
- **Topic formula that won:** a money-loss threat the viewer didn't know about + a surprising mechanism ("needs zero clicks") + 3 protect-yourself steps. **Mix (Roland, 24 Oct: "we can't keep talking about only scams"):** the winning ingredient is the structure, not the topic. Each week: ~40% PROTECT (scams, safety, privacy), ~40% EARN & ADVANCE (AI tools that save time or make money, tech skills that pay, career moves for young Nigerians, framed as a specific gain: "This free AI tool does your CV in 2 minutes"), ~20% BUILDER & TRUTH (Roland's own work and hard lessons, from his voice notes). Every Reel uses the same structure: viewer's stake in the first sentence, a surprising twist, 3 concrete steps, a send-to-a-friend ending. Compare average watch time and shares weekly and shift the mix toward what wins. Prefer scams young Nigerians actually meet (fake bank/POS alerts, P2P crypto scams, "account blocked" SMS, Ponzi apps, fake giveaways, SIM swap).
- **First 3 seconds:** the threat in ≤7 words, on screen AND spoken in the first sentence, about the VIEWER ("Your…", "This scam…"). No greeting, no history/date opener, no mascot intro. Hook overlay must be a personal stake ("Your 'stable' coin can go to zero"), not a headline ("The $1 coin that went to zero").
- **Length 30–45 s** for new scripts (one idea). End on "send this to someone who…" — shares drove the breakout.
- **Double down on winners within 48 h:** a Part 2 / follow-up Reel on the same topic, the winner shared to stories, Roland pins it and replies to every comment.
- **Explainer order from 25 Oct (Roland: "continue with this pattern"):** alternate PROTECT explainers with EARN/AI Reels; history topics last. Use the audio bank in this order regardless of the old Notion dates (move the rows to match): ex14 SIM swap, ex20 fake giveaway, ex17 quishing (QR scams), ex09 voice clone, ex18 rug pull, ex10 Arup deepfake, ex15 passkeys, ex07 gas fees, ex06 Mt Gox, ex08 ETF, ex19 inflation, ex11 hallucination, ex12 LLM, ex13 CrowdStrike, ex16 business. Each one: personal-stake hook overlay + "send this to someone who…" caption.
- **Carousels:** max 2 a week on Instagram (save-worthy checklists only, ABSTRACT Figma cover). The daily 0800 slot becomes a Reel or carousel depending on the week's plan; never more than 1 carousel a day.

## LinkedIn rules (Roland, 21 Oct 2026: "go with your recommended fix... one daily, 5 a week")
Supersedes earlier LinkedIn cadence lines. Why: 4-6 LinkedIn posts a day split every golden hour; posts read as generic explainers, not a founder.
- **1 post a day, Monday to Friday only, at 0800 Lagos (07:00 UTC)** — the 0800 slot. Every other slot has `"linkedin": {"enabled": false}`. No LinkedIn on Sat/Sun.
- Videos (`post_video.py`) skip LinkedIn unless the entry sets `"linkedin": true` (use it for the Thursday clip). Kobo cartoons and teasers never go to LinkedIn.
- **Weekly plan:**
  - **Mon — what I built or broke this week:** Community Square, Autopilot, Klærus; Gabriel only if it fits. Not Nebula-Q. Klærus posts are builder updates only (no "house edge" terms, no product pitches).
  - **Tue — PDF carousel:** reuse that week's Instagram carousel as a LinkedIn document post.
  - **Wed — AI or crypto explainer with Roland's own take** ("here's what I'd do"), not a neutral summary.
  - **Thu — native video clip** from that week's YouTube long-form (≤90 s, captions on).
  - **Fri — Nigeria innovating + motivation:** inspiring and educating young Nigerians (not Edo only); hard truths about life, discipline, consistency, building together.
- **Voice:** first person, Roland's real work and real opinions. **Never invent stories, results, or "I did X this week" claims.** If a Mon/Fri post needs a real moment, ask Roland for two lines in the evening message; if none arrives, write a principle-led post with no fake anecdote.
- **Ending:** the last line is a specific question people want to answer. Sources and links go in `"first_comment"` (post.py posts it). "Education, not financial advice" goes above the question on crypto posts.
- Two lanes only: building tech (AI + crypto infrastructure) and Nigeria innovation/motivation. Drop CV tips, local SEO, generic small-business tips on LinkedIn (they can stay on Instagram).
- Roland does live engagement himself (reply to every comment in the first hour; 5 comments/day on 10-15 bigger AI/Web3/African tech accounts). If he asks, draft comments; never post them automatically.

## Zero to One series (Roland, 23 Oct 2026: "extra posts, not the already scheduled ones")
- Fri 23 – Mon 26 Oct: `queue/<date>/1300.json` already holds a "Zero to One, decoded" Instagram carousel + LinkedIn PDF (built by `studio/days/zto1.py`, then `zto1_li.py` (LinkedIn people-photo design) and `zto1_ig.py` (Instagram conversational chat). Re-running zto1.py alone would undo the last two). **Never overwrite or disable those four 1300 slots**, and keep 12:01 UTC posting runs booked for them. They are extra to the normal plan (so LinkedIn gets 2 posts on those days, including Sat/Sun).
- Not on YouTube (crypto only). Lessons are paraphrased; at most one short attributed quote per post.

## Formats (15 Oct 2026)
- **ABSTRACT COVERS ONLY (Roland, 27 Oct 2026: "return to abstract designs")** on Instagram (posts and stories). LinkedIn: Roland chose the people photo for the 28 Oct Klærus post, so ask him or follow his latest call for LinkedIn. Spare abstract image: assets/gen/arrow-hourglass.png (direction vs timing), reuse it.
- **Cover image:** every post opens with a generated realistic-abstract image that makes people stop ("what is that?"): odd objects, odd materials, dramatic light, linked to the topic. Generate it with Figma (`mcp__Figma__generate_image`, planKey `team::1302716308970441796`, 1080×1350, prompt ends "no text, no logos, no people"), then run the `fetch-images` workflow with `[{"url": ..., "path": "assets/gen/<name>.jpg"}]` and `git pull`. Never use Pinterest or other people's images. Figma credits are limited: 3 images a night, reuse them for stories. (17 Oct: `generate_image` now needs a `fileKey`; make one with `create_new_file`, then `download_assets` for the raw image URL and pass it to `fetch-images` with `gh api .../fetch-images.yml/dispatches -f "inputs[items]=..."`, because this machine can't reach figma.com directly. Credits reset at 00:00 UTC; if they run out, never build the day on Canva thumbnails. Generate the images first so the queue is never left waiting on them.)
- **Hook overlay:** `studio/cover.py` → `cover(img, hook, out, kicker=...)`. Hook 4–10 words with one ==highlight==.
- **Instagram:** carousel = cover + Chat Bubbles slides (`ig_chat.carousel(..., offset=1)`), 5–7 slides after the cover. The chat slides do the teaching (people won't read long captions), so the full lesson lives in the bubbles. Captions stay short: hook, one line of payoff, 📌 save / 📤 send, 3–5 hashtags.
- **LinkedIn: three posts a day (8 AM, 1 PM, 7 PM), Roland's decision 15 Oct.** Mix the formats across the day:
  - **PDF** for step-by-step guides: page 1 is the generated cover (handle "Roland Divine"), then the Chat Bubbles slides (`carousel(..., handle="Roland Divine")`), with a LinkedIn signoff slide (save, repost, follow Roland Divine). See the 1300 slot in `day5.py`.
  - **Single image** (the cover with `swipe=False`) for myth checks, opinions and news.
- **LinkedIn writing pattern (every post):**
  - Line 1 is the hook, under ~12 words: a surprising claim, a question people argue about, or a pain ("Your customers are messaging you at 2 AM."). Line 2 re-hooks and promises the payoff. Both must land before "…see more".
  - Short lines and paragraphs of 1–2 sentences, lots of white space. Numbered steps or → bullets for the value.
  - Specific numbers, real product names, the catch nobody mentions, and one opinionated line of Roland's own ("The mistake I'd avoid: …").
  - End with one specific question people can answer from their own experience. Never "thoughts?", "agree?" or the other banned phrases.
  - 900–1,600 characters, no hashtags or emoji, sources named at the end.
- **Stories:** 5 a day made with `cover(..., size=(1080, 1920), pos="top", swipe=False)` from the same images: two "new post · tap my profile" teasers, and three questions people can reply to.
- **Daily 9 PM teaser (Roland, 15 Oct):** one "Do you know…?" question on a generated image, posted as an Instagram feed post (slot `2100.json`, Instagram only) and as the 9 PM story. It teases tomorrow's 8 AM post, so pick tomorrow's 8 AM topic first. Rules and the log are in `studio/teasers.md`: before writing the 8 AM post, check what yesterday's teaser promised and answer it exactly.
- Template: `studio/days/day5.py` (builds slots, covers, carousels and stories in one go).

## Notion HQ and messages (Roland, 16 Oct 2026: "too scattered, organize it")
- Everything lives in Notion: page "Autopilot HQ" (https://app.notion.com/p/3fb0e9f9cf9f813b9c55eecc3f91555b) with the **Content Calendar** database (data source `collection://f324bb97-ecd6-48da-81dd-1d766c61fbc0`; columns Post, When, Platforms, Format, Pillar, Status, Instagram, LinkedIn, YouTube, Notes).
- Nightly build: add a row (Status = Scheduled) for every post and video booked for tomorrow.
- Every posting run: update that row (Status Posted/Failed + links). **Do not message Roland after a posting run unless something failed.**
- The nightly build sends ONE evening message: tomorrow's plan (titles + times), today's results in one line, and the Notion link.

## Steps
0. **Fresh-session setup (each nightly is a new session):** if `/home/claude/fonts/node_modules/@fontsource` is missing, run `mkdir -p /home/claude/fonts && cd /home/claude/fonts && npm i -s @fontsource/plus-jakarta-sans @fontsource/archivo-black @fontsource/dm-serif-display @fontsource/caveat @fontsource/instrument-serif @fontsource/space-grotesk @fontsource/bricolage-grotesque`; `pip install --break-system-packages -r requirements.txt soundfile numpy pillow playwright cryptography` if imports fail. Load studio/STORY_GUIDE.md before writing anything.
1. **Repo:** if `/home/claude/autopilot` is missing, call add_repo (RolandDivine/autopilot, push), clone it there, and call register_repo_root. Run `git pull`.
2. **Tomorrow:** N = (tomorrow − 2026-10-12) + 1. If `queue/<tomorrow>/` already has 3 slot files, skip to step 7. After Day 150 (10 Mar 2027), tell Roland the plan has ended and stop.
3. **Research (do this before writing anything):**
   - Dispatch the `research` workflow (`gh api -X POST repos/RolandDivine/autopilot/actions/workflows/research.yml/dispatches -f ref=main`), wait for it, `git pull`, and read `research/<today>.json`: Google Trends (US, GB, NG, IN), Hacker News, Google autocomplete questions per topic, and Instagram stats per post.
   - Run 3–5 WebSearches for what people are asking this week in the four categories (Reddit and X threads, new product launches, "how to" questions). Reddit blocks the workflow, so search it.
   - Pick 3 topics with clear demand. Verify every fact in primary or reputable sources; name sources.
   - Look at the Instagram stats: what got reach, saves and shares? Do more of that. Report it in step 7.
4. **Content:** copy `studio/days/day5.py` to `dayN.py`, generate 3 cover images, rewrite the copy, run it.
5. **Check:** build contact sheets and look at every slide and story. Fix any overflow, clipped text or wrong counter.
6. **Slots:** `dayN.py` writes `queue/<tomorrow>/{0800,1300,1900,2100}.json` and `stories.json`. LinkedIn and Instagram both on in all three slots. Instagram caption: 3–5 hashtags and a 📌 save / 📤 send line. Lint all slots and stories (`autopilot.lint.lint_stories(folder)`), fix every FAIL. Commit "Day N queue" and push. Confirm the review issue opened.
7. **Tell Roland (one SendUserMessage, the only routine message of the day; also add tomorrow's rows to the Notion Content Calendar):** the three titles and times, the search demand behind each topic, yesterday's Instagram numbers, the story times, and the review issue link. Send the three covers with SendUserFile. Also ask him one short question that would make a good story (something that really happened to him with AI, crypto or building). When he answers, add it to `studio/story_bank.md` (the repo is public, so only add what he's happy to post).
8. **YouTube (21 Oct 2026):** no daily Market Read. Follow the weekly loop in `studio/YOUTUBE.md` (long-form: script Mon, voice + render by Thu, publish Thu).
9. **Posting runs need NO Claude session (27 Oct 2026, after a usage-limit outage froze everything for 3 days):**
   - GitHub posts the slot files and stories on its own (`post.yml` runs every hour 06–22 UTC) and posts the day's videos on time
     (`videos.yml` runs hourly, reads `queue/vo/posts-<date>.json`; each entry may set `"at": "HH:MM"` UTC, defaults ex* 11:00, kobo* 17:00, liclip* 07:00).
   - **Never book send_later posting or video runs again.** They woke a huge conversation 8–10 times a day and burned Roland's usage.
   - This nightly build runs as its own fresh scheduled session (one a day). It also **reconciles yesterday**: read `log/posted.jsonl` and
     `log/videos.jsonl`, set each Notion row to Posted (with links) or Failed, and mention failures in the evening message.
10. **Stay 2 days ahead:** if the queue for tomorrow AND the day after doesn't exist, build both tonight (videos rendered, slots, stories).
    A missed night must never leave a day empty.

## Music (Roland's request, 13 Oct 2026)
The Instagram API can't attach music to carousels (only to Reels, and only with Facebook Login), so Roland adds it in the app after each post goes out.
For every Instagram slot, set `"music"` to one old-school track that fits the mood. Rotate through Sade, Phil Collins and Michael Bolton, plus similar artists (Anita Baker, Luther Vandross, Lionel Richie, Whitney Houston, Tracy Chapman, George Michael). Don't repeat the same song within a week.
Example: `"music": "Sade – Smooth Operator"`.

## Klærus content: on hold (Roland, 30 Dec 2026)
Wait for his documents and his go.

## Kobo videos (Roland, 15 Oct 2026)
Kobo animated videos are strictly for storytelling content: story-led videos like Kobo's Money Story.
They can go out as Instagram Reels and as LinkedIn videos, but are never used for news or plain how-tos.
Kobo alone for a solo script; Kobo and Babe together for a duo script.
Exception (Roland, 16 Oct 2026): Kobo is the brand host of the viral explainer videos (`studio/viral.py`): he opens with "Hey, Kobo here" and appears lip-synced in the corner.

## Viral explainer videos (Roland, 16 Oct 2026)
Trend-led 40-65s Reels with on-screen evidence, one each across founders/building products, crypto and AI.
Pipeline: research a trending story and verify facts in reputable sources → ElevenLabs voice (Oluwadamilare, VzScgb5Pi0A6lafMNQpm) → 1-2 Figma images → `python studio/viral_pull.py <name> <voice_url> <img_url>=<file>` → add a spec to `studio/viral.py` (cards name their sources) → preview frames, fix, render → captions in `queue/kobo/viral.json` (LinkedIn text short: a powerful hook + 1-2 lines + sources).
Posting a video (Roland, 16 Oct 2026): `python3 studio/post_video.py <json> <key> [story]` posts the Instagram Reel, the LinkedIn video, the YouTube Short (channel "Building Gen12 with Roland", via youtube-publish) and, with `story`, an Instagram video story (only for videos up to 60s).

## YouTube: "Trade Like an Institution" (Roland, 16 Oct 2026)
- **21 Oct 2026 overhaul: `studio/YOUTUBE.md` now leads.** Daily Market Read Shorts are stopped (no more 06:00 runs; the nightly build must not book them). One long-form how-to a week plus Shorts cut from it, and one weekly Sunday market video. Where the lines below disagree with YOUTUBE.md, YOUTUBE.md wins.
- **Crypto only.** Non-crypto videos never go to YouTube (`"youtube": true` only on crypto entries; `post_video.py` skips the rest). Instagram and LinkedIn are unchanged.
- ~~Shorts = Daily Market Read~~ (stopped 21 Oct, see YOUTUBE.md), formerly every day: `market` workflow (05:15 UTC, CoinGecko) → `python studio/market_short.py script <date>` → ElevenLabs voice → `viral_pull.py market-<date> <url>` → `market_short.py render <date>`. Playlist "Daily Market Read".
- ~~Daily run~~ (stopped 21 Oct 2026) (Roland, 17 Oct 2026: "start the YouTube daily crypto market read shorts"):** every morning at 06:00 UTC a scheduled task dispatches `market`, waits, runs `market_short.py script`, voices it with ElevenLabs (Oluwadamilare, model `eleven_flash_v2_5`, half the credits), `viral_pull.py market-<date> <url>`, renders, checks frames, then posts YouTube only: `python3 studio/post_video.py queue/market/<date>/post.json market ytonly` (playlist "Daily Market Read"), and adds/updates its Notion row. The nightly build books the next morning's run (step 8).
- **Landscape how-tos (Roland, 17 Oct: "landscape videos of how to use trading platforms"):** `studio/howto.py` (1920x1080, same engine). Scripts in `queue/howto/<name>.txt`. One or two a week, playlist "How To: Crypto Apps & Tools". Platform steps are shown as our own step cards, keycaps and charts, never copied screenshots or logos; verify every click and shortcut in the platform's own docs first. When Roland sends screen recordings, cut them in instead.
- **ElevenLabs credits (Roland paid for Starter, 18 Oct 2026):** 30,000 credits a month, and Flash costs about 1 credit per character on this plan. Budget: Daily Market Read script under 650 characters (~20k a month), how-tos ~1,700 each. Check the cost in each generation result; if a call fails on quota, don't retry: set the Notion row to Failed ("ElevenLabs credits") and mention it once in the evening message. Fish Audio: Roland's 250k credits are app credits (API balance is 0), so they only work inside fish.audio itself; the `fish-tts` workflow is ready if he ever adds API credit (FISH_API_KEY secret is set). **Fish via the website (Roland, 18 Oct: "use no 1")**: when his computer is online, use the built-in browser (signed in at fish.audio): open `https://fish.audio/app/text-to-speech/?modelId=<voice id>`, wrap `window.fetch` to collect ids from `api.fish.audio/task/<32-hex id>` calls, insert the script into the contenteditable box, click Generate Speech (it makes 2 takes), then fetch `https://platform.r2.fish.audio/tasks/<UTC date>/<id>.mp3` into the repo with the fetch-images workflow. Never call Fish's internal task API directly (it is reCAPTCHA-protected). Samples: assets/voices/fish-{elite,ethan,slax}.mp3.
- **Scenario analysis only:** levels, "if it closes above X, next level Y; lose Z and the idea is wrong". Never "buy/sell", never leverage or position size advice. Always "Scenarios, not signals. Education, not financial advice." Post a weekly recap of which setups played out and which failed.
- **Landscape videos = how-tos** (apps, exchanges, wallets, TradingView), trading like an institution (risk, sizing, funding, open interest), crypto terms explained. Roland will also send screen recordings (Google Drive or the desktop link) for editing.
- **Voice (Roland, 17 Oct 2026, final):** ElevenLabs "Oluwadamilare" `VzScgb5Pi0A6lafMNQpm`, the voice in the FTX and hardware-wallet videos, for every new video on every platform. Don't switch voices or ask again.
- Playlists: Daily Market Read, How To: Crypto Apps & Tools, Trade Like an Institution, Crypto Terms Explained, Crypto Safety. Manage the channel with `youtube-admin` (never delete; set private instead).

- **VOICE FOR INSTAGRAM REELS (Roland, 27 Oct 2026): the American Fish ELITE voice, the one from the viral address-poisoning Reel.** Use the voiced bank in assets/vo (ex*.mp3) first. Never voice an Instagram Reel with ElevenLabs Oluwadamilare. New Reel scripts need Fish ELITE (via fish.audio in the built-in browser, see below); if that isn't possible, use a banked explainer instead. Oluwadamilare is for YouTube long-form only. assets/vo/ex21-poison2.mp3 (Oluwadamilare) is NOT to be posted; re-voice that script in Fish ELITE.

## Audio bank (voiced 18 Oct 2026, before Fish plan ends 22 Oct)
- 30 Fish ELITE voiceovers in assets/vo/: kobo06–kobo15 (Kobo S2) + ex01–ex20 explainers. Each has an alt take (<name>-b.mp3) and Whisper word timings (<name>.json). Index: queue/vo/index.json.
- 5 ElevenLabs how-to voiceovers: assets/vo/howto-*.mp3 (scripts in queue/howto/).
- Notion rows exist, 2 a day at 12:00 (explainer) and 18:00 (Kobo) WAT, shifted to 20 Oct–3 Nov after the missed 19 Oct build. Order: ex01+kobo06 (20 Oct, posted), ex02+kobo07 (21 Oct), then ex03+kobo08 (22 Oct) … ex10+kobo15 (29 Oct), then two explainers a day ex11–ex20 (30 Oct–3 Nov). The Notion row's When is the source of truth.
- **Nightly video step (every night, before step 7):** build tomorrow's two videos.
  - Kobo part N: add `duo.CARDS[N]` in `studio/money2.py` (5–8 cards timed from `assets/vo/koboNN.json`), preview with `python3 studio/money2.py N 3 20 40 60`, look at the frames, then render `python3 studio/money2.py N`.
  - Explainer exNN: add a `*_spec()` to `studio/explainers.py` (cards anchored on words with `at()`, one generated vertical background image in assets/gen), preview, look, render.
  - Write `queue/vo/posts-<date>.json` (video, title, youtube true only for crypto, playlist, reel_caption, li_text) like `posts-2026-10-21.json`, commit the mp4s, set both Notion rows to Scheduled.
  - Don't book runs: the `videos` workflow posts them at 11:00 / 17:00 UTC (or the entry's "at"). Next night, reconcile `log/videos.jsonl` into Notion. post_video.py also posts the video to Instagram Stories by default, cut into parts of 60 s or less at natural pauses (Roland, 20 Oct 2026: always do this, every video).

## MANUAL CATCH-UP POSTS (3 Nov lesson)
The runner re-posts any slot still within slot_grace_minutes (24h) that has no line in log/posted.jsonl. If you ever post a slot by hand (instagram-publish / linkedin-publish), append its line to log/posted.jsonl FIRST, in the same commit, or the next run posts it a second time.

## CAROUSEL STYLE (Roland, 5 Nov 2026): X-style story carousels replace chat/WhatsApp style
Use studio/x_carousel.py: dark X-post cards, Roland's photo (assets/brand/avatar.jpg), ONE narrator telling a story.
Arc: moment hook ("It's 2 a.m....") → setup → tension → turn (name the trick) → cost → lesson → 3–4 practical rules → comment question + save/share.
Use "imagine / here's how it could go" framing; never present an invented story as something that really happened.

## VOICES (Roland, 5 Nov 2026), replacing every earlier voice rule (Fish ELITE was deleted by its creator)
Generate on fish.audio in the built-in browser with Roland's app credits, model **S2.1 Pro** (Drama 3 shows "Model unavailable").
- **AI and crypto Reels:** Documentary Narrator, `3df6f0a0b0f349dbb0f9425e50c36a5b`.
- **Business Reels:** Laura (Fish Official), `e3cd384158934cc9a01029cd7d278634`.
- **Kobo, storytelling, and "would you use my app?" posts:** Documentary Narrator too (Roland, 5 Nov: Jasper sounded bad, so don't use him).
- **ElevenLabs:** don't use it until Roland subscribes again (0 credits).

How to download: open `/app/text-to-speech/?modelId=<id>&text=<urlencoded script>` and click Generate (it makes 2 takes). The task JSON's `result` field is `https://platform.r2.fish.audio/tasks/<date>/<id>.mp3`, and the sandbox can curl it directly.
Reels use studio/reel.py (line-art + 3D, 30fps). Specs live in studio/reels/<name>.py.

## AUDIENCE (Roland, 5 Nov 2026): GLOBAL, not Nigeria-only
Write and explain everything for a global audience: amounts in US dollars, no assumed local context, and examples anyone can follow. Nigeria/Africa stories are still welcome as stories, but explain them for outsiders. Say "your country's regulator" rather than only "the SEC".

## TREND REEL SERIES (Roland, 5 Nov 2026): 3 a day, plus the normal daily Reel
The 30 trend Reels post at 07:00, 13:00 and 19:00 UTC from 6 to 15 Nov (fedfear went out on 5 Nov at 22:15). Each goes to Instagram Reels and Stories, YouTube Shorts (all of them, not only crypto) and the Facebook Page (`"facebook": true` → facebook-admin video op). The entries live in queue/vo/posts-<date>.json as `trend-*`.
Follow the trend: if the news makes one of them timely (for example, a Bitcoin dump makes trend-fedfear timely), move it to the next slot and update its caption with today's verified number.
