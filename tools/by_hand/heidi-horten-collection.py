"""Heidi Horten Collection, Hanuschgasse 3, Vienna: the "Stoecklgebaeude" in the court of the Hanuschhof, behind the
Albertina (built 1914 as the archducal chancellery; converted into the museum by the next ENTERprise architects,
opened June 2022: the facades and side wings kept, the middle gutted and refitted with offset exhibition floors, and
the ground floor cut away at the north-west corner for the entrance).

Footprint: OpenStreetMap way 326625570 "Stoecklgebaeude" (fetched from the OSM API), which the satellite view (Esri
World Imagery) matches: a block 39 m by 22 m whose east side is cut back by 7.3 m for 21 m, so that the west wing on
the garden and the short north and south wings stand round a small court open to the east. The pin lies inside it.

From the photographs (ArchDaily, Lukas Schaller and others, 2022: the long west front across the sculpture garden, the
north end with the cut-out entrance, the garden front square on) and the satellite view: three tall storeys of yellow
render under a cornice, rounded corners at the north-west and south-west, curved gables with an oculus over the corner
bays on the west, north and south faces, and grey metal hipped roofs over each wing, glazed in two large patches on
the west slope.

Published: four floors above ground (Bollinger + Grohmann), the footprint (OSM), OSM's height of 17 m. Estimated from
the photographs: the ground floor 5.5 m, the cornice at 15.5 m, the roofs 4 m high to 19.5 m, the gables to 19.2 m,
and the entrance cut 4 m along the west front and 8 m along the north.

`along` runs north-north-east (bearing 19) up the west front from its south-west corner; `out` runs east-south-east,
so the garden front is out = 0, the south end is along = -2 and the north end along = 37.4.
"""

STOECKL = [[16.3680075, 48.2038439], [16.367914, 48.2038647], [16.3678251, 48.203685], [16.3679177, 48.2036643],
           [16.3679031, 48.2036352], [16.3678815, 48.2035917], [16.3676267, 48.2036474], [16.3676133, 48.2036569],
           [16.3676114, 48.2036697], [16.367766, 48.2039725], [16.3677794, 48.2039808], [16.3677966, 48.203983],
           [16.3680499, 48.2039234], [16.3680075, 48.2038439]]


def draw(h):
    s = h.site(19, 48.2036697, 16.3676114)   # the south-west corner of the west front
    part = h.part
    p = []
    CORNICE, TOP = 15.5, 19.5
    # The west wing on the garden, with its rounded south-west corner; the ground floor stops short of the entrance cut.
    p.append(part(s.ring([(-1.3, 0.6), (0, 0), (32.6, -0.1), (32.6, 8.0), (27.9, 8.0), (27.9, 14.2), (-1.9, 14.3),
                          (-2.0, 1.9)]), 0, CORNICE))
    # Above the cut: the north-west corner, round-cornered, from the first floor up, and the north wing on the ground.
    p.append(part(s.ring([(32.6, -0.1), (35.6, -0.1), (36.8, 0.5), (37.45, 1.6), (37.4, 8.0), (32.6, 8.0)]),
                  5.5, CORNICE))
    p.append(part(s.ring([(27.9, 8.0), (37.4, 8.0), (37.3, 21.6), (27.9, 21.5)]), 0, CORNICE))
    # The south wing.
    p.append(part(s.ring([(-1.9, 14.3), (6.8, 14.4), (6.8, 21.7), (-1.7, 21.8)]), 0, CORNICE))
    # The hipped metal roofs: one long one over the west wing, one over each short wing.
    p.append(part(s.ring([(-2.0, 0.0), (37.4, 0.0), (37.4, 14.2), (-2.0, 14.3)]), CORNICE, TOP, 4.0, 'hipped'))
    p.append(part(s.ring([(27.9, 0.0), (37.4, 0.0), (37.3, 21.6), (27.9, 21.5)]), CORNICE, TOP, 4.0, 'hipped'))
    p.append(part(s.ring([(-2.0, 0.0), (6.8, 0.0), (6.8, 21.7), (-1.7, 21.8)]), CORNICE, TOP - 0.3, 3.7, 'hipped'))

    # The curved gables over the corner bays: a wall rising past the cornice, then its round head with the oculus.
    def gable(a0, a1, o0, o1, wide_along):
        p.append(part(s.box(a0, a1, o0, o1), CORNICE, 17.6))
        if wide_along:
            m = (a0 + a1) / 2
            p.append(part(s.box(m - 1.6, m + 1.6, o0, o1), 17.6, 19.2, 0.8, 'pyramidal'))
        else:
            m = (o0 + o1) / 2
            p.append(part(s.box(a0, a1, m - 1.6, m + 1.6), 17.6, 19.2, 0.8, 'pyramidal'))
    gable(0.3, 4.8, -0.2, 0.8, True)       # west front, south corner bay
    gable(30.6, 35.1, -0.2, 0.8, True)     # west front, north corner bay
    gable(36.6, 37.6, 1.2, 5.7, False)     # north face, west bay, over the entrance
    gable(-2.2, -1.2, 1.2, 5.7, False)     # south face, west bay

    mark = ['...........',
            '.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '###########']
    return {'o': [STOECKL], 'p': p, 'v': 109, 'g': mark}
