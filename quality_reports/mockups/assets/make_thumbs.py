"""Draw the four tema-card thumbnails (Fortaleza 2019 hexes, aopdata) as small transparent PNGs.
Input: quality_reports/mockups/assets/fortaleza.js. Output: static/img/maps/thumb_*.png. Decorative only."""
import json, re, sys
from pathlib import Path
from PIL import Image, ImageDraw
root = Path(sys.argv[1])
D = json.loads(re.sub(r'^window\.FORTALEZA=|;\s*$', '', (root / 'quality_reports/mockups/assets/fortaleza.js').read_text()))
RAMP = ['#F1EDE4', '#DCE3E6', '#BFCBD1', '#8FA5B1', '#4D6D7E', '#003049']
W = 280; s = W / D['w']; H = int(D['h'] * s) + 1; SS = 3
for name, var in [('access', 'jobs'), ('landuse', 'school'), ('population', 'income'), ('grid', None)]:
    im = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    cls = D['cls'][var] if var else None; mx = max(cls) if cls else 0
    for i, p in enumerate(D['p']):
        pts = [(float(x) * s * SS, float(y) * s * SS) for x, y in (q.split(',') for q in p.split())]
        if cls: dr.polygon(pts, fill=RAMP[round(cls[i] * 5 / mx) if mx else 0])
        else: dr.polygon(pts, fill='#DCE3E6', outline='#8FA5B1')
    im = im.resize((W, H), Image.LANCZOS).quantize(colors=24, method=Image.Quantize.FASTOCTREE)
    out = root / f'static/img/maps/thumb_{name}.png'; im.save(out, optimize=True); print(out.name, im.size, out.stat().st_size)
