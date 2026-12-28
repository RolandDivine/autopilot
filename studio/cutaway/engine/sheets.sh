cd /home/claude/cut; o=$1; shift; for s in "$@"; do node cut.js $s sheet 2>&1 | grep Error; node cut.js $s cover 2>&1 | grep Error; done
python3 - "$o" "$@" <<'P'
import cv2,numpy as np,os,sys
r=[]
for s in sys.argv[2:]:
    a=cv2.imread(f'st/{s}.jpg') if os.path.exists(f'st/{s}.jpg') else np.zeros((480,2160,3),np.uint8);b=cv2.imread(f'out/{s}.jpg');b=cv2.resize(b,(270,480),interpolation=3) if b is not None else np.zeros((480,270,3),np.uint8);r.append(np.hstack([a,b]))
cv2.imwrite(f'st/{sys.argv[1]}.jpg',np.vstack(r))
P
