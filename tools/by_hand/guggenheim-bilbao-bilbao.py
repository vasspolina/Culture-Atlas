"""Guggenheim Museum Bilbao, Abandoibarra (Frank Gehry, 1993 to 1997).

OpenStreetMap outlines the whole building well and maps its western and central cluster as 20 parts with believable
heights (the blocks and petals from 9.6 to 28.8 m, the titanium petals rising to the atrium), so those are kept. It maps
nothing east of the atrium, and its atrium stops at 41.6 m. Added here, inside the mapped outline: the long boat-shaped
gallery that runs east along the river, stepped to a rounded back; its low tail under the La Salve bridge; the tower
beyond the bridge; and the atrium "flower" raised and capped with stepped petals. Sources: a view from the La Salve
bridge (Wikimedia Commons, "Guggenheim-bilbao-jan05.jpg") and the museum's own figures. Published: the atrium, 50 m
and more above the river (the museum's site gives 55 m); the boat gallery, more than 120 m long with its tail (drawn about 85 m on the mapped outline, plus the tail) and about 30 m wide. Estimated
from the photograph: the gallery's height (22 m at its western shoulder, falling east), the tower (45 m), and the
petals' sizes. `along` runs east, down the river front; `out` runs south, away from the river towards the city.
"""


def draw(h):
    s = h.site(90)                       # along = metres east of the pin, out = metres south
    part = h.part

    def ring(pts):                       # corners as (east, north) of the pin
        return s.ring([(e, -n) for e, n in pts])

    def shrink(pts, f, de=0, dn=0):
        cx, cy = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        return [(cx + (x - cx) * f + de, cy + (y - cy) * f + dn) for x, y in pts]

    # What is mapped, with the atrium's two tallest parts raised to the published height.
    p = []
    for q in h.mapped['p']:
        q = list(q)
        if q[2] == 35.2:
            q[2] = 41.0
        elif q[2] == 41.6:
            q[2] = 47.0
        p.append(q)
    # The flower: petals that lean out over the river side and the city side, and the glazed crown, to 50 m.
    p.append(part(s.circle(47, 40, 9.5, 16), 24, 44))
    p.append(part(s.circle(33, 30, 8.5, 16), 27, 43))
    p.append(part(s.circle(56, 22, 8.0, 16), 29, 45))
    p.append(part(s.circle(45, 30, 5.0, 12), 47, 50))
    # The boat gallery: the mapped outline east of the atrium, stepped in to a rounded back that falls eastwards.
    boat = [(58, 32), (71, 33), (83, 34), (96, 33), (109, 29), (131, 20), (145, 15),
            (136, -8), (126, -7), (110, -2), (102, -2), (95, 0), (80, 3), (62, 6)]
    p.append(part(ring(boat), 0, 11))
    p.append(part(ring(shrink(boat, 0.86, -5)), 11, 16))
    p.append(part(ring(shrink(boat, 0.68, -11)), 16, 20))
    p.append(part(ring(shrink(boat, 0.45, -18)), 20, 22.5))
    # Its tail under the bridge, low, and the foot of the tower beyond.
    tail = [(131, 20), (145, 15), (150, 22), (147, 25), (147, 32), (149, 39), (156, 36), (160, 33), (163, 28), (164, 19),
            (169, 11), (172, 8), (176, 15), (187, 8), (183, 3), (190, -2), (193, -7), (194, -12), (192, -20), (180, -16),
            (162, -12), (136, -8)]
    p.append(part(ring(tail), 0, 9))
    # The tower: a tall leaning stack on the far side of the bridge.
    tower = [(168, 6), (184, 5), (192, -6), (191, -18), (179, -15), (167, -9)]
    p.append(part(ring(tower), 9, 26))
    p.append(part(ring(shrink(tower, 0.8, -2, 1)), 26, 37))
    p.append(part(ring(shrink(tower, 0.6, -4, 2)), 37, 45))
    # Its mark: from across the river, the tower, the long gallery and the flower over the blocks.
    mark = ['.......#.#.',
            '......####.',
            '#....######',
            '#....######',
            '##..#######',
            '###########',
            '###########']
    # Seen from the far bank of the Nervion: the camera looks south at the river front.
    return {'o': h.mapped['o'], 'p': p, 'v': 180, 'g': mark}
