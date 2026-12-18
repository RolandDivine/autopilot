"""AI how-to Reels (Dec 2026 plan): five step cards, one outcome, a comment keyword. Spec shape = series.py.
Voice: Documentary Narrator (Fish) or Laura. Education, not income promises. Check tools with the ai-news-check skill first.
Add a reel here, put its take at assets/vo/<name>.mp3 + .json, then run render-reels.
"""
from .kit import Y, GRN, RED, GREY

DOC, LAURA = "3df6f0a0b0f349dbb0f9425e50c36a5b", "e3cd384158934cc9a01029cd7d278634"
N = 5

HOWTO = {
"howto-cv": {"voice": LAURA, "beats": [
    ("Applying for jobs and hearing nothing? Here is how to use AI to fix your CV in five steps.", ("icon", "doc", "AI + your CV", Y), [], Y),
    ("Step one. Paste the job description into any AI assistant.", ("step", 1, N, "Paste the job ad", "Use the real text, not a summary"), [], GRN),
    ("Step two. Ask it for the ten skills and keywords the employer wants.", ("step", 2, N, "Get the keywords", "Ask: list the top ten requirements"), [], GRN),
    ("Step three. Paste your CV, and ask which keywords are missing.", ("step", 3, N, "Find the gaps", "Add only what is true for you"), [], GRN),
    ("Step four. Rewrite each bullet as: action, tool, result, with a real number.", ("step", 4, N, "Rewrite your bullets", "Action, tool, result"), [], GRN),
    ("Step five. Read it aloud, and remove anything you cannot defend in an interview.", ("step", 5, N, "Check every claim", "AI can invent. You sign it."), [], GRN),
    ("Never pay anyone to get you a job. Real employers never ask for a fee.", ("stamp", "NO FEE", RED, "Real jobs are free to apply"), [], RED),
    ("Save this, and comment JOB for my free CV checklist.", ("cta", "COMMENT JOB", "Free CV checklist"), [], Y),
]},
"howto-scamcheck": {"voice": DOC, "beats": [
    ("Someone promises you money with AI? Run this five-check test first.", ("icon", "warning", "Make-money offers", RED), [], RED),
    ("Check one. Do they ask you to pay before you earn?", ("step", 1, N, "Pay first?", "If yes, stop"), [], RED),
    ("Check two. Do they promise a fixed income?", ("step", 2, N, "Fixed income promised?", "Nobody can guarantee it"), [], RED),
    ("Check three. Can you see real work, not screenshots?", ("step", 3, N, "Real proof?", "Ask for a live demo"), [], GRN),
    ("Check four. Can you find the company and the people behind it?", ("step", 4, N, "Who is behind it?", "Search names and registration"), [], GRN),
    ("Check five. Is there pressure to decide today?", ("step", 5, N, "Pressure to hurry?", "Real offers still exist tomorrow"), [], GRN),
    ("Fail two checks, walk away.", ("stamp", "WALK AWAY", RED, "Two fails is enough"), [], RED),
    ("Save this, and comment MONEY for the full checklist.", ("cta", "COMMENT MONEY", "Free scam checklist"), [], Y),
]},
}
