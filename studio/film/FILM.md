# 60-second films (YouTube + Instagram only)
Roland, 28 Dec 2026: 3 animated action films a week, separate from the daily stories. Original stories only (never a real
film's scene, characters or look), no weapons, labelled as AI-made. Playlist: "60-Second Films". Caption must contain
#60SecondFilm so scripts/fb_mirror.py leaves it off Facebook. `linkedin: false`. Slots: Tue, Thu, Sat 21:00 Lagos (20:00 UTC).

Film 1: LAST MINUTE (donor heart, 60-second clock, collapsing bridge, 2040 flying car).
- Car: 3D Builds artifact e43537c6-8cc8-42d6-8c48-908def7133ab (gencar.py -> gen2.py -> gen3.py write its parts). Export each part
  to stl/ with the type's command (`--stl FILE --body NAME`).
- Pipeline (Blender bpy + Cycles, 2 cores): shots.py (20 shots, 1440 frames at 24 fps) -> render.py OUT SPP W H SHOTS STEP ->
  EXR; `meta` step saves camera/car matrices; post.py (fog, bloom, spray, rain, grain, clock, captions) ; sound.py (all synthesised).
- About 12 s a frame at 540x960, so 4 to 5 hours. render.py skips finished frames. Send a preview first: 270x480, `e2` step, ~35 min.
- Keep use_persistent_data off for shots whose lights are keyed: lights that start dark stay dark.

Film 2: CAR BUILD (40 s). build.py -> buildpost.py -> buildscore.py (original score, real recorded instruments, 120 bpm). Replaces the synth track in buildsound.py.
