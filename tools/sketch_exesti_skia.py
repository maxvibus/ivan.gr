"""Σκίτσο για «Ἔξεστι» (30.11.2026), εκδοχή κα «η σκιά χωρίς κλειδί, ο χάρτης, η Αγία Σοφία, το γραφείο».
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
    cx, w2, y0, y1 = 790, 84, 196, 420
    arc = p.arc(cx, y0 + w2, w2, w2, math.pi, 2 * math.pi, 18)
    win = [(cx - w2, y1)] + arc + [(cx + w2, y1)]
    p.out.append(f'<defs><clipPath id="sk-exesti-win"><path d="{straight(win)}"/></clipPath></defs><g clip-path="url(#sk-exesti-win)">')
    fill(p, [(cx - w2, y0), (cx + w2, y0), (cx + w2, y1), (cx - w2, y1)])
    # ο ναός σε νότια όψη, με τις αναλογίες του κτηρίου (σε μέτρα): πλάτος κυρίως σώματος ~100, τρούλος
    # διαμέτρου ~31 με κορυφή στα ~56, βάση του τρούλου με σαράντα παράθυρα στα ~41, ημιθόλια ανατολικά και
    # δυτικά ως τα ~41, κόγχες ως τα ~27, οι μεγάλες αντηρίδες στις γωνίες του κεντρικού τετραγώνου
    hb, sc = y1 - 4, 1.62
    def hs(x, y):
        return cx + x * sc, hb - y * sc
    def shape(pts, w=1.1, op=.8, f=.16):
        p.out.append(f'<path d="{straight([hs(*c) for c in pts])}" fill="currentColor" fill-opacity="{f}" stroke="currentColor" stroke-width="{w}" stroke-opacity="{op}" stroke-linejoin="round"/>')
    q = lambda cx_, cy_, rx, ry, a0, a1, n=8: [(cx_ + rx * math.cos(a0 + (a1 - a0) * k / n), cy_ + ry * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
    # κόγχες και ημιθόλια, πίσω από τον κεντρικό όγκο
    for sx in (-1, 1):
        shape([(sx * 31, 22)] + [(x, y) for x, y in q(sx * 31, 22, 9, 6, 0 if sx > 0 else math.pi, math.pi / 2 if sx > 0 else math.pi / 2)] + [(sx * 31, 28)][:0], f=.12)
        shape([(sx * 15, 26)] + q(sx * 15, 26, 18, 15, 0 if sx > 0 else math.pi, math.pi / 2, 10) + [(sx * 15, 26)], f=.12)
    # το κυρίως σώμα με τα κλίτη και τα υπερώα
    shape([(-50, 0), (-50, 22), (50, 22), (50, 0)])
    for k in range(-44, 45, 8):                                                     # παράθυρα του ισογείου και των υπερώων
        p.out.append(f'<path d="M{hs(k, 4)[0]:.1f} {hs(k, 4)[1]:.1f} L{hs(k, 10)[0]:.1f} {hs(k, 10)[1]:.1f} M{hs(k, 13)[0]:.1f} {hs(k, 13)[1]:.1f} L{hs(k, 18)[0]:.1f} {hs(k, 18)[1]:.1f}" stroke="currentColor" stroke-width=".7" stroke-opacity=".55"/>')
    # οι μεγάλες αντηρίδες και ανάμεσά τους το τύμπανο του μεγάλου τόξου, με τα παράθυρά του
    for sx in (-1, 1):
        shape([(sx * 15, 22), (sx * 15, 40), (sx * 23, 38), (sx * 23, 22)])
    shape([(-15, 22), (-15, 34)] + q(0, 34, 15, 7, math.pi, 0, 10)[1:-1] + [(15, 34), (15, 22)], f=.1)
    for k in range(-10, 11, 4):
        edge(p, [hs(k, 26), hs(k, 32)], w=.7, op=.55, close=False)
    # η βάση του τρούλου με τα σαράντα παράθυρα, και ο τρούλος
    shape([(-16, 40), (-16, 44), (16, 44), (16, 40)])
    for k in range(-14, 15, 2):
        edge(p, [hs(k, 40.6), hs(k, 43.4)], w=.5, op=.6, close=False)
    shape([(-16, 44)] + q(0, 44, 16, 11.5, math.pi, 0, 14)[1:-1] + [(16, 44)])
    # ο σταυρός της βυζαντινής εποχής
    edge(p, [hs(0, 55.5), hs(0, 61)], w=1.1, op=.8, close=False)
    edge(p, [hs(-2, 59), hs(2, 59)], w=1.1, op=.8, close=False)
    for x in range(int(cx - w2) + 28, int(cx + w2), 28):                            # κάνναβος: τα τζάμια
        edge(p, [(x, y0), (x, y1)], w=.6, op=.28, close=False)
    for y in range(y1 - 28, y0, -28):
        edge(p, [(cx - w2, y), (cx + w2, y)], w=.6, op=.28, close=False)
    p.out.append('</g>')
    edge(p, win, w=2, op=.75)
    edge(p, [(cx - w2 - 10, y1 + 2), (cx + w2 + 10, y1 + 2), (cx + w2 + 10, y1 + 10), (cx - w2 - 10, y1 + 10)], w=1.6, op=.7)   # περβάζι


def desk(p):
    """Γραφείο με ανοιχτό χειρόγραφο και βούλα από βουλοκέρι, μελανοδοχείο με φτερό, και μια άδεια καρέκλα."""
    tx0, tx1, ty = 880, 1110, 508
    # η καρέκλα, τραβηγμένη λίγο πίσω, άδεια (πίσω από το γραφείο, προς τα αριστερά)
    c0, cs = 806, 548
    p.line([(c0, FL - 2), (c0 + 2, cs)], w=2.2, a=.2)
    p.line([(c0 + 46, FL - 2), (c0 + 44, cs)], w=2.2, a=.2)
    p.line([(c0 - 4, cs), (c0 + 52, cs)], w=2.6, a=.2)                                   # κάθισμα
    p.line([(c0, cs), (c0 - 6, cs - 70)], w=2.4, a=.2)                                   # πλάτη
    p.line([(c0 - 6, cs - 70), (c0 + 12, cs - 72)], w=2.2, a=.1)
    for k in (1, 2):
        p.line([(c0 - 1 - k * 2, cs - 22 * k), (c0 + 10 - k * 1, cs - 22 * k - 1)], w=1.4, op=.8, a=.1)
    # το γραφείο
    fill(p, [(tx0, ty), (tx1, ty), (tx1, FL), (tx0, FL)])
    p.line([(tx0 - 8, ty), (tx1 + 8, ty)], w=2.6, a=.3)
    p.line([(tx0 - 8, ty + 8), (tx1 + 8, ty + 8)], w=1.6, op=.8, a=.3)
    for lx in (tx0, tx1):
        p.line([(lx, ty + 8), (lx, FL - 2)], w=2.4, a=.3)
    mid = (tx0 + tx1) / 2
    for (a0, a1) in ((tx0 + 10, mid - 6), (mid + 6, tx1 - 10)):                       # συρτάρια
        edge(p, [(a0, ty + 16), (a1, ty + 16), (a1, ty + 44), (a0, ty + 44)], w=1.4, op=.8)
        p.dot((a0 + a1) / 2, ty + 30, r=2.6, op=.85)
    # το χειρόγραφο, ανοιχτό, με γραμμές γραφής
    m0 = tx0 + 70
    pages = [(m0, ty - 2), (m0 + 4, ty - 16), (m0 + 44, ty - 12), (m0 + 84, ty - 17), (m0 + 88, ty - 2)]
    p.out.append(f'<path d="{p.smooth(pages)} Z" style="fill:{BG}" stroke="currentColor" stroke-width="1.8"/>')
    p.line([(m0 + 44, ty - 12), (m0 + 44, ty - 2)], w=1.2, op=.8, a=.1)
    for k in range(4):
        p.line([(m0 + 8, ty - 12.5 + k * 2.6), (m0 + 38, ty - 11.5 + k * 2.6)], w=.8, op=.7, a=.2)
        p.line([(m0 + 50, ty - 11.5 + k * 2.6), (m0 + 80, ty - 13.5 + k * 2.6)], w=.8, op=.7, a=.2)
    # η βούλα από βουλοκέρι, κρεμασμένη από κορδέλα στην άκρη του γραφείου
    p.line([(m0 + 82, ty - 3), (m0 + 88, ty + 14), (m0 + 84, ty + 30)], w=2.2, col=OCHRE, a=.1)
    p.dot(m0 + 85, ty + 38, r=9, col=OCHRE)
    p.ring(m0 + 85, ty + 38, 4.5, w=1, n=12)
    # μελανοδοχείο, και μέσα του το φτερό της υπογραφής, μεγάλο και φανερό
    ix = tx0 + 26
    p.line([(ix - 9, ty - 1), (ix - 7, ty - 14), (ix + 7, ty - 14), (ix + 9, ty - 1)], w=2, closed=True, a=.1)
    p.line([(ix - 4, ty - 14), (ix - 4, ty - 17), (ix + 4, ty - 17), (ix + 4, ty - 14)], w=1.6, a=.05)
    quill = [(ix, ty - 15), (ix + 10, ty - 40), (ix + 24, ty - 66), (ix + 40, ty - 86)]
    vane = ([(ix + 9, ty - 38), (ix + 22, ty - 58), (ix + 38, ty - 80), (ix + 44, ty - 92), (ix + 40, ty - 86)]
            + [(ix + 30, ty - 80), (ix + 18, ty - 62), (ix + 10, ty - 42)])
    p.out.append(f'<path d="{p.smooth(vane, True)}" style="fill:{BG}" stroke="currentColor" stroke-width="1.6"/>')
    p.line(quill, w=1.8, a=.1)
    for k in range(5):                                                               # οι ίνες του φτερού
        t = .25 + k * .14
        x0 = ix + 10 + 30 * t; y0 = ty - 40 - 46 * t
        p.line([(x0, y0), (x0 + 9, y0 + 2)], w=.9, op=.7, a=.05)
        p.line([(x0, y0), (x0 - 6, y0 - 4)], w=.9, op=.7, a=.05)
    # ραβδί βουλοκεριού
    p.line([(tx1 - 52, ty - 3), (tx1 - 18, ty - 9)], w=5, col=OCHRE, a=.1)


def lamp(p):
    """Λυχνάρι από πηλό στο πάτωμα: σώμα, λαβή, στόμιο, φλόγα."""
    lx, ly = 118, 706                          # μπροστά μας, στο κάτω χείλος της εικόνας, μισό έξω από αυτήν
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
    man(p)
    key(p)
    return p.svg(ALT)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sk/skia.svg'
    open(out, 'w', encoding='utf-8').write(svg())
    print(out)
