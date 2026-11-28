"""ΔΕΥΤΕΡΗ ΜΟΡΦΗ (28.11.2026, με το μνήμα και την ουρά, φυλάγεται). Σκίτσο για «Ηθοποιοί και υποκριτές, σκηνοθέτες και θεατές» (28.11.2026, κατά την περιγραφή του Ιβάν).
Η θέση ανάποδα: οι θεατές κάθονται πάνω στη σκηνή, σε κερκίδες, κάτω από την αψίδα και τις αυλαίες,
και κοιτάζουν προς τα κάτω. Στην άδεια πλατεία, ανάμεσα στις σειρές των καθισμάτων, κάθεται μόνος
ο ηθοποιός, με την πλάτη προς εμάς, και τους κοιτάζει. Ύφος σχεδόν χαρακτικού: σκιές με πυκνές
παράλληλες και διασταυρούμενες γραμμές, η σκηνή φωτεινή, η πλατεία σκοτεινή. Ώχρα μόνο τα φώτα της ράμπας."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pen import Pen, OCHRE

ALT = ('Ένα θέατρο ανάποδα. Πάνω στη σκηνή, κάτω από την αψίδα και τις μαζεμένες αυλαίες, '
       'κάθονται σε κερκίδες οι θεατές. Μπροστά τους, στη μέση της σκηνής, ένα μνήμα με σταυρό και καντήλι· '
       'από τη μια πλευρά περιμένουν ένας ένας σε ουρά, με το χαρτί στο χέρι, κι από την άλλη '
       'κάποιος διαβάζει τον λόγο του. Στην άδεια, σκοτεινή πλατεία κάθεται μόνος ο ηθοποιός, '
       'με την πλάτη προς εμάς, και τους κοιτάζει.')

BG = 'var(--bg,#FBF8F2)'
ID = 'ivth'


def hide(p, pts):
    p.out.append(f'<path d="{p.smooth(pts, True)}" stroke="none" style="fill:{BG}"/>')


def clip(p, name, pts):
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ' Z'
    p.out.append(f'<clipPath id="{ID}-{name}"><path d="{d}"/></clipPath>')


def hatch(p, name, box, ang, gap, w=.7, op=.5, a=.5, fade=None):
    """Παράλληλες γραμμές χαρακτικού μέσα στο σχήμα «name». fade(x,y) -> 0..1 αραιώνει τις γραμμές.
    Οι γραμμές μαζεύονται σε λίγα μονοπάτια ανά βαθμίδα τόνου, για να μένει ελαφρύ το αρχείο."""
    x0, y0, x1, y1 = box
    t = math.radians(ang); dx, dy = math.cos(t), math.sin(t)
    nx, ny = -dy, dx
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    R = math.hypot(x1 - x0, y1 - y0) / 2 + 10
    buckets = {}
    k = -R
    while k <= R:
        bx, by = cx + nx * k, cy + ny * k
        # η γραμμή σπάει σε κομμάτια, ώστε ο τόνος να αλλάζει κατά μήκος της (σκοτάδι προς τις άκρες)
        segs = 6
        for j in range(segs):
            s0 = -R + 2 * R * j / segs; s1 = -R + 2 * R * (j + 1) / segs
            mx, my = bx + dx * (s0 + s1) / 2, by + dy * (s0 + s1) / 2
            if not (x0 - 20 < mx < x1 + 20 and y0 - 20 < my < y1 + 20):
                continue
            o = op * (fade(mx, my) if fade else 1)
            q = round(o * 10) / 10
            if q < .1:
                continue
            j1 = p.r.uniform(-a, a); j2 = p.r.uniform(-a, a)
            buckets.setdefault(q, []).append(
                f'M{bx + dx * s0 + nx * j1:.0f} {by + dy * s0 + ny * j1:.0f}L{bx + dx * s1 + nx * j2:.0f} {by + dy * s1 + ny * j2:.0f}')
        k += gap * p.r.uniform(.85, 1.15)
    p.out.append(f'<g clip-path="url(#{ID}-{name})" stroke="currentColor" stroke-width="{w}" fill="none">')
    for q, ds in sorted(buckets.items()):
        p.out.append(f'<path d="{"".join(ds)}" opacity="{q}"/>')
    p.out.append('</g>')


def spectator(p, x, y, s=1.0, turn=0, kind=0):
    """Ένας θεατής καθιστός, από μπροστά, σε τρόπο χαρακτικού: μαλλιά και σακάκι με πυκνές γραμμές,
    πρόσωπο φωτεινό με δυο-τρεις μόνο πινελιές σκιάς."""
    r = 11 * s
    sh = 21 * s                                       # μισό πλάτος ώμων
    body = [(x - sh, y + 52 * s), (x - sh - 1, y + 28 * s), (x - sh + 6 * s, y + 16 * s), (x - 5 * s, y + 12 * s),
            (x + 5 * s, y + 12 * s), (x + sh - 6 * s, y + 16 * s), (x + sh + 1, y + 28 * s), (x + sh, y + 52 * s)]
    hide(p, body)
    p.line(body, w=1.5, a=.3)
    # σακάκι: πέτα και σκιά με διασταυρούμενες γραμμές στη μία πλευρά
    p.line([(x - 4 * s, y + 13 * s), (x - 7 * s, y + 30 * s), (x - 2 * s, y + 50 * s)], w=.9, op=.7, a=.15)
    p.line([(x + 4 * s, y + 13 * s), (x + 7 * s, y + 30 * s), (x + 2 * s, y + 50 * s)], w=.9, op=.7, a=.15)
    for i in range(7):
        yy = y + (18 + i * 4.6) * s
        p.line([(x + 8 * s, yy), (x + sh - 1, yy + 5 * s)], w=.55, op=.55, a=.08)
    for i in range(4):
        yy = y + (30 + i * 5) * s
        p.line([(x + sh - 2, yy), (x + 9 * s, yy + 6 * s)], w=.5, op=.4, a=.08)
    for i in range(3):
        yy = y + (36 + i * 5) * s
        p.line([(x - sh + 2, yy), (x - sh + 7 * s, yy + 4 * s)], w=.5, op=.35, a=.08)
    # λαιμός
    p.line([(x - 4 * s, y + 9 * s), (x - 4 * s, y + 13 * s)], w=.9, op=.7, a=.05)
    p.line([(x + 4 * s, y + 9 * s), (x + 4 * s, y + 13 * s)], w=.9, op=.7, a=.05)
    # κεφάλι
    hx = x + turn
    head = [(hx + r * .86 * math.cos(t), y + r * math.sin(t) * (1.08 if math.sin(t) > 0 else 1)) for t in
            [i * 2 * math.pi / 18 for i in range(18)]]
    hide(p, head)
    p.line(head, w=1.4, closed=True, a=.2)
    # μαλλιά: σκούρος σκούφος από ομόκεντρες καμπύλες· κότσος ή φαλάκρα για ποικιλία
    if kind in (0, 1):
        for k in range(5):
            p.line(p.arc(hx, y - 1.5 * s + k * .6 * s, r * (.9 - k * .05), r * (1.02 - k * .16), math.pi * 1.04, math.pi * 1.96, 10),
                   w=.65, op=.8, a=.08)
        for side in (-1, 1):
            p.line([(hx + side * r * .86, y - 1 * s), (hx + side * r * .9, y + (5 if kind == 1 else 2) * s)], w=.8, op=.75, a=.05)
        if kind == 1:
            p.line(p.arc(hx + .5, y - r * 1.12, r * .38, r * .3, 0, 2 * math.pi, 10), w=1, op=.85, a=.08)
            p.line(p.arc(hx + .5, y - r * 1.12, r * .22, r * .16, 0, 2 * math.pi, 8), w=.6, op=.7, a=.05)
    else:
        for side in (-1, 1):
            for i in range(4):
                yy = y - 3 * s + i * 2.6 * s
                p.line([(hx + side * r * .88, yy), (hx + side * r * .62, yy + 1)], w=.6, op=.75, a=.05)
    # πρόσωπο: φρύδι-σκιά, μύτη, σκιά στη μία πλευρά (το φως έρχεται από κάτω, από τη ράμπα)
    p.line([(hx - 5 * s, y - 1.5 * s), (hx - 1.5 * s, y - 2 * s)], w=.7, op=.75, a=.05)
    p.line([(hx + 1.5 * s, y - 2 * s), (hx + 5 * s, y - 1.5 * s)], w=.7, op=.75, a=.05)
    p.line([(hx + .5 * s, y), (hx + 1.6 * s, y + 4 * s), (hx, y + 4.6 * s)], w=.6, op=.6, a=.05)
    for i in range(4):
        yy = y - 4 * s + i * 3 * s
        p.line([(hx + r * .45, yy), (hx + r * .78, yy + 2 * s)], w=.45, op=.45, a=.05)


def tomb(p, x, base):
    """Μαρμάρινο μνήμα: πλάκα, όρθια στήλη με σταυρό, καντήλι που φέγγει."""
    slab = [(x - 70, base), (x - 64, base - 16), (x + 64, base - 16), (x + 70, base)]
    hide(p, slab + [(x + 70, base + 2), (x - 70, base + 2)])
    p.line(slab, w=1.8, a=.3)
    p.line(p.seg(x - 64, base - 16, x + 64, base - 16, 8), w=1.2, op=.8, a=.2)
    for i in range(12):
        xx = x + 22 + i * 4
        p.line([(xx, base - 14), (xx + 4, base - 1)], w=.5, op=.5, a=.1)
    st = [(x - 26, base - 16), (x - 26, base - 70), (x - 18, base - 80), (x + 18, base - 80), (x + 26, base - 70), (x + 26, base - 16)]
    hide(p, st)
    p.line(st, w=1.8, a=.25)
    for i in range(14):                               # σκιά στη δεξιά πλευρά της στήλης
        yy = base - 74 + i * 4.2
        p.line([(x + 12, yy), (x + 24, yy + 4)], w=.5, op=.55, a=.08)
    p.line(p.seg(x, base - 98, x, base - 80, 3), w=2, a=.15)          # σταυρός
    p.line(p.seg(x - 9, base - 91, x + 9, base - 91, 3), w=2, a=.15)
    p.line([(x - 14, base - 60), (x + 6, base - 60)], w=.7, op=.6, a=.1)   # αχνές γραμμές επιγραφής
    p.line([(x - 14, base - 52), (x + 10, base - 52)], w=.7, op=.6, a=.1)
    p.line([(x - 10, base - 44), (x + 4, base - 44)], w=.7, op=.5, a=.1)
    p.group('sk-glow')                                # καντήλι
    p.line(p.arc(x - 46, base - 24, 5, 7, 0, 2 * math.pi, 10), w=1.2, col=OCHRE, a=.1)
    p.line([(x - 46, base - 32), (x - 44, base - 38), (x - 46, base - 43)], w=.9, op=.7, col=OCHRE, a=.1)
    p.end()


def standing(p, x, y, turn, s=1.0):
    """Όρθια μορφή, από μπροστά ή λίγο στραμμένη, με παλτό και σκιά χαρακτικού. Επιστρέφει το ύψος των χεριών."""
    r = 10.5 * s
    coat = [(x - 15 * s, y + 66 * s), (x - 18 * s, y + 30 * s), (x - 15 * s, y + 15 * s), (x - 5 * s, y + 11 * s),
            (x + 5 * s, y + 11 * s), (x + 15 * s, y + 15 * s), (x + 18 * s, y + 30 * s), (x + 15 * s, y + 66 * s)]
    hide(p, coat + [(x, y + 68 * s)])
    p.line(coat, w=1.5, a=.25)
    for k in (-6, 6):                                 # πόδια
        p.line([(x + k * s, y + 66 * s), (x + k * s, y + 78 * s), (x + (k + (3 if k > 0 else -3)) * s, y + 79 * s)], w=1.3, op=.9, a=.1)
    for i in range(9):                                # σκιά στο παλτό
        yy = y + (18 + i * 5.2) * s
        p.line([(x + 6 * s, yy), (x + 16 * s, yy + 5 * s)], w=.5, op=.55, a=.08)
    p.line([(x, y + 12 * s), (x - 1 * s, y + 64 * s)], w=.6, op=.5, a=.1)
    hx = x + turn
    head = [(hx + r * .86 * math.cos(t), y + r * math.sin(t)) for t in [i * 2 * math.pi / 18 for i in range(18)]]
    hide(p, head)
    p.line(head, w=1.4, closed=True, a=.15)
    for k in range(5):
        p.line(p.arc(hx, y - 1.5 * s + k * .6 * s, r * (.9 - k * .05), r * (1.02 - k * .16), math.pi * 1.04, math.pi * 1.96, 10), w=.65, op=.8, a=.08)
    p.line([(hx + .5 * s + turn * .3, y), (hx + 1.6 * s + turn * .3, y + 4 * s), (hx + turn * .3, y + 4.6 * s)], w=.6, op=.6, a=.05)
    return y + 30 * s


def paper(p, x, y, w=14, h=18, ang=0):
    pts = [(x, y), (x + w, y - ang), (x + w, y + h - ang), (x, y + h)]
    hide(p, pts)
    p.line(pts + [pts[0]], w=1, op=.9, a=.1)
    for i in range(3):
        p.line([(x + 3, y + 5 + i * 4), (x + w - 3, y + 5 + i * 4 - ang)], w=.5, op=.6, a=.05)


def queuer(p, x, y, s=1.0):
    """Ένας θεατής στην ουρά, στραμμένος προς το μνήμα, κρατά διπλωμένο το χαρτί του."""
    hy = standing(p, x, y, turn=3, s=s)
    p.line([(x + 14 * s, y + 18 * s), (x + 17 * s, y + 28 * s), (x + 12 * s, hy + 4)], w=1.1, op=.85, a=.1)
    paper(p, x + 1 * s, hy - 8, w=15 * s, h=19 * s, ang=3)


def speaker(p, x, y):
    """Αυτός που είναι η σειρά του: δίπλα στο μνήμα, ξεδιπλώνει το χαρτί και διαβάζει."""
    hy = standing(p, x, y, turn=-2, s=1.04)
    p.line([(x - 15, y + 18), (x - 20, y + 28), (x - 14, hy + 2)], w=1.1, op=.85, a=.1)
    p.line([(x + 15, y + 18), (x + 20, y + 28), (x + 14, hy + 2)], w=1.1, op=.85, a=.1)
    paper(p, x - 18, hy - 10, w=36, h=24, ang=0)
    p.line([(x - 3, y + 6), (x + 3, y + 6)], w=.8, op=.8, a=.05)     # ανοιχτό στόμα


def draw(p):
    W, H = p.W, p.H
    p.out.append('<defs>')
    clip(p, 'hall', [(0, 452), (1200, 452), (1200, 720), (0, 720)])
    clip(p, 'wallL', [(0, 0), (178, 0), (178, 452), (0, 452)])
    clip(p, 'wallR', [(1022, 0), (1200, 0), (1200, 452), (1022, 452)])
    clip(p, 'arch', [(178, 0), (1022, 0), (1022, 150)] + [(600 + 412 * math.cos(a), 150 - 96 * math.sin(a))
                                                            for a in [i * math.pi / 30 for i in range(31)]] + [(178, 150)])
    clip(p, 'back', [(300, 150), (900, 150), (900, 300), (300, 300)])
    clip(p, 'curtL', [(196, 150), (300, 150), (276, 250), (258, 330), (236, 420), (196, 420)])
    clip(p, 'curtR', [(1004, 150), (900, 150), (924, 250), (942, 330), (964, 420), (1004, 420)])
    clip(p, 'pit', [(150, 432), (1050, 432), (1050, 458), (150, 458)])
    p.out.append('</defs>')

    # --- τοίχοι του θεάτρου και το επάνω μέρος της αψίδας: σκοτεινά, διασταυρούμενες γραμμές ---
    for nm, bx in (('wallL', (0, 0, 178, 452)), ('wallR', (1022, 0, 1200, 452))):
        hatch(p, nm, bx, 62, 6.5, w=.7, op=.55)
        hatch(p, nm, bx, -28, 9, w=.6, op=.35)
    hatch(p, 'arch', (178, 0, 1022, 150), 58, 7, w=.6, op=.42)
    # θεωρεία στους πλαϊνούς τοίχους
    for side in (0, 1):
        for k in range(3):
            x0 = 28 if side == 0 else 1052
            y0 = 70 + k * 112
            pts = [(x0, y0 + 60), (x0, y0 + 12), (x0 + 60, y0), (x0 + 120, y0 + 12), (x0 + 120, y0 + 60)]
            hide(p, pts + [(x0 + 120, y0 + 72), (x0, y0 + 72)])
            p.line(p.poly(pts, 4), w=1.3, op=.75, a=.6)
            p.line(p.seg(x0 - 4, y0 + 72, x0 + 124, y0 + 72, 8), w=1.6, op=.8, a=.5)
            for i in range(9):
                xx = x0 + 6 + i * 13.5
                p.line(p.seg(xx, y0 + 62, xx, y0 + 72, 2), w=.8, op=.6, a=.3)
            for i in range(10):                      # βάθος του θεωρείου
                yy = y0 + 18 + i * 4.4
                p.line(p.seg(x0 + 10, yy, x0 + 110, yy, 5), w=.5, op=.45, a=.4)

    # --- η αψίδα της σκηνής -----------------------------------------------------------
    arc_pts = p.arc(600, 150, 412, 96, math.pi, 2 * math.pi, 40)
    p.line(arc_pts, w=2.6, a=.6)
    p.line(p.arc(600, 150, 430, 112, math.pi, 2 * math.pi, 40), w=1.4, op=.7, a=.6)
    p.line(p.arc(600, 150, 448, 126, math.pi * 1.02, math.pi * 1.98, 40), w=.9, op=.5, a=.6)
    for x in (188, 1012):                            # κολόνες
        p.line(p.seg(x, 150, x, 436, 14), w=2.4, a=.5)
        p.line(p.seg(x + (-12 if x < 600 else 12), 150, x + (-12 if x < 600 else 12), 436, 14), w=1.2, op=.7, a=.5)
    # κλειδί της αψίδας: απλό διακοσμητικό φύλλο
    p.line([(586, 58), (600, 50), (614, 58), (608, 76), (600, 82), (592, 76), (586, 58)], w=1.3, op=.8, a=.3)
    for i in range(5):
        p.line([(592 + i * 4, 60), (594 + i * 3, 74)], w=.5, op=.55, a=.1)

    # --- πίσω τοίχος της σκηνής, φωτεινός, αχνές όρθιες γραμμές -------------------------
    for x in range(312, 900, 22):
        p.line(p.seg(x, 152, x, 298, 6), w=.6, op=.16, a=.4)

    # --- κερκίδες πάνω στη σκηνή --------------------------------------------------------
    tiers = [(206, 330, 870, 1.0), (250, 318, 884, 1.1), (296, 304, 898, 1.2)]
    for ty, x0, x1, s in tiers:                       # πάγκοι
        yb = ty + 52 * s
        hide(p, [(x0 - 26, yb - 6), (x1 + 26, yb - 6), (x1 + 26, yb + 8), (x0 - 26, yb + 8)])
        p.line(p.seg(x0 - 26, yb - 4, x1 + 26, yb - 4, 14), w=1.4, op=.85, a=.4)
        p.line(p.seg(x0 - 26, yb + 6, x1 + 26, yb + 6, 14), w=.8, op=.55, a=.4)
        for i in range(int((x1 - x0) / 9)):
            xx = x0 - 22 + i * 9
            p.line([(xx, yb - 2), (xx + 5, yb + 5)], w=.45, op=.45, a=.1)
    import random
    rr = random.Random(28)
    for ti, (ty, x0, x1, s) in enumerate(tiers):
        n = int((x1 - x0) / (58 * s))
        off = (ti % 2) * .5
        for i in range(n + 1):
            f = (i + off) / (n + off)
            if f > 1: continue
            x = x0 + (x1 - x0) * f + rr.uniform(-5, 5)
            if ti == 2 and abs(x - 600) < 46:
                continue                               # πίσω από τον σταυρό του μνήματος
            turn = max(-2.5, min(2.5, (600 - x) / 110))
            spectator(p, x, ty + rr.uniform(-2, 2), s * rr.uniform(.94, 1.06), turn=turn, kind=rr.choice((0, 0, 1, 2)))

    # --- το μνήμα στη μέση της σκηνής, και ένας ένας οι θεατές σε ουρά με το χαρτί τους ---
    p.out.append('<g transform="translate(600 430) scale(1.3) translate(-600 -430)">')
    tomb(p, 600, 430)
    p.out.append('</g>')
    S2 = 1.38
    p.out.append(f'<g transform="translate(728 428) scale({S2}) translate(-728 -428)">')
    speaker(p, 728, 428 - 79 * 1.04)
    p.out.append('</g>')
    for i, x in enumerate((290, 342, 394, 446)):
        p.out.append(f'<g transform="translate({x} 428) scale({S2}) translate({-x} -428)">')
        queuer(p, x, 428 - 79 - (i % 2) * 1.5)
        p.out.append('</g>')

    # --- αυλαίες, μαζεμένες στα πλάγια, με πτυχές σαν χαρακτικό --------------------------
    hatch(p, 'curtL', (196, 150, 300, 420), 84, 5.5, w=.7, op=.6)
    hatch(p, 'curtR', (900, 150, 1004, 420), 96, 5.5, w=.7, op=.6)
    for k in range(6):
        p.line([(200 + k * 17, 152), (196 + k * 14, 250), (204 + k * 10, 340), (200 + k * 6, 420)], w=1.2, op=.75, a=.6)
        p.line([(1000 - k * 17, 152), (1004 - k * 14, 250), (996 - k * 10, 340), (1000 - k * 6, 420)], w=1.2, op=.75, a=.6)
    p.line([(300, 150), (276, 250), (258, 330), (236, 420)], w=2.2, a=.5)
    p.line([(900, 150), (924, 250), (942, 330), (964, 420)], w=2.2, a=.5)
    for side in (-1, 1):                             # κορδόνια που δένουν τις αυλαίες
        cx = 600 + side * 352
        p.line(p.arc(cx, 300, 26, 9, 0, math.pi, 10), w=1.6, op=.8, a=.3)
    # διακοσμητικό ύφασμα κάτω από την αψίδα
    swag = []
    for i in range(7):
        xa = 196 + i * 115.4
        swag += p.arc(xa + 57.7, 150, 57.7, 26, math.pi, 0, 12)[::-1] if False else \
            [(xa + 115.4 * t / 12, 150 + 26 * math.sin(math.pi * t / 12)) for t in range(13)]
    p.line(swag, w=1.5, op=.85, a=.4)
    p.line(p.seg(196, 150, 1004, 150, 20), w=1.8, op=.9, a=.4)

    # --- το χείλος της σκηνής, η ράμπα με τα φώτα ----------------------------------------
    edge = p.seg(150, 432, 1050, 432, 30)
    p.line(edge, w=2.6, a=.4)
    hatch(p, 'pit', (150, 432, 1050, 458), 0, 3.2, w=.6, op=.55, a=.3)
    for i in range(16):                              # φώτα της ράμπας
        x = 196 + i * 54
        p.group('sk-glow')
        p.line(p.arc(x, 431, 9, 5, math.pi, 2 * math.pi, 8), w=1.6, col=OCHRE, a=.2)
        for d in (-14, 0, 14):
            p.line([(x + d * .4, 422), (x + d, 404)], w=.9, op=.55, col=OCHRE, a=.3)
        p.end()
    p.line(p.seg(150, 458, 1050, 458, 30), w=1.6, op=.85, a=.4)

    # --- η πλατεία: σκοτάδι χαρακτικού, πιο πυκνό όσο απομακρύνεται από το φως -------------
    def dark(x, y, base, k):
        d = (y - 458) / 262
        return max(0, min(1, base + k * d + .45 * (abs(x - 600) / 600) ** 1.5))
    hatch(p, 'hall', (0, 452, 1200, 720), 16, 4.4, w=.75, op=.7, fade=lambda x, y: dark(x, y, .35, .75))
    hatch(p, 'hall', (0, 452, 1200, 720), -38, 5.6, w=.6, op=.6, fade=lambda x, y: dark(x, y, -.25, 1.2))
    hatch(p, 'hall', (0, 452, 1200, 720), 72, 7, w=.55, op=.5, fade=lambda x, y: dark(x, y, -.7, 1.4))

    # σειρές καθισμάτων: ράχες που πιάνουν λίγο φως από τη σκηνή, πάνω στο σκοτάδι
    rows = [(488, 560, .72), (522, 580, .78), (562, 600, .86), (610, 620, .95), (666, 640, 1.06), (730, 660, 1.18)]
    for ry, half, s in rows:
        n = int(2 * half / (44 * s))
        for i in range(n):
            xa = 600 - half + 2 * half * i / n; xb = 600 - half + 2 * half * (i + 1) / n
            ya = ry - ((xa - 600) / half) ** 2 * 30; yb = ry - ((xb - 600) / half) ** 2 * 30
            if 520 < (xa + xb) / 2 < 680 and ry in (610,):
                continue                               # η θέση του ηθοποιού
            top = (ya + yb) / 2 - 13 * s
            shape = [(xa + 3, ya), (xa + 4, top + 5 * s), ((xa + xb) / 2, top), (xb - 4, top + 5 * s), (xb - 3, yb)]
            hide(p, shape)
            p.line(shape, w=1.2, op=.9, a=.25)
            # η ράχη μισοσκότεινη: λίγες γραμμές, πιο πυκνές στις άκρες της πλατείας
            dd = .25 + .6 * abs((xa + xb) / 2 - 600) / 640 + (ry - 488) / 900
            for k in range(1, 5):
                xx = xa + (xb - xa) * k / 5
                p.line([(xx, top + 3 * s), (xx - 2, (ya + yb) / 2)], w=.5, op=round(min(.7, dd), 2), a=.1)

    # --- ο ηθοποιός, καθιστός, με την πλάτη προς εμάς, κοιτάζει τη σκηνή -------------------
    ax, ay = 600, 572
    S = 1.25
    back = [(ax - 50 * S, ay + 42 * S), (ax - 49 * S, ay + 14 * S), (ax - 42 * S, ay - 2 * S), (ax - 22 * S, ay - 12 * S),
            (ax - 8 * S, ay - 14 * S), (ax + 8 * S, ay - 14 * S), (ax + 22 * S, ay - 12 * S), (ax + 42 * S, ay - 2 * S),
            (ax + 49 * S, ay + 14 * S), (ax + 50 * S, ay + 42 * S)]
    hide(p, back + [(ax, ay + 50 * S)])
    p.line(back, w=2.4, a=.25)
    # σακάκι: σκιά με διασταυρούμενες γραμμές, πιο σκούρα στα δεξιά, φως στον αριστερό ώμο
    for i in range(16):
        yy = ay - 6 * S + i * 3.2 * S
        p.line([(ax - 6 * S, yy), (ax + 46 * S, yy + 10 * S)], w=.7, op=.8, a=.12)
    for i in range(10):
        yy = ay + 4 * S + i * 3.6 * S
        p.line([(ax + 46 * S, yy), (ax + 12 * S, yy + 12 * S)], w=.65, op=.7, a=.12)
    for i in range(8):
        yy = ay + 14 * S + i * 3.4 * S
        p.line([(ax - 46 * S, yy), (ax - 26 * S, yy + 6 * S)], w=.6, op=.6, a=.1)
    # ωμοπλάτες και τα χέρια στα μπράτσα του καθίσματος
    p.line([(ax - 30 * S, ay + 4 * S), (ax - 22 * S, ay + 16 * S), (ax - 24 * S, ay + 30 * S)], w=.9, op=.7, a=.2)
    p.line([(ax + 30 * S, ay + 4 * S), (ax + 22 * S, ay + 16 * S), (ax + 24 * S, ay + 30 * S)], w=.9, op=.7, a=.2)
    for side in (-1, 1):
        p.line([(ax + side * 49 * S, ay + 22 * S), (ax + side * 58 * S, ay + 36 * S), (ax + side * 60 * S, ay + 44 * S)], w=1.6, op=.9, a=.2)
    p.line([(ax - 2 * S, ay - 12 * S), (ax, ay + 10 * S), (ax + 1 * S, ay + 40 * S)], w=.7, op=.45, a=.2)   # ραφή
    # γιακάς
    p.line([(ax - 12 * S, ay - 12 * S), (ax - 6 * S, ay - 4 * S), (ax, ay - 8 * S), (ax + 6 * S, ay - 4 * S), (ax + 12 * S, ay - 12 * S)], w=1.2, op=.8, a=.1)
    # κεφάλι από πίσω, ελαφρά γερμένο προς τα πάνω, προς τη σκηνή
    hx, hy, hr = ax + 1, ay - 34 * S, 19 * S
    head = [(hx + hr * .88 * math.cos(t), hy + hr * math.sin(t)) for t in [i * 2 * math.pi / 22 for i in range(22)]]
    hide(p, head)
    p.line(head, w=2.2, closed=True, a=.15)
    for i in range(19):                               # μαλλιά: πυκνές κάθετες πινελιές, πιο σκούρες στα δεξιά
        xx = hx - hr * .78 + i * hr * .087
        top = hy - hr * math.sqrt(max(0, 1 - ((xx - hx) / (hr * .88)) ** 2)) + 1.5
        p.line([(xx, top), (xx + .6, top + hr * (.9 if i > 9 else .7)), (xx + 1.2, hy + hr * .55)], w=.65 if i < 10 else .85,
               op=.6 if i < 10 else .85, a=.1)
    for i in range(7):
        yy = hy + 2 * S + i * 2.6 * S
        p.line([(hx + 4 * S, yy), (hx + hr * .82, yy + 3 * S)], w=.5, op=.55, a=.05)
    for side in (-1, 1):                              # αυτιά
        p.line(p.arc(hx + side * hr * .9, hy + 2 * S, 3 * S, 5.5 * S, math.pi * (0.5 if side > 0 else -0.5), math.pi * (1.5 if side > 0 else .5), 6), w=1.1, op=.8, a=.05)
    # ράχη του δικού του καθίσματος, μπροστά μας, κρύβει το κάτω μέρος
    seat = [(ax - 56 * S, ay + 62 * S), (ax - 54 * S, ay + 42 * S), (ax, ay + 36 * S), (ax + 54 * S, ay + 42 * S), (ax + 56 * S, ay + 62 * S)]
    hide(p, seat)
    p.line(seat, w=1.8, a=.2)
    for i in range(12):
        xx = ax - 50 * S + i * 9 * S
        p.line([(xx, ay + 44 * S), (xx - 3, ay + 60 * S)], w=.55, op=.55, a=.1)
    # λεπτό φως από τη ράμπα στο περίγραμμα του κεφαλιού και του αριστερού ώμου
    p.group('sk-glow')
    p.line(p.arc(hx, hy, hr * .96, hr * 1.08, math.pi * 1.1, math.pi * 1.55, 8), w=1.2, op=.55, col=OCHRE, a=.1)
    p.line([(ax - 44 * S, ay - 3 * S), (ax - 24 * S, ay - 13 * S), (ax - 10 * S, ay - 15 * S)], w=1.1, op=.45, col=OCHRE, a=.1)
    p.end()
    return ALT


def svg():
    import re
    p = Pen(seed=sum(map(ord, 'ithopoioi-kai-ypokrites')))
    draw(p)
    out = p.svg(ALT)
    # ελαφρύτερο αρχείο: ακέραιες συντεταγμένες, κοινά χαρακτηριστικά στην εξωτερική ομάδα
    out = re.sub(r'd="([^"]*)"', lambda m: 'd="' + re.sub(r'(-?\d+)\.\d', lambda n: str(round(float(n.group(0)))), m.group(1)) + '"', out)
    out = out.replace(' stroke="currentColor" ', ' ').replace(' fill="none" ', ' ').replace(' fill="none"/>', '/>')
    out = out.replace(' opacity="1"', '')
    out = out.replace('<g stroke-linecap="round"', '<g stroke="currentColor" fill="none" stroke-linecap="round"', 1)
    return out


if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'sketches', 'ithopoioi-kai-ypokrites.svg')
    open(out, 'w', encoding='utf-8').write(svg()); print(out)
