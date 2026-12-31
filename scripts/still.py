"""full-size frames to look at closely: python3 still.py t1 t2 ...  -> prev/f_<t>.jpg"""
import sys; from film import *; import cv2
boot(1920,1080,2); os.makedirs('prev',exist_ok=True)
for a in sys.argv[1:]: cv2.imwrite(f'prev/f_{a}.jpg',frame(float(a),int(float(a)*30))[...,::-1],[1,93])
