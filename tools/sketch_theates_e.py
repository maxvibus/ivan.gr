"""Σκίτσο για «Ηθοποιοί και υποκριτές, σκηνοθέτες και θεατές» (28.11.2026, κατά την περιγραφή του Ιβάν).
Η θέση ανάποδα: οι θεατές κάθονται πάνω στη σκηνή, σε κερκίδες, κάτω από την αψίδα και τις αυλαίες,
και κοιτάζουν προς τα κάτω. Στην άδεια πλατεία, ανάμεσα στις σειρές των καθισμάτων, κάθεται μόνος
ο ηθοποιός, με την πλάτη προς εμάς, και τους κοιτάζει. Ύφος σχεδόν χαρακτικού: σκιές με πυκνές
παράλληλες και διασταυρούμενες γραμμές, η σκηνή φωτεινή, η πλατεία σκοτεινή. Ώχρα μόνο τα φώτα της ράμπας."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pen import Pen, OCHRE

ALT = ('Ένα θέατρο ανάποδα. Πάνω στη σκηνή, κάτω από την αψίδα και τις μαζεμένες αυλαίες, '
       'στέκεται ένα μπουλούκι κόσμου, όλοι σε προφίλ, στραμμένοι προς έναν τάφο με σταυρό και καντήλι. '
       'Μπροστά στον τάφο ένας διαβάζει φωναχτά από ένα χαρτί· πίσω του περιμένουν στην ουρά άλλοι, '
       'ο καθένας με το δικό του χαρτί. Στην άδεια, σκοτεινή πλατεία κάθεται μόνος ο ηθοποιός, '
       'με την πλάτη προς τη σκηνή, και γυρίζει το κεφάλι πάνω από τον ώμο του να κοιτάξει εμάς.')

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


def profile(p, x, base, s=1.0, kind=0, arm='down'):
    """Όρθια μορφή σε προφίλ, στραμμένη δεξιά, προς τον τάφο. Χαρακτικό: σκιά στην πλάτη, μαλλιά με καμπύλες.
    arm: 'down' τα χέρια κάτω, 'paper' κρατά το χαρτί του στο στήθος, 'read' το κρατά ψηλά και διαβάζει."""
    H = 112 * s
    top = base - H
    r = 10 * s
    hx, hy = x + 2 * s, top + r
    # παλτό: μπροστινή και πίσω γραμμή
    front = [(x + 4 * s, top + 22 * s), (x + 9 * s, top + 34 * s), (x + 10 * s, top + 56 * s), (x + 12 * s, top + 84 * s)]
    back = [(x - 8 * s, top + 21 * s), (x - 12 * s, top + 34 * s), (x - 12 * s, top + 60 * s), (x - 13 * s, top + 84 * s)]
    body = back[::-1] + [(x - 4 * s, top + 19 * s)] + front
    hide(p, body + [(x, top + 86 * s)])
    p.line(front, w=1.5, a=.15)
    p.line(back, w=1.5, a=.15)
    p.line([(x - 13 * s, top + 84 * s), (x + 12 * s, top + 84 * s)], w=1.2, op=.8, a=.1)
    for i in range(12):                               # σκιά στην πλάτη
        yy = top + (26 + i * 4.8) * s
        p.line([(x - 11 * s, yy), (x - 3 * s, yy + 4 * s)], w=.5, op=.6, a=.05)
    # πόδια και παπούτσια προς τα δεξιά
    for dx in (-4, 3):
        p.line([(x + dx * s, top + 84 * s), (x + dx * s, base - 3 * s), (x + (dx + 8) * s, base - 1 * s)], w=1.3, op=.95, a=.08)
    # κεφάλι σε προφίλ: σβέρκος, μέτωπο, μύτη, πηγούνι
    head = [(hx - r * .9, hy + 2 * s), (hx - r * .95, hy - 4 * s), (hx - r * .6, hy - r * .95), (hx, hy - r * 1.05),
            (hx + r * .7, hy - r * .8), (hx + r * .95, hy - 3 * s), (hx + r * 1.25, hy + 2 * s), (hx + r * .95, hy + 4 * s),
            (hx + r * 1.0, hy + 6 * s), (hx + r * .8, hy + 9 * s), (hx + r * .2, hy + r * 1.05), (hx - r * .4, hy + r * .9)]
    hide(p, head)
    p.line(head, w=1.4, closed=True, a=.05)
    p.line([(hx + r * .45, hy - 1.5 * s), (hx + r * .7, hy - 1.5 * s)], w=.8, op=.85, a=.02)    # μάτι
    p.line(p.arc(hx - r * .15, hy + 1 * s, 2.4 * s, 3.4 * s, math.pi * .5, math.pi * 1.5, 6), w=.8, op=.7, a=.02)  # αυτί
    if kind in (0, 1):                                # μαλλιά: καμπύλες στο πίσω και πάνω μέρος
        for k in range(5):
            p.line(p.arc(hx - 1 * s, hy - 1 * s + k * .5 * s, r * (.95 - k * .08), r * (1.05 - k * .1), math.pi * .75, math.pi * 1.6, 10),
                   w=.6, op=.8, a=.04)
        if kind == 1:                                 # κότσος
            p.line(p.arc(hx - r * 1.05, hy - r * .4, r * .32, r * .3, 0, 2 * math.pi, 10), w=1, op=.85, a=.04)
    else:                                             # φαλάκρα, λίγα μαλλιά στον σβέρκο
        for k in range(4):
            yy = hy + (k - 1) * 2.2 * s
            p.line([(hx - r * .92, yy), (hx - r * .6, yy + 1)], w=.6, op=.75, a=.03)
    p.line([(hx - 3 * s, hy + r * .95), (hx - 3 * s, top + 20 * s)], w=.9, op=.8, a=.04)          # σβέρκος
    p.line([(hx + 3 * s, hy + r * 1.0), (x + 4 * s, top + 21 * s)], w=.9, op=.8, a=.04)           # λαιμός
    # χέρι
    sx, sy = x - 1 * s, top + 24 * s
    if arm == 'down':
        p.line([(sx, sy), (x + 2 * s, top + 46 * s), (x + 4 * s, top + 64 * s)], w=1.2, op=.85, a=.08)
    else:
        if arm == 'paper':
            ex, ey, hx2, hy2 = x + 4 * s, top + 46 * s, x + 16 * s, top + 42 * s
            pw, ph, px, py = 12 * s, 17 * s, x + 15 * s, top + 33 * s
        else:
            ex, ey, hx2, hy2 = x + 8 * s, top + 40 * s, x + 24 * s, top + 26 * s
            pw, ph, px, py = 20 * s, 30 * s, x + 22 * s, top + 8 * s
        p.line([(sx, sy), (ex, ey), (hx2, hy2)], w=1.2, op=.9, a=.06)
        pts = [(px, py), (px + 6 * s, py - 2 * s), (px + 6 * s, py + ph - 2 * s), (px, py + ph)]
        if arm == 'read':                             # φύλλο ανοιχτό, γερμένο προς τον τάφο
            pts = [(px, py), (px + pw * .75, py - 4 * s), (px + pw * .75, py + ph - 4 * s), (px, py + ph)]
        d = 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in pts) + ' Z'
        p.out.append(f'<path d="{d}" stroke="currentColor" stroke-width="1.2" stroke-linejoin="miter" style="fill:{BG}"/>')
        if arm == 'paper':                            # διπλωμένο χαρτί: μια πτυχή στη μέση
            p.line([(px + 1.5 * s, py + ph * .5 - .5 * s), (px + 2.5 * s, py + ph * .5 - 1 * s)], w=.5, op=.7, a=.01)
        if arm == 'read':
            for i in range(4):
                yy = py + 4 * s + i * 4.5 * s
                p.line([(px + 2 * s, yy), (px + pw * .68, yy - 3.5 * s)], w=.5, op=.7, a=.02)
            # το στόμα ανοιχτό, και δυο γραμμούλες φωνής προς τον τάφο
            p.line([(hx + r * .85, hy + 6.5 * s), (hx + r * 1.05, hy + 7 * s)], w=.8, op=.9, a=.02)
            for k in range(2):
                p.line(p.arc(px + pw * .75 + 6 * s + k * 7 * s, hy + 4 * s, 4 * s + k * 3 * s, 7 * s + k * 4 * s,
                             -math.pi * .35, math.pi * .35, 6), w=.8, op=.55, a=.05)


def tomb(p, x, base):
    """Ο τάφος: πλάκα στο πάτωμα, όρθια μαρμάρινη στήλη με σταυρό, καντήλι που φέγγει."""
    slab = [(x - 58, base), (x - 52, base - 14), (x + 52, base - 14), (x + 58, base)]
    hide(p, slab + [(x + 58, base + 2), (x - 58, base + 2)])
    p.line(slab, w=1.8, a=.3)
    for i in range(14):
        xx = x + 8 + i * 3.4
        p.line([(xx, base - 12), (xx + 4, base - 1)], w=.5, op=.5, a=.1)
    st = [(x - 24, base - 14), (x - 24, base - 92), (x - 16, base - 102), (x + 16, base - 102), (x + 24, base - 92), (x + 24, base - 14)]
    hide(p, st)
    p.line(st, w=1.9, a=.25)
    for i in range(20):                               # σκιά στη δεξιά πλευρά της στήλης
        yy = base - 96 + i * 4.1
        p.line([(x + 10, yy), (x + 22, yy + 4)], w=.5, op=.6, a=.06)
    p.line(p.seg(x, base - 124, x, base - 102, 3), w=2.2, a=.12)          # σταυρός
    p.line(p.seg(x - 10, base - 116, x + 10, base - 116, 3), w=2.2, a=.12)
    for k, (w0, y0) in enumerate(((22, 78), (26, 70), (18, 62))):           # αχνή επιγραφή
        p.line([(x - 15, base - y0), (x - 15 + w0, base - y0)], w=.7, op=.55, a=.1)
    p.group('sk-glow')                                # καντήλι μπροστά στη στήλη
    p.line(p.arc(x + 38, base - 22, 5, 7, 0, 2 * math.pi, 10), w=1.2, col=OCHRE, a=.1)
    p.line([(x + 38, base - 30), (x + 40, base - 36), (x + 38, base - 41)], w=.9, op=.7, col=OCHRE, a=.1)
    p.end()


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

    # --- πάνω στη σκηνή: μπουλούκι κόσμου, όλοι σε προφίλ, στραμμένοι προς τον τάφο ---------
    import random
    rr = random.Random(28)
    floor = 428
    p.out.append('<g transform="translate(600 428) scale(1.45) translate(-600 -428)">')
    # πίσω σειρές του πλήθους: πιο ψηλά στη σκηνή, μικρότερες, πιο αχνές
    for dy, sc, x0, x1, n, op in ((-34, .8, 352, 640, 12, .75), (-18, .9, 350, 620, 10, .88)):
        xs = sorted(x0 + (x1 - x0) * rr.random() for _ in range(n))
        for x in xs:
            p.out.append(f'<g transform="translate({x:.0f} {floor + dy}) scale({sc}) translate({-x:.0f} {-floor})" opacity="{op}">')
            profile(p, x, floor, s=rr.uniform(.94, 1.06), kind=rr.choice((0, 0, 1, 2)), arm='down')
            p.out.append('</g>')
    # μπροστινή σειρά του πλήθους, πυκνή, σαν μπουλούκι
    for x in (352, 378, 406, 432, 460, 486, 514, 540):
        profile(p, x + rr.uniform(-5, 5), floor + rr.uniform(-1, 1), s=rr.uniform(.96, 1.05), kind=rr.choice((0, 1, 2)), arm='down')
    # η ουρά πίσω από αυτόν που διαβάζει, ο καθένας με το χαρτί του
    for i, x in enumerate((580, 620, 660)):
        profile(p, x, floor, s=1.02, kind=(1, 0, 2)[i], arm='paper')
    # ο τάφος και αυτός που διαβάζει μπροστά του
    tomb(p, 788, floor)
    profile(p, 712, floor, s=1.08, kind=0, arm='read')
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

    # --- ο ηθοποιός, καθιστός, κοιτάζει τη σκηνή και γυρίζει προς εμάς -------------------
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
    # το κεφάλι γυρίζει πάνω από τον αριστερό ώμο: ο λαιμός στρίβει, κι εκείνος κοιτάζει εμάς
    hx, hy, hr = ax - 23 * S, ay - 44 * S, 18 * S
    # ο ώμος που σηκώνεται με τη στροφή
    sh = [(ax - 50 * S, ay + 10 * S), (ax - 46 * S, ay - 6 * S), (ax - 34 * S, ay - 15 * S), (ax - 16 * S, ay - 18 * S), (ax - 2 * S, ay - 14 * S)]
    hide(p, sh + [(ax, ay + 10 * S)])
    p.line(sh, w=2.4, a=.2)
    # λαιμός στριμμένος: δύο περιγράμματα και ο τένοντας που τεντώνεται διαγώνια
    neck_l = [(hx - 8 * S, hy + 14 * S), (hx - 6 * S, ay - 20 * S), (ax - 30 * S, ay - 13 * S)]
    neck_r = [(hx + 11 * S, hy + 11 * S), (ax - 2 * S, ay - 20 * S), (ax + 8 * S, ay - 11 * S)]
    hide(p, neck_l + list(reversed(neck_r)))
    p.line(neck_l, w=1.6, op=.95, a=.08)
    p.line(neck_r, w=1.6, op=.95, a=.08)
    p.line([(hx + 9 * S, hy + 8 * S), (hx + 6 * S, ay - 24 * S), (ax - 16 * S, ay - 12 * S)], w=1.2, op=.85, a=.05)   # τένοντας
    for i in range(6):                               # σκιά στη μεριά του σβέρκου
        t = i / 6
        x0 = hx + 11 * S + (ax - 2 * S - hx - 11 * S) * t
        y0 = hy + 11 * S + (ay - 20 * S - hy - 11 * S) * t
        p.line([(x0, y0), (x0 - 6 * S, y0 + 2 * S)], w=.5, op=.6, a=.04)
    # γιακάς, στριμμένος μαζί
    p.line([(ax - 24 * S, ay - 10 * S), (ax - 14 * S, ay - 4 * S), (ax - 6 * S, ay - 9 * S), (ax + 2 * S, ay - 4 * S), (ax + 10 * S, ay - 11 * S)], w=1.2, op=.85, a=.08)
    # κεφάλι σε τρία τέταρτα, το πρόσωπο προς εμάς
    head = [(hx + hr * .86 * math.cos(t), hy + hr * (1.06 if math.sin(t) > 0 else 1) * math.sin(t)) for t in [i * 2 * math.pi / 24 for i in range(24)]]
    hide(p, head)
    p.line(head, w=2.2, closed=True, a=.12)
    # μαλλιά στο πάνω και στο πίσω μέρος (δεξιά μας, προς τη σκηνή)
    for i in range(14):
        xx = hx - hr * .55 + i * hr * .1
        top = hy - hr * math.sqrt(max(0, 1 - ((xx - hx) / (hr * .86)) ** 2)) + 1.5
        ln = hr * (.26 + .8 * max(0, i - 7) / 6)
        p.line([(xx, top), (xx + .8, top + ln)], w=.7 if i < 8 else .9, op=.65 if i < 8 else .85, a=.08)
    p.line(p.arc(hx + hr * .62, hy + 3 * S, 2.8 * S, 5 * S, -math.pi * .5, math.pi * .5, 6), w=1.1, op=.8, a=.04)   # αυτί
    # φρύδια: το ένα σηκωμένο
    p.line([(hx - 12 * S, hy - 4 * S), (hx - 6 * S, hy - 5.5 * S)], w=1.3, op=.95, a=.04)
    p.line([(hx - 1 * S, hy - 8 * S), (hx + 3 * S, hy - 9 * S), (hx + 6 * S, hy - 7 * S)], w=1.3, op=.95, a=.04)
    # μάτια στραμμένα έξω από την εικόνα, πάνω μας
    for ex in (hx - 9 * S, hx + 2 * S):
        p.line(p.arc(ex, hy - .5 * S, 3 * S, 1.8 * S, math.pi, 2 * math.pi, 6), w=.9, op=.85, a=.03)
        p.dot(ex - .6 * S, hy + .2 * S, r=1.3 * S)
    # μύτη και το στραβό μισοχαμόγελο
    p.line([(hx - 3 * S, hy), (hx - 5.5 * S, hy + 6.5 * S), (hx - 2 * S, hy + 7.5 * S)], w=1.1, op=.85, a=.04)
    p.line([(hx - 9 * S, hy + 11.5 * S), (hx - 3 * S, hy + 12.5 * S), (hx + 2 * S, hy + 10 * S)], w=1.2, op=.9, a=.04)
    for i in range(7):                               # σκιά στο πίσω κεφάλι
        yy = hy - 3 * S + i * 2.6 * S
        p.line([(hx + 7 * S, yy), (hx + hr * .78, yy + 3 * S)], w=.5, op=.55, a=.04)
    # ράχη του δικού του καθίσματος, μπροστά μας, κρύβει το κάτω μέρος
    seat = [(ax - 56 * S, ay + 62 * S), (ax - 54 * S, ay + 42 * S), (ax, ay + 36 * S), (ax + 54 * S, ay + 42 * S), (ax + 56 * S, ay + 62 * S)]
    hide(p, seat)
    p.line(seat, w=1.8, a=.2)
    for i in range(12):
        xx = ax - 50 * S + i * 9 * S
        p.line([(xx, ay + 44 * S), (xx - 3, ay + 60 * S)], w=.55, op=.55, a=.1)
    # ο αριστερός βραχίονας περασμένος πάνω από τη ράχη του καθίσματος, όπως όταν γυρίζεις πίσω
    sleeve = [(ax - 44 * S, ay + 4 * S), (ax - 49 * S, ay + 24 * S), (ax - 45 * S, ay + 35 * S), (ax - 16 * S, ay + 36 * S),
              (ax - 16 * S, ay + 43 * S), (ax - 48 * S, ay + 44 * S), (ax - 56 * S, ay + 34 * S), (ax - 54 * S, ay + 10 * S)]
    hide(p, sleeve)
    p.line(sleeve, w=1.8, a=.12, closed=True)
    for i in range(7):
        xx = ax - 42 * S + i * 4 * S
        p.line([(xx, ay + 39 * S), (xx - 2 * S, ay + 45 * S)], w=.55, op=.6, a=.04)
    hand = [(ax - 15 * S, ay + 37 * S), (ax - 6 * S, ay + 38 * S), (ax - 3 * S, ay + 44 * S), (ax - 6 * S, ay + 52 * S),
            (ax - 11 * S, ay + 53 * S), (ax - 14 * S, ay + 46 * S)]
    hide(p, hand)
    p.line(hand, w=1.5, a=.08, closed=True)
    for k in range(3):
        p.line([(ax - 11 * S + k * 2.6 * S, ay + 46 * S), (ax - 11 * S + k * 2.6 * S, ay + 51.5 * S)], w=.7, op=.7, a=.03)
    # λεπτό φως από τη ράμπα στο περίγραμμα του κεφαλιού και του αριστερού ώμου
    p.group('sk-glow')
    p.line(p.arc(hx, hy, hr * .9, hr * 1.06, math.pi * 1.5, math.pi * 1.95, 8), w=1.2, op=.55, col=OCHRE, a=.1)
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
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'sketches', 'ithopoioi-kai-ypokrites-e.svg')
    open(out, 'w', encoding='utf-8').write(svg()); print(out)
