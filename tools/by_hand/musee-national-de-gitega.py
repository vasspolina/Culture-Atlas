"""Musée national de Gitega, Burundi (1955).

From one photograph of the front (Wikimedia Commons, "BU Gitega (1).jpg"), one of the arches and the planted court
behind them (Flickr), and Esri's aerial view. A tall plain hall on the east with a strip of upright windows in its north
end; a long range of the same height behind; and between them a small open court, closed toward the forecourt by a lower
portico with three parabolic arches in front and by a wall with two more on its west side.

Measured on the aerial view: the plan, about 29 by 20 m. It is set where OpenStreetMap places the hall and the long
range, which is some 4 m north-west of the aerial view. OpenStreetMap leaves out the portico and the court. Estimated from the
photograph: 8 m for the hall and the range, 4.8 m for the portico. The back was seen only from above. `along` runs
east-south-east with the front, `out` south-south-west, away from the forecourt.
"""


def draw(h):
    s = h.site(110.4)
    part = h.part
    p = []

    def block(a0, a1, o0, o1, sides):
        """A block with its roof a little below the parapets on the sides named."""
        p.append(part(s.box(a0, a1, o0, o1), 0, 7.4))
        w = 0.35
        for q in sides:
            b = {'n': (a0, a1, o0, o0 + w), 'e': (a1 - w, a1, o0, o1), 'w': (a0, a0 + w, o0, o1)}[q]
            p.append(part(s.box(*b), 7.4, 8.0))

    block(-4.4, 5.5, -9.0, 8.8, 'new')           # the hall
    block(-17.9, -4.4, 0.4, 8.0, 'n')            # the long range
    block(-23.3, -17.9, 0.4, 10.3, 'nw')
    # The hall's window strip: six thin piers in front of the north end.
    for i in range(7):
        a = -2.6 + i * 1.05
        p.append(part(s.box(a - 0.12, a + 0.12, -9.35, -9.0), 1.8, 6.0))
    p.append(part(s.box(-2.9, 4.0, -9.4, -9.0), 6.0, 6.3))
    p.append(part(s.box(-2.9, 4.0, -9.4, -9.0), 1.5, 1.8))
    # The portico: a platform with steps, piers with the arches between them, and a deep band above.
    p.append(part(s.box(-19.2, -4.4, -9.9, 0.4), 0, 0.3))
    p.append(part(s.box(-19.0, -4.4, -9.4, 0.4), 0.3, 0.6))
    top = 4.8
    n = 3
    a0, a1 = -18.9, -4.4
    pitch = (a1 - a0) / n
    for i in range(n + 1):
        c = a0 + i * pitch
        lo, hi = max(a0, c - 1.25), min(a1, c + 1.25)
        p.append(part(s.box(lo, hi, -9.0, -8.6), 0.6, 2.4))
        lo, hi = max(a0, c - 1.6), min(a1, c + 1.6)
        p.append(part(s.box(lo, hi, -9.0, -8.6), 2.4, 3.6))
    p.append(part(s.box(a0, a1, -9.0, -6.6), 3.6, top))
    for lo, hi in ((-8.6, -7.8), (-5.2, -3.6), (-1.0, 0.4)):
        p.append(part(s.box(a0, a0 + 0.4, lo, hi), 0.6, 3.6))
    p.append(part(s.box(a0, a0 + 0.4, -6.6, 0.4), 3.6, top))
    o = s.ring([(-23.3, 0.4), (-18.9, 0.4), (-18.9, -9.0), (5.5, -9.0), (5.5, 8.8), (-4.4, 8.8), (-4.4, 8.0), (-17.9, 8.0),
                (-17.9, 10.3), (-23.3, 10.3)])
    mark = ['####.......',
            '####.......',
            '###########',
            '#.#########',
            '#.#########',
            '#.#########',
            '#.##.##.##.',
            '####.##.##.',
            '####.##.##.']
    return {'o': [o], 'p': p, 'v': 175, 'g': mark}
