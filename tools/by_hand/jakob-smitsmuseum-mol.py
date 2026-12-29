"""Jakob Smitsmuseum, Mol-Sluis: the old rectory of the parish, a banded brick house of two storeys with a gable over its door, a low wing
to its right and more at the back.

By P.J. Taeymans, 1892, enlarging a rectory of 1862; a museum since 1977 (Flemish heritage inventory, 52918). The low wing, once the
caretaker's, was taken into the museum in the works of 2022-2024, which also renewed the roofs and made the shed in the garden the
picture store (VRT NWS). Plan: OpenStreetMap's outline. Heights are measured: Flanders' open lidar of 2013-2015 (house 12.7 m to the
ridge, door gable 11.3 m, low wing 7.7 m, back wing 7.9 m, shed 3.7 m); the newest aerial shows the same volumes after the works. The
small extension behind the house lies under a tree: its 3.5 m is estimated. Left out: chimneys, gable tops, roof windows, fence.
`along` runs with the street (bearing 70), `out` runs south-south-east towards it.
"""


def draw(h):
    s = h.site(70, 51.211369, 5.133603)

    def b(a0, a1, o0, o1, top, rise=0, falls=None):
        q = h.part(s.box(a0, a1, o0, o1), 0, top, rise, 'gabled' if rise else '')
        q[5] = falls
        return q
    p = [b(-8.6, 3.7, -4.4, 5.4, 12.7, 4.3, 160), b(.3, 3.7, 1, 5.8, 11.3, 2.9, 70),      # house, gable over the door
         b(3.7, 12.1, -4.3, 5.1, 7.7, 3.7, 160),                                           # low wing and its bay
         h.part(s.ring([(8.4, 5), (12, 5), (11.4, 5.1), (10.6, 5.9), (9.2, 5.9)]), 0, 4),
         b(-11.4, -4.7, -11.8, -.1, 7.9, 2.6, 70), b(-12.7, -11.4, -5.2, -2.8, 5),         # back wing
         b(-.9, 3.9, -9.5, -4.3, 3.5), b(6.8, 13.3, -20, -7.8, 3.7, 1.3, 70)]              # extension, shed
    o = [s.ring([(-8.6, 5.4), (8.4, 5.1), (9.2, 5.9), (10.6, 5.9), (11.4, 5.1), (12.1, 5.1), (12.1, -4.3), (3.9, -4.3), (3.9, -9.5), (-.9, -9.5),
                 (-.9, -4.4), (-4.7, -4.4), (-4.7, -11.8), (-11.4, -11.8), (-11.4, -5.2), (-12.7, -5.2), (-12.7, -2.8), (-11.4, -2.8),
                 (-11.4, -.1), (-8.6, -.1)]), s.box(6.8, 13.3, -20, -7.8)]
    return {'o': o, 'p': p, 'v': 325, 'g': [
        '.....#.....',
        '.######....',
        '########...',
        '########...',
        '#.#.#.##...',
        '#.#.#.#####',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '#####.#####']}
