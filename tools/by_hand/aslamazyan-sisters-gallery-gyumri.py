"""The Gallery of Mariam and Yeranuhi Aslamazyan Sisters, 242 Abovyan Street, Gyumri: a merchant family's house of 1880, a
museum since 1987.

A two-storey house of black tuff in an L: a deep block along the street and a narrow wing behind it, at its north end.
Both look on a garden court through a wooden gallery on posts, with carved arches, that runs round the inner corner at
the upper floor. The roofs are low, of red metal; the street block carries solar panels.

Measured: the outline from OpenStreetMap (way 549766425), which satellite imagery shows about 5 m further west; the roofs
from the same imagery. Estimated from photographs: every height, from the storeys, and the depth of the gallery. Seen:
the court, in two views (onewaytour.com, armeniadiscovery.com). The street front was not seen, and is drawn plain.

`along` runs north with the street (bearing 4.5); `out` runs east, towards the street; the street front is at +6.6.
"""


def draw(h):
    s = h.site(4.5, 40.7862459, 43.8409543)
    part, box, ring = h.part, s.box, s.ring
    p = []

    def roof(r, base, top, rise, shape, to=None, across=0):
        p.append([[r], base, top, rise, shape, to, across])

    # The street block and the wing, behind the line of the gallery.
    p.append(part(ring([(-5, 6.6), (17.4, 6.6), (20, -6.9), (-1.6, -6.9)]), 0, 7.6))
    p.append(part(ring([(-5.2, 6.9), (17.4, 6.9), (17.6, 6), (-5, 6)]), 7.1, 7.7))
    p.append(part(ring([(15.7, -6.9), (20, -6.9), (22.3, -20.5), (15.7, -20.5)]), 0, 7.6))
    # The gallery: its floor, posts, rail and the edge of the roof over it.
    walk = [(-1.1, -9), (13.6, -9), (13.6, -20.5), (15.7, -20.5), (15.7, -6.9), (-1.6, -6.9)]
    p.append(part(ring(walk), 3.5, 3.8))
    p.append(part(ring(walk), 7.2, 7.6))
    posts = [(a, -8.9) for a in (-.9, 2, 4.9, 7.8, 10.7, 13.5)] + [(13.7, o) for o in (-11.8, -14.7, -17.6, -20.3)]
    for a, o in posts:
        p.append(part(box(a - .12, a + .12, o - .12, o + .12), 0, 7.2))
    p.append(part(box(-1, 13.6, -9, -8.8), 3.8, 4.7))
    p.append(part(box(13.6, 13.8, -20.4, -9), 3.8, 4.7))
    # The low hipped roofs, the firewall along the north side, and a vent on the ridge.
    roof(ring([(-4.8, 6.8), (17.4, 6.8), (20, -6.9), (19.4, -9.3), (-1.2, -9.3)]), 7.6, 10, 2.3, 'hipped')
    roof(ring([(13.3, -20.7), (13.3, -5), (19.6, -5), (22.2, -20.7)]), 7.6, 9.6, 1.9, 'hipped')
    p.append(part(ring([(17.3, 6.6), (17.8, 6.6), (22.6, -20.4), (22.1, -20.4)]), 0, 9))
    p.append(part(box(4.4, 5.3, -4.6, -3.6), 8.6, 10.2))

    outline = ring([(17.4, 6.6), (-5, 6.6), (-1.1, -9), (13.6, -9), (13.6, -20.5), (22.3, -20.5)])
    # The gallery on the court: the roof, the posts with their arches, the rail, the posts below.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '#..#...#..#',
            '#..#...#..#',
            '###########',
            '###########',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#']
    # From the court, looking north-east into the corner.
    return {'o': [outline], 'p': p, 'v': 48, 'g': mark}
