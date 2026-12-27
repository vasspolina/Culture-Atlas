"""Château de Malmaison: a long house between two pavilions with steep slate roofs, at the end of its entrance court.

The middle is three storeys under one long hipped roof. At each end a pavilion with a tall pointed roof steps out towards
the garden, a lower mansarded range leans on its outer side, and a two-storey wing with a pediment comes forward to the
court. The entrance hall, a glazed porch shaped like a campaign tent, stands in the middle of the court front.

Measured: the outline from OpenStreetMap (French cadastre); heights from IGN's open lidar surface model (LiDAR HD, height
above ground). The north pavilion was under scaffolding when the lidar was flown, so it takes the heights of its southern
twin; IGN's aerial photograph of 2018 shows the two roofs alike. Seen in photographs: the court front and the garden
front (Wikimedia Commons), and the roofs from above.
Estimated: the eaves, read off the garden photograph, and the size of the chimneys.

`along` runs up the house to the north-north-west; `out` runs into the entrance court, to the east-north-east.
"""


def draw(h):
    s = h.site(329.2, 48.8708, 2.166848)
    part = h.part
    p = [
        # The house and its long roof.
        part(s.box(-18.2, 16.9, -5.0, 6.3), 0, 16.0, 4.4, 'hipped'),
        # The porch in the court.
        part(s.box(-3.6, 2.0, 6.3, 12.2), 0, 4.9, 1.3, 'gabled'),
        part(s.box(-9.2, -8.2, 0.4, 1.8), 14.5, 17.8),
        part(s.box(5.2, 6.2, 0.4, 1.8), 14.5, 17.8),
    ]
    for f in (lambda a: -0.65 - a, lambda a: -0.65 + a):   # the south end, then the north, its mirror
        b = lambda a0, a1, o0, o1: s.box(min(f(a0), f(a1)), max(f(a0), f(a1)), o0, o1)
        p += [
            # The pavilion with the pointed roof, its two dormers to the garden and its tall chimney.
            part(b(17.5, 27.1, -6.5, 3.8), 0, 19.0, 7.4, 'pyramidal'),
            part(b(18.7, 21.3, -6.4, -3.4), 11.6, 14.4, 0.6, 'round'),
            part(b(23.0, 25.6, -6.4, -3.4), 11.6, 14.4, 0.6, 'round'),
            part(b(25.6, 26.8, -0.8, 0.8), 11.6, 20.4),
            # The mansarded range on its outer side, turning the corner to the court.
            part(b(27.1, 32.3, -5.6, 9.6), 0, 14.8, 4.6, 'mansard'),
            part(b(23.7, 27.1, 3.8, 9.6), 0, 13.6, 3.4, 'mansard'),
            # The wing towards the court.
            part(b(17.5, 23.7, 3.8, 18.4), 0, 12.0, 1.4, 'hipped'),
        ]
    o = s.ring([(-18.0, 6.6), (-3.5, 6.4), (-3.5, 12.2), (2.0, 12.2), (2.0, 6.4), (16.9, 6.1), (16.9, 18.6), (23.4, 18.6),
                (23.4, 10.8), (31.5, 10.8), (31.6, -5.5), (26.3, -5.5), (26.3, -6.6), (16.9, -6.5), (16.8, -5.0), (-18.2, -5.0),
                (-18.2, -6.5), (-27.8, -6.4), (-27.8, -5.6), (-33.1, -5.6), (-33.1, 9.6), (-24.3, 9.6), (-24.3, 18.2),
                (-18.0, 18.2)])
    # Its mark: the long roof between the two pointed ones.
    mark = ['.#.......#.',
            '.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#']
    # From the avenue, into the court.
    return {'o': [o], 'p': p, 'v': 239, 'g': mark}
