# Week 3 image fetcher (free sources only): Pixabay (Pixabay licence, commercial OK, no attribution) and
# Art Institute of Chicago (CC0 public domain). Saves candidates + a contact sheet so a human/Claude picks the good ones.
# usage: python fetch.py px <name> "<query>" [n] [orientation]   |   python fetch.py aic <name> "<query>" [n]
import sys, os, json, urllib.request, urllib.parse
from PIL import Image, ImageDraw
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'real', 'w3')
CAND = os.path.join(ROOT, '_cand'); os.makedirs(CAND, exist_ok=True)
UA = {'User-Agent': 'sussa-content-bot/1.0', 'AIC-User-Agent': 'sussa-content-bot/1.0'}
def get(u, raw=False):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
    return r if raw else json.loads(r)
def sheet(name, files):
    th = [Image.open(f).convert('RGB') for f in files]
    W = 260; cols = 6; rows = (len(th) + cols - 1) // cols
    S = Image.new('RGB', (cols * W, rows * (W + 30)), '#222'); d = ImageDraw.Draw(S)
    for i, im in enumerate(th):
        im.thumbnail((W - 6, W - 6)); x, y = (i % cols) * W, (i // cols) * (W + 30)
        S.paste(im, (x + 3, y + 3)); d.text((x + 6, y + W + 4), str(i), fill='#ff0')
    S.save(os.path.join(CAND, f'_{name}_sheet.jpg'), quality=85)
mode, name, q = sys.argv[1], sys.argv[2], sys.argv[3]
n = int(sys.argv[4]) if len(sys.argv) > 4 else 12
meta, files = {}, []
if mode == 'px':
    key = open('D:/SussaApp/Signing/pixabay_key.txt').read().strip()
    orient = sys.argv[5] if len(sys.argv) > 5 else 'all'
    res = get('https://pixabay.com/api/?' + urllib.parse.urlencode({'key': key, 'q': q, 'image_type': 'photo', 'orientation': orient, 'per_page': max(n, 3), 'safesearch': 'true', 'order': 'popular'}))
    for i, h in enumerate(res.get('hits', [])[:n]):
        f = os.path.join(CAND, f'{name}_{i}.jpg'); open(f, 'wb').write(get(h['largeImageURL'], True)); files.append(f)
        meta[f'{name}_{i}'] = {'src': 'pixabay', 'id': h['id'], 'page': h['pageURL'], 'user': h['user'], 'w': h['imageWidth'], 'h': h['imageHeight']}
else:
    res = get('https://api.artic.edu/api/v1/artworks/search?' + urllib.parse.urlencode({'q': q, 'limit': n * 2, 'fields': 'id,title,artist_title,date_display,image_id,is_public_domain', 'query[term][is_public_domain]': 'true'}))
    for a in res['data']:
        if len(files) >= n: break
        if not a.get('image_id') or not a.get('is_public_domain'): continue
        f = os.path.join(CAND, f'{name}_{len(files)}.jpg')
        try: open(f, 'wb').write(get(f"https://www.artic.edu/iiif/2/{a['image_id']}/full/1686,/0/default.jpg", True))
        except Exception:
            try: open(f, 'wb').write(get(f"https://www.artic.edu/iiif/2/{a['image_id']}/full/843,/0/default.jpg", True))
            except Exception: continue
        meta[f'{name}_{len(files)}'] = {'src': 'aic', 'id': a['id'], 'title': a['title'], 'artist': a.get('artist_title'), 'date': a.get('date_display')}
        files.append(f)
mf = os.path.join(CAND, f'_meta_{name}.json'); M = json.load(open(mf)) if os.path.exists(mf) else {}
M.update(meta); json.dump(M, open(mf, 'w'), indent=1)
if files: sheet(name, files)
print(name, len(files))
