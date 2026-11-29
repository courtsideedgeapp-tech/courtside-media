"""Free, original animated b-roll background (no stock or NBA footage).
bg_frame(t, base) -> RGBA frame: the static court background plus drifting arena
light beams, a bouncing ball with trail and shadow, speed streaks and embers.
Kept dim so text on top stays readable. Set env NO_BROLL=1 to disable."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920
OR = (255, 106, 31); GOLD = (245, 197, 66); INK = (244, 241, 234)
ON = os.environ.get("NO_BROLL") != "1"

def _beam():
    s = Image.new("RGBA", (620, 1500), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    d.polygon([(310 - 14, 0), (310 + 14, 0), (570, 1300), (50, 1300)], fill=(255, 190, 120, 70))
    s = s.filter(ImageFilter.GaussianBlur(26))
    fade = Image.linear_gradient("L").resize((620, 1500)).transpose(Image.FLIP_TOP_BOTTOM)
    a = s.getchannel("A"); from PIL import ImageChops
    s.putalpha(ImageChops.multiply(a, fade)); return s
def _ball(r=70):
    s = Image.new("RGBA", (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(s); c = r + 4
    d.ellipse([c - r, c - r, c + r, c + r], fill=(214, 92, 26, 255), outline=(30, 14, 8, 255), width=4)
    d.arc([c - r, c - r, c + r, c + r], 90, 270, fill=(30, 14, 8, 255), width=4)
    d.line([(c, c - r), (c, c + r)], fill=(30, 14, 8, 255), width=4)
    d.line([(c - r, c), (c + r, c)], fill=(30, 14, 8, 255), width=4)
    d.arc([c - r * 2, c - r, c, c + r], 300, 60, fill=(30, 14, 8, 255), width=4)
    d.arc([c, c - r, c + r * 2, c + r], 120, 240, fill=(30, 14, 8, 255), width=4)
    return s
BEAM = _beam(); BALL = _ball()
rnd = random.Random(7)
STREAKS = [(rnd.uniform(0, H), rnd.uniform(500, 1400), rnd.uniform(120, 360), rnd.uniform(0, 3)) for _ in range(14)]
EMBERS = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(40, 120), rnd.uniform(2, 5), rnd.uniform(0, 6.28)) for _ in range(34)]

def bg_frame(t, base):
    img = base.copy()
    if not ON: return img
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # sweeping arena light beams from the top
    for k, (x0, ph) in enumerate(((220, 0.0), (860, 2.1))):
        x = x0 + 170 * math.sin(t * 0.9 + ph)
        b = BEAM.copy(); b.putalpha(b.getchannel("A").point(lambda v: int(v * (0.55 + 0.25 * math.sin(t * 1.7 + ph)))))
        ov.alpha_composite(b, (int(x - 310), 0))
    d = ImageDraw.Draw(ov)
    # speed streaks (fast break)
    for y, x_, ln, off in STREAKS:
        x = (W + ln) - ((t * 900 + x_ * 2 + off * 300) % (W + 2 * ln))
        d.line([(x, y), (x + ln, y)], fill=INK + (26,), width=3)
    # embers rising
    for x, y, sp, r, ph in EMBERS:
        yy = (y - t * sp) % H; xx = x + 18 * math.sin(t * 1.3 + ph)
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=GOLD + (int(70 + 40 * math.sin(t * 3 + ph)),))
    # bouncing ball with shadow and trail, drifting across the lower court
    per = 1.05; ph = (t % per) / per; h = 4 * ph * (1 - ph)
    bx = 540 + 330 * math.sin(t * 0.8); by = 1640 - 380 * h
    sh = 60 + 40 * (1 - h)
    d.ellipse([bx - sh * 1.4, 1700 - sh * 0.22, bx + sh * 1.4, 1700 + sh * 0.22], fill=(0, 0, 0, int(120 - 60 * h)))
    for i in range(1, 5):
        tt = t - i * 0.035; p2 = (tt % per) / per; h2 = 4 * p2 * (1 - p2)
        x2 = 540 + 330 * math.sin(tt * 0.8); y2 = 1640 - 380 * h2
        g = BALL.copy(); g.putalpha(g.getchannel("A").point(lambda v, i=i: int(v * (0.14 - i * 0.025))))
        ov.alpha_composite(g, (int(x2 - BALL.width / 2), int(y2 - BALL.height / 2)))
    rot = BALL.rotate(-t * 300, resample=Image.BICUBIC)
    rot.putalpha(rot.getchannel("A").point(lambda v: int(v * 0.5)))
    ov.alpha_composite(rot, (int(bx - rot.width / 2), int(by - rot.height / 2)))
    img.alpha_composite(ov)
    return img
