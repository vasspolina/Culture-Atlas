"""Everard Read and CIRCA, Johannesburg: CIRCA, the exhibition building at 2 Jellicoe Avenue (studioMAS, 2009).

Only CIRCA is drawn. The older gallery at 6 Jellicoe Avenue, across Keyes Avenue, is a house with added rooms under
trees; the photographs show no more of its outside than a distant glimpse of the entrance, so it is left out.
Measured, from the architects' plans, section and elevations on ArchDaily, which carry scale bars and floor levels: the
screen of fins is an ellipse 30.5 by 12 m, its top falling from 13.4 m above the ground floor at the east end to 10.5 m
at the west, its foot from 2.1 m to 0.5 m below; the concrete drum inside is 25 by 7.4 m; the first floor is at 2.7 m,
the roof deck at 8.7 m, the office on it covers the east part and the deck is open to the west.
Estimated: the street falls about 2.4 m from east to west, and the drawing's flat ground is set midway, 1.2 m under the
ground floor; the ellipse's place and bearing are read from Esri's aerial view, allowing for its lean. The 500 fins are
drawn as 48 panels. The fire stair and the planted steel screen to the south are left out.
Photographs: ArchDaily (from the north and north-west), The Heritage Portal (2019, with the deck), Flickr.
`along` runs east along the ellipse's long axis, `out` south, away from Jellicoe Avenue.
"""
import math


def draw(h):
    s = h.site(79, -26.143521, 28.036229)
    part = h.part
    g = 1.2                       # the ground floor above the drawing's ground
    a, b = 15.25, 6.0

    def oval(ra, rb, n=40, lo=-99):
        return s.ring([(max(lo, ra * math.cos(2 * math.pi * i / n)), rb * math.sin(2 * math.pi * i / n)) for i in range(n)])

    p = [part(oval(12.5, 3.7), 0, g + 2.7),                    # the concrete drum
         part(oval(a - 0.7, b - 0.7), g + 2.7, g + 8.7)]       # the main exhibition floor, up to the deck
    # The office on the deck and its roof, open to the west.
    p.append(part(oval(12.5, 3.7, 40, -3.3), g + 8.7, g + 11.0))
    p.append(part(oval(a - 0.9, b - 0.9, 40, -6.0), g + 11.0, g + 11.4))
    # The screen of fins, its top and foot both sloping down to the west.
    n = 48
    for i in range(n):
        t0, t1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        ring = s.ring([(a * math.cos(t0), b * math.sin(t0)), (a * math.cos(t1), b * math.sin(t1)),
                       ((a - 0.4) * math.cos(t1), (b - 0.4) * math.sin(t1)), ((a - 0.4) * math.cos(t0), (b - 0.4) * math.sin(t0))])
        k = (math.cos((t0 + t1) / 2) + 1) / 2                  # 0 at the west end, 1 at the east
        p.append(part(ring, round(g - 0.5 + 2.6 * k, 2), round(g + 10.5 + 2.9 * k, 2)))
    # From across Jellicoe Avenue: the fins standing free of the drum, the top higher to the east.
    mark = ['####.......',
            '#.#.####...',
            '#.#.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.#.#',
            '..#######.#',
            '..#########',
            '..#######..']
    return {'o': [oval(a, b)], 'p': p, 'v': 160, 'g': mark}
