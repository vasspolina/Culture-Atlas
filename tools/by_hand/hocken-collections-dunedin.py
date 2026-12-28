"""Hocken Collections (Uare Taoka o Hakena), 90 Anzac Avenue, Dunedin, New Zealand: the former dairy factory and offices of
the Co-operative Dairy Company of Otago, of the early 1950s (1951 on Wikipedia, 1954 in the library's own blog), which the
University of Otago's library of New Zealand history has occupied since 1998. A plain two-storey rendered front looks west,
with a tall frame of piers round the door and a glass canopy; behind it lie wide factory halls under low gabled roofs, the
two nearest the front running across the building, the next three running back from them, and one more across.

Sources: OpenStreetMap way 159925411 ("Hocken Collections"), kept as the outline; the open 1 m lidar of Dunedin, 2021
(LINZ), read in the building's own frame; Esri World Imagery, which shows every ridge and gutter; photographs of the front
("HockenLibrary.jpg", Wikimedia Commons; NZ Musician; Bella Vista Motels; Southern Heritage Trust). The hipped store in
the yard and the university's workshops next door are separate buildings and are left out.

Measured from the lidar, above the ground at the door: front 8.2 m, front ridges 10.2 with gutters at 8.1, back ridges 7.9 to
9.5 with gutters at 5.8, the raised roof on the south 10.3, the low east strip 4.8. Estimates: the frame round the door
(6.9 m high, 10 m wide), its piers and the canopy, from the photographs.

`along` runs back from the front (bearing 69, east-north-east); `out` runs to its right, south-east; from the point
-45.8698, 170.518.
"""

OUTLINE = [(-52.2, -17.9), (-46.6, -17.9), (-46.6, -21.4), (-45.9, -21.9), (44.8, -21.9), (44.8, 8.1), (39.4, 8.1), (39.4, 6.5),
           (22.1, 6.5), (22.1, 17.9), (19.8, 17.9), (19.8, 21.6), (-16.4, 21.4), (-46.6, 10.8), (-46.6, 6.7), (-52.2, 6.7)]


def draw(h):
    s = h.site(69, -45.8698, 170.518)
    part = h.part
    p = []

    def gable(a0, a1, o0, o1, eave, top):
        p.append(part(s.box(a0, a1, o0, o1), eave, top, round(top - eave, 1), 'gabled'))

    # Front block, two storeys.
    p.append(part(s.box(-52.2, -46.6, -17.9, 6.7), 0, 8.2))
    # The two halls that run across the building, and the slanting south wall they end on.
    p.append(part(s.ring([(-46.6, -21.4), (-45.9, -21.9), (-16.4, -21.9), (-16.4, 21.4), (-46.6, 10.8)]), 0, 8.1))
    gable(-46.6, -31.4, -21.6, 6.0, 8.1, 10.2)
    gable(-31.4, -16.4, -21.6, 6.0, 8.1, 10.2)
    # The raised roof along their south ends.
    p.append(part(s.ring([(-41.0, 6.0), (-16.4, 6.0), (-16.4, 12.4), (-29.5, 12.4)]), 8.1, 10.3))
    # The three halls that run back.
    p.append(part(s.box(-16.4, 22.1, -21.9, 10.0), 0, 5.8))
    gable(-15.0, 21.6, -20.6, -5.6, 5.8, 7.9)
    gable(-15.0, 21.6, -5.2, 9.8, 5.8, 8.0)
    p.append(part(s.ring([(-16.4, 10.0), (22.1, 10.0), (22.1, 17.9), (19.8, 17.9), (19.8, 21.6), (-16.4, 21.4)]), 0, 7.2))
    gable(-15.8, 19.8, 10.6, 21.4, 7.2, 9.5)
    # The hall across the back, and the low strip behind it.
    p.append(part(s.box(22.1, 39.4, -21.9, 6.5), 0, 5.8))
    gable(22.4, 39.2, -21.6, 6.3, 5.8, 8.3)
    p.append(part(s.box(39.4, 44.8, -21.9, 8.1), 0, 4.8))
    # The door: a frame of piers, and the canopy.
    p.append(part(s.box(-52.9, -52.2, -10.8, -0.6), 6.2, 6.9))
    for o in (-10.5, -9.2, -7.9, -3.5, -2.2, -0.9):
        p.append(part(s.box(-52.9, -52.2, o - .3, o + .3), 0, 6.2))
    p.append(part(s.ring([(-52.9, -9.2), (-54.8, -8.6), (-55.4, -5.7), (-54.8, -2.8), (-52.9, -2.2)]), 3.5, 3.8))
    return {
        'o': [s.ring(OUTLINE)],
        'p': p,
        'v': 85,    # looking east at the front and the long north side of the halls behind
        'g': [
            '...........',
            '...........',
            '###########',
            '###########',
            '#.#######.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.###.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
        ],
    }
