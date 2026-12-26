"""Staatliches Museum Schwerin, Alter Garten 3, Schwerin: the gallery building by Hermann Willebrand, opened in 1882, and
the concrete extension by Scheidt Kasprusch with Reiner Becker, opened in 2016.

Measured: the plan, OpenStreetMap way 25538032 with its parts (portico, stairs, centre block, wings, apse, the low
galleries along both ends) and way 428483691 (the extension and the glass link to it).
From photographs (Wikimedia Commons: the front from Alter Garten, the front and lake side from across the water in 2013,
a high view from the castle in 2009, the extension): five columns on the mapped plan carry a pediment over the head of a
broad outdoor stair; a taller centre block behind with piers at its corners; two-storey wings with low metal roofs and
glazed lanterns; one-storey galleries below them at the ends; the extension as a plain box, its link raised above the
yard. OpenStreetMap's heights are corrected where the photographs disagree.
Estimated, scaled from those photographs: wings 12.5 m at the eaves, centre block 17 m, portico 15.5 m at its peak, low
galleries 7.5 m (OpenStreetMap has 4 and 7), extension 9 m, stairs 4 m. No height model was at hand for this one.
`along` runs along the front on Alter Garten from its north-west end south-east (bearing 151); `out` runs square to it,
south-west down the stairs; the extension lies behind, at negative `out`.
"""


def draw(h):
    s = h.site(150.7, 53.6264, 11.4183)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The two wings of the front, with low roofs and glazed lanterns along them.
    box(-33.9, -11.8, -14.8, 4.9, 0, 14.3, 1.8, 'hipped')
    box(4.1, 26.6, -15.3, 4.8, 0, 14.3, 1.8, 'hipped')
    box(-29.5, -15.5, -7.0, -2.8, 12.8, 15.2, 1.0, 'gabled')
    box(8.5, 22.5, -7.2, -3.0, 12.8, 15.2, 1.0, 'gabled')
    # The centre block, its corner piers, the hall behind it and the apse of the stair hall.
    box(-11.8, 4.2, -6.2, 5.8, 0, 17)
    box(-10.0, 2.4, -5.0, 4.0, 17, 18.6, 1.6, 'hipped')
    for a in (-11.0, 3.4):
        box(a - 1.0, a + 1.0, 3.9, 6.2, 0, 18.0)
        box(a - 0.4, a + 0.4, 4.6, 5.4, 18.0, 20.0)
    box(-11.8, 4.1, -15.2, -6.2, 0, 15.5, 1.5, 'hipped')
    p.append(h.part(s.arc(-3.9, -15.2, 0, 7.7, 180, 360, 20), 0, 13.5, 1.5, 'cone'))
    box(-5.1, -2.8, -24.2, -22.4, 0, 12)
    # The portico: platform, five columns, entablature and a pediment built up in steps.
    box(-11.9, 4.2, 5.8, 10.3, 0, 4)
    for a, o in ((-9.0, 8.5), (-6.4, 8.8), (-3.8, 8.8), (-1.2, 8.8), (2.4, 8.4)):
        p.append(h.part(s.circle(a, o, 0.55, 10), 4, 11.6))
    box(-11.4, 3.8, 5.8, 10.0, 11.6, 13.0)
    for i, half in enumerate((7.6, 5.7, 3.8, 1.9)):
        box(-3.8 - half, -3.8 + half, 5.8, 10.2, 13.0 + 0.625 * i, 13.625 + 0.625 * i)
    # The outdoor stairs down to Alter Garten.
    box(-9.4, 3.8, 10.3, 14.0, 0, 4)
    for i in range(8):
        box(-10.0, 6.2, 14.0 + 1.6 * i, 15.6 + 1.6 * i, 0, 3.6 - 0.45 * i)
    # The rear wings, and the low galleries at both ends.
    box(-41.5, -24.8, -40.8, -14.5, 0, 14.3, 1.8, 'hipped')
    box(18.3, 28.5, -31.3, -15.7, 0, 14.0, 1.5, 'hipped')
    box(-40.7, -33.9, -14.3, 5.7, 0, 7.5)
    box(26.6, 33.2, -31.4, 5.2, 0, 7.5)
    p.append(h.part(s.ring([(13.7, -32.3), (18.3, -31.3), (33.0, -31.3), (32.9, -38.1), (13.7, -37.9), (12.2, -36.3),
                            (11.5, -34.5), (12.2, -33.0)]), 0, 8.5))
    # The extension of 2016 and the raised glass link to it.
    box(-24.9, 12.7, -62.9, -48.5, 0, 9)
    box(-29.1, -26.2, -49.0, -40.8, 3, 7.3)
    box(-29.1, -24.9, -52.2, -49.0, 3, 7.3)
    outline = [s.ring([(-40.6, 5.8), (-33.9, 5.6), (-33.9, 4.9), (-11.8, 4.9), (-11.9, 10.3), (-9.4, 10.3), (-9.4, 13.9),
                       (-10.0, 13.9), (-10.0, 26.7), (6.2, 26.8), (6.2, 13.9), (3.8, 14.0), (3.8, 10.2), (4.2, 10.2),
                       (4.1, 4.8), (26.5, 4.8), (26.6, 5.3), (33.3, 5.2), (32.4, -31.3), (33.0, -31.3), (32.9, -38.1),
                       (13.7, -37.9), (11.5, -34.5), (13.8, -32.3), (18.3, -31.3), (18.3, -15.3), (4.2, -15.3),
                       (3.0, -18.8), (0.8, -21.5), (-2.8, -22.9), (-2.8, -24.3), (-5.1, -24.2), (-8.0, -21.8),
                       (-10.8, -18.9), (-11.9, -14.8), (-24.7, -14.7), (-24.8, -40.8), (-26.2, -40.8), (-26.2, -48.5),
                       (12.7, -48.5), (12.6, -63.0), (-25.0, -62.8), (-25.0, -52.2), (-29.1, -52.2), (-29.1, -40.8),
                       (-41.6, -40.7), (-41.4, -14.3), (-40.8, -14.3)])]
    # Its mark: the columned portico at the head of its stairs, between the lower wings.
    mark = ['...#...#...',
            '...##.##...',
            '..#######..',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#######.#',
            '###########']
    # Seen from Alter Garten, looking north-east up the stairs.
    return {'o': outline, 'p': p, 'v': 52, 'g': mark}
