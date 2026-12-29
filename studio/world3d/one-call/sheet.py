import cv2,numpy as np,sys,glob
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));w=int(sys.argv[3]) if len(sys.argv)>3 else 270;a=[cv2.resize(cv2.imread(x),(w,w*16//9),interpolation=3) for x in f];n=int(sys.argv[4]) if len(sys.argv)>4 else 7
while len(a)%n:a.append(a[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(a[i:i+n]) for i in range(0,len(a),n)]))
