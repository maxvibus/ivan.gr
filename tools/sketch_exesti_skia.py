"""Σκίτσο για «Ἔξεστι» (30.11.2026), εκδοχή κε «η σκιά χωρίς κλειδί, ο χάρτης, η Αγία Σοφία, το γραφείο».
Ένας άνθρωπος, ικανοποιημένος, με τα μάτια κλειστά, κρατά απλωμένο στο πλάι ένα κλειδί σαν τρόπαιο. Ένα λυχνάρι
στο πάτωμα ρίχνει τη σκιά του μεγάλη στον τοίχο, και η σκιά, στο χρώμα του φωτός, απλώνει το ίδιο χέρι άδειο: το κλειδί δεν είναι
δικό της. Στον ίδιο τοίχο ένα παράθυρο προς την Αγία Σοφία, και μπροστά
ένα γραφείο με χειρόγραφο, βούλα από βουλοκέρι, μελανοδοχείο με φτερό, και μια άδεια καρέκλα.
Ώχρα μόνο το κλειδί, η φλόγα, η βούλα και το βουλοκέρι. Καμία λέξη."""
import os, sys, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pen import Pen, OCHRE

ALT = ('Ένας άνθρωπος στέκεται με τα μάτια κλειστά, ικανοποιημένος, και κρατά απλωμένο στο πλάι ένα κλειδί. '
       'Ένα λυχνάρι στο πάτωμα ρίχνει τη σκιά του μεγάλη στον τοίχο, που είναι ένας παγκόσμιος χάρτης· η σκιά απλώνει το ίδιο χέρι, αλλά χωρίς κλειδί. Στον τοίχο ένα παράθυρο προς την Αγία Σοφία, '
       'και μπροστά ένα γραφείο με ανοιχτό χειρόγραφο, βούλα από βουλοκέρι και φτερό για την υπογραφή, με μια άδεια καρέκλα.')

BG = 'var(--bg,#FBF8F2)'
FL = 612                                   # πάτωμα
PX, LY, K = -900, 596, 1.15                # προβολή της σκιάς: κέντρο και μεγέθυνση
X = 300                                    # άξονας της μορφής
MAN_DY = 50                                # ο άνθρωπος κατεβαίνει έξω από το κάδρο του χάρτη
HX, HY = X + 4, 372                        # κεφάλι
FX, FY = X + 116, 416                      # γροθιά (κέντρο)
KX = FX                                    # άξονας του κλειδιού
# η πόρτα στον τοίχο
DL, DR, DT = 404, 646, 190                 # φύλλο: αριστερή, δεξιά ακμή, κορυφή
JR = 830                                   # δεξί πλαίσιο: το άνοιγμα είναι από DR ως JR


def proj(x, y):
    return PX + K * (x - PX), LY + K * (y - LY)


def straight(pts, close=True):
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + (' Z' if close else '')


def loop(pts):
    """Κλειστή ομαλή καμπύλη χωρίς ουρά: ξεκινά από το μέσο της τελευταίας πλευράς."""
    n = len(pts)
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    x, y = mid(pts[-1], pts[0]); d = f'M{x:.1f} {y:.1f}'
    for i in range(n):
        q = pts[i]; mx, my = mid(q, pts[(i + 1) % n])
        d += f' Q{q[0]:.1f} {q[1]:.1f} {mx:.1f} {my:.1f}'
    return d + ' Z'


def edge(p, pts, w=1.4, op=1, close=True):
    p.out.append(f'<path d="{straight(p.wob(pts, .5), close)}" fill="none" stroke="currentColor" stroke-width="{w}" opacity="{op}" stroke-linejoin="round"/>')


def fill(p, pts, col=BG, op=1):
    p.out.append(f'<path d="{straight(pts)}" stroke="none" style="fill:{col}" opacity="{op}"/>')


