# Story kit: one JSON file = one 40-second 3D cartoon video
Style: bright cartoon 3D, chunky characters with faces, one simple metaphor carried through the whole video, a new sky colour nearly every shot, something MOVING in every shot. Portrait 9:16.

## File: videos/<date>-<slug>.json
{
 "date":"2027-01-01","slug":"kebab-case","pillar":"DISCIPLINE|CRYPTO|MONEY|AI|BUSINESS",
 "search":"the phrase people type into YouTube/Instagram/TikTok search",
 "title":"YouTube title, under 70 characters, search phrase near the front",
 "voice":"the full spoken script, 95 to 115 words, plain sentences, digits for numbers ($5,000, 66, 80%)",
 "caption":"first line = hook that names the viewer; 3 short Q&A paragraphs; honest caveat; either/or question; Follow + send line; 'AI-made animation and voice.'; exactly 5 hashtags",
 "sources":[{"claim":"...","url":"https://..."}],
 "cover":{"lines":["LINE ONE","*LIME LINE*","LINE THREE"],"shot":0},
 "actors":{"hero":{"color":"#FFD21F","hair":0},"bot":{"kind":"robot","color":"#35B8FF"},"boss":{"kind":"suit","color":"#2A2F5A","hair":2}},
 "shots":[ ...12 to 15 shots... ],
 "list":{"at":"Save this","title":"SHORT TITLE","items":["3 or 4 items, max 28 characters each"]},
 "send":["SEND THIS TO ONE FRIEND","WHO ... (max 28 characters)"],
 "question":"either/or question, max 55 characters"
}
## Voice rules
Sentence 1 names the viewer or hits them with the most surprising moment. No warm-up. Story and tension until the end. One analogy a 12-year-old gets. One proof with a real, sourced number. One honest caveat. Then "Save this" + why, then "Follow me for the next story." then "And send this to ...". Tough love for discipline; no insults. No income promises, no buy/sell calls, no real person's voice or quotes invented.
## Shot
{"at":"2 to 5 exact words copied from the voice where this shot starts (first shot: the first words)",
 "sky":"sunset|blue|orange|purple|teal|grey|pink|green|night|gold|red|cyan",
 "lines":["WHITE LINE","ACCENT LINE"],   // max 16 characters each, 2 lines
 "accent":"lime|yellow|pink|cyan|orange|white",
 "count":{"pre":"$","from":0,"to":100,"post":""},   // optional moving number shown at the top; keep ONE meaning per video
 "cam":"close|mid|wide|low|top|push|pull|orbit|follow", // follow = follows the hero
 "ground":"flat|stairs|cliff|clouds|road|water|none",
 "act":[{"who":"hero","do":"run","from":[-2,0,0],"to":[2,0,0],"face":"right"}],
 "props":[{"type":"coin","at":[1,0,0],"size":1,"color":"#FFD21F","anim":"drop","text":"$1","delay":0.2}],
 "fx":"confetti|rain|sparks|dust|hearts|snow|money|shake|lightning", "src":"short source line"}
Cards: a shot with "card":{"big":"$5,000","small":"FINE","note":"..."} and "sky" shows a full-colour number card (use 1 or 2 per video, under 2 seconds).
## Space (units: a person is 1.75 tall)
Ground is y=0. In "close" you see x -1.2..1.2; "mid" x -2..2, y 0..4.5; "wide" x -4.5..4.5, y 0..9; "top" looks down on -4..4. z goes back (negative) to -8 and forward to 1.5. The top third of the screen holds the headline, so keep action below y=3 in mid.
face: "camera","right","left","away". A person without "to" stays put.
## do
idle, walk, run, jump, cheer, wave, sit, sad (sits, head in hands), think, point, push, carry (arms up holding), climb, type (sits at a desk), sleep, kneel (prays), shrug, scared, fall (tumbles from "from" to "to"), dance, look (hand over eyes), talk, crawl, stand_tired
Same "who" may appear once per shot. Extra crowd: {"who":"crowd","n":8,"do":"run",...} spreads n differently coloured people around "from" to "to".
## props
coin, coinstack (n), bars (values:[..], colors), chart (values:[..]) = 3D price line hero can fall from, safe, door, phone, laptop, magnifier, book, clock, calendar (text), tree, plant, note (banknote), scales (tilt:-1..1), ladder, balloon, umbrella, rocket, trophy, paper (text), shop, wall (n bricks), bridge, boulder, hourglass, chain, key, mountain, battery (level 0..1), sign (text, max 12 chars), flag (text), building, tower, box (text), bomb, magnet, bed, desk, brain, bulb, target, lock, mirror, cake (slices), bucket, tap, fire, cloud, heart, medal, hole, gate, train, car, boat, island, spotlight, mask, dice, cup, microphone, envelope
anim: pop, drop, grow, shrink, spin, shake, break, rise, melt, fly (towards "to"), swing, pulse, tip, slide (towards "to"), fade, none. "delay" in seconds from the start of the shot.
