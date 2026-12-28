"""David and Alfred Smart Museum of Art, 5550 South Greenwood Avenue, University of Chicago, by Edward Larrabee Barnes, 1974
(architecture.uchicago.edu).

A plain limestone-faced box, almost windowless to the streets, one step lower along 56th Street, with a long lantern on the roof;
it is entered on the west through a low porch and a walled passage that lead to the court on its north side.

Only the museum's own building is drawn. Across the court stands its twin, the Cochrane-Woods Art Center, which belongs to
the Department of Art History, and is left out together with the half of the passage that leads to it.

Measured, from the USGS laser scan of 2017 (USGS_LPC_IL_4County_Cook_2017_LAS_2019), in metres above the lawn on Greenwood Avenue:
roof 8.1, lower south part 5.9 with a 6.4 wall on the street, lantern 11.2, porch 3.9, passage 4.1, and every plan line but
the east wall, which trees hide from the laser (taken from the aerial). OpenStreetMap's outline (way 152586233) lies about 1 m
further east than scan and aerial; the drawing is set halfway. Estimated: the thickness of the porch's roof and walls.

`along` runs east (bearing 90), `out` runs south.
"""


def draw(h):
    s = h.site(90, 41.793599, -87.600191)
    part, box = h.part, s.box
    W, E, N, S = -20.9, 20.3, -10.2, 29.3
    step = 18.7
    p = [
        part(box(W, E, N, step), 0, 8.1),
        part(box(W, E, step, S - .9), 0, 5.9),
        part(box(W, E, S - .9, S), 0, 6.4),
        part(box(-12.2, 11.8, -4.9, 1.8), 8.1, 11.2),
        # The passage, and the open porch in front of it.
        part(box(-19.5, -16.9, -20.6, N), 0, 4.1),
        part(box(-19.5, -16.9, -30.6, -20.6), 3.1, 4.1),
        part(box(-25.2, -19.5, -30.6, -20.6), 3.1, 3.9),
        part(box(-25.2, -16.9, -21.2, -20.6), 0, 3.1),
        part(box(-25.2, -16.9, -30.6, -30), 0, 3.1),
    ]
    outline = s.ring([(W, N), (-19.5, N), (-19.5, -20.6), (-25.2, -20.6), (-25.2, -30.6), (-16.9, -30.6), (-16.9, N), (E, N), (E, S), (W, S)])
    # The blank box, its lantern above, the low porch at its side.
    mark = ['...........',
            '....#####..',
            '....#...#..',
            '..#########',
            '..#.......#',
            '..#.......#',
            '###.......#',
            '#.#.......#',
            '#.#.......#',
            '#.#########']
    return {'o': [outline], 'p': p, 'v': 120, 'g': mark}
