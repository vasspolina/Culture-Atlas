"""Groeningemuseum, Bruges: Joseph Viérin's museum of 1929-30 (renovated 2002) in the former Eekhout abbey grounds
between the Dijver and the Groeninge lane, with the neo-gothic building by Jean-Baptiste Bethune that the museum has used
since 1995 to its south, and the old gatehouse of the Onze-Lieve-Vrouw provostry at Dijver 12, the museum's address and
entrance from the street (where the record's pin stands).

Sources: OpenStreetMap ways 299956629 (Groeningemuseum, outline from the city's GRB survey, 2025) and 299956630 (the
gatehouse), both kept as the outline; Esri World Imagery seen from above, which shows the Viérin block as a grid of
top-lit gallery rooms: seven large rooms under hipped roofs with glass lanterns, a double row of ten small top-lit
rooms along the garden (north) front, a long gallery under a glazed ridge on the east side and an octagonal hall at
the north-west corner; the Bethune building as a long slate-roofed range with a round stair turret at its east end;
Commons photographs of the Dijver gatehouse (a stone front with a curved pediment). Plan positions are taken from
the outline and the aerial image. No heights are published: all heights are estimates (galleries one tall storey,
eaves 7-8 m, lanterns to about 12 m; Bethune range eaves 9 m, ridge 16 m; gatehouse about 11 m).

The BRUSK exhibition hall (opened 2026) touches the north-east corner and is not part of this drawing.

Frame: `along` runs with the garden (north) front of the Viérin block, bearing 81, from its north-west corner;
`out` runs square to it, to the south, towards the Bethune building.
"""


def draw(h):
    s = h.site(81, 51.20543736107507, 3.2263407111167908)
    P = h.part
    parts = []

    # Viérin block: one slab under everything, then the top-lit rooms.
    slab = s.ring([(0.1, -0.1), (33.0, -0.1), (37.9, 4.1), (41.7, 5.8), (41.7, 40.7), (46.5, 40.7), (46.5, 44.6),
                   (16.6, 42.6), (3.0, 42.7), (1.4, 41.2), (-4.6, 41.2), (-6.0, 39.5), (-5.9, 31.3), (-7.9, 31.2),
                   (-7.9, 18.7), (-6.0, 5.0), (-3.7, 1.9), (-0.6, 2.7)])
    parts.append(P(slab, 0, 7))
    # garden front: two rows of five small top-lit rooms
    for i in range(5):
        a0 = 0.6 + i * 6.5
        parts.append(P(s.box(a0, a0 + 6.0, 0.5, 4.8), 0, 9, 2, 'hipped'))
        parts.append(P(s.box(a0, a0 + 6.0, 5.2, 9.6), 0, 9.5, 2.5, 'hipped'))
    # east gallery under a glazed ridge, low service yard south of it
    parts.append(P(s.box(33.4, 41.4, 5.5, 31.5), 0, 11, 3, 'gabled'))
    parts.append(P(s.box(33.4, 41.4, 31.5, 40.5), 0, 6))
    # the seven large rooms with lanterns, in three columns, and the two west rooms
    rooms = [(0.3, 10.6, 10.3, 25.6), (11.0, 21.8, 10.3, 19.8), (22.2, 33.0, 10.3, 24.8),
             (0.3, 10.6, 26.0, 42.0), (11.0, 21.8, 20.2, 31.6), (22.2, 33.0, 25.2, 42.3),
             (-7.6, -0.1, 16.0, 31.0)]
    for a0, a1, o0, o1 in rooms:
        parts.append(P(s.box(a0, a1, o0, o1), 0, 12.5, 4.5, 'hipped'))
    parts.append(P(s.box(-5.6, -0.1, 31.4, 40.8), 0, 10.5, 3, 'hipped'))
    parts.append(P(s.box(11.0, 21.8, 32.0, 42.3), 0, 8))
    # north-west octagonal hall with its lantern
    parts.append(P(s.ring([(-6.0, 5.0), (-9.3, 7.7), (-12.6, 6.8), (-15.3, 8.3), (-13.8, 11.0), (-14.7, 11.3),
                           (-11.5, 17.4), (-7.9, 18.7), (-1.0, 12.0)]), 0, 6.5))
    parts.append(P(s.circle(-7.0, 11.0, 4.2, 8), 0, 11, 3.5, 'pyramidal'))

    # south terrace, round court and the passage to the Bethune building
    parts.append(P(s.ring([(16.6, 43.0), (37.8, 44.5), (32.9, 45.6), (25.6, 49.6), (22.7, 49.9), (16.8, 53.1)]), 0, 3.5))
    parts.append(P(s.circle(15.8, 47.4, 3.5, 16), 0, 4))
    parts.append(P(s.ring([(22.7, 49.9), (25.6, 49.6), (28.9, 53.0), (25.7, 55.4)]), 0, 4.5))

    # Bethune's neo-gothic range, its west cross wing and the stair turret
    parts.append(P(s.ring([(3.0, 66.9), (8.4, 76.8), (34.0, 63.4), (28.6, 53.3)]), 0, 16, 7, 'gabled'))
    parts.append(P(s.ring([(-0.3, 60.1), (7.7, 56.2), (11.1, 62.8), (3.1, 66.8)]), 0, 14.5, 6, 'gabled'))
    parts.append(P(s.circle(33.3, 67.0, 2.0, 12), 0, 19, 5, 'cone'))

    # gatehouse on the Dijver (Dijver 12)
    gate = s.ring([(-34.9, -51.9), (-26.3, -58.7), (-22.4, -52.6), (-31.4, -46.4)])
    parts.append(P(gate, 0, 11, 3.5, 'hipped'))

    museum = [s.at(a, o) for a, o in [
        (41.7, 10.6), (41.7, 17.8), (44.6, 17.9), (44.5, 22.5), (41.6, 22.3), (41.6, 26.0), (43.1, 26.0), (43.1, 31.0),
        (41.6, 31.0), (41.6, 40.7), (46.5, 40.7), (46.5, 44.6), (37.8, 44.5), (34.7, 44.8), (32.9, 45.6), (25.6, 49.6),
        (28.9, 53.0), (34.2, 63.2), (33.0, 63.9), (35.2, 67.0), (33.5, 69.0), (31.4, 67.3), (30.4, 65.2), (8.4, 76.8),
        (2.8, 66.9), (-0.3, 60.1), (7.7, 56.2), (11.1, 62.8), (25.7, 55.4), (22.7, 49.9), (16.8, 53.1), (12.8, 47.5),
        (16.6, 42.6), (3.0, 42.7), (1.4, 41.2), (-4.6, 41.2), (-6.0, 39.5), (-5.9, 31.3), (-7.9, 31.2), (-7.9, 18.7),
        (-11.5, 17.4), (-14.7, 11.3), (-13.8, 11.0), (-15.3, 8.3), (-12.6, 6.8), (-9.3, 7.7), (-6.7, 3.8),
        (-3.7, 1.9), (-0.6, 2.7), (0.1, -0.1), (33.0, -0.1), (37.9, 4.1), (41.7, 5.8)]]
    museum.append(museum[0])

    return {
        'o': [museum, gate],
        'p': parts,
        'v': 171,
        'g': [
            '...........',
            '.#...#...#.',
            '###.###.###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
        ],
    }
