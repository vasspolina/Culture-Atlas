"""Museu Regional do Dundo (Museu do Dundo), Dundo, Lunda Norte, Angola. Founded in 1936 by the diamond company
Diamang; this building was put up in the 1940s, and reopened in 2012 after rehabilitation.

A square of red-brick wings, about 66 m a side, under red hipped roofs round three courts (a long one on the west,
two smaller ones on the east either side of a link wing), its four corners cut off. The entrance is at the
south-east corner, where the roads meet: a two-storey pavilion, taller than the wings, with the door in its cut-off
corner at the head of a flight of steps and the letters MUSEU DO DUNDO on the face to its left.
Sources: OpenStreetMap way 1549897185 (the outline, untagged) with the three courts mapped inside it (ways
1549897186 to 1549897188) and the museum's node beside the pin; Esri aerial imagery at zoom 17 (the red roofs: the
north, east and south wings, the middle wing and the link; the west wing is under trees there and is taken from the
mapped outline); photographs of the entrance corner with the museum's name on the wall (verangola.net, buala.org,
arquipelagos.pt, hoteisangola.com, a ResearchGate figure of the front).

Published: none of the dimensions. From the mapped outline and courts: the plan and the wings' widths (10 to 13 m).
Read from the photographs: the pavilion two storeys over a plinth of seven steps, eaves 8.8 m (people at the 3 m
door), roof to 11.3 m; the wings a little lower, eaves 7.6 m, roof to 9.8 m; the pavilion's faces about 10 m each
side of a door face about 6 m wide (the mapped outline cuts the corner wider). The entrance is placed at the
south-east corner because that is the corner on the road junction, with a road along each wing as in the photographs.

`along` runs east by south (bearing 101.7) with the north wing, `out` south by west, from the record's pin, which is
on the middle wing.
"""


def draw(h):
    s = h.site(101.7)
    part = h.part
    p = []

    def wing(pts):
        p.append(part(s.ring(pts), 0, 9.8, 2.2, 'hipped'))
    wing([(-31.5, -20.6), (-23.8, -26.7), (26.3, -26.7), (34.2, -16.5), (-31.5, -16)])      # north
    wing([(24, -16.5), (34.2, -16.5), (34, 26), (23, 26)])                                 # east
    wing([(-31.7, 28.8), (-22.8, 40.2), (20, 40.2), (20, 28), (-31.7, 28)])                # south
    wing([(-31.5, -16), (-20.8, -16), (-20.8, 28), (-31.7, 28)])                           # west
    wing([(-5.2, -16), (7.5, -16), (7.5, 28), (-5.2, 28)])                                 # middle
    wing([(7.5, 1), (24, 1), (24, 11.8), (7.5, 11.8)])                                     # link
    # The entrance pavilion at the south-east corner, the door in its cut-off corner.
    p.append(part(s.ring([(19.5, 26), (34, 26), (33.7, 35.7), (29.2, 40.2), (19.5, 40.2)]), 0, 11.3, 2.5, 'hipped'))
    o = [s.ring([(-31.7, 28.8), (-22.8, 40.2), (29.2, 40.2), (33.7, 35.7), (34.2, -16.5), (26.3, -26.7), (-23.8, -26.7),
                 (-31.5, -20.6)]),
         s.box(-20.8, -5.2, -16, 28), s.box(7.5, 24, -16, 1), s.box(7.5, 23, 11.8, 28)]
    g = [
        '...........',
        '...........',
        '....###....',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '####...####',
        '####...####',
    ]
    return {'o': o, 'p': p, 'v': 327, 'g': g}
