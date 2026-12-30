"""God Eyes: the most viewed YouTube videos published in the last N hours.

    python3 tools/god_eyes.py own          (our own videos, to avoid repeats)
    python3 tools/god_eyes.py [hours=24] [min_views=1000000] [out_folder=god_eyes_runs]

Run it from a clone of this repo, branch divi-studios, with the gh CLI signed in. It sends one encrypted read-only job
to the youtube-admin workflow (scripts/yt_private.py, op "trending") and prints a short list. It never uploads or edits.
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from cryptography.fernet import Fernet  # noqa: E402

from autopilot import private_jobs as pj  # noqa: E402

REPO, BRANCH = "repos/RolandDivine/autopilot", "divi-studios"


def gh(*a):
    return subprocess.run(["gh", "api", *a], check=True, capture_output=True, text=True).stdout


def job(ops):
    sealed, key = pj.seal(open(os.path.join(ROOT, "secrets/jobs-divi.pub")).read(), ops)
    t = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    gh("-X", "POST", f"{REPO}/actions/workflows/youtube-admin.yml/dispatches", "-f", f"ref={BRANCH}",
       "-f", "inputs[account]=divi", "-f", "inputs[job]=" + sealed)
    for _ in range(72):
        time.sleep(5)
        runs = [x for x in json.loads(gh(f"{REPO}/actions/workflows/youtube-admin.yml/runs?per_page=5&branch={BRANCH}"))["workflow_runs"]
                if x["created_at"] >= t]
        if runs and runs[-1]["status"] == "completed":
            break
    else:
        raise SystemExit("YouTube job timed out")
    j = json.loads(gh(f"{REPO}/actions/runs/{runs[-1]['id']}/jobs"))["jobs"][0]["id"]
    log = gh(f"{REPO}/actions/jobs/{j}/logs")
    c = "".join(re.findall(r"Z R:(\S+)", log))
    if not c:
        raise SystemExit(log[-1500:])
    return json.loads(Fernet(key).decrypt(c.encode()))


if sys.argv[1:]==['own']:  # titles of our own videos, scheduled ones too, so no story is told twice
    for v in job([{'op':'videos'}])[0]['ok']: print(v['id'],'|',v['snippet']['title'],'|',v['status'].get('publishAt') or v['status']['privacyStatus'],'|',v['statistics'].get('viewCount','0'))
    raise SystemExit
H=float(sys.argv[1]) if len(sys.argv)>1 else 24; M=int(sys.argv[2]) if len(sys.argv)>2 else 1_000_000; OUT=sys.argv[3] if len(sys.argv)>3 else 'god_eyes_runs'
now=dt.datetime.now(dt.timezone.utc); a=(now-dt.timedelta(hours=H)).strftime('%Y-%m-%dT%H:%M:%SZ')
Q=['true story','story time animated','heist|scam|FBI|CIA story','motivation','motivational speech','mystery explained','how did this survive','crime story','the man who','why does explained','love story animated','mindset']
Q=[{'q':q,'relevanceLanguage':'en'} for q in Q]+[{'regionCode':r} for r in ('US','GB','NG','MX')]
r=job([{'op':'trending','after':a,'regions':['US','GB','CA','AU','NG','IN','ZA','MX'],'categories':['','24','22','27','25'],'pages':4,'queries':Q,'top':400}])[0]
if 'error' in r: raise SystemExit(r['error'])
r=r['ok']
def secs(d): return sum(int(n)*{'H':3600,'M':60,'S':1}[u] for n,u in re.findall(r'(\d+)([HMS])',d))
for v in r['videos']:
    v['sec']=secs(v['dur']); v['hours']=round((now-dt.datetime.fromisoformat(v['at'].replace('Z','+00:00'))).total_seconds()/3600,1)
    v['perHour']=int(v['views']/max(v['hours'],.5)); v['xSubs']=round(v['views']/max(v.get('subs',0),1),1); v['likePct']=round(100*v['likes']/max(v['views'],1),1); v['link']='https://www.youtube.com/watch?v='+v['id']; v['paid']=v['likePct']<.3
os.makedirs(OUT,exist_ok=True); f=OUT+'/'+now.strftime('%Y%m%d-%H%M')+'.json'; json.dump({**r,'now':now.isoformat(),'after':a},open(f,'w'),indent=1)
SKIP={'10':'music','17':'sport','25':'news','43':'show','44':'trailer'}  # film and gaming stay: animators often file there
fit=[v for v in r['videos'] if v['views']>=M and 15<=v['sec']<=1500 and v['cat'] not in SKIP and v['live']=='none' and not v['paid']]
print(f,'| seen',r['seen'],'| published in window',len(r['videos']),'| over',f'{M:,}',sum(v['views']>=M for v in r['videos']),'| short list',len(fit))
words=lambda t:{w for w in re.findall(r"[a-z']{5,}",t.lower()) if w not in ('shorts','video','short','viral','trending','funny','comedy','youtube','shortsfeed','official','india','indian','motivation','would','every','vertical','youtubeshorts','about','there','their','being','after','could','never','still','people','first','other','these','which','while','where','makes','gameplay','bikin','para','cuando','todos')}
ct={}
live={}
for v in r['videos']:
    if v['live']!='none' or v['paid'] or v['sec']>1500 or v['cat'] in SKIP:
        for w in words(v['title']): live[w]=live.get(w,0)+v['views']
        continue
    for w in words(v['title']): ct.setdefault(w,[]).append(v)
print('live-stream crazes (weak proof):',', '.join(f'{w} {n/1e6:.0f}M' for w,n in sorted(live.items(),key=lambda x:-x[1])[:6]))
print('hot words in short-list type videos (videos, total views):',', '.join(f"{w} {len(l)}x {sum(x['views'] for x in l)/1e6:.0f}M" for w,l in sorted(ct.items(),key=lambda x:-sum(y['views'] for y in x[1])*(len(x[1])>2))[:14] if len({x['channelId'] for x in l})>2 and sum(x['views'] for x in l)>=5e6))
print('views | per hour | age h | subs | like% | length s | id | title | channel | lang')
for v in fit: print(f"{v['views']/1e6:.1f}M {v['perHour']/1e3:.0f}k/h {v['hours']}h {v.get('subs',0)/1e3:.0f}k {v['likePct']}% {v['sec']}s {v['id']} | {v['title'][:80]} | {v['channel'][:24]} | {v['lang']}")
