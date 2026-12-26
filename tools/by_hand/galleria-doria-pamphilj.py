"""Palazzo Doria Pamphilj, Via del Corso, Rome (16th to 18th century: the wing on the Piazza del Collegio Romano by Antonio
del Grande, 1659 to 1675; the front on the Corso by Gabriele Valvassori, 1730 to 1735; the front on Via del Plebiscito by
Paolo Ameli, 1740s).

Plan: OpenStreetMap's outline of the whole block with its courts (relation 1707363), which fits the straight-down aerial
(Esri World Imagery); the ridges, the raised blocks and the flat-roofed modern part on Via della Gatta are taken from the
aerial. Left out: the church of Santa Maria in Via Lata at the north corner and the Palazzo Bonaparte at the south one.
Heights are estimated: five storeys (OpenStreetMap's levels) counted on photographs of the fronts from Wikimedia Commons.
`along` runs up the Corso, bearing 344; `out` runs towards the Corso, whose front stands at out = 12.9, from the courts.
"""


def draw(h):
    s = h.site(344, 41.898, 12.4814)
    p = []
    ring = s.ring
    outer = [(-77.3, -12.4), (-77.3, 12.9), (0.1, 12.8), (0.0, 2.5), (-2.6, 2.5), (-2.6, -21.2), (26.1, -21.2), (26.1, -33.0),
             (2.8, -34.4), (-0.5, -65.1), (-2.4, -91.5), (-60.1, -93.4), (-90.0, -92.7), (-146.7, -92.4), (-147.3, -12.3)]
    corso = [(-35.7, -18.4), (-10.4, -19.1), (-9.8, 2.7), (-35.1, 3.4)]
    great = [(-24.0, -76.2), (-55.5, -78.1), (-57.8, -22.2), (-23.9, -23.5)]
    plebiscito = [(-134.7, -45.8), (-99.1, -44.6), (-99.7, -26.4), (-135.3, -27.6)]
    south_west = [(-130.1, -59.8), (-115.0, -59.7), (-114.4, -76.2), (-129.4, -76.5)]
    garden = [(-107.0, -63.6), (-84.0, -63.5), (-84.1, -42.1), (-77.3, -42.1), (-77.4, -24.6), (-91.6, -24.6),
              (-91.5, -57.1), (-107.0, -57.1)]
    alley = [(-106.4, -78.6), (-79.1, -78.2), (-79.2, -74.1), (-106.4, -74.5)]
    courts = [corso, great, plebiscito, south_west, garden, alley]
    p.append([[ring(outer)] + [ring(q) for q in courts], 0, 18.5, 0, '', None, 0])

    def wing(pts, eave, top, shape='gabled'):
        """A range that stands above the common body, with its tiled roof."""
        p.append(h.part(ring(pts), 18.5, top, top - eave, shape))
    # The front on the Corso, and the ranges round its arcaded court.
    wing([(-77.0, 3.6), (-77.0, 12.7), (-0.2, 12.6), (-0.2, 3.6)], 23.5, 26.5)
    p.append(h.part(ring([(-9.6, -19.0), (-2.8, -19.0), (-2.8, 3.4), (-9.6, 3.4)]), 18.5, 20.5))
    # The long range from the courts' corner out to the Piazza del Collegio Romano.
    wing([(-23.0, -21.6), (25.9, -21.4), (25.9, -32.8), (-23.0, -33.2)], 21.5, 24.5)
    # The wing on the Piazza del Collegio Romano, with its small lookout, and the one down Via della Gatta.
    wing([(2.4, -35.0), (-23.6, -34.0), (-23.6, -76.0), (-23.6, -92.0), (-2.6, -91.3), (-0.7, -65.1)], 22.5, 25.5, 'hipped')
    p.append(h.part(ring([(-3.0, -51.0), (-10.0, -51.0), (-10.0, -58.0), (-3.0, -58.0)]), 22.5, 29.0, 2.5, 'pyramidal'))
    wing([(-23.8, -77.0), (-59.5, -78.6), (-60.0, -93.2), (-23.8, -92.2)], 21.5, 24.0)
    # South of the great court: a range from the Corso westwards, with a taller block at its middle.
    wing([(-58.3, -22.0), (-76.8, -22.0), (-76.8, 3.0), (-58.3, 3.0)], 21.0, 23.5)
    wing([(-58.3, -22.0), (-58.3, -46.0), (-76.8, -46.0), (-76.8, -22.0)], 20.5, 22.5)
    wing([(-62.0, -46.0), (-83.5, -46.0), (-83.5, -66.0), (-62.0, -66.0)], 23.0, 26.5, 'hipped')
    # The palace on Via del Plebiscito, in ranges round its two courts.
    wing([(-146.5, -92.2), (-135.6, -92.2), (-136.0, -12.6), (-147.0, -12.6)], 23.5, 27.0, 'hipped')
    wing([(-135.6, -26.0), (-78.0, -24.2), (-78.0, -12.6), (-136.0, -12.6)], 22.0, 25.0)
    wing([(-134.4, -46.2), (-108.0, -45.4), (-108.0, -59.2), (-134.4, -59.4)], 21.5, 24.0)
    wing([(-135.2, -92.2), (-107.0, -92.4), (-107.0, -79.0), (-135.2, -78.0)], 21.5, 24.0)

    # Its mark: the Corso front, three tall rows of windows and the doorway at the middle.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#####.#####']
    # Seen from across the Corso, the long front and the courts behind it.
    return {'o': [ring(outer)] + [ring(q) for q in courts], 'p': p, 'v': 270, 'g': mark}
