"""National Museum in Poznan, Aleje Marcinkowskiego 9: the former Kaiser Friedrich Museum (Karl Hinckeldeyn, 1900 to 1903)
and the long north wing (designed by Marian Trzaska at the turn of the 1970s, opened in 2001).

The old building is a sandstone block with a pedimented front under a green copper roof, four ranges round a glazed hall.
The new wing runs north from it down the avenue, a plain low box with a barrel-shaped roof showing above it.

Measured: the plan from OpenStreetMap (way 35276947, and way 737394206 for the old building). Scaled from a straight-on
photograph of the front, 48.5 m wide: cornice 17.2 m, pediment 21.4 m, ridge about 21.5 m, the new wing's street wall about
10 m. From above (Esri World Imagery): the hipped, glazed and barrel roofs and where they stand. Estimated: the heights of
the glazed roofs, of the back corners and of everything on the new wing's roof. The street falls to the north and east,
which is not drawn. Seen in photographs (whitemad.pl, the museum's site, waymarking.com): the west front, the south side,
the east back, the new wing's entrance. Architects and dates: Wikipedia and the city's plaque on the building.

`along` runs north down the avenue (bearing 2.1) from the seam between old and new, `out` runs east, away from the avenue;
the old front is at out = -7.
"""


def draw(h):
    # The corner where the new wing's street wall meets the old building, 46.4 m east and 30.4 m south of the record's pin.
    s = h.site(2.1, 52.408377, 16.929585)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The front range: walls, cornice, hipped copper roof, and the gable that closes it at the north end.
    p.append(part(box(-45.9, 0, -6.7, 4.6), 0, 16.4))
    p.append(part(box(-46.5, .3, -7.3, 4.6), 16.4, 17.6))
    roof(box(-45.7, -.6, -6.5, 4.6), 17.6, 21.6, 4, 'hipped')
    p.append(part(box(-1.4, 0, -5.5, 3.2), 17.6, 20.2))
    # The middle of the front, its pediment, and the block with the flagstaff behind it.
    m = -22
    p.append(part(box(m - 8.2, m + 8.2, -8, -5), 0, 17.6))
    roof(box(m - 8.8, m + 8.8, -8.2, -1.5), 17.6, 21.4, 3.8, 'gabled', None, 1)
    p.append(part(box(m - 1.3, m + 1.3, -4.4, -2), 20.5, 22.3))
    for a, o in ((m - 10, -6.4), (m + 10, -6.4), (-45.2, -6), (-1, -6.2)):
        p.append(part(s.circle(a, o, .7, 10), 17.6, 20.2))
    # The south range along Paderewskiego, copper to the street and glass inside.
    p.append(part(box(-45.7, -34, 4.6, 45), 0, 16.4))
    roof(box(-45.7, -34, 4.6, 45), 16.4, 19.2, 2.8, 'gabled')
    # The back: a corner pavilion at either end with a glazed roof between them.
    p.append(part(box(-46.6, -35, 44.6, 56.4), 0, 16.8))
    roof(box(-46.6, -35, 44.6, 56.4), 16.8, 20.8, 4, 'hipped')
    p.append(part(box(-35, -18, 45, 55.6), 0, 16.4))
    roof(box(-35, -18, 45, 55.6), 16.4, 19.6, 3.2, 'gabled')
    p.append(part(box(-18, -5.5, 45, 56.4), 0, 16.4))
    roof(box(-18, -5.5, 45, 56.4), 16.4, 19.6, 3.2, 'hipped')
    # The hall in the middle under its glass roof, and the flat-roofed range to its north.
    p.append(part(box(-34, -16, 4.6, 45), 0, 15.4))
    roof(box(-33.2, -16.6, 8, 39.5), 15.4, 19.6, 3, 'gabled')
    p.append(part(box(-16, -6, 4.6, 45), 0, 15.6))
    roof(box(-14.6, -8, 9, 38), 15.6, 16.8, 1.2, 'gabled')
    # The new wing: the low box on the avenue, the strip behind it, and the end that steps out at the north-east.
    p.append(part(s.ring([(0, 0), (85.6, 0), (85.6, 36), (54.5, 43.3), (-6, 45), (-6, 9.9), (0, 9.8)]), 0, 10))
    p.append(part(box(54.5, 97.4, 35.9, 49.1), 0, 10.4))
    p.append(part(box(4, 52, 29.8, 37.6), 10, 11.8))
    p.append(part(box(38, 50, 18.5, 25.5), 10, 12.4))
    # The barrel roof over its middle hall.
    roof(box(-1, 37.5, 11.5, 25), 10, 14, 3, 'round')
    # The platform with steps before the new entrance.
    p.append(part(box(60, 84, -5, 0), 0, 1.4))

    outline = s.ring([(-46.2, -7.3), (0, -7.3), (0, 0), (85.6, 0), (85.6, 36), (97.4, 36), (97.4, 49), (54.5, 49.3), (54.5, 43.3), (-6, 45), (-5.4, 56.4), (-46.6, 56.4)])
    # The front: pediment over the middle, long roof, tall windows above the arched ones.
    mark = ['.....#.....',
            '.#########.',
            '#####.#####',
            '####...####',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 92, 'g': mark}