# --- τα σχήματα της μορφής, κοινά για τη μορφή και τη σκιά της -------------------
COAT = [(X - 30, 506), (X - 30, 470), (X - 32, 412), (X - 14, 396), (X + 14, 396), (X + 32, 412), (X + 32, 470), (X + 30, 506)]
ARM_HIP = [(X - 28, 414), (X - 52, 456), (X - 34, 486)]
ARM_OUT = [(X + 28, 410), (X + 66, 410), (FX - 8, FY)]
BIT = [(KX + 3, 350), (KX + 17, 350), (KX + 17, 356), (KX + 12, 356), (KX + 12, 361), (KX + 17, 361),
       (KX + 17, 368), (KX + 10, 368), (KX + 10, 374), (KX + 3, 374)]


LAND110 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'land110.json'), encoding='utf-8'))
LANDS = [
    [(-168, 66), (-140, 70), (-95, 72), (-75, 62), (-60, 50), (-80, 25), (-97, 18), (-105, 22), (-125, 40), (-125, 50), (-150, 60)],
    [(-55, 60), (-42, 60), (-20, 70), (-30, 82), (-60, 80)],
    [(-80, 10), (-60, 8), (-35, -7), (-40, -22), (-58, -38), (-70, -55), (-75, -40), (-80, -5)],
    [(-10, 36), (0, 44), (-5, 48), (5, 52), (10, 58), (25, 70), (40, 66), (40, 45), (28, 40), (15, 38)],
    [(-17, 15), (-15, 28), (-5, 36), (10, 37), (32, 31), (43, 12), (51, 11), (40, -15), (32, -30), (20, -35), (12, -18), (9, 4), (-8, 5)],
    [(40, 66), (70, 73), (110, 77), (140, 72), (170, 66), (160, 60), (140, 50), (130, 40), (122, 30), (108, 20), (100, 8), (95, 18), (80, 8), (72, 20), (60, 25), (50, 30), (40, 45)],
    [(114, -22), (130, -12), (142, -11), (153, -27), (146, -39), (135, -34), (115, -34)],
]


def silhouette(p):
    """Η σκιά: τα ίδια σχήματα, γεμάτα, με τον μετασχηματισμό της προβολής — χωρίς το κλειδί: η σκιά δεν το κρατά."""
    p.out.append(f'<defs><clipPath id="sk-exesti-wall"><rect x="0" y="0" width="1200" height="{FL}"/></clipPath></defs><g clip-path="url(#sk-exesti-wall)">')
    p.out.append(f'<g opacity=".38" fill="{OCHRE}" stroke="{OCHRE}" stroke-linecap="round" stroke-linejoin="round" '
                 f'transform="translate({PX} {LY}) scale({K}) translate({-PX} {-LY})">')
    for s in (-1, 1):
        p.out.append(f'<path d="M{X + s * 14} 500 L{X + s * 16} {FL}" stroke-width="20" fill="none"/>')
    p.out.append(f'<path d="{straight(COAT)}" stroke="none"/>')
    p.out.append(f'<path d="{straight([(X - 8, 400), (X + 14, 400), (X + 12, 386), (X - 6, 386)])}" stroke="none"/>')
    p.out.append(f'<ellipse cx="{HX}" cy="{HY}" rx="21" ry="24" transform="rotate(-10 {X + 3} 394)" stroke="none"/>')
    p.out.append(f'<path d="{straight(ARM_HIP, False)}" stroke-width="13" fill="none"/>')
    p.out.append(f'<path d="{straight(ARM_OUT, False)}" stroke-width="13" fill="none"/>')
    p.out.append(f'<rect x="{FX - 9}" y="{FY - 9}" width="18" height="18" rx="5" stroke="none"/>')
    p.out.append('</g></g>')


HALF = ([(-29, 0), (-29, -24), (-25, -24), (-25, -14)]
        + [(-19 + 6 * math.cos(t), -14 - 6 * math.sin(t)) for t in [math.pi - k * math.pi / 2 / 4 for k in range(5)]]   # κόγχη
        + [(-9 + 10 * math.cos(t), -20 - 9 * math.sin(t)) for t in [math.pi - k * math.pi / 2 / 5 for k in range(1, 6)]]  # ημιθόλιο
        + [(-12, -31)]
        + [(12 * math.cos(t), -31 - 10 * math.sin(t)) for t in [math.pi - k * math.pi / 2 / 6 for k in range(7)]])       # μισός τρούλος
