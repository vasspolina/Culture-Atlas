"""Odesa National Fine Arts Museum: the Potocki Palace, Sofiivska Street 5a (1823 to 1828; architect unknown, approved by
Francesco Boffo in 1828; galleries and wings joined to it in later rebuilds).

Sources: OpenStreetMap's outline of the museum (way 424509788, named "Одеський національний художній музей") and its
portico roof (way 436640708), checked against Esri satellite imagery, which matches them to about 2 m; the photographs
"Sofievskaya-5a23.jpg" (the court front and the north-west gallery, from the court) and "Odessa Art Museum Front.jpg"
(the portico, from the court garden) on Wikimedia Commons; Ukrainian and English Wikipedia (two storeys, a six-column
portico with a pediment, curved galleries joining the main block to the side wings round a cour d'honneur).
Published: two storeys, six columns, the plan (from the mapped outline). Estimated from the photographs: the main
block's eaves at 14 m and hipped roof to 17.5 m, the giant columns to 12 m and the pediment to 16.8 m, the one-storey
curved gallery at 7.5 m, the wings at 9 m, the small red-roofed block behind at 11 m. The south-east wing of the court
is gone (other buildings stand there); only the start of its gallery remains, as mapped.

`along` runs south-east along the court front (bearing 139.5), from the pin in the main block; `out` runs south-west
from it into the court, towards Sofiivska Street. The court front is at out = 8.8; the portico stands before it.
"""


def draw(h):
    s = h.site(139.5)
    part = h.part
    p = []
    # The main block: two tall storeys under a low hipped roof, with two rooms projecting at the back.
    p.append(part(s.box(-12.4, 18.0, -8.8, 8.8), 0, 17.5, 3.5, 'hipped'))
    p.append(part(s.box(-12.1, -3.6, -13.1, -8.8), 0, 14.0))
    p.append(part(s.box(9.5, 18.0, -13.6, -8.8), 0, 14.0))
    # The south-east end: a lower block and the stub of the curved gallery that once led to the south-east wing.
    p.append(part(s.box(18.0, 32.0, -12.1, 4.0), 0, 12.0))
    p.append(part(s.ring([(17.6, 4.0), (31.2, 4.0), (31.1, 9.2), (27.1, 12.7), (25.2, 11.0), (23.3, 9.6), (21.4, 9.0),
                          (19.6, 8.8), (17.6, 8.9)]), 0, 7.5))
    # The portico: a plinth, six giant columns, the entablature and the pediment facing the court.
    p.append(part(s.box(-5.3, 10.7, 8.8, 14.5), 0, 1.0))
    for i in range(6):
        p.append(part(s.circle(-4.3 + 2.8 * i, 13.5, 0.6, 12), 1.0, 12.0))
    p.append(part(s.box(-5.3, 10.7, 8.8, 14.5), 12.0, 13.2))
    pediment = part(s.box(-5.3, 10.7, 6.0, 14.5), 13.2, 16.8, 3.6, 'gabled')
    pediment[5] = 139.5          # slopes fall along the front: the ridge runs out into the court
    p.append(pediment)
    # The north-west gallery: one storey, curving forward from the main block to the wing.
    p.append(part(s.ring([(-12.2, -0.6), (-17.5, -0.4), (-21.4, 0.6), (-25.6, 2.8), (-29.2, 5.7), (-29.3, 14.6),
                          (-25.5, 15.1), (-25.1, 13.7), (-24.1, 12.0), (-22.7, 10.6), (-21.0, 9.2), (-18.7, 8.1),
                          (-15.5, 7.2), (-12.4, 7.1)]), 0, 7.5))
    # The north-west wing: two ranges with skylit roofs and the link between them; the outer range fronts the court.
    p.append(part(s.box(-45.5, -29.3, 5.5, 14.6), 0, 9.0, 1.5, 'hipped'))
    p.append(part(s.box(-30.1, -25.9, 14.6, 25.9), 0, 9.0))
    p.append(part(s.box(-47.2, -26.1, 25.7, 37.6), 0, 9.0, 1.5, 'hipped'))
    # Behind the gallery: the small red-roofed block that the museum's outline takes in.
    p.append(part(s.box(-25.9, -12.2, -13.4, -5.1), 0, 11.0, 3.0, 'hipped'))
    outline = [(-12.2, -0.6), (-17.5, -0.4), (-21.4, 0.6), (-25.6, 2.8), (-29.2, 5.7), (-45.5, 5.5), (-45.6, 14.4),
               (-29.3, 14.6), (-30.1, 25.8), (-47.1, 25.7), (-47.2, 37.5), (-26.2, 37.6), (-26.1, 25.9), (-25.5, 15.1),
               (-25.1, 13.7), (-24.1, 12.0), (-22.7, 10.6), (-21.0, 9.2), (-18.7, 8.1), (-15.5, 7.2), (-12.4, 7.1),
               (-12.4, 8.7), (-5.3, 8.8), (-5.5, 13.8), (10.6, 14.5), (10.8, 8.7), (17.6, 8.9), (19.6, 8.8), (21.4, 9.0),
               (23.3, 9.6), (25.2, 11.0), (27.1, 12.7), (31.1, 9.2), (31.3, 0.4), (32.1, -12.1), (18.0, -11.8),
               (17.9, -13.5), (9.6, -13.6), (9.5, -8.7), (-3.7, -8.9), (-3.6, -13.1), (-12.1, -13.1), (-25.8, -13.4),
               (-25.9, -5.5), (-12.2, -5.1)]
    # The mark: the pedimented portico of six columns.
    mark = ['.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the court, as in the photographs: the camera looks north-east at the portico.
    return {'o': [s.ring(outline)], 'p': p, 'v': 49.5, 'g': mark}
