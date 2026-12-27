"""National Museum of Lithuania, Vilnius: the New Arsenal at the foot of the castle hill, a long two-storey range that
bends slightly at its portico, and the Castellan's House at the same address behind it.

The plans are OpenStreetMap's outlines, checked on the aerial picture (Esri), which gives the hipped ends and the ridge.
Heights are scaled from a square view of the front (Flickr) against the portico's mapped 17.8 m: eaves 9.2 m, ridge
about 14.5, columns to 8, the attic over the name 12. The Castellan's House was seen only from above: its two storeys
and roof are an estimate. The Old Arsenal and the Gediminas Tower, separate buildings, are left out.
`along` runs north-east up the front (bearing 34), `out` runs south-east, away from the square the portico faces.
"""


def draw(h):
    s = h.site(34, 54.687222, 25.289167)
    part, ring, box = h.part, s.ring, s.box

    def roof(r, base, top, rise, shape, down):
        q = part(r, base, top, rise, shape)
        q[5] = down
        return q

    p = [
        # The two halves of the range, each with its own hipped end, and the roof where they meet behind the portico.
        roof(ring([(-52.1, -15.7), (-54.0, -1.7), (9.0, -1.2), (9.0, -11.2)]), 0, 14.5, 5.3, 'hipped', 119),
        roof(ring([(9.0, -11.2), (9.0, -1.2), (75.4, -2.1), (77.4, -13.5), (78.3, -18.6)]), 0, 14.5, 5.3, 'hipped', 127),
        roof(box(-6.0, 24.0, -11.8, -1.2), 9.0, 14.5, 5.3, 'gabled', 124),
        # The portico: steps, three columns each side of the arched middle, the beam with the name, the attic.
        part(box(-2.2, 20.2, -17.0, -11.0), 0, 0.8),
        part(box(5.7, 7.0, -15.2, -11.0), 0.8, 8.0),
        part(box(11.0, 12.3, -15.2, -11.0), 0.8, 8.0),
        part(box(7.0, 11.0, -15.2, -11.0), 6.6, 8.0),
        part(ring([(0.1, -15.8), (17.9, -15.8), (17.9, -10.4), (0.1, -10.4)]), 8.0, 10.5),
        part(box(4.9, 13.1, -15.6, -10.0), 10.5, 12.0),
        # The Castellan's House.
        roof(ring([(22.9, 48.0), (19.9, 37.1), (52.7, 32.3), (52.5, 41.6)]), 0, 11.5, 4.5, 'gabled', 114),
    ]
    for a in (0.9, 3.0, 5.1, 12.9, 15.0, 17.1):
        p.append(part(s.circle(a, -15.0, 0.6, 12), 0.8, 8.0))
    # Chimneys on the ridge.
    for a, o in ((-32.0, -7.2), (-17.0, -6.4), (-1.0, -6.0), (25.0, -6.4), (52.0, -8.0), (64.0, -9.0)):
        p.append(part(box(a - 0.7, a + 0.7, o - 0.4, o + 0.4), 13.0, 15.6))
    outline = [ring([(78.3, -18.6), (17.9, -11.8), (17.8, -15.8), (0.1, -15.0), (0.3, -10.8), (-52.1, -15.7), (-54.0, -1.7), (0.6, -0.6), (22.3, -2.5), (75.4, -2.1), (77.4, -13.5)]),
               ring([(22.9, 48.0), (19.9, 37.1), (52.7, 32.3), (52.5, 41.6)])]
    # The portico under the long roof: the attic, the beam, columns each side of the arch.
    mark = ['###########',
            '###########',
            '....###....',
            '.#########.',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    return {'o': outline, 'p': p, 'v': 124, 'g': mark}
