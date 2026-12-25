"""Naturalis Biodiversity Center, Darwinweg 2, Leiden. The collection tower and the office and laboratory wings
around it date from 1998 (opened 7 April 1998). The new museum by Neutelings Riedijk Architecten, with the stone
friezes by Iris van Herpen, was built on its north side and opened in 2019. It is a stack of offset blocks
with banded red stone walls, and a 36 m atrium rises out of it under a white honeycomb lattice crown.

Sources: OpenStreetMap (way 285622674, the BAG outline of the whole complex, tagged with the architect, and its parts
1038357227 to 1038357229: the crown square, the tower and the south strip); the site plan, north and east elevations
and photographs on ArchDaily (2019); the Naturalis press file. The outline matches the site plan, including the
north edge, which runs at a slant to the rest along the Mendelweg. The parts are drawn on OpenStreetMap's positions.

Published: the collection tower is 64.5 m tall (Naturalis press file) and the atrium is 36 m (Dezeen, ArchDaily).
Estimated from the elevations at their scale bars: the crown's top at 42 m; the museum blocks at 5, 12, 20,
27.5 and 34 m above an open ground floor, offset a few metres from one another; the old wings at 21 m with
a block on the south strip at 25 m; the tower body at 60.5 m, with its middle slab rising to 64.5 m.

All positions are in metres from the pin: x east, y north (the frame is due north, bearing 0). The museum is
the north part (y > 0), the crown square stands in its middle, the tower stands to its south-west, and the 1998 wings
fill the south. The pin sits on the building, just south of the crown square.
"""


def draw(h):
    s = h.site(0)
    P = h.part

    def ring(pts):
        return s.ring([(y, x) for x, y in pts])

    def north_edge(x):
        # the slanted north edge of the outline, from (-46.4, 39.6) to (33.8, 54.5)
        return 39.6 + (x + 46.4) * 14.9 / 80.2

    def block(x0, x1, y0, dn):
        return ring([(x0, y0), (x1, y0), (x1, north_edge(x1) + dn), (x0, north_edge(x0) + dn)])

    outline = ring([(-46.4, 39.6), (33.8, 54.5), (36.6, 10.5), (30.8, 9.7), (31.3, 3.1), (39.2, 4.5),
                    (41.1, -7.2), (42.3, -18.3), (43.4, -33.6), (43.0, -54.7), (42.1, -66.6), (-0.5, -62.2),
                    (-0.8, -58.1), (-21.7, -59.4), (-25.4, -59.0), (-25.3, -60.6), (-39.3, -61.5), (-42.2, -17.2),
                    (-31.9, -16.6), (-32.6, -5.4), (-38.0, -5.7)])

    parts = []
    # the 1998 wings, south of the museum, and the block on the south strip
    parts.append(P(ring([(-38.0, -5.7), (-32.6, -5.4), (-31.9, -16.6), (-42.2, -17.2), (-39.3, -61.5),
                         (-25.3, -60.6), (-21.7, -59.4), (-0.8, -58.1), (-0.5, -62.2), (42.1, -66.6),
                         (43.0, -54.7), (43.4, -33.6), (42.3, -18.3), (41.1, -7.2), (39.2, 4.5), (31.3, 3.1),
                         (30.8, 9.7), (36.6, 10.5), (36.0, 14.0), (25.5, 13.0), (25.5, -1.1), (-24.7, -4.4)]),
                   0, 21, 0, 'flat'))
    parts.append(P(ring([(-23.1, -37.1), (-21.6, -59.3), (28.3, -55.7), (26.8, -33.6)]), 21, 25, 0, 'flat'))
    # the collection tower: body, and its middle slab a little higher
    parts.append(P(ring([(-23.4, -10.4), (-22.1, -30.5), (-0.5, -29.2), (-1.8, -9.0)]), 0, 60.5, 0, 'flat'))
    parts.append(P(ring([(-16.0, -10.0), (-14.9, -30.0), (-7.5, -29.6), (-8.6, -9.5)]), 60.5, 64.5, 0, 'flat'))
    # the museum: an open ground floor, then four banded blocks, each set a few metres off the one below
    parts.append(P(block(-43.0, 31.0, 4.0, -3.0), 0, 5, 0, 'flat'))
    parts.append(P(block(-46.0, 34.5, 2.0, 0.0), 5, 12, 0, 'flat'))
    parts.append(P(block(-45.0, 37.5, 5.0, 1.5), 12, 20, 0, 'flat'))
    parts.append(P(block(-43.5, 33.5, 1.0, -1.5), 20, 27.5, 0, 'flat'))
    parts.append(P(block(-46.0, 36.0, 6.0, 0.5), 27.5, 34, 0, 'flat'))
    # the atrium under the lattice crown (OpenStreetMap's square), rising above the blocks
    parts.append(P(ring([(-27.5, 38.7), (22.7, 42.0), (25.5, -1.1), (-24.7, -4.4)]), 0, 42, 0, 'flat'))

    return {
        'o': [outline],
        'p': parts,
        'v': 220,
        'g': [
            '.......##..',
            '.......##..',
            '.......##..',
            '#.#.#.#.##.',
            '.#.#.#.###.',
            '#.#.#.#.##.',
            '###########',
            '.#########.',
            '###########',
            '.#########.',
            '#.#.#.#.#..',
        ],
    }
