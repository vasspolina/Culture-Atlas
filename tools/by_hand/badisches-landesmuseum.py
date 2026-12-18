"""Badisches Landesmuseum in the Karlsruhe Palace (Schloss Karlsruhe), Karlsruhe.

The palace was begun in 1715 for Margrave Karl Wilhelm as the centre of the fan-shaped town; it was rebuilt from 1749
to 1781 by Albrecht Friedrich von Kesslau after designs by Leopoldo Retti and Balthasar Neumann, finished by Philippe
de La Guepiere, burnt out in 1944 and rebuilt outside in its old form; the museum has filled it since. The tower, the
old lead tower at the hub of the 32 streets, stands behind the corps de logis on a short link wing; it was cut down and
given its cupola in 1785.

Sources: OpenStreetMap's outline of the palace (way "Schloss Karlsruhe", Q517334) and its parts, checked against
aerial imagery (it fits the walls) and photographs on Wikimedia Commons: the aerial view from the south-west and the
drone view from the south down the axis. Published: the tower's 51 m (the height before 1785, de.wikipedia); the
viewing platform near 42 m. Estimated from the photographs and OSM: the eaves (about 13.5 m on the wings, 15 m on the
corps de logis), the mansard roofs (to 24 to 27 m), the tower at 50 m to the top of its lantern (OSM gives 50 m), the
white belvederes on the end pavilions (31 m) and the lanterns on the corner pavilions.

`along` runs east (bearing 94.4, square to the palace axis) and `out` runs south down the axis towards the town; the
frame's origin is the middle of the tower. The corps de logis lies between out = 40 and 54, the two wings run out at
45 degrees to the end pavilions at out = 90 to 100.
"""


def draw(h):
    s = h.site(94.4, 49.0139715, 8.404429625)
    part = h.part
    # The palace's ground, as OpenStreetMap maps it (it fits the aerial imagery), in this frame.
    ground = [(-5.2, 54.2), (24.9, 54.1), (24.9, 61.0), (31.8, 61.0), (65.5, 93.7), (65.3, 94.0), (67.9, 96.5),
              (68.1, 96.2), (70.4, 98.5), (72.6, 96.3), (75.3, 96.1), (78.5, 92.8), (78.5, 90.5), (81.0, 87.8),
              (43.3, 51.4), (43.3, 40.5), (47.6, 40.5), (47.5, 31.2), (43.6, 31.2), (41.6, 29.2), (37.4, 29.2),
              (35.3, 31.3), (30.9, 31.3), (30.9, 39.5), (8.4, 39.6), (8.4, 28.9), (5.0, 28.9), (4.9, 8.5), (2.4, 5.7),
              (5.7, 2.3), (5.7, -2.4), (2.3, -5.7), (-2.4, -5.7), (-5.7, -2.3), (-5.6, 2.4), (-2.3, 5.7), (-5.1, 8.5),
              (-5.1, 28.9), (-8.9, 29.0), (-8.9, 39.7), (-31.1, 39.7), (-31.1, 31.8), (-35.5, 31.8), (-37.8, 29.4),
              (-41.6, 29.5), (-44.0, 31.8), (-47.9, 31.8), (-48.0, 40.7), (-43.3, 40.8), (-43.3, 50.7), (-59.0, 66.7),
              (-59.0, 67.5), (-73.4, 82.5), (-73.8, 82.2), (-80.9, 89.5), (-78.0, 92.1), (-78.0, 94.3), (-75.2, 97.1),
              (-72.9, 97.2), (-70.1, 99.8), (-63.3, 92.9), (-63.7, 92.5), (-32.5, 61.2), (-24.7, 61.1), (-24.7, 54.2)]
    outline = [s.ring(ground)]
    p = []
    # Corps de logis: two storeys and a mezzanine under a mansard with two rows of dormers.
    p.append(part(s.box(-24.8, 24.9, 39.6, 54.2), 0, 25.0, 10.0, 'mansard'))
    # Its middle risalit, a little taller, and the portico (balcony) before the door.
    p.append(part(s.box(-9, 9, 40.5, 54.2), 0, 26.5, 10.0, 'mansard'))
    p.append(part(s.box(-6, 6, 54.2, 58.3), 0, 6.0))
    # The corner pavilions where the wings meet the corps de logis, each with a small lantern.
    for k in (1, -1):
        p.append(part(s.ring([(24.9 * k, 39.6), (43.3 * k, 39.6), (43.3 * k, 51.0), (32.1 * k, 61.0), (24.9 * k, 61.0)]),
                      0, 27.0, 11.5, 'mansard'))
        p.append(part(s.circle(34.5 * k, 49.0, 1.8, 12), 26.0, 29.5, 1.5, 'dome'))
        # Rear pavilions behind the corps de logis, towards the park.
        p.append(part(s.box(min(30.9 * k, 47.6 * k), max(30.9 * k, 47.6 * k), 29.3, 40.5), 0, 23.0, 8.0, 'hipped'))
    # The two wings, at 45 degrees down to the forecourt.
    p.append(part(s.ring([(65.5, 93.7), (76.1, 83.1), (36.8, 45.0), (26.4, 55.7)]), 0, 24.0, 10.5, 'mansard'))
    p.append(part(s.ring([(-63.7, 92.5), (-28.2, 56.3), (-38.6, 45.9), (-74.0, 82.0)]), 0, 24.0, 10.5, 'mansard'))
    # The end pavilions, with their white belvederes.
    p.append(part(s.ring([(63.8, 91.9), (70.4, 98.5), (72.6, 96.3), (75.3, 96.1), (78.5, 92.8), (78.5, 90.5),
                          (81.0, 87.8), (74.2, 81.2)]), 0, 25.5, 11.0, 'mansard'))
    p.append(part(s.ring([(-63.7, 92.5), (-73.8, 82.2), (-80.9, 89.5), (-78.0, 92.1), (-78.0, 94.3), (-75.2, 97.1),
                          (-72.9, 97.2), (-70.1, 99.8)]), 0, 25.5, 11.0, 'mansard'))
    for a, o in ((71.8, 90.5), (-72.1, 91.3)):
        p.append(part(s.circle(a, o, 2.4, 16), 22.0, 28.0))
        p.append(part(s.circle(a, o, 2.4, 16), 28.0, 31.0, 3.0, 'dome'))
    # The link wing from the corps de logis back to the tower.
    p.append(part(s.box(-8.9, 8.4, 29.0, 39.6), 0, 21.0, 7.0, 'hipped'))
    p.append(part(s.box(-5.1, 4.9, 5.7, 29.0), 0, 20.0, 6.0, 'hipped'))
    # The tower: the shaft, a gallery stage, the cupola, the lantern and its cap.
    p.append(part(s.circle(0, 0, 5.8, 8), 0, 33.0))
    p.append(part(s.circle(0, 0, 5.4, 8), 33.0, 36.0))
    p.append(part(s.circle(0, 0, 5.4, 16), 36.0, 43.0, 7.0, 'round'))
    p.append(part(s.circle(0, 0, 2.2, 8), 42.0, 47.0))
    p.append(part(s.circle(0, 0, 2.2, 12), 47.0, 50.0, 3.0, 'onion'))
    # Its mark: the long front with its tower behind, and the belvederes at the ends.
    mark = ['.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '#...###...#',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the forecourt, looking north up the axis at the front and the tower.
    return {'o': outline, 'p': p, 'v': 4, 'g': mark}
