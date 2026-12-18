"""Free AI video on a GitHub runner (CPU, no paid API). LTX-Video 2B 0.9.8 distilled, 8 steps.
Env: PROMPT, IMAGE (optional repo path: animate this still), W, H, FRAMES, OUT, SEED.
Memory plan for a 16 GB runner: encode the prompt with T5 in bf16, free it, then run the transformer.
"""
import gc, os, time, torch
from diffusers import LTXConditionPipeline, LTXVideoTransformer3DModel, AutoencoderKLLTXVideo
from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
from diffusers.utils import export_to_video, load_image
from transformers import T5EncoderModel, T5TokenizerFast

torch.set_num_threads(os.cpu_count())
CKPT = "https://huggingface.co/Lightricks/LTX-Video/blob/main/ltxv-2b-0.9.8-distilled.safetensors"
P, NEG = os.environ["PROMPT"], "worst quality, inconsistent motion, blurry, jittery, distorted, text, watermark"
W, H, F = int(os.environ.get("W", 512)), int(os.environ.get("H", 768)), int(os.environ.get("FRAMES", 97))
t0 = time.time()
tok = T5TokenizerFast.from_pretrained("Lightricks/LTX-Video", subfolder="tokenizer")
te = T5EncoderModel.from_pretrained("Lightricks/LTX-Video", subfolder="text_encoder", torch_dtype=torch.bfloat16)
with torch.no_grad():
    def enc(s):
        t = tok(s, padding="max_length", max_length=128, truncation=True, return_tensors="pt")
        return te(t.input_ids)[0].float(), t.attention_mask
    pe, pm = enc(P)
del te; gc.collect()
print(f"text encoded {time.time()-t0:.0f}s", flush=True)
tr = LTXVideoTransformer3DModel.from_single_file(CKPT, torch_dtype=torch.float32)
vae = AutoencoderKLLTXVideo.from_single_file(CKPT, torch_dtype=torch.float32)
pipe = LTXConditionPipeline.from_pretrained("Lightricks/LTX-Video-0.9.7-distilled", transformer=tr, vae=vae,
                                            text_encoder=None, tokenizer=None, torch_dtype=torch.float32)
print(f"loaded {time.time()-t0:.0f}s", flush=True)
kw = {}
if os.environ.get("IMAGE"):
    kw["conditions"] = [LTXVideoCondition(image=load_image(os.environ["IMAGE"]).resize((W, H)), frame_index=0)]
v = pipe(prompt_embeds=pe, prompt_attention_mask=pm, width=W, height=H, num_frames=F, guidance_scale=1.0,
         timesteps=[1000, 993, 987, 981, 975, 909, 725, 0.03], decode_timestep=0.05, decode_noise_scale=0.025,
         image_cond_noise_scale=0.0, generator=torch.Generator().manual_seed(int(os.environ.get("SEED", 7))),
         callback_on_step_end=lambda p, i, t, k: (print(f"step {i} {time.time()-t0:.0f}s", flush=True), k)[1], **kw).frames[0]
out = os.environ.get("OUT", "assets/ai-clips/test.mp4")
os.makedirs(os.path.dirname(out), exist_ok=True)
export_to_video(v, out, fps=24)
print(f"::notice title=ai video::{out} {W}x{H} {F} frames in {time.time()-t0:.0f}s")
