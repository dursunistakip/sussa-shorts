# Copy rendered v4 posts into the Telegram queue: python growth/tiktok/v4/enqueue.py <renderRoot> <weekDir> <date>...
# -> growth/tiktok/queue/<date>_1/NN.jpg + caption.txt + label.txt (one slideshow a day since 2026-11-30)
import sys, os, glob, shutil
from PIL import Image
R, W, dates = sys.argv[1], sys.argv[2], sys.argv[3:]
Q = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'queue')
for d in dates:
    out = os.path.join(Q, d + '_1'); shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
    for p in sorted(glob.glob(f'{R}/{d}/*.png')):
        Image.open(p).convert('RGB').save(os.path.join(out, os.path.basename(p)[:-4] + '.jpg'), quality=92)
    shutil.copy(f'{R}/{d}/caption.txt', f'{out}/caption.txt'); shutil.copy(f'{W}/{d}.label', f'{out}/label.txt')
    print(d, len(glob.glob(out + '/*.jpg')), 'slides queued')
