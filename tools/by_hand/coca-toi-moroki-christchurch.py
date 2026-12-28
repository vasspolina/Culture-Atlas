"""CoCA, the Centre of Contemporary Art Toi Moroki, 66 Gloucester Street, Christchurch, New Zealand: the gallery built for
the Canterbury Society of Arts, which moved here in 1968, a purpose-built example of the "Christchurch style" (Wikipedia).
It reopened after the earthquake repairs on 13 February 2016. Two concrete boxes face the street on either side of a
recessed glass stair and door, raised over a cafe on the west and an open carport on the east. Each wears a ribbed metal
skirt with half a pyramid behind it, a rooflight that slopes up from the street and drops in a sheet of glass at the
back; two more rows of four stand over the galleries behind.

Sources: OpenStreetMap way 93126802, kept for the plan; the open 1 m lidar of Christchurch, 2020-2021 (LINZ), read in the
building's own frame, which shows every rooflight; Esri World Imagery; photographs from Gloucester Street, old and new, and
of the rooflights from the roof and from inside (discoverywall.nz; Toi Otautahi).

Measured from the lidar, above the pavement: roof 10.8 m, side beams 11.4 and 11.1, skirts 11.9, rooflights 15.2 at the
peak, the lift house 13.6, the canopy 3.4. Estimates, from the front photograph: the underside of the upper floors (3.6 m),
the foot of the skirts (10.1), the depth of the carport. Each rooflight is three sloping faces that
meet at its peak. The office block to the east,
the low offices to the west and the sheds in the yard behind are not the gallery's and are left out.

`along` runs along the street to the east (bearing 90); `out` runs back from it to the south; from the point
-43.5301, 172.632.
"""

W, E, N, S = -1.9, 11.7, -16.2, 24.6


def draw(h):
    s = h.site(90, -43.5301, 172.632)
    part = h.part
    p = []

    # The galleries behind, and the two boxes on the street.
    p.append(part(s.box(W, E, -10.4, S), 0, 10.8))
    p.append(part(s.box(W, 4.2, N, -10.4), 3.6, 10.9))
    p.append(part(s.box(6.2, E, N, -10.4), 3.6, 10.9))
    # Under them: the cafe on the west, the open carport on the east with its wall and pier.
    p.append(part(s.box(W, 4.2, -15.9, -10.4), 0, 3.6))
    p.append(part(s.box(11.2, E, N, -10.4), 0, 3.6))
    p.append(part(s.box(6.2, 7.3, N, -10.4), 0, 3.6))
    # The recessed stair and door, and the canopy.
    p.append(part(s.box(4.2, 6.2, -11.4, -10.4), 0, 7.3))
    p.append(part(s.box(4.0, 6.4, -19.3, -14.5), 2.8, 3.4))
    # The beams along the sides, and the lift and stair houses.
    p.append(part(s.box(W, -1.4, -9.4, S), 10.8, 11.4))
    p.append(part(s.box(11.3, E, -9.4, S), 10.8, 11.1))
    p.append(part(s.box(3.3, 7.0, -1.8, 5.3), 10.8, 13.6))
    p.append(part(s.box(0.6, 3.3, -1.2, 4.6), 10.8, 13.6, 2.0, 'skillion'))
    p[-1][5] = 180
    # The skirts on the street, and the walls the rooflights stand on.
    for a0, a1 in ((-1.4, 3.6), (6.5, 11.4)):
        p.append(part(s.box(a0, a1, -16.6, -10.4), 10.1, 11.9))
        p.append(part(s.box(a0, a1, 5.0, 24.4), 10.8, 11.9))
        # The rooflights: half pyramids, the peak at the back.
        for o0, o1 in ((-16.0, -10.5), (5.0, 9.6), (10.0, 14.5), (14.9, 19.5), (19.9, 24.4)):
            m = (a0 + a1) / 2
            for ring, falls in (([(a0, o0), (a1, o0), (m, o1)], 0), ([(a0, o0), (m, o1), (a0, o1)], 270), ([(a1, o0), (a1, o1), (m, o1)], 90)):
                p.append(part(s.ring(ring), 11.9, 15.2, 3.3, 'skillion'))
                p[-1][5] = falls
    return {
        'o': [s.ring([(W, N), (4.2, N), (4.2, -11.4), (6.2, -11.4), (6.2, N), (E, N), (E, S), (W, S)])],
        'p': p,
        'v': 158,    # looking south at the street front, the rows of rooflights climbing behind
        'g': [
            '..#.....#..',
            '.###...###.',
            '#####.#####',
            '...........',
            '####...####',
            '####.#.####',
            '####.#.####',
            '...........',
            '####.#.#..#',
            '####.#.#..#',
        ],
    }
