"""Comment on a LinkedIn post as Roland (Actions -> linkedin-comment).

    POST=urn:li:ugcPost:123  TEXT="..."
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from autopilot.linkedin_client import LinkedInClient, escape_commentary  # noqa: E402

c = LinkedInClient()
try:
    c.comment(os.environ["POST"], escape_commentary(os.environ["TEXT"]))
    print(f"::notice title=LinkedIn comment posted::{c.url(os.environ['POST'])}")
except Exception as e:
    print(f"::error title=LinkedIn comment failed::{str(e)[:500]}".replace("\n", " "))
    sys.exit(1)
