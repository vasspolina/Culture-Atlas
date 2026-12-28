"""Museu Nacional de Historia Natural e da Ciencia, Rua da Escola Politecnica, Lisbon: the former Polytechnic School.

A two-storey neoclassical block on a stone base, tiled ranges round a large court, with a pedimented portico of four columns in the middle
of the street front. The Portuguese listing order of 2013 credits most of the 19th-century design to Pierre-Joseph Pezerat.
Plan: OpenStreetMap's outline with its court and two light wells (81 m by 104 m). Ridges, slopes and the flat roofs at the back are off the
aerial (Esri, corrected for its lean). Heights are estimated from two photographs from the street, against people at the door: cornice
14.5 m, ridges 17.3 m, pediment 18 m, base 3.5 m. A guess: the height of the flat-roofed part at the north-west corner, seen only from above.
Left out: flags, the frieze, roof plant, and the observatory and laboratory buildings in the garden.
`along` runs east-south-east down the street (bearing 108.2), `out` runs south-south-west to the street, from the middle of the block.
"""

EAST, SOUTH, WEST, NORTH = 108.2, 198.2, 288.2, 18.2      # the way a slope falls


def draw(h):
    s = h.site(108.2, 38.7180448, -9.1506352)
    p = []
    EAVE, RIDGE = 14.5, 17.3

    def slope(pts, fall, low=EAVE, high=RIDGE):
        q = h.part(s.ring(pts), 0, high, round(high - low, 2), 'skillion')
        q[5] = fall
        p.append(q)

    # The four ranges round the court
    slope([(-33.5, -20), (32, -20), (25.5, -16.5), (-25.5, -16.5)], SOUTH, 15.4)
    slope([(-33.5, 21), (32, 21), (25.5, 11.5), (-25.5, 11.5)], NORTH)
    slope([(-33.5, -20), (-33.5, 21), (-25.5, 11.5), (-25.5, -16.5)], EAST)
    slope([(32, -20), (32, 21), (25.5, 11.5), (25.5, -16.5)], WEST)
    slope([(-33.5, -23), (32, -23), (32, -20), (-33.5, -20)], NORTH, 15.8)
    slope([(-33.5, 21), (32, 21), (32, 23.5), (-33.5, 23.5)], SOUTH, 16)
    slope([(-33.5, -26), (-40, -26), (-40.4, 23.5), (-33.5, 23.5)], WEST)
    # The long east side, from the garden to the street corner
    slope([(32, -45.5), (40.4, -52.3), (40.4, 52), (32, 45.5)], EAST)
    # The street front, east wing, round its light well
    slope([(10, 45.5), (32, 45.5), (40.4, 52), (10, 52)], SOUTH)
    slope([(10, 45.5), (32, 45.5), (23.2, 33.2), (16.7, 33.2)], NORTH)
    slope([(10, 45.5), (16.7, 33.2), (16.7, 23.5), (10, 23.5)], EAST)
    slope([(32, 45.5), (23.2, 33.2), (23.2, 23.5), (32, 23.5)], WEST)
    # The street front, west wing
    slope([(-35, 45.5), (-10, 45.5), (-10, 51.4), (-40.9, 50.6)], SOUTH)
    slope([(-35, 45.5), (-40.9, 50.6), (-40.4, 23.5), (-35, 23.5)], WEST)
    slope([(-35, 45.5), (-10, 45.5), (-10, 35), (-28, 35)], NORTH)
    slope([(-35, 45.5), (-28, 35), (-28, 23.5), (-35, 23.5)], EAST)
    p.append(h.part(s.box(-28, -10, 23.5, 35), 0, EAVE))
    # The middle of the front: its roof, the two piers, the four columns, the pediment, the steps
    p.append(h.part(s.box(-10, 10, 23.5, 48), 0, 17, 3, 'gabled'))
    for a0, a1 in ((-11, -7), (7, 11)):
        p.append(h.part(s.box(a0, a1, 48, 52.2), 0, EAVE))
    p.append(h.part(s.box(-7, 7, 48, 51.6), 0, 2.2))
    p.append(h.part(s.box(-6, 6, 51.6, 53.4), 0, 1.1))
    for a in (-5.4, -1.8, 1.8, 5.4):
        p.append(h.part(s.circle(a, 51, .65, 12), 2.2, 12.6))
    p.append(h.part(s.box(-7, 7, 48, 52.2), 12.6, EAVE))
    q = h.part(s.box(-7, 7, 44, 52.2), EAVE, 18, 3.5, 'gabled')
    q[5] = EAST
    p.append(q)
    # The north-east ranges behind the court
    p.append(h.part(s.box(5, 32, -40.5, -26), 0, 17, 3.2, 'hipped'))
    slope([(7, -52.3), (40.4, -52.3), (32, -46.5), (7, -46.5)], NORTH)
    slope([(7, -46.5), (32, -46.5), (32, -40.5), (7, -40.5)], SOUTH)
    # The flat roofs of the north-west corner
    p += [h.part(s.box(-39.8, -5.6, -52.2, -23), 0, 11.5), h.part(s.box(-5.6, 5, -42.4, -23), 0, 12.5), h.part(s.box(-5.6, 7, -52.3, -48.2), 0, 11.5)]

    o = [(-40.9, 50.6), (-39.7, -52.2), (40.4, -52.3), (40.5, 52), (11, 51.5), (11, 52.3), (-11, 51.9), (-11, 51.1)]
    holes = [s.box(-25.5, 25.5, -16.5, 11.5), s.box(16.7, 23.2, 23.5, 33.2), s.box(-5.6, 6, -48.2, -42.4)]
    # The portico and its pediment between the two wings.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    return {'o': [s.ring(o)] + holes, 'p': p, 'v': 40, 'g': mark}
