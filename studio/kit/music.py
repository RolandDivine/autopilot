"""Original music bed + transition SFX (numpy synthesis). music.py timings.json -> music.wav, sfx.wav"""
import json, sys, numpy as np, soundfile as sf
tim = json.load(open(sys.argv[1])); D = tim["duration"]; SR = 44100; N = int(D * SR)
rng = np.random.default_rng(3); t = np.arange(N) / SR
import os; bpm = int(os.environ.get("BPM", 112)); rng = np.random.default_rng(int(os.environ.get("SEED", 3))); beat = 60 / bpm; bar = 4 * beat
def env(n, a, d): x = np.arange(n) / SR; return np.minimum(1, x / a) * np.exp(-x / d)
def put(buf, sig, at):
    i = int(at * SR); j = min(len(buf), i + len(sig))
    if i < len(buf): buf[i:j] += sig[:j - i]
mus = np.zeros((N, 2))
# kick
kn = int(.35 * SR); kt = np.arange(kn) / SR
kick = np.sin(2 * np.pi * (45 + 110 * np.exp(-kt * 28)) * kt) * np.exp(-kt * 9) * .9
clap = rng.normal(0, 1, int(.18 * SR)) * env(int(.18 * SR), .001, .045) * .35
hat = rng.normal(0, 1, int(.05 * SR)); hat = np.diff(hat, prepend=0) * env(len(hat), .0005, .012) * .16
PROGS={"a":[(57,[57,60,64]),(53,[53,57,60]),(48,[48,52,55]),(55,[55,59,62])],"b":[(50,[50,53,57]),(46,[46,50,53]),(53,[53,57,60]),(48,[48,52,55])],"c":[(52,[52,55,59]),(48,[48,52,55]),(55,[55,59,62]),(50,[50,54,57])]}
prog=PROGS[os.environ.get("PROG","a")]
f = lambda m: 440 * 2 ** ((m - 69) / 12)
nb = int(D / beat) + 1
for b in range(nb):
    at = b * beat; ch = prog[(b // 4) % 4]; intro = at < 1.6
    if not intro:
        for side in (0, 1): put(mus[:, side], kick, at)
        if b % 2: [put(mus[:, s], clap * (1.0 if s else .9), at) for s in (0, 1)]
    for h in (0, .5):
        hh = hat * (1.0 if h else .55); put(mus[:, 0], hh * .8, at + h * beat); put(mus[:, 1], hh, at + h * beat)
    # sub bass (offbeat pump)
    bn = int(beat * .9 * SR); bt = np.arange(bn) / SR
    bass = (np.sin(2 * np.pi * f(ch[0] - 24) * bt) + .25 * np.sin(4 * np.pi * f(ch[0] - 24) * bt)) * env(bn, .01, .25) * .32
    if not intro: [put(mus[:, s], bass, at + beat * .5) for s in (0, 1)]
    # pluck chord on beats 1 and 3 (stereo spread)
    if b % 2 == 0:
        pn = int(beat * 1.6 * SR); pt = np.arange(pn) / SR
        for k, m in enumerate(ch[1]):
            sig = np.sign(np.sin(2 * np.pi * f(m) * pt)) * .3 + np.sin(2 * np.pi * f(m + 12) * pt)
            sig = sig * env(pn, .004, .22) * .055
            put(mus[:, k % 2], sig, at); put(mus[:, (k + 1) % 2], sig * .6, at + .012)
# soft pad underneath
pad = np.zeros(N)
for i, (r, ch) in enumerate([prog[(int(x / bar)) % 4] for x in np.arange(0, D, bar)]):
    st = int(i * bar * SR); en = min(N, int((i + 1) * bar * SR)); pt = t[st:en] - t[st]
    pad[st:en] = sum(np.sin(2 * np.pi * f(m) * pt + np.sin(pt * 3) * .5) for m in ch) * .025 * np.minimum(1, pt / .3)
mus[:, 0] += pad; mus[:, 1] += pad
mus[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR))[:, None]
sf.write("music.wav", np.tanh(mus * 1.2) * .85, SR)
# SFX: whoosh into each cut + sub impact on cut
sfx = np.zeros((N, 2))
for sc in tim["scenes"][1:]:
    st = sc[1]
    wn = int(.45 * SR); w = rng.normal(0, 1, wn); k = np.linspace(0, 1, wn) ** 2
    lp = np.zeros(wn); a = 0.0
    for i in range(wn): a += (0.02 + .5 * k[i]) * (w[i] - a); lp[i] = a
    lp *= k * .5; put(sfx[:, 0], lp, st - .45); put(sfx[:, 1], lp[::-1] * 0 + lp, st - .43)
    imn = int(.4 * SR); it = np.arange(imn) / SR
    imp = np.sin(2 * np.pi * (38 + 60 * np.exp(-it * 20)) * it) * np.exp(-it * 7) * .5
    [put(sfx[:, s], imp, st) for s in (0, 1)]
sf.write("sfx.wav", np.clip(sfx, -1, 1), SR)
print("ok", round(D, 1))
