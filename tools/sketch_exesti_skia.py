"""Σκίτσο για «Ἔξεστι» (30.11.2026), εκδοχή η «η σκιά και η πόρτα».
Ιδέα: ένας άνθρωπος κρατά ψηλά ένα κλειδί, ικανοποιημένος, με τα μάτια κλειστά, σαν τρόπαιο. Ένα λυχνάρι
στο πάτωμα ρίχνει τη σκιά του στον τοίχο πίσω του, και εκεί η σκιά του κλειδιού πέφτει μέσα στην κλειδαριά
μιας πόρτας που έχει μόλις ανοίξει: μια λεπτή γραμμή φωτός στην ακμή της. Το κλειδί είναι για την πόρτα,
όχι για εκείνον. Ώχρα μόνο το κλειδί, η φλόγα και το φως της χαραμάδας. Καμία λέξη."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pen import Pen, OCHRE

ALT = ('Ένας άνθρωπος στέκεται μπροστά σε μια πόρτα και κρατά ψηλά ένα κλειδί, ικανοποιημένος, '
       'με τα μάτια κλειστά. Ένα λυχνάρι στο πάτωμα ρίχνει τη σκιά του στον τοίχο πίσω του. Στη σκιά το κλειδί '
       'βρίσκεται μέσα στην κλειδαριά της πόρτας, και η πόρτα έχει μόλις ανοίξει: από τη χαραμάδα περνά φως.')

BG = 'var(--bg,#FBF8F2)'
FL = 612                                   # πάτωμα
LX, LY = 54, 596                           # η φλόγα του λυχναριού
PX = -330                                  # κέντρο προβολής (το φως πέφτει λοξά, από αριστερά)
K = 1.25                                   # μεγέθυνση της σκιάς στον τοίχο


def proj(x, y):
    return PX + K * (x - PX), LY + K * (y - LY)


def hide(p, pts):
    p.out.append(f'<path d="{p.smooth(pts, True)}" stroke="none" style="fill:{BG}"/>')


def figure_outline(X):
    """Το περίγραμμα της μορφής, όπως είναι σχεδιασμένη (για τη σκιά)."""
    hx, hy = X + 4, 372
    return [(X - 26, FL), (X - 28, 506), (X - 31, 470), (X - 33, 412), (X - 52, 352), (X - 67, 302), (X - 67, 290),
            (X - 60, 286), (X - 59, 270), (X - 62, 270), (X - 62, 264), (X - 59, 264), (X - 59, 224), (X - 53, 224),
            (X - 53, 230), (X - 39, 230), (X - 39, 235), (X - 44, 235), (X - 44, 240), (X - 39, 240), (X - 39, 246),
            (X - 46, 246), (X - 46, 252), (X - 53, 252), (X - 53, 264), (X - 50, 264), (X - 50, 270), (X - 53, 270),
            (X - 51, 286), (X - 45, 292), (X - 45, 304),
            (X - 36, 352), (X - 16, 398), (X - 6, 394), (hx - 21, hy + 4), (hx - 19, hy - 14), (hx - 8, hy - 23),
            (hx + 8, hy - 23), (hx + 19, hy - 14), (hx + 21, hy + 4), (X + 14, 396), (X + 33, 412), (X + 58, 456),
            (X + 38, 490), (X + 31, 506), (X + 26, FL), (X + 4, FL), (X + 2, 522), (X - 4, 522), (X - 6, FL)]


def straight(pts):
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ' Z'


def svg():
    p = Pen(seed=29)
    X = 318                                    # άξονας της μορφής

    # --- ο τοίχος: αρχιτεκτονική όψη, αχνή (δόμοι, ποδιά, παραστάδες) ----------
    for y in range(140, FL - 40, 52):
        p.line(p.seg(40, y, 1160, y, 18), w=1, op=.16, a=.4)
        off = 0 if (y // 52) % 2 else 90
        for x in range(60 + off, 1160, 180):
            p.line(p.seg(x, y, x, y + 52, 2), w=.8, op=.12, a=.3)
    p.line(p.seg(40, FL - 40, 1160, FL - 40, 18), w=1.4, op=.4, a=.4)        # ποδιά
    for x in (16, 1180):
        p.line(p.seg(x, 100, x, FL, 8), w=1.4, op=.35, a=.4)
    p.line(p.seg(30, FL, 1170, FL, 24), w=2.2, op=.85)                        # πάτωμα

    # --- η πόρτα στον τοίχο: η σκιά του κλειδιού πέφτει μέσα στην κλειδαριά της, και η πόρτα έχει μόλις ανοίξει
    kx, ky = proj(X - 56, 226)                 # η άκρη του κλειδιού στη σκιά
    DL, DR, DT = kx - 196, kx + 52, 70          # αριστερή, δεξιά ακμή, κορυφή
    p.out.append(f'<path d="{straight([(DL, FL - 1), (DL, DT), (DR + 4, DT), (DR + 4, FL - 1)])}" stroke="none" style="fill:{BG}"/>')
    p.line(p.seg(DL, FL, DL, DT, 12), w=1.6, op=.55, a=.4)
    p.line(p.seg(DL, DT, DR, DT, 8), w=1.6, op=.55, a=.4)
    p.line(p.seg(DL + 16, FL - 40, DL + 16, DT + 16, 12), w=1, op=.3, a=.3)
    p.line(p.seg(DL + 16, DT + 16, DR - 16, DT + 16, 8), w=1, op=.3, a=.3)
    p.line(p.seg(DR - 16, DT + 16, DR - 16, FL - 40, 12), w=1, op=.3, a=.3)
    p.line(p.seg(DL + 16, FL - 40, DR - 16, FL - 40, 8), w=1, op=.3, a=.3)
    # η χαραμάδα: λεπτή γραμμή φωτός στην ακμή της πόρτας
    p.out.append(f'<path d="M{DR + 2:.1f} {DT + 1:.1f} L{DR + 2:.1f} {FL - 1:.1f}" stroke="{OCHRE}" stroke-width="3.2" opacity=".9"/>')
    p.out.append(f'<path d="M{DR + 2:.1f} {DT + 1:.1f} L{DR + 2:.1f} {FL - 1:.1f}" stroke="{OCHRE}" stroke-width="14" opacity=".14"/>')
    # η κλειδαριά: πλάκα με βίδες, και από κάτω το πόμολο, για να διαβάζεται ότι είναι πόρτα
    p.out.append(f'<rect x="{kx - 12:.1f}" y="{ky - 12:.1f}" width="42" height="60" rx="7" fill="none" stroke="currentColor" stroke-width="1.4" opacity=".6"/>')
    for yy in (ky - 5, ky + 41):
        p.dot(kx + 9, yy, r=1.6, op=.6)
    p.ring(kx + 9, ky + 74, 7, w=1.6, op=.6, n=14)
    p.line([(kx + 9, ky + 74), (kx - 26, ky + 76)], w=4, op=.6, a=.2)

    # --- η σκιά στον τοίχο ----------------------------------------------------
    # όλη η σκιά σε μία ομάδα με κοινή διαφάνεια, για να μη σκουραίνουν οι επικαλύψεις
    p.out.append('<g opacity=".17" fill="currentColor" stroke="none">')
    sh = [proj(x, y) for x, y in figure_outline(X)]
    p.out.append(f'<path d="{straight(p.wob(sh, .5))}"/>')
    p.out.append('</g>')
    # --- το λυχνάρι στο πάτωμα ------------------------------------------------
    lamp = [(LX - 34, FL - 4), (LX - 26, FL - 16), (LX + 6, FL - 18), (LX + 30, FL - 12), (LX + 36, FL - 6), (LX + 20, FL - 2)]
    p.line(lamp, w=2, closed=True, a=.3)
    p.line(p.arc(LX - 30, FL - 10, 8, 6, math.pi * .5, math.pi * 1.5, 6), w=1.6, a=.2)   # λαβή
    p.line([(LX + 30, FL - 12), (LX + 40, FL - 16), (LX + 38, FL - 8)], w=1.6, a=.2)     # ακροφύσιο
    flame = [(LX + 40, FL - 16), (LX + 34, FL - 30), (LX + 40, FL - 48), (LX + 46, FL - 30)]
    p.out.append(f'<path class="sk-flicker" d="{p.smooth(flame, True)}" fill="{OCHRE}" stroke="none"/>')
    for k, r in enumerate((26, 46, 70)):
        p.ring(LX + 40, FL - 30, r, w=1, op=.35 - k * .1, col=OCHRE, n=28)

    # --- ο άνθρωπος -----------------------------------------------------------
    hx, hy = X + 4, 372
    # πόδια και παπούτσια
    for s in (-1, 1):
        p.line([(X + s * 6, 500), (X + s * 12, 560), (X + s * 14, FL - 6)], w=2.6, a=.4)
        p.line([(X + s * 20, 500), (X + s * 24, 560), (X + s * 24, FL - 6)], w=2.6, a=.4)
        p.line([(X + s * 6, FL - 3), (X + s * 34, FL - 3)], w=3.2, a=.3)
    # σακάκι: όρθιο, στήθος φουσκωμένο
    coat = [(X - 30, 506), (X - 30, 470), (X - 32, 412), (X - 14, 396), (X + 14, 396), (X + 32, 412), (X + 32, 470), (X + 30, 506)]
    hide(p, coat)
    p.line(coat, w=2.8, closed=True, a=.4)
    p.line([(X - 6, 398), (X - 2, 430), (X + 2, 506)], w=1.4, op=.7, a=.3)
    p.line([(X - 14, 398), (X - 20, 420), (X - 4, 436)], w=1.3, op=.75, a=.2)
    p.line([(X + 14, 398), (X + 20, 420), (X + 4, 436)], w=1.3, op=.75, a=.2)
    p.line([(X + 6, 398), (X + 2, 430)], w=1.4, op=.7, a=.3)
    for y in (446, 470, 494):
        p.dot(X + 4, y, r=2.2, op=.8)
    # το αριστερό χέρι στη μέση, αγκώνας προς τα έξω
    p.line([(X + 30, 414), (X + 54, 456), (X + 36, 486)], w=2.6, a=.3)
    p.line([(X + 26, 428), (X + 42, 458), (X + 30, 478)], w=1.6, op=.7, a=.3)
    # το δεξί χέρι σηκωμένο, η γροθιά κρατά το κλειδί
    p.line([(X - 30, 410), (X - 50, 352), (X - 62, 302)], w=2.6, a=.3)
    p.line([(X - 18, 404), (X - 38, 352), (X - 50, 304)], w=1.8, op=.8, a=.3)
    fist = p.arc(X - 56, 296, 11, 10, 0, 2 * math.pi, 14)
    hide(p, fist)
    p.line(fist, w=2.2, closed=True, a=.2)
    # το κλειδί, παλιό και βαρύ: λαβή με διακοσμημένο χαλκά, κολάρο, στέλεχος, δόντι με εγκοπές
    kx0 = X - 56
    p.out.append('<g>')
    shaft = [(kx0 - 3, 286), (kx0 - 3, 224), (kx0 + 3, 224), (kx0 + 3, 286)]
    p.out.append(f'<path d="{straight(shaft)}" fill="{OCHRE}" stroke="currentColor" stroke-width="1.2"/>')
    collar = [(kx0 - 6, 270), (kx0 + 6, 270), (kx0 + 6, 264), (kx0 - 6, 264)]
    p.out.append(f'<path d="{straight(collar)}" fill="{OCHRE}" stroke="currentColor" stroke-width="1.2"/>')
    bit = [(kx0 + 3, 230), (kx0 + 17, 230), (kx0 + 17, 235), (kx0 + 12, 235), (kx0 + 12, 240), (kx0 + 17, 240),
           (kx0 + 17, 246), (kx0 + 10, 246), (kx0 + 10, 252), (kx0 + 3, 252)]
    p.out.append(f'<path d="{straight(bit)}" fill="{OCHRE}" stroke="currentColor" stroke-width="1.2"/>')
    # η λαβή κάτω από τη γροθιά: διπλός χαλκάς
    p.ring(kx0, 315, 9, w=4.2, col=OCHRE, n=18)
    p.ring(kx0, 315, 11, w=1, n=18)
    p.ring(kx0, 315, 7, w=1, n=16)
    p.out.append('</g>')
    # λαιμός, κεφάλι με το πηγούνι ψηλά, μάτια μισόκλειστα, ικανοποίηση
    p.line([(X - 6, 396), (X - 4, 390)], w=2, a=.1); p.line([(X + 12, 396), (X + 12, 390)], w=2, a=.1)
    p.out.append(f'<g transform="rotate(-10 {X + 3} 394)">')
    head = p.arc(hx, hy, 21, 24, 0, 2 * math.pi, 26)
    hide(p, head)
    p.line(head, w=2.8, closed=True, a=.3)
    p.line(p.arc(hx, hy - 12, 20, 13, math.pi * 1.05, math.pi * 1.95, 9), w=2.2, op=.85, a=.2)   # μαλλιά
    for s in (-1, 1):
        p.line(p.arc(hx + s * 8, hy - 2, 5, 2.5, 0, math.pi, 6), w=1.6, a=.05)                    # κλειστά βλέφαρα
    p.line([(hx + 1, hy + 1), (hx + 3, hy + 7), (hx, hy + 8)], w=1.4, op=.8, a=.05)
    p.line(p.arc(hx + 1, hy + 11, 6, 3, .2, math.pi - .2, 6), w=1.6, a=.05)                       # χαμόγελο
    p.line([(hx - 21, hy + 2), (hx - 25, hy + 6), (hx - 21, hy + 10)], w=1.6, a=.05)              # αυτί

    p.out.append('</g>')
    return p.svg(ALT)


if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/sk/skia.svg'
    open(out, 'w', encoding='utf-8').write(svg())
    print(out)
