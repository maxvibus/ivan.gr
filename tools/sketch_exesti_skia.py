"""Σκίτσο για «Ἔξεστι» (30.11.2026), εκδοχή ι «η σκιά και η πόρτα».
Ιδέα: ένας άνθρωπος, ικανοποιημένος, με τα μάτια κλειστά, κρατά απλωμένο στο πλάι ένα κλειδί, σαν τρόπαιο.
Ένα λυχνάρι στο πάτωμα ρίχνει τη σκιά του στον τοίχο πίσω του. Εκεί η σκιά του κλειδιού έχει μπει στην
κλειδαριά μιας πόρτας, και η πόρτα έχει ανοίξει: πίσω της φαίνεται ο κόσμος, ένας χάρτης, μια εκκλησία,
έγγραφα με βουλοκέρι. Το κλειδί είναι για την πόρτα και για όσους είναι πίσω της, όχι για εκείνον.
Ώχρα μόνο το κλειδί, η φλόγα, το φως από την άλλη μεριά και η βούλα. Καμία λέξη."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pen import Pen, OCHRE

ALT = ('Ένας άνθρωπος στέκεται σε ένα δωμάτιο με τα μάτια κλειστά, ικανοποιημένος, και κρατά απλωμένο στο πλάι '
       'ένα κλειδί. Ένα λυχνάρι στο πάτωμα ρίχνει τη σκιά του στον τοίχο πίσω του. Στη σκιά το κλειδί έχει μπει '
       'στην κλειδαριά μιας πόρτας, και η πόρτα έχει ανοίξει: πίσω της φαίνονται ένας χάρτης του κόσμου, μια εκκλησία '
       'και έγγραφα με βουλοκέρι.')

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


def silhouette(p):
    """Η σκιά: τα ίδια σχήματα, γεμάτα, με τον μετασχηματισμό της προβολής."""
    p.out.append(f'<defs><clipPath id="sk-exesti-wall"><rect x="0" y="0" width="1200" height="{FL}"/></clipPath></defs><g clip-path="url(#sk-exesti-wall)">')
    p.out.append(f'<g opacity=".17" fill="currentColor" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" '
                 f'transform="translate({PX} {LY}) scale({K}) translate({-PX} {-LY})">')
    for s in (-1, 1):
        p.out.append(f'<path d="M{X + s * 14} 500 L{X + s * 16} {FL}" stroke-width="20" fill="none"/>')
    p.out.append(f'<path d="{straight(COAT)}" stroke="none"/>')
    p.out.append(f'<path d="{straight([(X - 8, 400), (X + 14, 400), (X + 12, 386), (X - 6, 386)])}" stroke="none"/>')
    p.out.append(f'<ellipse cx="{HX}" cy="{HY}" rx="21" ry="24" transform="rotate(-10 {X + 3} 394)" stroke="none"/>')
    p.out.append(f'<path d="{straight(ARM_HIP, False)}" stroke-width="13" fill="none"/>')
    p.out.append(f'<path d="{straight(ARM_OUT, False)}" stroke-width="13" fill="none"/>')
    p.out.append(f'<rect x="{FX - 9}" y="{FY - 9}" width="18" height="18" rx="5" stroke="none"/>')
    p.out.append(f'<rect x="{KX - 3}" y="350" width="6" height="58" stroke="none"/>')
    p.out.append(f'<path d="{straight(BIT)}" stroke="none"/>')
    p.out.append(f'<circle cx="{KX}" cy="{FY + 18}" r="8" fill="none" stroke-width="4"/>')
    p.out.append('</g></g>')


def door(p):
    # πλαίσιο, στο ύψος της πόρτας
    edge(p, [(DL - 8, FL), (DL - 8, DT - 8), (JR + 8, DT - 8), (JR + 8, FL)], w=1.6, op=.55, close=False)
    fill(p, [(DL, FL - 1), (DL, DT), (JR, DT), (JR, FL - 1)])
    # ό,τι φαίνεται από το άνοιγμα: φως, και ο κόσμος από την άλλη μεριά
    p.out.append(f'<defs><clipPath id="sk-exesti-gap"><rect x="{DR}" y="{DT}" width="{JR - DR}" height="{FL - DT}"/></clipPath></defs>')
    p.out.append('<g clip-path="url(#sk-exesti-gap)">')
    # η άλλη αίθουσα, σε προοπτική από το ύψος των ματιών μας: το σημείο φυγής είναι αριστερά από το άνοιγμα,
    # γι' αυτό φαίνεται ο δεξής πλευρικός τοίχος και ο αριστερός κρύβεται πίσω από την κάσα
    vx, vy, sc = 600, 372, .7
    def v(x, y):
        return vx + (x - vx) * sc, vy + (y - vy) * sc
    bl, bt = v(DR, DT); br, bb = v(JR, FL)
    fill(p, [(DR, FL), (DR, DT), (JR, DT), (JR, FL)], col='currentColor', op=.05)   # η αίθουσα, στο μισοσκόταδο
    # το φως του λυχναριού περνά από την πόρτα: φωτίζει τον δεξή τοίχο, τη μέση του δαπέδου και ένα κομμάτι
    # του πίσω τοίχου, σε σχήμα πόρτας μετατοπισμένο δεξιά και ψηλά, όπως έρχεται χαμηλά από αριστερά
    fill(p, [(JR, DT), (br, bt), (br, bb), (JR, FL)], col=OCHRE, op=.26)            # δεξής τοίχος
    fill(p, [(DR + 40, FL), (JR, FL), (br, bb), (bl + 70, bb)], col=OCHRE, op=.16)  # δάπεδο
    fill(p, [(bl + 70, bb), (br, bb), (br, bt + 30), (bl + 96, bt + 30)], col=OCHRE, op=.2)   # πίσω τοίχος
    for (x0, y0) in ((DR, DT), (JR, DT), (DR, FL), (JR, FL)):
        x1, y1 = v(x0, y0)
        edge(p, [(x0, y0), (x1, y1)], w=1, op=.45, close=False)
    edge(p, [(bl, bt), (br, bt), (br, bb), (bl, bb)], w=1.2, op=.55)
    for k in (1, 2, 3):                                                             # σανίδες του δαπέδου
        t = k / 4
        edge(p, [(DR + (JR - DR) * t, FL), (bl + (br - bl) * t, bb)], w=.6, op=.3, close=False)
    blv = max(bl, DR)                                                               # ό,τι φαίνεται από τον πίσω τοίχο
    vx = (blv + br) / 2
    # στον πίσω τοίχο: μικρός παγκόσμιος χάρτης
    mx0, my0, mw, mh = blv + 8, bt + 14, br - blv - 16, 52
    def m(lon, lat):
        return mx0 + (lon + 180) / 360 * mw, my0 + (84 - lat) / 144 * mh
    fill(p, [(mx0, my0), (mx0 + mw, my0), (mx0 + mw, my0 + mh), (mx0, my0 + mh)])
    edge(p, [(mx0, my0), (mx0 + mw, my0), (mx0 + mw, my0 + mh), (mx0, my0 + mh)], w=1.1, op=.65)
    for lat in (60, 30, 0, -30):
        edge(p, [m(-180, lat), m(180, lat)], w=.5, op=.25, close=False)
    for lon in range(-120, 180, 60):
        edge(p, [m(lon, 84), m(lon, -60)], w=.5, op=.25, close=False)
    LANDS = [
        [(-168, 66), (-140, 70), (-95, 72), (-75, 62), (-60, 50), (-80, 25), (-97, 18), (-105, 22), (-125, 40), (-125, 50), (-150, 60)],
        [(-55, 60), (-42, 60), (-20, 70), (-30, 82), (-60, 80)],
        [(-80, 10), (-60, 8), (-35, -7), (-40, -22), (-58, -38), (-70, -55), (-75, -40), (-80, -5)],
        [(-10, 36), (0, 44), (-5, 48), (5, 52), (10, 58), (25, 70), (40, 66), (40, 45), (28, 40), (15, 38)],
        [(-17, 15), (-15, 28), (-5, 36), (10, 37), (32, 31), (43, 12), (51, 11), (40, -15), (32, -30), (20, -35), (12, -18), (9, 4), (-8, 5)],
        [(40, 66), (70, 73), (110, 77), (140, 72), (170, 66), (160, 60), (140, 50), (130, 40), (122, 30), (108, 20), (100, 8), (95, 18), (80, 8), (72, 20), (60, 25), (50, 30), (40, 45)],
        [(114, -22), (130, -12), (142, -11), (153, -27), (146, -39), (135, -34), (115, -34)],
    ]
    for land in LANDS:
        pts = [m(*q) for q in land]
        p.out.append(f'<path d="{straight(pts)}" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width=".8" stroke-opacity=".7" stroke-linejoin="round"/>')
    # στον πίσω τοίχο: παράθυρο με τζάμια σε κάνναβο, όπως ο χάρτης, και έξω του η Αγία Σοφία
    wx0, wx1, wy0, wy1 = vx - 30, vx + 30, my0 + mh + 14, my0 + mh + 94
    win = [(wx0, wy1), (wx0, wy0 + 30)] + p.arc(vx, wy0 + 30, 30, 30, math.pi, 2 * math.pi, 12)[1:] + [(wx1, wy1)]
    p.out.append(f'<defs><clipPath id="sk-exesti-win"><path d="{straight(win)}"/></clipPath></defs>')
    p.out.append('<g clip-path="url(#sk-exesti-win)">')
    # ο ουρανός πίσω από τον ναό: ίδιο φόντο και ίδιος κάνναβος με τον χάρτη
    fill(p, [(wx0, wy0), (wx1, wy0), (wx1, wy1), (wx0, wy1)])
    cw, ch = mw / 6, mh * 30 / 144
    k = 0
    while mx0 + k * cw <= wx1:
        x = mx0 + k * cw
        if x >= wx0: edge(p, [(x, wy0), (x, wy1)], w=.5, op=.25, close=False)
        k += 1
    y = my0 + mh
    while y <= wy1:
        if y >= wy0: edge(p, [(wx0, y), (wx1, y)], w=.5, op=.25, close=False)
        y += ch
    hb = wy1 - 4                                                                     # η βάση του ναού
    def h(pts):
        return [(vx + x, hb + y) for x, y in pts]
    half = ([(-29, 0), (-29, -24), (-25, -24), (-25, -14)]
            + [(-19 + 6 * math.cos(t), -14 - 6 * math.sin(t)) for t in [math.pi - k * math.pi / 2 / 4 for k in range(5)]]   # κόγχη
            + [(-9 + 10 * math.cos(t), -20 - 9 * math.sin(t)) for t in [math.pi - k * math.pi / 2 / 5 for k in range(1, 6)]]  # ημιθόλιο
            + [(-12, -31)]
            + [(12 * math.cos(t), -31 - 10 * math.sin(t)) for t in [math.pi - k * math.pi / 2 / 6 for k in range(7)]])       # μισός τρούλος
    sil = half + [(-x, y) for x, y in reversed(half)]
    p.out.append(f'<path d="{straight(h(sil))}" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width=".9" stroke-opacity=".7" stroke-linejoin="round"/>')
    for k in range(-10, 11, 4):                                                     # τα παράθυρα στη βάση του τρούλου
        edge(p, h([(k, -31), (k, -34)]), w=.6, op=.6, close=False)
    edge(p, h([(0, -41), (0, -48)]), w=1, op=.75, close=False)
    edge(p, h([(-3, -45.5), (3, -45.5)]), w=1, op=.75, close=False)
    for k in range(-21, 22, 6):
        edge(p, h([(k, -3), (k, -9)]), w=.6, op=.5, close=False)
    p.out.append('</g>')
    edge(p, win, w=1.2, op=.7)
    # μπροστά στον πίσω τοίχο: γραφείο με συρτάρια, χειρόγραφο ανοιχτό με βούλα από βουλοκέρι, μελανοδοχείο με φτερό
    ty, tx0, tx1 = bb - 24, blv + 6, br - 6
    fill(p, [(tx0, ty), (tx1, ty), (tx1, ty + 22), (tx0, ty + 22)])
    edge(p, [(tx0 - 3, ty), (tx1 + 3, ty), (tx1 + 3, ty + 3), (tx0 - 3, ty + 3)], w=1.1, op=.75)                        # πάγκος
    for lx_ in (tx0 + 2, tx1 - 2):
        edge(p, [(lx_, ty + 3), (lx_, bb + 2)], w=1.3, op=.7, close=False)
    for (d0, d1) in ((tx0 + 4, (tx0 + tx1) / 2 - 2), ((tx0 + tx1) / 2 + 2, tx1 - 4)):                                  # συρτάρια
        edge(p, [(d0, ty + 6), (d1, ty + 6), (d1, ty + 19), (d0, ty + 19)], w=.9, op=.65)
        p.dot((d0 + d1) / 2, ty + 12.5, r=1.4, op=.75)
    edge(p, [(tx0, ty + 22), (tx1, ty + 22)], w=.9, op=.55, close=False)
    # το χειρόγραφο: δύο σελίδες ανοιχτές, γραμμές γραφής, κορδέλα με βούλα που κρέμεται από την άκρη
    cx0 = tx0 + 34
    pages = [(cx0, ty - 1), (cx0 + 2, ty - 9), (cx0 + 22, ty - 7), (cx0 + 42, ty - 10), (cx0 + 44, ty - 1)]
    p.out.append(f'<path d="{p.smooth(pages)} Z" style="fill:{BG}" stroke="currentColor" stroke-width="1.1" opacity=".85"/>')
    edge(p, [(cx0 + 22, ty - 7), (cx0 + 22, ty - 1)], w=.8, op=.6, close=False)
    for k in range(3):
        edge(p, [(cx0 + 5, ty - 6.5 + k * 1.8), (cx0 + 19, ty - 6 + k * 1.8)], w=.55, op=.6, close=False)
        edge(p, [(cx0 + 25, ty - 6 + k * 1.8), (cx0 + 40, ty - 7 + k * 1.8)], w=.55, op=.6, close=False)
    p.line([(cx0 + 41, ty - 1), (cx0 + 45, ty + 8), (cx0 + 42, ty + 15)], w=1.4, col=OCHRE, a=.05)
    p.dot(cx0 + 42, ty + 19, r=4.6, col=OCHRE)
    p.ring(cx0 + 42, ty + 19, 2.2, w=.7, n=10)
    # μελανοδοχείο με φτερό, ραβδί βουλοκεριού
    edge(p, [(tx0 + 8, ty - 1), (tx0 + 8, ty - 9), (tx0 + 20, ty - 9), (tx0 + 20, ty - 1)], w=1, op=.8, close=False)
    p.line([(tx0 + 15, ty - 9), (tx0 + 22, ty - 26), (tx0 + 28, ty - 32)], w=1.1, op=.8, a=.05)
    p.line([(tx0 + 22, ty - 26), (tx0 + 27, ty - 24), (tx0 + 28, ty - 32)], w=.8, op=.6, a=.05)
    p.line([(tx1 - 30, ty - 2), (tx1 - 10, ty - 7)], w=3, col=OCHRE, a=.05)
    p.out.append('</g>')
    # το φύλλο της πόρτας, λίγο γυρισμένο προς τα μέσα
    leaf = [(DL, FL), (DL, DT), (DR, DT + 8), (DR, FL - 6)]
    fill(p, leaf)
    edge(p, leaf, w=1.6, op=.6)
    edge(p, [(DL + 16, FL - 40), (DL + 16, DT + 18), (DR - 16, DT + 24), (DR - 16, FL - 44)], w=1, op=.3)


def lock(p):
    """Η κλειδαριά, εκεί όπου πέφτει η σκιά του κλειδιού, και το πόμολο από κάτω της."""
    sx, sy0 = proj(KX, 350)
    _, sy1 = proj(KX, 374)
    x0, x1 = sx - 13, sx + 30
    p.out.append(f'<rect x="{x0:.1f}" y="{sy0 - 10:.1f}" width="{x1 - x0:.1f}" height="{sy1 - sy0 + 22:.1f}" rx="7" fill="none" stroke="currentColor" stroke-width="1.4" opacity=".6"/>')
    for yy in (sy0 - 4, sy1 + 6):
        p.dot(sx + 9, yy, r=1.6, op=.6)
    hy = sy1 + 116
    p.ring(sx + 9, hy, 7, w=1.6, op=.6, n=14)
    p.line([(sx + 9, hy), (sx - 26, hy + 2)], w=4, op=.6, a=.2)


def lamp(p):
    """Λυχνάρι από πηλό στο πάτωμα: σώμα, λαβή, στόμιο, φλόγα."""
    lx, ly = 92, FL - 12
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
    # ο τοίχος: αρχιτεκτονική όψη, αχνή
    for y in range(140, FL - 40, 52):
        p.line(p.seg(40, y, 1160, y, 18), w=1, op=.16, a=.4)
        off = 0 if (y // 52) % 2 else 90
        for x in range(60 + off, 1160, 180):
            p.line(p.seg(x, y, x, y + 52, 2), w=.8, op=.12, a=.3)
    p.line(p.seg(40, FL - 40, 1160, FL - 40, 18), w=1.4, op=.4, a=.4)
    for x in (16, 1180):
        p.line(p.seg(x, 100, x, FL, 8), w=1.4, op=.35, a=.4)
    door(p)
    silhouette(p)
    lock(p)
    p.line(p.seg(30, FL, 1170, FL, 24), w=2.2, op=.85)
    lamp(p)
    man(p)
    key(p)
    return p.svg(ALT)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sk/skia.svg'
    open(out, 'w', encoding='utf-8').write(svg())
    print(out)
