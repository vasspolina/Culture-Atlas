"""New Art Exchange, 39 Gregory Boulevard, Hyson Green, Nottingham: Hawkins\\Brown, opened 2008 (RIBA National Award
2009), about 1,360 m2 over four storeys on a concrete frame, clad in jet-black Dutch brick with square frameless windows
scattered over the faces.

From OpenStreetMap's outline (way 209377353, tagged New Art Exchange; kept as it is), the Commons/geograph photograph
"New Art Exchange, Hyson Green" (geograph 1811231, from Gregory Boulevard to the north-east, the camera looking
south-west) and the Building and e-architect descriptions (four storeys, black brick, a cafe with a shop window to
the street). The photograph shows two volumes, which the outline matches: a four-storey cube on the west (12 m wide on
the street, 22 m deep, the outline's southward jog at the back), and a lower black-brick block on the east, up to the
former Methodist church (Hyson Green Community Centre), its street face flush with the cube's; a single-storey glazed
cafe with a flat canopy runs past the cube's street corner on the west. The storey count is published; no heights are:
cube about 17.5 m, lower block about 10.5 m, cafe 4 m, all estimated from the photograph against the railings and the
door. The cafe's depth is estimated. `along` runs east-north-east along Gregory Boulevard from the outline's north-west
corner (bearing 73); `out` runs south-south-east, away from the street.
"""


def draw(h):
    s = h.site(73, 52.9660029, -1.1686625)
    part = h.part
    p = []

    # The four-storey black cube on the west, running back to the outline's rear jog.
    p.append(part(s.ring([(0, 0), (12.3, 0.05), (12.0, 22.2), (-0.1, 22.3)]), 0, 17.5))
    # The lower block on the east, its street face flush with the cube's.
    p.append(part(s.ring([(12.3, 0.05), (24.9, 0.1), (24.6, 19.8), (12.0, 19.8)]), 0, 10.5))
    # The glazed cafe at the west street corner, under a flat canopy that runs on past the cube's corner.
    p.append(part(s.box(-3.0, 0.0, 0.0, 7.0), 0, 4.0))
    p.append(part(s.box(-3.4, 4.0, -0.6, 7.4), 3.6, 4.0))

    # The ground it covers: the mapped outline, with the cafe.
    o = s.ring([(-3.4, -0.6), (4.0, -0.6), (4.0, 0.0), (24.9, 0.1), (24.6, 19.8), (12.0, 19.8), (12.0, 22.2),
                (-0.1, 22.3), (0.0, 7.4), (-3.4, 7.4)])
    # Its mark: the black cube with its scattered square windows, the lower block at its side, the glazed cafe.
    mark = ['#######....',
            '#.##.##....',
            '##.####....',
            '#.#####....',
            '####.######',
            '#.#.#######',
            '#######.#.#',
            '##.########',
            '###########',
            '.....######']
    # From Gregory Boulevard to the north-east, as in the photograph: the camera looks south-west.
    return {'o': [o], 'p': p, 'v': 215, 'g': mark}
