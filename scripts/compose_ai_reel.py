"""Compose a viral-style Reel from free AI parts, on a GitHub runner:
- voice: Kokoro-82M (open TTS, Hugging Face), one take per beat so timing is exact
- music: MusicGen-small (open, Hugging Face), instrumental bed under the voice
- picture: AI clips (ai-video workflow) or stills with a slow push-in, punch-zoom cuts, flash transitions
- captions: word-by-word pop captions (ASS), keywords in colour
Spec: config/ai-reels/<name>.json  {"voice":"am_michael","music":"...","beats":[{"text":"...","clip":"assets/...","key":["FREE"]}]}
"""
import json, os, subprocess, sys, re
from pathlib import Path
import numpy as np, soundfile as sf

ROOT = Path(__file__).resolve().parents[1]
name = sys.argv[1]
spec = json.loads((ROOT / f"config/ai-reels/{name}.json").read_text())
W, H, FPS, SR = 1080, 1920, 30, 24000
tmp = Path("/tmp/air"); tmp.mkdir(exist_ok=True)
run = lambda *a: subprocess.run(a, check=True)

# ---- voice
from kokoro import KPipeline
tts = KPipeline(lang_code="a")
gap = int(.12 * SR)
voice, beats = [], []
for b in spec["beats"]:
    a = np.concatenate([x.audio.numpy() for x in tts(b["text"], voice=spec.get("voice", "am_michael"), speed=spec.get("speed", 1.08))])
    a = np.concatenate([a, np.zeros(gap, np.float32)])
    beats.append(len(a) / SR); voice.append(a)
vo = np.concatenate(voice); dur = len(vo) / SR + .8
sf.write(tmp / "vo.wav", vo, SR)
print("voice", [round(x, 2) for x in beats], flush=True)

# ---- music
try:
    from transformers import AutoProcessor, MusicgenForConditionalGeneration
    import torch
    proc = AutoProcessor.from_pretrained("facebook/musicgen-small")
    mg = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
    inp = proc(text=[spec.get("music", "modern cinematic electronic beat, 100 bpm, pulsing synth bass, no vocals")], padding=True, return_tensors="pt")
    with torch.no_grad():
        m = mg.generate(**inp, max_new_tokens=int(min(dur, 29) * 50) + 10)[0, 0].numpy()
    msr = mg.config.audio_encoder.sampling_rate
    sf.write(tmp / "music.wav", m, msr)
    print("music ok", flush=True)
    music = True
except Exception as e:  # noqa: BLE001
    print("music skipped", e); music = False

# ---- picture: one segment per beat
segs = []
for i, (b, d) in enumerate(zip(spec["beats"], beats)):
    src, out = ROOT / b["clip"], tmp / f"s{i}.mp4"
    z = "zoompan=z='min(1.0+0.0025*on,1.25)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"
    punch = f",scale=iw*1.12:ih*1.12,crop=1080:1920" if i % 2 else ""
    grade = "eq=contrast=1.08:saturation=1.15,vignette=PI/5,noise=alls=6:allf=t"
    if src.suffix.lower() in (".jpg", ".png"):
        vf = f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{z},{grade}"
        run("ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", str(src), "-t", f"{d:.3f}", "-vf", vf, "-r", "30", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out))
    else:  # AI clip: upscale, slow to fit the beat (looped if still short), slight push-in
        cd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout)
        slow = max(1.0, min(2.0, d / cd))
        vf = (f"setpts={slow:.3f}*PTS,minterpolate=fps=30:mi_mode=blend,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920"
              f"{punch},{grade}")
        run("ffmpeg", "-loglevel", "error", "-y", "-stream_loop", "-1", "-i", str(src), "-t", f"{d:.3f}", "-vf", vf, "-r", "30", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out))
    segs.append(out)
(tmp / "list.txt").write_text("".join(f"file '{s}'\n" for s in segs))
run("ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", str(tmp / "pic.mp4"))

# ---- captions: 1-3 words at a time, pop in, keywords coloured
def ts(t):
    return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
ass = ["[Script Info]", "PlayResX: 1080", "PlayResY: 1920", "", "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginV",
       "Style: C,Montserrat Black,104,&H00FFFFFF,&H00000000,&H64000000,1,1,7,4,5,0", "", "[Events]",
       "Format: Layer, Start, End, Style, Text"]
t = 0.0
for b, d in zip(spec["beats"], beats):
    words = b["text"].split(); keys = {k.lower() for k in b.get("key", [])}
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(" ".join(cur)) > 11 or w[-1] in ".,?!:":
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    total = sum(len(" ".join(c)) for c in chunks); speech = d - .12; tt = t
    for c in chunks:
        cd = speech * len(" ".join(c)) / total
        txt = " ".join(("{\\c&H0AD6FF&}" + w.upper() + "{\\c&HFFFFFF&}") if re.sub(r"\W", "", w).lower() in keys else w.upper() for w in c)
        ass.append(f"Dialogue: 0,{ts(tt)},{ts(tt+cd)},C,{{\\pos(540,1180)\\fscx70\\fscy70\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}}{txt}")
        tt += cd
    t += d
(tmp / "cap.ass").write_text("\n".join(ass))

# ---- mix + final
mix = ["-i", str(tmp / "vo.wav")]
af = "[1:a]volume=1.0,apad[v]"
if music:
    mix += ["-i", str(tmp / "music.wav")]
    af = f"[1:a]apad[v];[2:a]aloop=loop=-1:size=2e9,volume=0.16,afade=t=out:st={dur-1.5:.2f}:d=1.5[m];[v][m]amix=inputs=2:duration=first:normalize=0[a0];[a0]alimiter=limit=0.95[a]"
out = ROOT / f"assets/reels/{name}.mp4"; out.parent.mkdir(parents=True, exist_ok=True)
run("ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp / "pic.mp4"), *mix, "-filter_complex",
    af if music else af.replace("[v]", "[a]"), "-map", "0:v", "-map", "[a]", "-vf", f"ass={tmp/'cap.ass'}", "-t", f"{dur:.2f}",
    "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out))
print(f"::notice title=ai reel::{out.relative_to(ROOT)} {dur:.1f}s")
