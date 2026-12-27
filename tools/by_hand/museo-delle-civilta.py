"""Museo delle Civilta, Rome (EUR): the Palazzo delle Scienze, the Palazzo delle Arti e Tradizioni Popolari, and the tall
colonnade that joins them across the garden on Piazza Marconi.

Planned from 1938 for the world's fair of 1942 (Italian ministry and Turismo Roma pages). The plans are OpenStreetMap's
outlines, which the Esri satellite view (0.24 m to the pixel) bears out; it also shows the hipped roofs, the courts and the
lower block across the court of the Palazzo delle Scienze. The long front with square piers below and round columns above
is seen on a drone photograph (Turismo Roma); the whole group from the west, with the open colonnade against
the sky, on a photograph from the square (Flickr). Estimated: the heights. The cornice's 22 m comes from the building's
shadow against that of the obelisk (45 m), which gives 22 to 25 m; the storeys are in proportion to the drone photograph.
Each front has more columns than are drawn. The front of the Palazzo delle Scienze, which faces north, is drawn like the
other; it was seen only from above. The low terrace south of it belongs to another plot and is left out.
`along` runs east-south-east with the two long fronts, `out` runs south-south-west.
"""


def draw(h):
    s = h.site(110.6)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))
    C, R = 22.0, 24.5              # cornice, ridge

    def bar(a0, a1, o0, o1):
        box(a0, a1, o0, o1, 0, R, R - C, 'hipped')

    def front(a0, a1, face, inward, n):
        """A long front: a deep porch of square piers below and a gallery of round columns above, under one cornice."""
        i, j = sorted((face, face + 4.5 * inward))
        box(a0, a1, i, j, 6.4, 8.4)
        box(a0, a1, i, j, 19.4, C)
        o = face + 1.0 * inward
        for k in range(n):
            a = a0 + 0.9 + (a1 - a0 - 1.8) * k / (n - 1)
            box(a - 0.8, a + 0.8, o - 0.8, o + 0.8, 0, 6.4)
            p.append(h.part(s.circle(a, o, 0.65, 8), 8.4, 19.4))

    # Palazzo delle Scienze: four ranges round a court, a lower block across it.
    bar(-36.1, 60.5, 9.0, 23.4)
    bar(-36.1, -21.0, 9.0, 81.3)
    bar(-36.1, 41.8, 62.0, 81.3)
    bar(25.2, 41.8, 9.0, 81.3)
    front(-36.1, 62.4, 4.5, 1, 14)
    box(-11.0, 9.0, 23.4, 62.0, 0, 13.0)
    # The link round a small court, and the long eastern range.
    box(41.8, 60.5, 26.1, 33.4, 0, C)
    box(41.8, 46.5, 23.4, 26.1, 0, C)
    bar(60.5, 84.4, -35.5, 82.8)

    # Palazzo delle Arti e Tradizioni Popolari: the front range and the one at right angles to it.
    bar(-34.1, 87.4, -156.5, -131.4)
    bar(64.6, 87.0, -156.0, -87.3)
    front(-34.1, 64.6, -126.9, -1, 14)
    # Its back ranges round a yard open to the south, and the block with the tall porch on the avenue.
    bar(-34.0, -14.5, -178.0, -156.5)
    bar(-51.2, 46.0, -215.7, -202.6)
    bar(29.4, 46.0, -215.7, -167.0)
    box(-51.2, -43.4, -203.0, -186.0, 0, C)
    bar(-54.2, -29.2, -186.6, -172.5)
    box(-54.2, -34.0, -172.5, -168.5, 19.4, C)
    for k in range(5):
        p.append(h.part(s.circle(-53.1 + 4.5 * k, -169.6, 0.8, 8), 0, 19.4))

    # The colonnade between the two palaces, open on both sides.
    box(58.9, 70.6, -88.0, -35.5, 18.6, C)
    for k in range(8):
        for a in (60.3, 69.2):
            p.append(h.part(s.circle(a, -85.6 + 6.8 * k, 0.95, 8), 0, 18.6))

    scienze = s.ring([(-36.1, 4.5), (62.4, 4.5), (62.4, -35.5), (84.4, -35.5), (84.4, 82.8), (60.5, 82.8), (60.5, 33.4), (41.8, 33.4),
                      (41.8, 81.3), (-36.1, 81.3)])
    arti = s.ring([(64.0, -87.3), (64.6, -128.0), (-34.1, -126.9), (-34.0, -168.5), (-54.2, -168.5), (-54.2, -186.6), (-51.2, -186.6),
                   (-51.2, -215.7), (46.0, -215.7), (46.0, -167.0), (29.4, -167.0), (29.4, -202.6), (-43.4, -202.6), (-43.4, -186.0),
                   (-29.2, -186.0), (-29.2, -178.0), (-14.5, -178.0), (-14.5, -157.0), (87.4, -155.5), (86.8, -87.3)])
    # Its mark: the long front, columns over piers.
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From the square, between the two palaces towards the colonnade.
    return {'o': [scienze, arti], 'p': p, 'v': 65, 'g': mark}
