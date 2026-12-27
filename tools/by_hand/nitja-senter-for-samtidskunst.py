"""Nitja Centre for Contemporary Art, Lillestrøm, by Haugen/Zohar Arkitekter (opened 2021).

One white corrugated block with seven unequal sides. Its upper floors hang out over a glazed, gold-lined entrance on the
south-west, and a wedge is cut out of the top at the south point for a roof terrace behind a lower parapet.

Measured: the outline and the set-back of the ground floor from OpenStreetMap, checked against Norway's open lidar surface
and terrain models (Kartverket, Høydedata), which give every roof height; the ground slopes by about a metre, so heights are
from its mean. Photographs seen: the south-west and south-east sides (Wikimedia Commons). Estimated from them: the height of
the overhang and of the terrace parapet. The north and east sides were seen only from above.

`along` is east and `out` is south of the record's point.
"""


def draw(h):
    s = h.site(90, 59.9546862, 11.0440595)
    part = h.part

    def ring(pts):
        # Points are written east, north.
        return s.ring([(e, -n) for e, n in pts])

    west, notch, south = (-19.5, 5.8), (-13, -5.6), (-8.4, -13.7)
    north = [(8.5, 6.3), (-9.2, 10.6), (-10.5, 10.5)]
    outer = ring([west, notch, south, (.3, -8.7), (5.7, -5.5)] + north)
    p = []
    # The ground floor: glass set back under the overhang, and the wall that carries the south point.
    p.append(part(ring([west, (-9.9, -3.7), (-8.7, -4.9), (-8.7, -6.6), south, (.3, -8.7), (5.7, -5.5)] + north), 0, 4.4))
    # The upper floors: full height behind, cut down to the terrace at the south point.
    p.append(part(ring([west, notch, (.3, -8.7), (5.7, -5.5)] + north), 4.4, 13.8))
    p.append(part(ring([notch, south, (.3, -8.7)]), 4.4, 9.9))
    # The terrace parapet on its two open sides.
    p.append(part(ring([notch, south, (-8.3, -13.2), (-12.5, -5.7)]), 9.9, 11.0))
    p.append(part(ring([south, (.3, -8.7), (-.2, -8.6), (-8.3, -13.2)]), 9.9, 11.0))
    # The plant room on the roof.
    p.append(part(ring([(.4, .6), (4.8, -1.2), (5.8, 2), (1.4, 3.3)]), 13.8, 15.0))

    # Its mark: the tall white block with the cut at the top, hanging over the open entrance.
    mark = ['.######....',
            '.######....',
            '.##########',
            '.##########',
            '###########',
            '###########',
            '###########',
            '........###',
            '#.#.#....##',
            '#.#.#....##']
    # From the square, looking north-east.
    return {'o': [outer], 'p': p, 'v': 42, 'g': mark}
