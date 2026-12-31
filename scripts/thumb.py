"""the YouTube thumbnail, 1280x720: python3 thumb.py  -> out/thumb.jpg. Direct it in episode.py: def thumb(t): ... return v"""
from film import *; import film, cv2
boot(1920,1080,2); im=film.draw(dict(f=episode.thumb),0.,1); os.makedirs('out',exist_ok=True); im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA); im=np.clip((im.astype(np.float32)-128)*1.08+132,0,255).astype(np.uint8); cv2.imwrite('out/thumb.jpg',im[...,::-1],[1,94]); cv2.imwrite('prev/thumb_small.jpg',cv2.resize(im,(168,94),interpolation=cv2.INTER_AREA)[...,::-1])
