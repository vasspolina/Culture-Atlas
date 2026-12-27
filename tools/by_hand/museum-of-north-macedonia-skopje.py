"""Museum of the Republic of North Macedonia, Skopje (built 1971 to 1976, dates from the museum's own history page).

Two wings of square halls, joined corner to corner round a court, each hall a white panelled box raised over a recessed
ground floor, its roof folded along one diagonal so that the outer corner stands high; a long flat block joins the wings.
Seen: the museum's own period photograph of the west wing from the court, its drawn view from above (axonometric), its
plan, all on museum.org.mk, and the building from above (Esri World Imagery). Measured: the grid of squares, 14.6 m a
side, from OpenStreetMap's outline (way 32812963) and the aerial, which agree within a metre. Estimated: every height,
scaled off the period photograph from the width of the halls: floor of the halls 4.2 m, low corners 8.8 m, high corners
11.2 m; the flat block 8.6 m. The conservation centre with the red roof at the north end is another office, left out.
`along` runs up the west wing (bearing 41), `out` runs away from it along the east wing's side of the grid; the origin
is the record's pin as first recorded, in the court's south-west corner.
"""


def draw(h):
    s = h.site(41, 42.0025, 21.43583333)
    part = h.part
    FLOOR, LOW, HIGH = 4.2, 8.8, 11.2
    p = []

    def hall(a0, o0, east_west, ground=(2.2, 2.2, 2.2, 2.2)):
        """One square: ridge on its east-west diagonal, or on its north-south one."""
        a1, o1 = a0 + 14.7, o0 + 14.7
        n, e, so, w = (a1, o0), (a1, o1), (a0, o1), (a0, o0)
        halves = (((w, n, e), 356), ((w, so, e), 176)) if east_west else (((n, e, so), 86), ((n, w, so), 266))
        for tri, down in halves:
            q = part(s.ring(tri), FLOOR, HIGH, HIGH - LOW, 'skillion')
            q[5] = down
            p.append(q)
        g = ground
        p.append(part(s.box(a0 + g[0], a1 - g[1], o0 + g[2], o1 - g[3]), 0, FLOOR))

    # The west wing: three halls on the court, three behind them, two on the hill side.
    for a0, o0 in ((34.9, -38.9), (20.4, -24.0), (5.9, -9.2)):
        hall(a0, o0, True)
    for a0, o0 in ((20.2, -38.9), (5.7, -24.0), (-8.8, -10.4)):
        hall(a0, o0, True, (0, 0, 0.5, 0))
    hall(5.5, -38.9, True)
    hall(-9.0, -25.1, True)
    # The east wing: three halls to the court, two in the middle with skylights, three to the south.
    for a0, o0 in ((12.9, 20.2), (27.9, 34.8), (42.9, 49.6)):
        hall(a0, o0, False)
    for a0, o0 in ((12.9, 34.9), (27.9, 49.5)):
        hall(a0, o0, True, (0, 0, 0, 0))
        for da in (4.4, 7.9):
            for do in (4.4, 7.9):
                p.append(part(s.box(a0 + da, a0 + da + 2.6, o0 + do, o0 + do + 2.6), LOW, HIGH + 0.4))
    for a0, o0 in ((-1.8, 34.9), (12.9, 49.6), (27.9, 64.2)):
        hall(a0, o0, False)
    # The flat block between the wings, its ridge of skylights and the storey set back on its roof.
    p.append(part(s.ring([(5.9, 4.3), (5.9, 5.5), (12.9, 5.5), (12.9, 34.9), (-1.8, 34.9), (-1.8, 42), (-19.1, 42), (-19.1, -0.8),
                          (-8.8, -0.8), (-8.8, 4.3)]), 0, 8.6))
    p.append(part(s.box(-13.2, -3.1, 6.5, 34.7), 8.6, 11.4))
    p.append(part(s.box(1.0, 3.2, 11.7, 26.2), 8.6, 9.3))
    outline = [(49.6, -38.9), (5.0, -38.9), (4.9, -25.1), (-9.5, -25.1), (-9.5, -0.8), (-19.1, -0.8), (-19.1, 42.0), (-1.8, 42.0),
               (-1.8, 49.6), (12.9, 49.6), (12.9, 64.3), (27.9, 64.3), (27.9, 78.9), (42.6, 78.9), (42.6, 64.3), (57.6, 64.3),
               (57.6, 49.6), (42.6, 49.6), (42.6, 34.8), (27.6, 34.8), (27.6, 20.2), (12.9, 20.2), (12.9, 5.5), (20.6, 5.5),
               (20.6, -9.2), (35.1, -9.2), (35.1, -24.2), (49.6, -24.2)]
    # The row of folded halls seen from the court: tall at each corner, low between, over a shadowed ground floor.
    mark = ['.#...#...#.',
            '###.###.###',
            '###########',
            '#.###.###.#',
            '#.###.###.#',
            '###########',
            '...........',
            '.#..#.#..#.',
            '###########']
    # From the north-east, over the court, as in the museum's own drawing: both wings and the block between them.
    return {'o': [s.ring(outline)], 'p': p, 'v': 225, 'g': mark}
