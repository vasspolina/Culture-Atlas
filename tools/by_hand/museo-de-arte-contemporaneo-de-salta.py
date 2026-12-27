"""Museo de Arte Contemporaneo de Salta (MAC), Zuviria 90, on the corner of Plaza 9 de Julio.

A corner building of two high storeys with rusticated arches along the plaza, balconies above them, a cut corner with a
glazed balcony, and a tiled roof behind a balustrade set with round-headed dormers and a larger pediment at mid-front and
corner. The tall white theatre next door is not part of it.

Measured: the plan, from Esri's aerial views of 2018, 2023 and today (OpenStreetMap does not map the building): 22 m along
Zuviria, then the cut corner. Heights are scaled from a square-on photograph of the plaza front by that length: ground
floor 6.5 m, cornice 12.7 m, roof 14.8 m, pediments 15.4 m.
Estimated: the wing on Calle Espana stops here at the wall that divides the roof, 19 m from the corner; the roofs carry on
beyond it under the same balustrade, and whether the museum uses that part is not known. The lower roofs in the court.
Seen: the plaza front by day and night, the corner, the aerial views. Not seen: the Espana side from the street.

`along` runs north up Zuviria from the theatre, `out` runs east, into the block.
"""


def draw(h):
    s = h.site(5.9, -24.7888285 - 11.9 / 111320, -65.4095218 - 7.5 / 101060)
    part, box = h.part, s.box
    p = []
    # Ground floor: the open arcade on the plaza, its piers, the shops and hall behind.
    p.append(part(s.ring([(0, 3), (20.6, 3), (23, 5.2), (23, 19.4), (19.3, 19.4), (19.3, 6.6), (0, 6.6)]), 0, 5.4))
    p.append(part(s.ring([(23, 6), (26.3, 6), (26.2, 19.4), (23, 19.4)]), 0, 5.4))
    for i in range(8):
        a = .45 + i * 3.05
        p.append(part(box(a - .45, a + .45, 0, 1), 0, 5.4))
    p.append(part(s.ring([(26.3, 3.5), (26.3, 6), (25.3, 6), (25, 3.2)]), 0, 5.4))
    # The main floor, corner cut, with its long balcony and the glazed bay on the corner.
    p.append(part(s.ring([(0, 0), (22.4, 0), (26.3, 3.5), (26.2, 19.4), (19.3, 19.4), (19.3, 6.6), (0, 6.6)]), 5.4, 12.7))
    p.append(part(box(6.4, 15.6, -.9, 0), 6.3, 7.5))
    for a in (1.9, 4.9, 17.2, 20.2):
        p.append(part(box(a - 1, a + 1, -.8, 0), 6.3, 7.5))

    def corner(t0, t1, d0, d1):      # along the cut corner (0 to 5.2 m), and out from it
        ux, uy = 3.9 / 5.24, 3.5 / 5.24
        q = lambda t, d: (22.4 + t * ux + d * uy, t * uy - d * ux)
        return s.ring([q(t0, d0), q(t1, d0), q(t1, d1), q(t0, d1)])
    p.append(part(corner(1, 4.2, 0, 1), 6.3, 11.4))
    # The balustrade line, the dormers, the pediments.
    p.append(part(s.ring([(0, 0), (22.4, 0), (26.3, 3.5), (26.2, 19.4), (25.8, 19.4), (25.9, 3.7), (22.2, .4), (0, .4)]), 12.7, 13.6))
    for a in (1.9, 4.9, 7.9, 14.1, 17.2, 20.2):
        p.append(part(box(a - .6, a + .6, .1, 1.6), 12.7, 14.3))
    for o in (6.2, 9.2, 12.2, 15.2, 18):
        p.append(part(box(24.7, 26.1, o - .6, o + .6), 12.7, 14.3))
    p.append(part(box(9.6, 12.4, 0, 1.2), 12.7, 15.4))
    p.append(part(corner(1, 4.2, -1, 0), 12.7, 15.4))
    # The tiled roof, falling to both streets.
    p.append([[s.ring([(0, .5), (22, .5), (22.6, 1.1), (19.3, 6.6), (0, 6.6)])], 12.7, 14.8, 1.7, 'skillion', 275.9, 0])
    p.append([[s.ring([(25.8, 3.9), (25.7, 19.4), (19.3, 19.4), (19.3, 6.6), (22.6, 1.1)])], 12.7, 14.8, 1.7, 'skillion', 5.9, 0])
    # The party wall on Espana, and the lower roofs in the court.
    p.append(part(box(19.3, 26.2, 19.4, 20.1), 0, 15.2))
    p.append(part(box(14.4, 19.3, 6.6, 19.4), 0, 6.5))
    p.append([[box(0, 11.4, 6.6, 16.8)], 0, 9.5, 1.4, 'gabled', None, 0])

    outline = s.ring([(0, 0), (22.4, 0), (26.3, 3.5), (26.2, 20.1), (14.4, 20.1), (14.4, 16.8), (0, 16.8)])
    # The plaza front: the pediment, a row of dormers, the windows, the arches.
    mark = ['.....#.....',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 110, 'g': mark}
