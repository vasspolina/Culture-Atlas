"""Oita Prefectural Art Museum (OPAM), Oita, by Shigeru Ban (completed October 2014, opened 2015).

A plain long box: a tall glazed hall on the street with a closed upper volume on it, wrapped in a lattice of timber
under glass. A service block stands behind, joined by a lower link, and a round glazed stair at the east end leads up to
the street bridge. The height, 24.792 m, is published in the elevator trade journal's data on the building
(n-elekyo.or.jp). The photographs are the architect's (shigerubanarchitects.com), from the south and the
south-east. The plan, 88 by 37 m, is OpenStreetMap's in size, placed by two aerial pictures that agree with each other
(the Geospatial Information Authority of Japan and Esri) and lie about 4 m north of the map. Estimated: where the upper
volume starts (12.6 m, from the south-east photograph), the stair (14 m), and the link and the rear block (13 and 18 m), which
were seen only from above. The folding doors of the front are drawn shut. The bridge over the street is left out.
`along` runs east (87.8 degrees), `out` runs south.
"""


def draw(h):
    s = h.site(87.8, 33.23947222, 131.60138889)
    a0, a1, o0, o1 = -49, 38.8, -8.8, 28.2
    p = [
        # The glazed hall, a little behind the face of the upper volume, and that volume.
        h.part(s.box(a0 + .8, a1 - .8, o0 + .8, o1 - .8), 0, 12.6),
        h.part(s.box(a0, a1, o0, o1), 12.6, 24.1),
        # The rim of the roof and the raised roof over the middle.
        h.part(s.box(a0, a1, o0, o0 + 1), 24.1, 24.8),
        h.part(s.box(a0, a1, o1 - 1, o1), 24.1, 24.8),
        h.part(s.box(a0, a0 + 1, o0 + 1, o1 - 1), 24.1, 24.8),
        h.part(s.box(a1 - 1, a1, o0 + 1, o1 - 1), 24.1, 24.8),
        h.part(s.box(-31, 9.3, .8, 18.3), 24.1, 24.8),
        # The link and the rear block.
        h.part(s.box(-34, 12, -13.5, o0 + .8), 0, 13),
        h.part(s.box(-37.5, 15, -31.5, -13.5), 0, 18),
        # The round stair at the east end, and the landing that joins it to the hall.
        h.part(s.circle(47.2, 20.8, 3.7, 28), 0, 14),
        h.part(s.box(a1 - .8, 44, 14.8, 17.6), 5, 8.5),
    ]
    o = s.ring([(a0, o0), (-34, o0), (-34, -13.5), (-37.5, -13.5), (-37.5, -31.5), (15, -31.5), (15, -13.5), (12, -13.5), (12, o0), (a1, o0), (a1, o1), (a0, o1)])
    mark = ['###########',
            '#.#.#.#.#.#',
            '##.#.#.#.##',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [o, s.circle(47.2, 20.8, 3.7, 28)], 'p': p, 'v': 330, 'g': mark}
