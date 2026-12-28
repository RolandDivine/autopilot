import re
s=open('fishvo.py').read()
s=s.replace("sf.write('vo.wav'","""subprocess.run(['ffmpeg','-y','-v','error','-i',f+'.mp3','-ar','44100','-ac','1','fish/v44.wav']);X,S4=sf.read('fish/v44.wav');R=S4/SR;o=np.zeros(int(D*S4)+S4);t=.1
for k in range(10):
    q=X[int(cut[k]*R):int(cut[k+1]*R)].copy();z=int(.006*S4);q[:z]*=np.linspace(0,1,z);q[-z:]*=np.linspace(1,0,z);i=int(t*S4);o[i:i+len(q)]+=q;t+=(cut[k+1]-cut[k]+int(.05*SR))/SR
sf.write('vo44.wav',o[:int(D*S4)],S4)
0 and sf.write('vo.wav'""").replace("y=np.concatenate(out)","y=np.concatenate(out);D=len(y)/SR")
s=re.sub(r"json\.dump\(dict.*","",s);exec(s)
