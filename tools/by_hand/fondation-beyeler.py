"""Fondation Beyeler, Baselstrasse 101, Riehen (Renzo Piano Building Workshop, 1994-97; north hall lengthened by 12 m, 1999).

From the photographs on Wikimedia Commons ("Riehen - Fondation Beyeler.jpg", the south end and the winter garden from the
southwest; "Fondation Beyeler, Riehen, Switzerland.JPG", the south end across the pond; "Fond.Beyeler Gartenfront.JPG"),
the swisstopo SWISSIMAGE orthophoto, and the Piano office's project page: four parallel walls clad in red porphyry, 127 m
long and 4.8 m high (published), run north-south under a flat glass roof that floats above them and overhangs on every
side; the north and south galleries end in windows 6.8 m wide and 5 m high (published), so the bays are drawn 8 m from
wall to wall; a long glazed winter garden runs down the west side, toward the fields. The roof's outline is OpenStreetMap's
(the same in swisstopo VECTOR25, and it matches the orthophoto): 140 m by 30.6 m. Estimated from the photographs: the walls
to 6.0 m where they meet the roof's glass band, the roof from 6.4 to 7.6 m, the winter garden to 6.0 m, the low walled
strip along Baselstrasse (from the orthophoto) 3 m. Peter Zumthor's new buildings in the Iselin-Weber park to the
southwest (Wyss Museum, pavilion, gatehouse) are separate buildings, still opening in stages until January 2027, and
are not drawn. `along` runs north-northeast with the walls from the roof's south edge; `out` runs east-southeast from
its west edge toward the road.
"""


def draw(h):
    s = h.site(21.8, 47.587514, 7.6504566)    # the roof's southwest corner
    part = h.part
    p = []
    a0, a1 = 6.0, 134.0          # the walls, 128 m, inside the roof's overhang at both ends
    # The winter garden on the west side, glass to the roof.
    p.append(part(s.box(a0 + 1.0, a1 - 1.0, 1.0, 4.0), 0, 6.0))
    # The galleries between the walls, their glass ends set back from the walls' ends.
    for o0 in (5.2, 13.2, 21.2):
        p.append(part(s.box(a0 + 1.2, a1 - 1.2, o0, o0 + 6.8), 0, 6.4))
    # The four porphyry walls, 1.2 m thick, 8 m apart.
    for o0 in (4.0, 12.0, 20.0, 28.0):
        p.append(part(s.box(a0, a1, o0, o0 + 1.2), 0, 6.0))
    # The low walled strip between the building and Baselstrasse, by the entrance.
    p.append(part(s.box(22.0, 88.0, 31.0, 34.5), 0, 3.0))
    # The roof: one thin flat slab floating over everything, in four strips as the orthophoto shows them.
    for o0, o1 in ((0.0, 6.0), (6.0, 15.5), (15.5, 24.5), (24.5, 30.6)):
        p.append(part(s.box(0.0, 140.2, o0, o1), 6.4, 7.6))
    o = s.box(0.0, 140.2, 0.0, 30.6)
    # Its mark: the south end, the roof slab over four wall ends, overhanging on the winter garden's side.
    mark = ['###########',
            '###########',
            '...........',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#..#..#..#',
            '.#..#..#..#']
    # Seen from the southwest across the pond, as in the photographs: the south end and the winter garden.
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
