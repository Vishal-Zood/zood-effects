"""Light-wall mode for fx.py (--light, or "light": true in a plan).

Several effects draw white text, yellow accents or see-through glass that disappear on a white or
pale background. This swaps those for dark, readable versions while that one effect is drawn."""
from PIL import Image

INK, CORAL = (24, 24, 28), (201, 92, 60)
DARK_TEXT = {'cover-star', 'headline-box', 'phone-fan', 'select-resize', 'huge-strike'}
NO_YELLOW = {'cover-star', 'tier-list', 'scribble', 'pause-point'}
GLASS = {'glass-widgets': dict(amt=0.62, tint=(72, 64, 58), alpha=236), 'checklist': dict(amt=0.80, tint=(14, 13, 16), alpha=246),
         'liquid-glass-graph': dict(amt=0.72, tint=(30, 28, 32), alpha=240), 'over-the-shoulder-zoom': dict(amt=0.72, tint=(30, 28, 32), alpha=240)}


def install(g):
    """g = the globals of fx.py."""
    text_img, comp, glass, yellow = g['text_img'], g['comp'], g['glass'], g['YELLOW']

    def dark_text(s, size, kind='bold', fill=(255, 255, 255), *a, **k):
        if min(tuple(fill)[:3]) > 195: fill, k['shadow'] = INK, 0
        return text_img(s, size, kind, fill, *a, **k)

    def wrap(name, fn):
        def run(c, e):
            if name in DARK_TEXT: g['text_img'] = dark_text
            if name in NO_YELLOW: g['YELLOW'] = CORAL
            if name in GLASS:
                o = GLASS[name]
                g['glass'] = lambda c, w, h, r, cx, cy, amt=0.22, tint=None, blur=None, alpha=240, dark=0.0, liquid=True: \
                    glass(c, w, h, r, cx, cy, blur=blur, liquid=False, **o)
            if name == 'messages':  # each bubble draws a white halo first: turn it into a soft shadow
                n = [0]
                def soft(c, im, *a, **k):
                    n[0] += 1
                    if n[0] % 2 and isinstance(im, Image.Image):
                        z = Image.new('RGBA', im.size, (70, 58, 52, 0)); z.putalpha(im.getchannel('A').point(lambda v: int(v * 0.26))); im = z
                    return comp(c, im, *a, **k)
                g['comp'] = soft
            try: return fn(c, e)
            finally: g['text_img'], g['comp'], g['glass'], g['YELLOW'] = text_img, comp, glass, yellow
        return run

    for name in DARK_TEXT | NO_YELLOW | set(GLASS) | {'messages'}:
        fn, d = g['EFFECTS'][name]; g['EFFECTS'][name] = (wrap(name, fn), d)
