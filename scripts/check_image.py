"""Inspect actual output dimensions and alpha; does not certify visual fidelity."""
import argparse
import json
from PIL import Image

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('image')
p.add_argument('--size', nargs=2, type=int)
p.add_argument('--transparent', action='store_true')
a = p.parse_args()
with Image.open(a.image) as im:
    im.load()
    alpha = im.convert('RGBA').getchannel('A')
    lo, hi = alpha.getextrema()
    checks = {
        'dimensions': a.size is None or list(im.size) == a.size,
        'transparent': not a.transparent or (lo < 255 and hi > 0),
    }
    print(json.dumps({'path': a.image, 'format': im.format, 'size': im.size,
                      'mode': im.mode, 'alpha_range': [lo, hi], 'checks': checks,
                      'visual_review': 'required'}, ensure_ascii=False))
raise SystemExit(0 if all(checks.values()) else 1)