SOFIA = HALF + [(-x, y) for x, y in reversed(HALF)]


def window(p):
    """Τοξωτό παράθυρο στον τοίχο, με τζάμια σε κάνναβο· έξω η Αγία Σοφία."""
    cx, w2, y0, y1 = 790, 108, 176, 420
    arc = p.arc(cx, y0 + w2, w2, w2, math.pi, 2 * math.pi, 18)
    win = [(cx - w2, y1)] + arc + [(cx + w2, y1)]
    p.out.append(f'<defs><clipPath id="sk-exesti-win"><path d="{straight(win)}"/></clipPath></defs><g clip-path="url(#sk-exesti-win)">')
    fill(p, [(cx - w2, y0), (cx + w2, y0), (cx + w2, y1), (cx - w2, y1)])
    # ο ναός σε νότια όψη (βυζαντινή μορφή), σε μέτρα: δυτικά ο νάρθηκας, ανατολικά η αψίδα του ιερού,
    # το κυρίως σώμα με δύο σειρές τοξωτά παράθυρα (ισόγειο και υπερώα), οι δύο μεγάλες νότιες αντηρίδες,
    # ανάμεσά τους το τύμπανο του μεγάλου τόξου με δύο σειρές παράθυρα, πίσω τα ημιθόλια και οι κόγχες,
    # η βάση του τρούλου με τα σαράντα παράθυρα και τις μικρές αντηρίδες της, ο χαμηλός τρούλος, ο σταυρός
    hb, sc = y1 - 4, 1.95
    def hs(x, y):
        return cx + x * sc, hb - y * sc
    def shape(pts, w=1, op=.8, f=.16):
        p.out.append(f'<path d="{straight([hs(*c) for c in pts])}" fill="currentColor" fill-opacity="{f}" stroke="currentColor" stroke-width="{w}" stroke-opacity="{op}" stroke-linejoin="round"/>')
    def arc(x0, y0, rx, ry, a0, a1, n=10):
        return [(x0 + rx * math.cos(a0 + (a1 - a0) * k / n), y0 + ry * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
    def awin(x, yb, w, h, op=.75):                      # τοξωτό παράθυρο: κάτω μέση (x, yb), πλάτος, ύψος
        pts = [(x - w / 2, yb), (x - w / 2, yb + h - w / 2)] + arc(x, yb + h - w / 2, w / 2, w / 2, math.pi, 0, 6)[1:] + [(x + w / 2, yb)]
        p.out.append(f'<path d="{straight([hs(*c) for c in pts])}" fill="{BG}" stroke="currentColor" stroke-width=".6" stroke-opacity="{op}"/>')
    # ημιθόλια και κόγχες, πίσω από όλα
    for sx in (-1, 1):
        shape([(sx * 14, 30)] + [(sx * x, y) for x, y in arc(14, 30, 20, 11, math.pi / 2, 0, 10)] + [(sx * 34, 30)], f=.1)
        shape([(sx * 30, 24)] + [(sx * x, y) for x, y in arc(30, 24, 11, 6, math.pi / 2, 0, 8)] + [(sx * 41, 24)], f=.1)
    # νάρθηκας και αψίδα του ιερού
    shape([(-52, 0), (-52, 17), (-46, 20), (-38, 20), (-38, 0)])
    for x in (-49, -44, -40.5):
        awin(x, 4, 2.2, 7)
    shape([(38, 0), (38, 22), (44, 22)] + arc(44, 0, 6, 22, math.pi / 2, 0, 8)[1:] + [(50, 0)][:0])
    for x in (41, 45):
        awin(x, 6, 2, 8)
    # το κυρίως σώμα: ισόγειο και υπερώα
    shape([(-38, 0), (-38, 24), (38, 24), (38, 0)])
    edge(p, [hs(-38, 13), hs(38, 13)], w=.6, op=.5, close=False)
    for x in [k * 4.6 for k in range(-7, 8) if not 13.5 <= abs(k * 4.6) <= 27.5]:
        awin(x, 2.5, 2.4, 8.5)
        awin(x, 15, 2.2, 7)
    # οι δύο μεγάλες νότιες αντηρίδες, με κλιμακωτές στέψεις
    for sx in (-1, 1):
        x0, x1 = sx * 15, sx * 26
        shape([(x0, 0), (x0, 39), (x0 + sx * 3, 41), (x1 - sx * 3, 41), (x1, 38), (x1, 0)])
        for y in (28, 34):
            awin((x0 + x1) / 2, y, 2.4, 4.5)
    # το τύμπανο του μεγάλου τόξου, με δύο σειρές παράθυρα
    shape([(-15, 24), (-15, 31)] + arc(0, 31, 15, 10, math.pi, 0, 14)[1:-1] + [(15, 31), (15, 24)], f=.1)
    for x in (-11, -6.6, -2.2, 2.2, 6.6, 11):
        awin(x, 25, 2.6, 5)
    for x in (-8, -4, 0, 4, 8):
        awin(x, 32, 2.4, 5.2 - abs(x) * .15)
    # η βάση του τρούλου, με τα παράθυρα και τις μικρές αντηρίδες ανάμεσά τους
    shape([(-16.5, 41), (-16.5, 45), (16.5, 45), (16.5, 41)])
    for k in range(-15, 16, 2):
        awin(k + 1, 41.4, 1.1, 3, op=.6)
    for k in range(-16, 17, 2):
        edge(p, [hs(k, 41), hs(k, 45.6)], w=.7, op=.75, close=False)
    # ο τρούλος και ο σταυρός
    shape([(-16.5, 45)] + arc(0, 45, 16.5, 11, math.pi, 0, 16)[1:-1] + [(16.5, 45)])
    edge(p, [hs(0, 56), hs(0, 62)], w=1.1, op=.85, close=False)
    edge(p, [hs(-2.2, 59.8), hs(2.2, 59.8)], w=1.1, op=.85, close=False)
    for x in range(int(cx - w2) + 28, int(cx + w2), 28):                            # κάνναβος: τα τζάμια
        edge(p, [(x, y0), (x, y1)], w=.6, op=.28, close=False)
    for y in range(y1 - 28, y0, -28):
        edge(p, [(cx - w2, y), (cx + w2, y)], w=.6, op=.28, close=False)
    p.out.append('</g>')
    edge(p, win, w=2, op=.75)
    edge(p, [(cx - w2 - 10, y1 + 2), (cx + w2 + 10, y1 + 2), (cx + w2 + 10, y1 + 10), (cx - w2 - 10, y1 + 10)], w=1.6, op=.7)   # περβάζι


def desk(p):
    """Γραφείο σε τρία τέταρτα, με ανοιχτό χειρόγραφο και βούλα από βουλοκέρι, μελανοδοχείο με φτερό·
    μπροστά του μια άδεια καρέκλα, με την πλάτη προς εμάς. Ανάμεσα στα πόδια φαίνεται ο χάρτης."""
    F0, F1, TY, AB, FLY = 868, 1058, 512, 544, 646          # μπροστινή όψη: άκρες, πάνω ακμή, κάτω ακμή ποδιάς, πόδια
    DX, DY = 34, -22                                        # το βάθος, προς τα πάνω δεξιά
    top = [(F0, TY), (F1, TY), (F1 + DX, TY + DY), (F0 + DX, TY + DY)]
    front = [(F0, TY), (F1, TY), (F1, AB), (F0, AB)]
    side = [(F1, TY), (F1 + DX, TY + DY), (F1 + DX, AB + DY), (F1, AB)]
    # τα πίσω πόδια πρώτα, ώστε να κρύβονται πίσω από την ποδιά
    for x0 in (F0 + DX + 4, F1 + DX - 4):
        p.line([(x0, AB + DY), (x0, FLY + DY)], w=2, op=.75, a=.2)
    for poly in (top, front, side):
        fill(p, poly)
    edge(p, top, w=2, op=.9); edge(p, front, w=2, op=.9); edge(p, side, w=2, op=.85)
    for x0 in (F0 + 4, F1 - 4):
        p.line([(x0, AB), (x0, FLY)], w=2.4, a=.2)
    mid = (F0 + F1) / 2
    for (a0, a1) in ((F0 + 10, mid - 6), (mid + 6, F1 - 10)):                       # συρτάρια
        edge(p, [(a0, TY + 7), (a1, TY + 7), (a1, AB - 6), (a0, AB - 6)], w=1.3, op=.8)
        p.dot((a0 + a1) / 2, (TY + AB) / 2, r=2.4, op=.85)
    by = TY - 10                                             # γραμμή πάνω στην επιφάνεια, στη μέση του βάθους
    # μελανοδοχείο και φτερό της υπογραφής, μεγάλο και φανερό
    ix = F0 + 30
    p.line([(ix - 9, by), (ix - 7, by - 13), (ix + 7, by - 13), (ix + 9, by)], w=2, closed=True, a=.1)
    p.line([(ix - 4, by - 13), (ix - 4, by - 16), (ix + 4, by - 16), (ix + 4, by - 13)], w=1.6, a=.05)
    # το φτερό: στέλεχος από το μελανοδοχείο, και ο θύσανος σε σχήμα φύλλου, σε ώχρα, με τις ίνες του
    import math as _m
    ang = _m.radians(-58); ux, uy = _m.cos(ang), _m.sin(ang); nx, ny = -uy, ux
    def P(t, w=0):
        return ix + ux * t + nx * w, by - 14 + uy * t + ny * w
    vane = [P(26)] + [P(26 + k * 8, 9 * _m.sin(_m.pi * k / 10) ** .8) for k in range(1, 10)] + [P(108)] + \
           [P(26 + k * 8, -6 * _m.sin(_m.pi * k / 10) ** .8) for k in range(9, 0, -1)]
    p.out.append(f'<path d="{loop(vane)}" fill="{OCHRE}" fill-opacity=".55" stroke="{OCHRE}" stroke-width="1.6"/>')
    for k in range(3, 12):                                                            # ίνες
        t = 26 + k * 7
        p.line([P(t, 0), P(t - 5, 7 * _m.sin(_m.pi * (t - 26) / 82))], w=.8, col=OCHRE, a=.05)
        p.line([P(t, 0), P(t - 4, -5 * _m.sin(_m.pi * (t - 26) / 82))], w=.8, col=OCHRE, a=.05)
    p.line([P(0), P(40), P(104)], w=1.6, col='currentColor', a=.05)                    # στέλεχος
    # το χειρόγραφο, ανοιχτό πάνω σε ένα χαμηλό αναλόγιο, ώστε να φαίνεται πάνω από την πλάτη της καρέκλας
    m0 = F0 + 70
    edge(p, [(m0 + 12, by), (m0 + 22, by - 16), (m0 + 74, by - 16), (m0 + 84, by)], w=1.4, op=.8, close=False)   # αναλόγιο
    pages = [(m0, by - 14), (m0 + 4, by - 30), (m0 + 48, by - 26), (m0 + 92, by - 31), (m0 + 96, by - 14), (m0 + 48, by - 12)]
    p.out.append(f'<path d="{loop(pages)}" style="fill:{BG}" stroke="currentColor" stroke-width="1.8"/>')
    p.line([(m0 + 48, by - 26), (m0 + 48, by - 12)], w=1.2, op=.8, a=.1)
    for k in range(4):
        p.line([(m0 + 9, by - 26 + k * 3), (m0 + 42, by - 24.5 + k * 3)], w=.8, op=.7, a=.2)
        p.line([(m0 + 54, by - 24.5 + k * 3), (m0 + 88, by - 27 + k * 3)], w=.8, op=.7, a=.2)
    # μια διπλωμένη, σφραγισμένη επιστολή πάνω στο γραφείο, με τη βούλα από βουλοκέρι στη μέση της
    lx0, ly0 = F1 - 52, by + 2
    env = [(lx0, ly0), (lx0 + 48, ly0), (lx0 + 48 + 12, ly0 - 12), (lx0 + 12, ly0 - 12)]
    fill(p, env); edge(p, env, w=1.4, op=.9)
    edge(p, [(lx0, ly0), (lx0 + 30, ly0 - 7), (lx0 + 60, ly0 - 12)], w=.9, op=.6, close=False)
    sx_, sy_ = lx0 + 30, ly0 - 6
    wav = [(sx_ + (7 + .9 * (-1) ** k) * _m.cos(k * _m.pi / 8), sy_ + (5 + .7 * (-1) ** k) * _m.sin(k * _m.pi / 8)) for k in range(16)]
    p.out.append(f'<path d="{loop(wav)}" fill="{OCHRE}" stroke="{OCHRE}" stroke-width=".8"/>')
    p.out.append(f'<ellipse cx="{sx_:.1f}" cy="{sy_:.1f}" rx="3.6" ry="2.5" fill="none" stroke="currentColor" stroke-width=".8" opacity=".7"/>')
    # η καρέκλα μπροστά στο γραφείο, άδεια, με την πλάτη προς εμάς
    c0, c1, cs = 920, 992, 606
    cdx, cdy = 20, -14
    for (x0, y0, y1) in ((c0 + cdx + 2, cs + cdy, 652), (c1 + cdx - 2, cs + cdy, 652)):   # πίσω πόδια
        p.line([(x0, y0), (x0, y1)], w=2, op=.8, a=.1)
    seat = [(c0, cs), (c1, cs), (c1 + cdx, cs + cdy), (c0 + cdx, cs + cdy)]
    fill(p, seat)
    edge(p, seat, w=2.2, op=.9)
    for x0 in (c0 + 2, c1 - 2):
        p.line([(x0, cs), (x0, 670)], w=2.4, a=.1)
    for x0 in (c0 + 2, c1 - 2):                                                     # η πλάτη, προς εμάς
        p.line([(x0, cs), (x0 - 3, 532)], w=2.4, a=.1)
    for y0 in (532, 556):
        p.line([(c0 - 2, y0), (c1 - 4, y0)], w=2.2 if y0 == 532 else 1.6, a=.1)


def lamp(p):
    """Λυχνάρι από πηλό στο πάτωμα: σώμα, λαβή, στόμιο, φλόγα."""
    lx, ly = 118, 648                          # μπροστά μας, στο όριο της εικόνας, πιο κοντά από τον τοίχο
    glow = f'<radialGradient id="sk-exesti-glow"><stop offset="0" stop-color="{OCHRE}" stop-opacity=".45"/><stop offset="1" stop-color="{OCHRE}" stop-opacity="0"/></radialGradient>'
    p.out.append(f'<defs>{glow}</defs><circle cx="{lx + 58}" cy="{ly - 22}" r="70" fill="url(#sk-exesti-glow)"/>')
    body = p.arc(lx, ly, 38, 13, 0, 2 * math.pi, 22)
    fill(p, body)
    p.line(body, w=2.4, closed=True, a=.3)
    p.line(p.arc(lx, ly - 6, 15, 5, 0, 2 * math.pi, 12), w=1.6, op=.8, closed=True, a=.2)      # οπή στο πάνω μέρος
    p.line([(lx + 30, ly - 6), (lx + 52, ly - 10), (lx + 60, ly - 6), (lx + 52, ly + 1), (lx + 32, ly + 6)], w=2.2, a=.2)   # στόμιο
    p.line(p.arc(lx - 44, ly - 4, 10, 9, math.pi * .45, math.pi * 1.55, 8), w=2.2, a=.2)       # λαβή
    p.group('sk-flicker', (lx + 58, ly - 8))
    p.out.append(f'<path d="M{lx + 58} {ly - 8} Q{lx + 70} {ly - 22} {lx + 59} {ly - 40} Q{lx + 48} {ly - 22} {lx + 58} {ly - 8}Z" fill="{OCHRE}" stroke="{OCHRE}" stroke-width="1"/>')
    p.end()


def man(p):
    # πόδια και παπούτσια
    for s in (-1, 1):
        p.line([(X + s * 6, 500), (X + s * 12, 560), (X + s * 14, FL - 6)], w=2.6, a=.4)
        p.line([(X + s * 20, 500), (X + s * 24, 560), (X + s * 24, FL - 6)], w=2.6, a=.4)
        p.line([(X + s * 6, FL - 3), (X + s * 34, FL - 3)], w=3.2, a=.3)
    # το χέρι στη μέση, αγκώνας προς τα έξω
    p.line([(X - 30, 414), (X - 54, 456), (X - 36, 486)], w=2.6, a=.3)
    p.line([(X - 26, 428), (X - 42, 458), (X - 30, 478)], w=1.6, op=.7, a=.3)
    # σακάκι
    fill(p, COAT)
    p.line(COAT, w=2.8, closed=True, a=.4)
    p.line([(X - 6, 398), (X - 2, 430), (X + 2, 506)], w=1.4, op=.7, a=.3)
    p.line([(X - 14, 398), (X - 20, 420), (X - 4, 436)], w=1.3, op=.75, a=.2)
    p.line([(X + 14, 398), (X + 20, 420), (X + 4, 436)], w=1.3, op=.75, a=.2)
    p.line([(X + 6, 398), (X + 2, 430)], w=1.4, op=.7, a=.3)
    for y in (446, 470, 494):
        p.dot(X + 4, y, r=2.2, op=.8)
    # το χέρι απλωμένο στο πλάι: μανίκι, μανσέτα
    p.line([(X + 26, 403), (X + 66, 403), (FX - 10, FY - 8)], w=2.6, a=.3)
    p.line([(X + 30, 418), (X + 68, 417), (FX - 10, FY + 7)], w=2.6, a=.3)
    p.line([(FX - 14, FY - 9), (FX - 13, FY + 9)], w=1.6, op=.8, a=.1)
    # η γροθιά: τα δάχτυλα τυλίγουν το στέλεχος, ο αντίχειρας από πάνω
    fist = [(FX - 9, FY - 8), (FX + 7, FY - 9), (FX + 11, FY - 4), (FX + 11, FY + 6), (FX + 6, FY + 10), (FX - 9, FY + 9)]
    fill(p, fist)
    p.line(fist, w=2.2, closed=True, a=.2)
    for dy in (-3, 2, 6):
        p.line([(FX + 2, FY + dy), (FX + 10, FY + dy)], w=1.1, op=.8, a=.1)
    p.line([(FX - 8, FY - 7), (FX - 1, FY - 12), (FX + 5, FY - 9)], w=1.8, a=.1)
    # λαιμός, κεφάλι με το πηγούνι ψηλά, μάτια κλειστά, ικανοποίηση
    p.line([(X - 6, 396), (X - 4, 390)], w=2, a=.1); p.line([(X + 12, 396), (X + 12, 390)], w=2, a=.1)
    p.out.append(f'<g transform="rotate(-10 {X + 3} 394)">')
    head = p.arc(HX, HY, 21, 24, 0, 2 * math.pi, 26)
    fill(p, head)
    p.line(head, w=2.8, closed=True, a=.3)
    p.line(p.arc(HX, HY - 12, 20, 13, math.pi * 1.05, math.pi * 1.95, 9), w=2.2, op=.85, a=.2)   # μαλλιά
    for s in (-1, 1):
        p.line(p.arc(HX + s * 8, HY - 2, 5, 2.5, 0, math.pi, 6), w=1.6, a=.05)                    # κλειστά βλέφαρα
    p.line([(HX + 1, HY + 1), (HX + 3, HY + 7), (HX, HY + 8)], w=1.4, op=.8, a=.05)
    p.line(p.arc(HX + 1, HY + 11, 6, 3, .2, math.pi - .2, 6), w=1.6, a=.05)                       # χαμόγελο
    p.line([(HX + 21, HY + 2), (HX + 25, HY + 6), (HX + 21, HY + 10)], w=1.6, a=.05)              # αυτί
    p.out.append('</g>')


def key(p):
    """Παλιό κλειδί: στέλεχος προς τα πάνω, δόντι με εγκοπές, κολάρο, χαλκάς κάτω από τη γροθιά."""
    p.out.append(f'<path d="{straight([(KX - 3, FY - 10), (KX - 3, 350), (KX + 3, 350), (KX + 3, FY - 10)])}" fill="{OCHRE}" stroke="currentColor" stroke-width="1.2"/>')
    p.out.append(f'<path d="{straight([(KX - 6, 392), (KX + 6, 392), (KX + 6, 386), (KX - 6, 386)])}" fill="{OCHRE}" stroke="currentColor" stroke-width="1.2"/>')
    p.out.append(f'<path d="{straight(BIT)}" fill="{OCHRE}" stroke="currentColor" stroke-width="1.2"/>')
    p.ring(KX, FY + 18, 8, w=4.2, col=OCHRE, n=18)
    p.ring(KX, FY + 18, 10, w=1, n=18)
    p.ring(KX, FY + 18, 6, w=1, n=16)


def svg():
    p = Pen(seed=29)
    # ο τοίχος είναι ένας παγκόσμιος χάρτης, σε όλο το φόντο
    X0, X1, Y0, Y1 = 16, 1180, 100, FL
    def m(lon, lat):
        return X0 + (X1 - X0) * (lon + 180) / 360, Y0 + (Y1 - Y0) * (84 - lat) / 144
    fill(p, [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)])
    for lat in (60, 30, 0, -30):
        p.line(p.seg(*m(-180, lat), *m(180, lat), 24), w=.8, op=.16, a=.3)
    for lon in range(-150, 180, 30):
        p.line(p.seg(*m(lon, 84), *m(lon, -60), 12), w=.8, op=.16, a=.3)
    # οι ακτές από τα δεδομένα Natural Earth (1:110 εκ., κοινό κτήμα, μέσω world-atlas), σε ισορθογώνια προβολή
    p.out.append(f'<defs><clipPath id="sk-exesti-map"><rect x="{X0}" y="{Y0}" width="{X1 - X0}" height="{Y1 - Y0}"/></clipPath></defs><g clip-path="url(#sk-exesti-map)">')
    for ring in LAND110:
        un, prev = [], None
        for lon, lat in ring:                                   # ξεδιπλώνει τον αντιμεσημβρινό
            if prev is not None:
                while lon - prev > 180: lon -= 360
                while lon - prev < -180: lon += 360
            un.append((lon, lat)); prev = lon
        for off in (0, -360, 360):
            if max(x for x, _ in un) + off < -180 or min(x for x, _ in un) + off > 180: continue
            p.out.append(f'<path d="{straight([m(x + off, y) for x, y in un])}" fill="currentColor" fill-opacity=".07" stroke="currentColor" stroke-width="1" stroke-opacity=".3" stroke-linejoin="round"/>')
    p.out.append('</g>')
    for x in (X0, X1):
        p.line(p.seg(x, Y0, x, FL, 8), w=1.4, op=.35, a=.4)
    p.line(p.seg(X0, Y0, X1, Y0, 24), w=1.4, op=.35, a=.4)
    window(p)
    silhouette(p)
    desk(p)
    p.line(p.seg(30, FL, 1170, FL, 24), w=2.2, op=.85)
    lamp(p)
    # ο άνθρωπος στέκεται έξω από το κάδρο, στο ύψος του λυχναριού· η σκιά του μένει στον χάρτη
    p.out.append(f'<g transform="translate(0 {MAN_DY})">')
    man(p)
    key(p)
    p.out.append('</g>')
    return p.svg(ALT)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sk/skia.svg'
    open(out, 'w', encoding='utf-8').write(svg())
    print(out)
