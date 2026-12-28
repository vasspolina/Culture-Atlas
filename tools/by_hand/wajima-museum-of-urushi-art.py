"""Wajima Museum of Urushi Art: a broad upper storey on round columns under a deep tiled hipped roof, with a long wing behind.

The architect and the building year were not found. The outline is OpenStreetMap's; the roofs, their ridges and eaves are taken
from the aerial picture of Japan's mapping agency, the rooms from the museum's floor maps. Photographs on the museum's site and
museum.or.jp show the street front; the wing and the small block joined to it behind are known from above only. No height is
published. Estimated from the front photograph: upper floor from 3.8 m, eaves at 9.4 m, ridge 13 m; wing the same eaves with
its ridge at 12.3 m; small block 7.5 m.
`along` runs east (88.3 degrees), towards the street; `out` runs south.
"""

def draw(h):
    s = h.site(88.3, 37.389766, 136.891936)

    def roof(a0, a1, o0, o1, eave, ridge):
        """A flat eave with the tiled hip set in from its edge."""
        return [h.part(s.box(a0, a1, o0, o1), eave, eave + 0.6), h.part(s.box(a0 + 1.6, a1 - 1.6, o0 + 1.6, o1 - 1.6), eave + 0.6, ridge, round(ridge - eave - 0.6, 2), 'hipped')]

    p = [
        # The front range: glass set back on the ground floor, the upper storey over it.
        h.part(s.box(14.5, 27.5, -22, 9), 0, 3.8),
        h.part(s.box(14.5, 24, 9, 23.5), 0, 3.8),
        h.part(s.box(12.6, 31.8, -24.2, 25.6), 3.8, 9.4),
        # The wing behind it.
        h.part(s.box(-32.6, 12.6, -18.2, -4.4), 0, 9.4),
    ]
    p += roof(10.7, 33.6, -26, 27.5, 9.4, 13)
    p += roof(-34.4, 11, -20, -3, 9.4, 12.3)
    w = h.part(s.box(9, 17, -18.4, -4.6), 10, 12.3, 2.3, 'gabled')       # the wing's ridge runs on into the front roof
    w[5] = 178.3
    p.append(w)
    # The small block joined to the wing.
    p += [
        h.part(s.box(-31.5, -16.5, -32, -21), 0, 4.7),
        h.part(s.box(-32.5, -15.8, -32.8, -20.4), 4.6, 7.5, 2.7, 'hipped'),
        h.part(s.box(-15.8, -11, -32.6, -20), 0, 4.8),
    ]
    # The columns along the front, and round the open south end.
    for i in range(10):
        o = -23.2 + i * 47.8 / 9
        p.append(h.part(s.circle(30.9, o, 0.55, 10), 0, 3.8))
    for a in (13.6, 19.4, 25.1):
        p.append(h.part(s.circle(a, 24.6, 0.55, 10), 0, 3.8))
    o = [(-34.4, -20), (-32.5, -20), (-32.5, -32.8), (-11, -32.8), (-11, -20), (10.7, -20), (10.7, -26), (33.6, -26), (33.6, 27.5), (10.7, 27.5), (10.7, -3), (-34.4, -3)]
    mark = ['..#######..',
            '.#########.',
            '###########',
            '.#########.',
            '.###.#.###.',
            '.###.#.###.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    return {'o': [s.ring(o)], 'p': p, 'v': 283, 'g': mark}
