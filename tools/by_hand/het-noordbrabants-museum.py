"""Het Noordbrabants Museum, 's-Hertogenbosch: the Gouvernement (Verwersstraat 41) and the former Provinciale Griffie on
the Waterstraat, between the forecourt off the Verwersstraat and the museum garden.

The Gouvernement began as a Jesuit college (1615), was fitted out for the military governor in 1629 and largely rebuilt
in 1768-69 by Pieter de Swart, Louis XVI, a stone front with a pedimented middle bay facing north-east onto the forecourt
(Rijksmonument 21894). Wim Quist added two wings when it became the museum (1984-87); in 2011-13 it was joined to the
Griffie block on the Waterstraat and the Design Museum (Museumkwartier). The Design Museum's own 2013 building on De
Mortel (the long block west of the garden) is a separate record and is not drawn here.

Sources: OpenStreetMap footprints (BAG 0796100000219192, the Gouvernement and the Quist wings; 0796100000241245, the
Griffie block); heights from 3D BAG (LoD 2.2 roof faces, ground 5.6 m NAP): Gouvernement eaves about 13 m, the flat top
of its broken roof 16.5 m, the south-east pavilion's ridge 18.5 m, the pediment 16.3 m; the Quist range 9.5-13.8 m; the
Griffie 14.2-14.5 m flat with an 18.9 m mansard range and a 20.3 m lift head. Esri aerial imagery for the layout.
Mansard and hipped forms are read from the aerials and the 3D BAG slopes; eave heights are rounded.

Frame: h.site(138) at the pin (on the Gouvernement's roof); `along` runs south-east along the palace range, `out` runs
south-west, toward the garden (negative `out` is the forecourt side).
"""


def draw(h):
    s = h.site(138)
    P = h.part
    p = [
        # Gouvernement: the 1768-69 range, broken (mansard) roof, and the higher south-east pavilion
        P(s.box(-19, 24, -4, 8), 0, 16.5, 3.5, 'mansard'),
        P(s.box(24, 34, -5, 9.5), 0, 18.5, 5.5, 'hipped'),
        P(s.box(4, 15, -5.5, -3.5), 0, 13.3),                     # the stone middle bay
        P(s.box(4, 15, -5.5, -2), 13.3, 16.3, 3, 'hipped'),        # its pediment, as a low hip
        P(s.box(24, 48, -7.5, -2), 0, 3.8),                       # low annex on the forecourt side
        # Quist wings, south-east
        P(s.box(34, 48, -3, 7), 0, 13.8, 4, 'gabled'),
        P(s.box(48, 77, -4, 11), 0, 9.7),
        P(s.box(60, 77, -5, -2), 0, 8),
        P(s.box(76, 81, 10, 65), 0, 4),                           # glazed gallery along the garden
        # Griffie block on the Waterstraat, north-west
        P(s.box(-31, -17, -3, 20), 0, 14.2),
        P(s.ring([(-37, 20), (-22, 20), (-22, 52), (-39, 55)]), 0, 18.9, 4.9, 'mansard'),
        P(s.box(-22, 14, 30, 52), 0, 14.5),
        P(s.box(-28, -23, 39, 45), 14.5, 20.3),                   # lift and plant head
        P(s.box(-4, 8, 8, 30), 0, 14.6, 5.3, 'gabled'),
        P(s.box(8, 18, 10, 60), 0, 9.6),                          # garden gallery (glass roof)
        P(s.box(4, 10, 52, 58), 0, 19.2),
        P(s.box(-17, -4, 8, 30), 0, 9.4),
    ]
    rings = [
        s.ring([(81.0, 40.9), (81.4, 50.9), (76.6, 64.8), (76.2, 13.3), (73.6, 10.6), (63.3, 10.5), (60.7, 7.8),
                (50.5, 7.8), (47.7, 5.1), (47.7, 7.8), (32.5, 7.7), (30.3, 10.4), (26.9, 10.7), (24.4, 8.3),
                (24.4, 7.1), (11.6, 7.7), (-2.3, 8.1), (-16.6, 8.7), (-16.6, -2.4), (24.0, -4.5), (24.1, -7.5),
                (31.1, -7.2), (31.2, -6.0), (47.6, -5.9), (47.6, -3.8), (60.3, -3.7), (68.4, -3.7), (76.7, -4.4),
                (77.1, 7.0), (77.6, 10.1), (81.1, 10.1)]),
        s.ring([(-39.5, 55.3), (-28.3, 8.8), (-25.6, -2.3), (-16.6, -2.4), (-16.6, 8.7), (-19.8, 18.8),
                (-21.1, 27.0), (-25.0, 30.6), (-20.9, 31.9), (-15.7, 32.4), (-15.4, 30.3), (-7.1, 31.1), (-7.3, 33.3),
                (-3.9, 33.6), (-2.3, 8.1), (11.6, 7.7), (11.4, 10.2), (18.3, 10.8), (14.8, 49.2), (13.8, 60.3),
                (4.5, 57.0), (6.9, 51.3), (-7.0, 50.0), (-7.1, 51.3), (-17.3, 50.4), (-17.2, 49.0), (-29.1, 47.8),
                (-31.2, 57.3)]),
    ]
    g = [
        '.....#.....',
        '....###....',
        '...#####...',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': rings, 'p': p, 'v': 228, 'g': g}
