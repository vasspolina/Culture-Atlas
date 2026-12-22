"""Manege Central Exhibition Hall, Isaakievskaya ploshchad 1, St Petersburg: the Horse Guards Riding Hall
(Giacomo Quarenghi, 1804-1807; converted to an exhibition hall 1977).

Sources: OpenStreetMap's multipolygon for the building (relation 11284410, "Манеж", historic=riding_hall), which gives
the plan: about 139 m long and 32 m wide, with a shallow projection on the side to ulitsa Yakubovicha; the covered
walkway and terrace walls mapped in front of the east end, and the two Dioscuri statues on their plinths at its corners.
Russian Wikipedia ("Конногвардейский манеж"): an eight-column Doric portico, iron roof. The photograph
"Konnogvardeysky manege in SPB.jpg" (Wikimedia Commons), taken from the square: a deep portico of eight columns with a
second column behind each corner, a low wide pediment the full width of the hall, and the long flank with arched
windows under one gabled roof of the same pitch. No published heights were found: the columns (about 10.7 m on a 1.8 m
stylobate), the entablature top (15 m), the ridge (20.5 m) and the portico depth (12 m) are estimated from that
photograph against people and the plan's width.

`along` runs east-north-east (bearing 59) from the hall's west end towards St Isaac's Square and the portico;
`out` runs square to it, towards ulitsa Yakubovicha (south-south-east). The north-west long wall is at out = -29.1.
"""


def draw(h):
    s = h.site(59.044, 59.9335626, 30.3015019)
    part = h.part
    n0, s0 = -29.1, 2.2          # the long walls
    p = []
    # The hall: one long gabled volume, eaves at 15 m, the ridge at 20.5 m.
    p.append(part(s.box(0, 127, n0, s0), 0, 20.5, 5.5, 'gabled'))
    # The south wall steps out slightly towards the east end, and a shallow projection in the middle of that side.
    p.append(part(s.box(80, 127, s0, 3.3), 0, 15.0))
    p.append(part(s.box(62.5, 80, s0, 5.8), 0, 15.5))
    # The portico on St Isaac's Square: terrace, stylobate, columns, entablature and the full-width pediment.
    p.append(part(s.box(139, 144, n0, 3.3), 0, 1.2))
    p.append(part(s.ring([(141, -27.5), (143.5, -27.5), (143.5, -24.5), (141, -24.5)]), 1.2, 4.0))
    p.append(part(s.ring([(141, -1.5), (143.5, -1.5), (143.5, 1.5), (141, 1.5)]), 1.2, 4.0))
    p.append(part(s.box(127, 139.5, n0, 3.3), 0, 1.8))
    w = 3.3 - n0
    for i in range(8):
        o = n0 + 0.9 + i * (w - 1.8) / 7
        p.append(part(s.circle(138.2, o, 0.7, 12), 1.8, 12.5))
    for o in (n0 + 0.9, 3.3 - 0.9):
        p.append(part(s.circle(133.2, o, 0.7, 12), 1.8, 12.5))
    p.append(part(s.box(127, 139.2, n0, 3.3), 12.5, 15.0))
    p.append(part(s.box(127, 139.2, n0, 3.3), 15.0, 20.5, 5.5, 'gabled'))
    # The ground it covers, as OpenStreetMap outlines it.
    pts = [(0, 2.2), (0, n0), (124.0, n0), (139.1, n0), (139.1, 3.2), (123.6, 3.3), (80, 3.3), (80, 5.8),
           (62.5, 5.8), (62.5, 2.2)]
    o = s.ring(pts)
    # Its mark: the pediment over eight columns on the steps.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from St Isaac's Square, a little from the south: the portico and the flank on ulitsa Yakubovicha.
    return {'o': [o], 'p': p, 'v': 262, 'g': mark}
