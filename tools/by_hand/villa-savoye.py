"""Villa Savoye, 82 rue de Villiers, Poissy (Le Corbusier and Pierre Jeanneret, 1928-1931).

From the Wikipedia article (the plan is a square of sixteen bays on a 4.75 m grid, extended on two sides by
cantilevers; the salon faces south-east, the kitchen and service terrace south-west), the photograph from the south lawn
in that article ("VillaSavoye.jpg": the box on thin pilotis, the ribbon windows, the green service walls set back under
it, the curved screens of the solarium on the roof) and Esri satellite imagery (the screens stand on the north-west half
of the roof). The footprint is OpenStreetMap's (way 38327851, "Villa Savoye"): 18.7 m by 21.4 m, which matches the
published grid (4 x 4.75 m = 19 m, plus the cantilevers). The heights are estimated from the photograph against that
grid: pilotis to the underside of the box at 3.2 m, the box with its parapet to 6.9 m, the solarium screens to about
9.6 m and 10.2 m. The set-back of the glazed ground floor and the screens' exact places are estimates.
`along` runs along the north-west (entrance) facade from the west corner to the north corner; `out` runs from that
facade towards the south-east; the box covers along 0 to 18.7, out 0 to 21.4.
"""
import math


def draw(h):
    s = h.site(54.6, 48.9244593, 2.0280922)
    part = h.part
    A, O = 18.7, 21.4
    p = []
    # The ground floor: glazed and set back, its north-west end curved to the turning circle of a car.
    r, ca, co = 7.85, A / 2, 10.85
    pts = [(ca + r * math.cos(math.radians(t)), co + r * math.sin(math.radians(t))) for t in range(180, 361, 10)]
    pts += [(ca + r, 19.9), (ca - r, 19.9)]
    p.append(part(s.ring(pts), 0, 3.0))
    # The pilotis: round columns on the 4.75 m grid round the edge, the box cantilevered past them on two sides.
    cols_a = [0.3, 4.75, 9.35, 13.95, 18.4]
    cols_o = [1.2, 5.95, 10.7, 15.45, 20.2]
    for a in cols_a:
        for o in cols_o:
            if a in (0.3, 18.4) or o in (1.2, 20.2):
                p.append(part(s.circle(a, o, 0.17, 8), 0, 3.2))
    # The box of the main floor, ribbon windows all round, the roof terrace inside its parapet.
    p.append(part(s.box(0, A, 0, O), 3.2, 6.9))
    # The solarium on the roof: a low curved-ended screen with its window, and the taller half-drum beside it.
    p.append(part(s.box(1.5, 8.5, 3.0, 3.4), 6.9, 9.6))
    p.append(part(s.circle(1.5, 4.2, 1.2, 12), 6.9, 9.6))
    p.append(part(s.arc(12.0, 5.8, 2.6, 3.0, 150, 390), 6.9, 10.2))
    o = s.box(0, A, 0, O)
    mark = ['...#####...',
            '.########..',
            '...........',
            '###########',
            '#.........#',
            '#.#######.#',
            '#.........#',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#..#..#..#']
    # Seen from the south lawn as in the photograph: the camera looks north at the south corner.
    return {'o': [o], 'p': p, 'v': 10, 'g': mark}
