import subprocess,concurrent.futures as c,os,urllib.parse
M="18045 29351 45033 9585 30326 43499 43483 18781 3346 7353 11028 22587 9953 28089 9979 33755 1514 48919 41739 17426 42897 2081 4180 1623 26923 608 6213 4709 6472 4231 30137 4442 22938 4079 4150 4353 11433 28374 48291 4244 7406 45743 51539 45454 6734 27988 20077 25220 3672 28901 3653 49878 48509 47948 4394 1599 21751 4519 46148".split()
N={'launch':"KSC ART II Cause Way Launch low angle",'liftoff':"art002m1200912222_Liftoff_1",'tli':"jsc2026m000056_Artemis_II_Trans_Lunar_Injection__AVAIL",'recap':"Welcome Home, Artemis II (Official NASA Recap)"}
def g(a):
    n,us=a
    for u in us:
        f=f'raw/{n}.mp4';subprocess.run(['curl','-sL','-m','75','-A','Mozilla/5.0','-o',f,u])
        p=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip()
        if p:return n,p
    return n,'FAIL'
J=[(m,[f'https://assets.mixkit.co/videos/{m}/{m}-1080.mp4',f'https://assets.mixkit.co/videos/{m}/{m}-720.mp4']) for m in M]
for k,i in N.items():
    q=urllib.parse.quote(i);J.append((k,[f'https://images-assets.nasa.gov/video/{q}/{q}~{s}.mp4' for s in('large','medium')]))
with c.ThreadPoolExecutor(14) as e:
    for r in e.map(g,J):print(*r)
