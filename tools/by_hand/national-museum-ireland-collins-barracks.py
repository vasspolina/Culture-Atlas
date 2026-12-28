"""National Museum of Ireland, Decorative Arts and History, Collins Barracks, Benburb Street, Dublin.

The former Royal Barracks: first designed by Thomas Burgh about 1700, largely rebuilt by Henry Keene about 1770, the
east range added about 1760; made into a museum by Gilroy McMahon (National Inventory of Architectural Heritage,
no. 50070155, whose storeys, bays, breakfronts and roofs are followed here). Drawn: the museum's own buildings, that is
the four ranges round Clarke Square, the two lower wings that hold the front lawn, the glazed links at the corners and
the modern block on the north-east. The barrack buildings to the west (Riding School, Asgard shed) are not drawn.

Sources: OpenStreetMap way 48806099 and its parts 1499139180 to 1499139187 (plan); the Esri aerial (roofs, cross
gables, the modern block); the Inventory's photographs of the front, both wings and the square from north and south.
Measured: the plan. Estimated: heights. The front scales from its mapped width of 49.7 m to about 15.6 m at the cornice
and 19.2 m at the ridge, lantern 23 m; the three-storey wings to 11 m and 14.2 m. The square's other three ranges, also of
four storeys, are given the front's height. The modern block (12.5 m) is judged from its shadow beside the east range's;
no photograph of it was seen.

`along` runs east (bearing 90) and `out` south from the point the drawing was measured from; the corners are written as
metres east and north of it.
"""


def draw(h):
    s = h.site(90, 53.348389, -6.285861)

    def ring(pts):
        return s.ring([(x, -n) for x, n in pts])

    def part(pts, base, top, roof=0, shape='', across=0):
        return [[ring(pts)], base, top, roof, shape, None, across]

    E, R = 19.2, 3.6      # ridge of the four-storey ranges, and the height of their roofs
    p = [
        # The front range, with its pedimented centre standing a little forward on both sides, and the lantern.
        part([(-25.7, 5.6), (-26.1, -2.9), (23.6, -6.2), (24.1, 3.2)], 0, E, R, 'gabled'),
        part([(-6.0, 8.5), (-7.3, -4.9), (5.4, -5.8), (6.3, 7.7)], 0, E + 0.3, R, 'gabled'),
        part([(-1.9, 0.6), (-2.0, -1.8), (0.4, -2.0), (0.5, 0.4)], 18.0, 21.6),
        part([(-2.3, 1.0), (-2.5, -2.2), (0.8, -2.4), (0.9, 0.8)], 21.6, 23.0, 1.0, 'pyramidal'),
        # The two three-storey wings either side of the lawn, hipped at the street end.
        part([(-37.3, -35.6), (-35.2, -2.5), (-43.1, -2.0), (-45.2, -35.1)], 0, 14.2, 3.2, 'hipped'),
        part([(35.0, -39.5), (42.8, -39.5), (42.8, -7.3), (34.8, -6.8)], 0, 14.2, 3.2, 'hipped'),
        # West range, in two lengths where it bends, and its breakfront on the square.
        part([(-43.1, -2.0), (-34.0, -2.6), (-31.9, 26.0), (-41.3, 25.8)], 0, E, R, 'gabled'),
        part([(-41.3, 25.8), (-31.9, 26.0), (-27.5, 94.6), (-36.8, 95.2)], 0, E, R, 'gabled'),
        part([(-39.8, 44.9), (-30.4, 44.4), (-29.7, 55.2), (-39.2, 55.8)], 0, E + 0.3, R, 'gabled', 1),
        # East range, the same.
        part([(34.0, -6.8), (44.0, -7.3), (46.0, 27.0), (34.5, 27.6)], 0, E, R, 'gabled'),
        part([(34.5, 27.6), (46.0, 27.0), (49.9, 91.9), (38.9, 92.8)], 0, E, R, 'gabled'),
        part([(34.8, 42.5), (47.0, 41.8), (47.7, 53.0), (35.5, 53.8)], 0, E + 0.3, R, 'gabled'),
        # North range, with its breakfront.
        part([(-24.7, 101.5), (39.5, 97.8), (40.3, 108.1), (-24.1, 111.5)], 0, E, R, 'gabled'),
        part([(1.0, 99.4), (13.4, 98.7), (14.0, 109.5), (1.6, 110.2)], 0, E + 0.3, R, 'gabled', 1),
        # The glazed links that closed the corners: two on the front, two at the back.
        part([(-33.9, -2.6), (-26.1, -2.9), (-25.4, 6.6), (-33.3, 7.1)], 0, 14.5),
        part([(23.6, -6.2), (34.0, -6.8), (34.4, 2.4), (24.2, 3.0)], 0, 14.5),
        part([(-36.8, 95.2), (-27.5, 94.6), (-24.7, 101.5), (-24.1, 111.5), (-31.5, 112.0), (-33.4, 105.9), (-36.8, 98.9)], 0, 14.5),
        part([(38.9, 92.8), (49.9, 91.9), (50.8, 106.8), (49.7, 107.0), (50.0, 110.2), (40.4, 110.8), (39.5, 97.8)], 0, 14.5),
        # The modern block behind, a run of low steps beside a flat hall.
        part([(40.5, 110.8), (51.0, 110.1), (52.4, 134.2), (42.5, 134.8)], 0, 12.0),
        part([(51.0, 110.1), (60.9, 109.3), (62.4, 133.4), (52.4, 134.2)], 0, 12.5),
    ]
    mark = ['.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '####...####',
            '####...####']
    outer = ring([(-45.2, -35.1), (-37.3, -35.6), (-35.2, -2.5), (-7.0, -4.9), (5.4, -5.8), (34.8, -6.8), (35.0, -39.5),
                  (42.8, -39.5), (42.8, -7.3), (44.0, -7.3), (46.0, 27.0), (49.9, 91.9), (50.8, 106.8), (51.0, 110.1),
                  (60.9, 109.3), (62.4, 133.4), (42.5, 134.8), (40.5, 108.3), (-24.1, 111.5), (-31.5, 112.0),
                  (-36.8, 98.9), (-41.3, 25.8)])
    court = ring([(-33.3, 7.1), (-31.9, 26.0), (-27.5, 94.6), (-24.7, 101.5), (39.5, 97.8), (38.9, 92.8), (34.5, 27.6),
                  (34.4, 2.4), (6.3, 4.4), (6.3, 7.7), (-6.0, 8.5), (-6.2, 5.0)])
    return {'o': [outer, court], 'p': p, 'v': 357, 'g': mark}
