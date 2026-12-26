"""Museo Nacional del Peru (MUNA), Lurin, beside Pachacamac: a square box of concrete lattice over a cross of low terraces.

By leonmarcial arquitectos (ArchDaily). Two of its storeys are under the ground and are not drawn.
Measured: the plan is OpenStreetMap's (89.5 by 92.8 m square, four terraces about 17 m deep) and agrees with the Esri satellite
view; the heights are read off the architects' section A-A against its scale bar (terraces 5.3 m, roof 14 m, raised middle
15.8 m, skylight 16.5 m); the roof plan states floors at +14.02 and +15.77. Photographs on ArchDaily show the entrance side, two
more sides and the building from the air. Estimated: how far the wall behind the lattice stands back, the width of the
openings, and the height of the ticket canopy, from photographs. `along` runs south-east with the entrance front, `out` south-west.
"""


def draw(h):
    s = h.site(139.4, -12.254268, -76.91078)
    p = []
    A, O = 44.75, 46.4

    def add(ring, base, top, *holes):
        p.append([[ring, *holes], base, top, 0, '', None, 0])

    # The four terraces; the entrance is a wide opening cut in the south-western one.
    add(s.box(-A, -12.5, O, O + 17), 0, 5.4)
    add(s.box(12.5, A, O, O + 17), 0, 5.4)
    add(s.box(-12.5, 12.5, O, O + 11), 0, 5.4)
    add(s.box(-12.5, 12.5, O + 11, O + 17), 4.0, 5.4)
    add(s.box(-A, A, -O - 16.3, -O), 0, 5.4)
    add(s.box(-A - 17.6, -A, -O, O), 0, 5.4)
    add(s.box(A, A + 17.6, -O, O), 0, 5.4)
    # The upper box: walls set back behind the lattice, two open courts, and a third under a grid of beams.
    of = lambda e, n: s.of([-76.9110868 + e / 108784, -12.2544682 + n / 111320])
    courts = [of(35.85, 66.35), of(26.55, -23.55), of(76.85, 18.1)]
    holes = [s.box(a - 8.2, a + 8.2, o - 8.8, o + 8.8) for a, o in courts]
    ring = s.box(-A, A, -O, O)
    add(s.box(-A + 3.5, A - 3.5, -O + 3.5, O - 3.5), 0, 13.4, *holes)
    add(ring, 13.2, 14.0, *holes)
    a, o = courts[2]
    for i in range(1, 5):
        add(s.box(a - 8.2 + i * 3.28 - 0.25, a - 8.2 + i * 3.28 + 0.25, o - 8.8, o + 8.8), 13.2, 14.0)
        add(s.box(a - 8.2, a + 8.2, o - 8.8 + i * 3.52 - 0.25, o - 8.8 + i * 3.52 + 0.25), 13.2, 14.0)
    # The lattice: whole above, and below it left open in the middle of each side.
    add(ring, 8.0, 13.2, s.box(-A + 0.7, A - 0.7, -O + 0.7, O - 0.7))
    for q in (-1, 1):
        for a0, a1 in ((-A, -18), (18, A)):
            add(s.box(a0, a1, *sorted((q * O, q * (O - 0.7)))), 5.4, 7.7)
            add(s.box(*sorted((q * A, q * (A - 0.7))), a0 * O / A, a1), 5.4, 7.7)
    # The raised middle of the roof, and the skylight over the hall.
    a, o = of(30.75, 25.75)
    add(s.box(a - 22.8, a + 22.8, o - 22, o + 22), 14.0, 15.8)
    add(s.box(a - 9, a + 9, o - 9, o + 9), 15.8, 16.5)
    # The ticket hall: a long canopy on beams beside the square.
    t = h.site(15.3, -12.254771, -76.911758)
    add(t.box(-34.6, 34.6, -9.6, 9.6), 3.9, 4.7)
    add(t.box(-31, 31, -4, 6), 0, 3.9)
    outline = [s.ring([(-A, O + 17), (A, O + 17), (A, O), (A + 17.6, O), (A + 17.6, -O), (A, -O), (A, -O - 16.3), (-A, -O - 16.3),
                       (-A, -O), (-A - 17.6, -O), (-A - 17.6, O), (-A, O)]), t.box(-34.6, 34.6, -9.6, 9.6)]
    # Its mark: the lattice over the terrace, with the wide door.
    mark = ['...#####...',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '###########',
            '####...####',
            '####...####']
    # Seen from the square: the entrance front faces south-west.
    return {'o': outline, 'p': p, 'v': 49, 'g': mark}
