"""Bursa Museum of Turkish and Islamic Art: the Yesil Medrese, the madrasa of the Green Mosque complex (early 1400s).

Low ranges of cells under tiled roofs round three sides of a garden court, with an arcade of eighteen columns along
them; the entrance under its curved eaves in the middle of the north-west front; and opposite it, closing the court,
the tall square lecture hall with a lead dome on an eight-sided drum, about 10 m across.

Measured: the plan, from the scaled plan in the TDV Islam Encyclopedia (36 x 38.5 m in its text), set on the
OpenStreetMap outline (ways 407484818 and 407484819). Estimated: the heights, from the spacing of the bays in a
straight view of the front (eaves 6.2 m, entrance 7.4 m) and, for the hall, from its proportion to the arcade in a
photograph of the court (walls 10 m, drum 12.6 m, dome 16.6 m). Seen: the entrance front, a side wall, the court with
the hall, and from above; not the hall from the street.

`along` runs north-east with the entrance front (bearing 55.6), `out` runs south-east through the court; the front is
at out = -9.5 and the hall ends at out = 41.
"""


def draw(h):
    s = h.site(55.6, 40.1816, 29.0732)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    # The cells: the entrance range in two halves, the two side ranges.
    p.append(part(box(-14.9, 3, -9.5, -2), 0, 6.2))
    p.append(part(box(7.1, 25, -9.5, -2), 0, 6.2))
    p.append(part(box(-14.9, -7.7, -2, 28.5), 0, 6.2))
    p.append(part(box(17.6, 25, -2, 28.5), 0, 6.2))
    # The arcade round the court: columns, and the wall over the arches.
    for o in (1.9, 5.5, 9.1, 12.9, 17.3, 20.8, 24.4):
        for a in (-4, 13.9):
            p.append(part(s.circle(a, o, .3, 8), 0, 3))
    for a in (-.8, 2.7, 6.8, 10.3):
        p.append(part(s.circle(a, 1.9, .3, 8), 0, 3))
    p.append(part(box(-4.4, 14.3, 1.5, 2.3), 3, 6))
    p.append(part(box(-4.4, -3.6, 2.3, 27), 3, 6))
    p.append(part(box(13.5, 14.3, 2.3, 27), 3, 6))
    # Their tiled roofs, with the chimneys.
    roof(box(-15.5, 25.6, -10.1, 2.9), 6.2, 8.8, 2.6, 'hipped')
    roof(box(-15.5, -3, -10.1, 29), 6.2, 8.8, 2.6, 'hipped')
    roof(box(12.9, 25.6, -10.1, 29), 6.2, 8.8, 2.6, 'hipped')
    spots = [(a, -2.6) for a in (-6, -1.5, 11.5, 16)] + [(a, o) for a in (-8.6, 18.6) for o in (5, 11, 17, 22.5)]
    for a, o in spots:
        p.append(part(box(a - .4, a + .4, o - .4, o + .4), 8, 9.8))
        roof(box(a - .5, a + .5, o - .5, o + .5), 9.8, 10.6, .8, 'pyramidal')
    # The entrance: a taller frame round a deep arched opening, and the eaves that curve out over it.
    p.append(part(box(1.4, 3, -10, -4), 0, 7.3))
    p.append(part(box(7.1, 8.7, -10, -4), 0, 7.3))
    p.append(part(box(3, 7.1, -10, -4), 5, 7.3))
    p.append(part(box(3, 7.1, -4, -2), 0, 6.2))
    p.append(part(box(.6, 9.5, -11.3, -4), 7.3, 7.7))
    roof(box(.6, 9.5, -11.3, -2), 7.7, 9, 1.3, 'hipped')
    # The lecture hall and the wall that closes the court on either side of it.
    p.append(part(box(-7.7, 17.6, 26.8, 28.5), 0, 6.2))
    p.append(part(box(-2, 12.1, 26.8, 41.1), 0, 9.6))
    p.append(part(box(-2.3, 12.4, 26.5, 41.4), 9.6, 10))
    p.append(part(s.circle(5.05, 34.1, 6.7, 8), 10, 12.6))
    roof(s.circle(5.05, 34.1, 6, 36), 12.6, 16.4, 3.8, 'dome')
    p.append(part(s.circle(5.05, 34.1, .2, 8), 16.2, 17.4))
    # The steps up to the hall from the court.
    p.append(part(box(3.3, 6.8, 24.9, 26.8), 0, 1.7))
    p.append(part(box(1, 9.1, 25.2, 26.8), 0, .9))

    outline = s.ring([(-14.9, -9.5), (25, -9.5), (25, 28.5), (12.1, 28.5), (12.1, 41.1), (-2, 41.1), (-2, 28.5), (-14.9, 28.5)])
    # The entrance arch under its curved eaves, the dome of the hall above.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '...#####...',
            '###########',
            '..#######..',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    return {'o': [outline], 'p': p, 'v': 125, 'g': mark}
