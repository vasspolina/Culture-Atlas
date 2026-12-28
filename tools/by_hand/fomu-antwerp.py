"""FOMU, the photography museum of Antwerp: the brick warehouse "Vlaanderen" on the Waalsekaai with its three stair turrets, the
exhibition wing behind it and the collection tower beside it on the Verviersstraat.

The warehouse is of 1911, by Frans Van Dijk, a flat roof with a saw-tooth light in the middle; the museum moved in in 1986, and
Georges Baines with Patrick De Sterck added the wing behind it, opened in 2004 (Flemish heritage inventory, 209285).
Plan: OpenStreetMap's outlines, checked against the floor plan of i.s.m. architecten (divisare), which
shows the warehouse and the wing as one museum. Heights are measured: Flanders' open lidar of 2013-2015 (20.6 m to the roof of the
warehouse, 24 m to the turrets, 17.5, 20.7 and 24 m for the wing). The collection tower (named by the museum in its article on green
facades) was raised after that flight: its 20.5 m is estimated from how far its roof leans in the newest aerial, beside the
warehouse's. The turrets' plan size is estimated from the photographs. Left out: arches, bay window, flags, solar panels, plants.
`along` runs south-east (bearing 128.3) down the Verviersstraat to the quay, `out` runs south-west to that street.
"""


def draw(h):
    s = h.site(128.3, 51.209035, 4.387551)
    ware = [(-15.8, 4.7), (-15.6, 16.9), (-1.1, 16.9), (9.8, -12.2), (-6.1, -18.2), (-10.9, -18.1), (-10.9, -13.5), (-16.2, -15.7)]

    def turret(a, o, da=2.9, do=3.4):                      # (a, o) its outer corner on the quay front; set square to that front
        u, v = (.351, -.936), (-.936, -.351)
        r = [(a + u[0] * x + v[0] * y, o + u[1] * x + v[1] * y) for x, y in ((0, 0), (do, 0), (do, da), (0, da))]
        return h.part(s.ring(r), 0, 24.2, 1.2, 'pyramidal')
    saw = h.part(s.ring([(-12.3, 5), (-3.5, -16.5), (2.5, -14.2), (-6.3, 7.3)]), 20.6, 23, 2.4, 'skillion')
    saw[5] = 151
    p = [h.part(s.ring(ware), 0, 20.6), saw, turret(4, 3.6), turret(9.4, -10.6),
         h.part(s.box(-15.7, -12.4, 12.9, 16.9), 0, 24.2, 1.2, 'pyramidal'),
         h.part(s.box(-30.3, -15.8, 5, 16.9), 0, 20.5),                                                    # collection tower
         h.part(s.ring([(-16.3, -28), (-5.9, -28.2), (-6, -18.2), (-10.9, -18.1), (-10.9, -13.5), (-16.3, -15.7)]), 0, 14.4),
         h.part(s.box(-24.6, -16.2, -19, 5), 0, 17.5), h.part(s.box(-24.6, -16.2, -10.8, -5.2), 17.5, 19.4),   # link
         h.part(s.box(-39.3, -24.6, -28, 5.2), 0, 17.5), h.part(s.box(-39.2, -24.6, -25.2, 2.8), 17.5, 20.7),  # wing
         h.part(s.box(-45.5, -39.3, -17, 5.3), 0, 17.5), h.part(s.box(-45.4, -39.2, -15.4, -4.9), 17.5, 20.8),
         h.part(s.box(-42.6, -24.6, -14.6, -5), 20.7, 24), h.part(s.box(-50.8, -45.5, -14.4, -10.2), 0, 3.3)]
    o = s.ring([(-30.3, 16.9), (-1.1, 16.9), (9.8, -12.2), (-6.1, -18.2), (-5.9, -28.2), (-16.3, -28), (-16.3, -19), (-24.6, -19), (-24.6, -28),
                (-39.3, -28), (-39.3, -17), (-45.5, -17), (-45.5, -14.4), (-50.8, -14.4), (-50.8, -10.2), (-45.5, -10.2), (-45.5, 5.3), (-30.3, 5)])
    return {'o': [o], 'p': p, 'v': 342, 'g': [
        '......#...#',
        '......#...#',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '###.##.#.##']}
