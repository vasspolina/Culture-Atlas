"""Museo del Vetro, Murano: Palazzo Giustinian, once the seat of the bishops of Torcello, on the Fondamenta Giustinian.

A patrician house in Gothic forms, rebuilt for the bishops after 1689 to a design by Antonio Gaspari (the museum's own
account). The canal front has three storeys, a row of round-headed windows with three balconies, and a large carved coat of
arms over the middle one. Behind it a brick wing with an open arcade runs into the garden.

Measured: the front (33 m), its depth and the garden wing from OpenStreetMap, where the palace is drawn in one outline with
its neighbours on both sides; the walls between them are taken from the kinks in that outline and Esri's aerial picture.
Scaled from the straight-on photograph against the 33 m: the eaves (14.2 m), balconies and coat of arms. Seen in photographs:
the canal front (Flickr, Artsupp), and the garden side with the arcade (Flickr).
Estimated: the slope of the roofs, the number of arches (7) and the depth of the arcade. The old bead factory beside the
garden and the low houses along the quay are left out.

`along` runs south-west with the quay, seen from the canal from right to left; `out` runs north-west, into the garden.
"""


def draw(h):
    s = h.site(219, 45.4566, 12.356861)
    part = h.part
    eave, c = 14.2, 0.6
    front = lambda a: -6.2 + (a + 15.3) * 0.024
    body = [(-15.3, -6.2), (17.7, -5.4), (17.3, 8.4), (3.2, 7.6), (-9.8, 7.6), (-15.3, 7.4)]
    p = [part(s.ring(body), 0, eave),
         part(s.ring([(-15.7, -6.8), (18.1, -6.0), (17.7, 8.6), (-15.7, 7.8)]), eave - 0.7, eave),     # the cornice
         part(s.ring([(-15.7, -6.8), (18.1, -6.0), (17.7, 8.6), (-15.7, 7.8)]), eave, eave + 2.6, 2.6, 'hipped'),
         # The garden wing: closed behind the arcade, whole above it.
         part(s.ring([(-9.8, 7.5), (-0.3, 7.5), (-1.6, 25.7), (-11.1, 25.1)]), 0, 4.4),
         part(s.ring([(-9.8, 7.5), (3.2, 7.5), (1.8, 26.0), (-11.1, 25.1)]), 4.4, 12.9),
         part(s.ring([(-9.5, 2.0), (3.9, 2.0), (2.1, 26.4), (-11.5, 25.5)]), 12.9, 15.6, 2.7, 'hipped')]
    # The columns of the arcade.
    for i in range(8):
        t = i / 7
        p.append(part(s.circle(2.9 - 1.3 * t, 8.0 + 17.6 * t, 0.25, 8), 0, 3.0))
        p.append(part(s.circle(2.9 - 1.3 * t, 8.0 + 17.6 * t, 0.45, 8), 3.0, 4.4))
    # Balconies: a wide one in the middle, one on each side.
    for a, w in ((c, 2.8), (c - 5.4, 1.6), (c + 5.4, 1.6)):
        y = front(a)
        p.append(part(s.box(a - w, a + w, y - 1.0, y), 4.9, 6.2))
    # The gable over the middle window and the coat of arms, narrowing to its crown.
    y = front(c)
    for w, z0, z1, d in ((2.5, 9.9, 10.3, 0.5), (1.7, 10.3, 10.9, 0.5), (1.0, 10.9, 12.2, 0.5), (1.2, 12.2, 13.0, 0.5), (0.6, 13.0, 13.9, 0.45)):
        p.append(part(s.box(c - w, c + w, y - d, y), z0, z1))
    # Two bands across the front, and the two low lanterns on the roof.
    for z in (4.5, 9.4):
        p.append(part(s.ring([(-15.3, -6.4), (17.7, -5.6), (17.7, -5.2), (-15.3, -6.0)]), z, z + 0.3))
    for a in (-9.3, 10.4):
        p.append(part(s.box(a - 1.2, a + 1.2, 0.2, 1.8), eave + 1.8, eave + 3.2))
    ring = s.ring(body[:4] + [(1.8, 26.0), (-11.1, 25.1), (-9.8, 7.8)] + body[5:])
    # Its mark: the cornice, the arms over the middle window, the row of windows and its balcony, the door.
    mark = ['###########',
            '#####.#####',
            '#.##...##.#',
            '#####.#####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '####...####',
            '#.#.#.#.#.#',
            '#####.#####']
    # The canal front, from across the water.
    return {'o': [ring], 'p': p, 'v': 322, 'g': mark}
