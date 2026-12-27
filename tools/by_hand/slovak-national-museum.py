"""Slovak National Museum, Bratislava (Michal Milan Harminc, 1928, as OpenStreetMap records it from the monuments register):
the wedge-shaped block on the Danube embankment, with its temple front under a gable at the narrow west end.

The plan is OpenStreetMap's outline and court, checked on the aerial picture. No open height model of the city could be
reached, so the heights are scaled from photographs against the mapped widths: the west front (19 m wide) gives the cornice
22.5 m and the gable 28.5; the river front (84 m long, seen square across the Danube) gives the cornice 21.5 to 22 and the
ridge 29. The base storey, 8 m, stands forward of the front and carries the statues.
`along` runs east with the river front (bearing 91.3), `out` runs south, to the river.
"""


def draw(h):
    s = h.site(91.3, 48.140282, 17.1131225)
    part, ring = h.part, s.ring

    def ridge(r, base, top, roof, shape, down):
        q = part(ring(r), base, top, roof, shape)
        q[5] = down
        return q

    head = [(-15.6, -1.4), (-5.3, -3.0), (4.5, -7.4), (6.0, 6.0), (4.5, 18.2), (-2.6, 17.4), (-13.6, 18.2)]
    p = [
        # The base storey of the west front, its two corners and the middle with the door.
        part(ring([(-17.1, -1.5), (-5.2, -3.2), (-2.6, 17.4), (-14.7, 18.4), (-16.1, 17.8), (-16.4, 12.6)]), 0, 8.0),
        part(ring([(-18.6, 4.8), (-17.0, 4.5), (-15.5, 12.4), (-17.7, 12.6)]), 0, 9.0),
        # The upper front and its gable.
        part(ring(head), 0, 22.5),
        ridge([(-16.2, -1.9), (4.5, -4.6), (7.0, 17.0), (-14.0, 18.9)], 22.5, 28.5, 6.0, 'gabled', 178),
        # The flat dark roof between the front and the court.
        part(ring([(4.5, -7.4), (17.8, -3.5), (19.0, 5.8), (6.0, 6.5)]), 0, 25.0),
        # The street wing, the river wing and the rounded east end, round the wedge of the court.
        ridge([(-2.0, -5.9), (60.7, -22.3), (63.2, -13.6), (17.8, -3.3), (3.0, 1.0)], 0, 29.0, 7.0, 'hipped', 346),
        ridge([(-2.4, 18.6), (65.9, 18.0), (66.4, 8.9), (57.3, 5.5), (19.0, 5.8), (3.0, 6.0)], 0, 29.0, 7.0, 'hipped', 181),
        ridge([(51.5, -19.8), (60.7, -22.3), (63.5, -13.1), (65.7, -3.4), (66.4, 8.9), (66.0, 17.8), (57.0, 17.9), (57.3, 5.5), (55.4, -12.1)], 0, 29.0, 7.0, 'hipped', 88),
    ]
    outline = [ring([(-17.1, -1.7), (-5.2, -3.2), (-5.4, -4.9), (3.5, -7.4), (35.5, -16.1), (60.7, -22.3), (63.5, -13.1), (65.7, -3.4), (66.4, 8.9), (66.0, 17.8), (-2.4, 18.6),
                     (-2.8, 17.0), (-14.7, 18.3), (-16.1, 17.8), (-17.7, 12.6), (-18.6, 4.8)]),
               ring([(55.4, -12.1), (57.3, 5.5), (19.0, 5.8), (17.8, -3.5)])]
    # The west front: the gable, the four tall pilasters, the door in the base storey.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '##.##.##.##',
            '#####.#####']
    return {'o': outline, 'p': p, 'v': 65, 'g': mark}
