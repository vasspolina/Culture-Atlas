"""Cuartel del Arte, Pachuca: a long, narrow two-storey range on the west side of the square of the former convent of San
Francisco, with a pedimented centre to the street. The convent was used as a barracks, which gave the building its name.

The outline (54 m by 10 m) is OpenStreetMap's, and Esri's aerial picture agrees with it to about 2 m: one flat red roof.
The street front comes from four photographs: a stone range with a centre of pink stone brought a little forward, a balcony
with a balustrade across it, a cornice, and a pediment. The back, of rough stone and without a pediment, comes from a
photograph of the square. Measured: the length and depth, and the width of the centre (16 m, on the aerial picture).
Estimated from a person at the door: the cornice (12 m), the storey line (6.2 m) and the pediment's peak (14.6 m), good to
about 1.5 m. Not drawn: the low wall that closes the square and the convent, which are other buildings.

`along` runs down the street front to the south-south-west; `out` runs from it into the street. Zero is the north corner.
"""


def draw(h):
    m = h.site(90, 20.120942, -98.73183)
    s = h.site(195.7, 20.120942 + 34.9 / 111320, -98.73183 - 10.7 / 104526)
    ring = m.ring([(-10.7, -34.9), (-1.0, -31.4), (-15.8, 19.8), (-25.3, 17.1)])
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    # The range, its street cornice and the parapet on the square.
    p.append(h.part(ring, 0, 11.6))
    box(-0.3, 54.3, -0.9, 0.5, 12.0, 11.3)
    box(0.2, 53.8, 0, 0.25, 6.5, 6.1)
    # Corner pilasters.
    box(-0.1, 1.1, 0, 0.35, 11.3)
    box(52.9, 54.1, 0, 0.35, 11.3)
    # The centre: wall, pilasters, balcony and balustrade, cornice, pediment.
    c = 27.0
    box(c - 8, c + 8, 0, 0.6, 11.3)
    box(c - 8.2, c - 7.2, 0.6, 0.9, 11.3)
    box(c + 7.2, c + 8.2, 0.6, 0.9, 11.3)
    box(c - 7.9, c + 7.9, 0.6, 1.5, 6.5, 6.1)
    box(c - 7.9, c + 7.9, 1.3, 1.5, 7.5, 6.5)
    box(c - 8.5, c + 8.5, -2.0, 1.2, 12.1, 11.3)
    p.append([[s.box(c - 8.5, c, -2.0, 1.1)], 12.1, 14.6, 2.5, 'skillion', 15.7, 0])
    p.append([[s.box(c, c + 8.5, -2.0, 1.1)], 12.1, 14.6, 2.5, 'skillion', 195.7, 0])
    # The door's stone surround.
    box(c - 2.0, c - 1.5, 0.6, 0.95, 4.2)
    box(c + 1.5, c + 2.0, 0.6, 0.95, 4.2)
    box(c - 2.0, c + 2.0, 0.6, 0.95, 5.2, 4.2)
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '#.##...##.#']
    # Seen from the street to the west.
    return {'o': [ring], 'p': p, 'v': 85, 'g': mark}
