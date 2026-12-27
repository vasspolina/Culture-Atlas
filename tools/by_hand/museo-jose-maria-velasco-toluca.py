"""Museo del Paisaje José María Velasco, Lerdo de Tejada 400, Toluca: the two-storey corner house at Lerdo and Nicolás
Bravo, with plain white walls, dark window frames and a courtyard under a glass roof.

From a photograph of the corner (whichmuseum.com), press photographs of the courtyard (La Razón) and Esri World Imagery from above.
The outline and the glass roof are measured on the aerial view; OpenStreetMap does not map the house. No height is
published: the walls (10 m) are scaled from the street doors, the roof and the glass are estimated.
Its neighbour to the north is the Museo Felipe Santiago Gutiérrez, drawn in its own file in the same frame.
Metres east and north of 19.293347, -99.657911, the frame the three museums on this street share.
"""


def draw(h):
    s = h.site(90, 19.293347, -99.657911)
    part = h.part

    def ring(pts):                      # given as (east, north)
        return s.ring([(e, -n) for e, n in pts])

    def box(e0, e1, n0, n1):
        return s.box(e0, e1, -n1, -n0)

    WALL, ROOF = 10.0, 9.3
    c = [(9.0, -4.0), (10.4, -33.4), (-11.6, -37.4), (-15.8, -5.2)]         # NE, SE (the street corner), SW, NW
    i = [(8.4, -4.6), (9.7, -32.9), (-11.0, -36.7), (-15.1, -5.8)]
    k = [(9.3, -4.0), (10.8, -33.7), (-11.6, -37.8), (-11.6, -37.3), (10.3, -33.3), (8.9, -4.0)]
    g = [(2.6, -10.8), (3.2, -26.0), (-9.0, -27.8), (-10.8, -12.2)]         # the courtyard's glass roof
    p = [part(ring(c), 0, ROOF)]
    p += [part(ring([c[n], c[(n + 1) % 4], i[(n + 1) % 4], i[n]]), ROOF, WALL) for n in range(4)]
    p.append(part(ring(k), WALL - 0.45, WALL + 0.1))                        # the cornice on the two streets
    p += [part(ring(g), ROOF, 9.7), part(ring([(0.4, -11.4), (0.9, -25.4), (-7.0, -26.8), (-8.6, -12.4)]), 9.7, 10.1)]
    # The window frames of both storeys, standing out a little: on Bravo (east) and on Lerdo (south).
    for n in range(6):
        t = (n + 0.5) / 6
        x, y = 9.0 + 1.4 * t, -4.0 - 29.4 * t
        for lo, hi in ((0.2, 3.5), (5.3, 8.6)):
            p.append(part(box(x - 0.1, x + 0.2, y - 0.8, y + 0.8), lo, hi))
        x, y = 10.4 - 22.0 * t, -33.4 - 4.0 * t
        for lo, hi in ((0.2, 3.5), (5.3, 8.6)):
            p.append(part(box(x - 0.8, x + 0.8, y - 0.3, y + 0.1), lo, hi))
    # Its mark: the corner house seen on its edge, two rows of windows running back from the corner.
    mark = ['.....#.....',
            '...#####...',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.###.#.#',
            '###########']
    # Seen from the street corner: the camera looks northwest.
    return {'o': [ring(c)], 'p': p, 'v': 318, 'g': mark}
