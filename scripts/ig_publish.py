"""Publish repo images to Instagram by hand (Actions -> instagram-publish).

    KIND=stories  PATHS="assets/stories/start-here-1.jpg assets/reels/clip.mp4"  (images, or MP4s up to 60s)
    KIND=post     PATHS="a-1.jpg a-2.jpg"  CAPTION="..."
    KIND=reel     PATHS="assets/reels/video.mp4"  CAPTION="..."
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot.ig_client import InstagramClient  # noqa: E402

repo = os.environ.get("GITHUB_REPOSITORY", "RolandDivine/autopilot")
paths = os.environ["PATHS"].split()
urls = [f"https://raw.githubusercontent.com/{repo}/main/{p}" for p in paths]
c = InstagramClient()
ok = True
if os.environ.get("KIND", "stories") == "stories":
    for u in urls:
        try:
            print(f"::notice title=story posted::{c.publish_story(u)} {u.rsplit('/', 1)[-1]}")
        except Exception as e:
            ok = False
            print(f"::error title=story failed::{str(e)[:500]}".replace("\n", " "))
            break
elif os.environ.get("KIND") == "reel":
    for u in urls:
        try:
            sp = lambda k: [v.lstrip("@") for v in os.environ.get(k, "").split() if v]
            mid, link = c.publish_reel(u, os.environ.get("CAPTION", ""), collaborators=sp("COLLABORATORS"),
                                       user_tags=sp("USER_TAGS"), thumb_offset=os.environ.get("THUMB_MS") or None,
                                       cover_url=f"https://raw.githubusercontent.com/{repo}/main/{os.environ['COVER']}" if os.environ.get("COVER") else None)
            print(f"::notice title=reel published::{link or mid}")
            if os.environ.get("FIRST_COMMENT"):
                try:
                    c.comment(mid, os.environ["FIRST_COMMENT"])
                    print("::notice title=first comment posted::ok")
                except Exception as e:
                    print(f"::warning title=first comment failed::{str(e)[:300]}")
        except Exception as e:
            ok = False
            print(f"::error title=reel failed::{str(e)[:500]}".replace("\n", " "))
            break
else:
    try:
        mid, link = c.publish(urls, os.environ.get("CAPTION", ""))
        print(f"::notice title=post published::{link or mid}")
    except Exception as e:
        ok = False
        print(f"::error title=post failed::{str(e)[:500]}".replace("\n", " "))
sys.exit(0 if ok else 1)
