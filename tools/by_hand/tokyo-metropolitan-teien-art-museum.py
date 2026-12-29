"""Tokyo Metropolitan Teien Art Museum: a cream two-storey palace round a court, and a later glass and stone annex behind it.

The house was built in 1933 for Prince Asaka by the works office of the Imperial Household Ministry; the annex, by Kume Sekkei
with Hiroshi Sugimoto as adviser, dates from 2013 (the museum's own page on its buildings).
Plan traced on the aerial picture of Japan's mapping agency and OpenStreetMap's outline. The city's 3D model (Project PLATEAU) gives
12 m for the house and 10.2 m for the annex, with highest points of 16.2 m and 14.1 m. Square-on photographs of the entrance
front and the garden front, scaled to those widths, give the porch 6.5 m, the round bays, the loggia, the balcony, the open lookout
15.6 m and the low north range 5.7 m; other photographs show the annex from the garden. Estimated: the winter garden on the roof
14.2 m, the back of the house 11.4 m, the kitchen court ranges, the pavilion at the north end, and the annex cafe 5.8 m.
`along` runs north (5.8 degrees), `out` east through the entrance; the garden front faces south.
"""

def draw(h):
    s = h.site(5.8, 35.636799, 139.719189)
    bay = [(-13, 5), (-14.7, 4.2), (-15.9, 2.6), (-16.3, 1), (-15.9, -0.6), (-14.7, -2.2), (-13, -3)]
    p = [
        # The house: the ground floor is cut back on the garden side for the loggia.
        h.part(s.ring([(-13, -3), (10.4, -3), (10.4, -1.5), (3.2, -1.5), (3.2, 15), (10.4, 15), (10.4, 27.5), (-13, 27.5), (-13, 22.5), (-10, 22.5), (-10, 5.5), (-13, 5.5)]), 0, 4.6),
        h.part(s.ring([(-13, -3), (3.2, -3), (3.2, 15), (10.4, 15), (10.4, 27.5), (-13, 27.5)]), 4.6, 12),
        h.part(s.ring([(-8, -9.5), (-1.5, -9.5), (-1.5, -8.5), (10.4, -8.5), (10.4, -1.5), (3.2, -1.5), (3.2, -3), (-8, -3)]), 0, 11.4),
        h.part(s.box(-10.4, -3.2, 4, 14.5), 12, 14.2),           # the winter garden on the roof
        h.part(s.ring(bay), 0, 7.3),                             # the round bay on the garden
        h.part(s.box(-14.2, -13, 5.5, 18), 5.2, 6.5),            # the balcony over the loggia
        h.part(s.box(-16, -10, 5.2, 18), 0, 0.7),                # its steps
        # The lookout over the south-east corner: a flat roof on posts.
        h.part(s.box(-13, -7.9, 22, 27.5), 12, 12.9),
        h.part(s.box(-9.6, -7.9, 20, 23), 12, 14.9),
        h.part(s.box(-13.4, -5.2, 19.4, 27.9), 14.9, 15.6),
        # The entrance porch with its arch and its wide slab, and the round bay beside it.
        h.part(s.box(-4.6, -2.9, 27.5, 33.5), 0, 6.5),
        h.part(s.box(1.3, 3, 27.5, 33.5), 0, 6.5),
        h.part(s.box(-2.9, 1.3, 27.5, 33.5), 4.4, 6.5),
        h.part(s.box(-6, 4.2, 27.5, 34.4), 6.5, 7.3),
        h.part(s.arc(8.1, 27.5, 0, 2.15, 0, 180, 16), 4.7, 10.9),
        # The low ranges round the court, and the pavilion at the north end of the front.
        h.part(s.box(10.4, 26.5, 19.5, 27), 0, 5.7),
        h.part(s.box(21.5, 26.5, 0, 19.5), 0, 5),
        h.part(s.box(10.4, 24.7, -7, 0), 0, 6.5),
        h.part(s.box(23, 27.5, 27, 28.5), 0, 4),
        h.part(s.box(20.5, 28.2, 27, 29.6), 4, 4.5),
    ]
    for a, o in ((-12.7, 22.3), (-12.7, 27.2), (-8.2, 27.2)):
        p.append(h.part(s.box(a - 0.3, a + 0.3, o - 0.3, o + 0.3), 12.9, 14.9))
    for o in (6.1, 8.5, 10.8, 13.2, 15.5, 17.9):                 # the piers of the loggia, then two columns
        p.append(h.part(s.box(-13, -12.1, o - 0.35, o + 0.35), 0.7, 4.6))
    for o in (19.2, 21.3):
        p.append(h.part(s.circle(-12.6, o, 0.28, 12), 0, 4.6))
    # The annex: a tall hall, a gallery floor set over glass, the cafe under a thin roof on steel posts, the glass link.
    p += [
        h.part(s.box(4.8, 25.4, -58.5, -41.6), 0, 12.4),
        h.part(s.box(8.7, 25.1, -41.6, -39.7), 0, 9.5),
        h.part(s.box(10, 25.1, -39.7, -21), 0, 4.4),
        h.part(s.box(8.7, 25.1, -39.7, -19.8), 4.4, 10.2),
        h.part(s.box(-5, 10, -58, -31), 0, 5),
        h.part(s.box(-8.2, 8.7, -58.5, -28.2), 5, 5.8),
        h.part(s.box(-3.2, 4.8, -58.5, -39), 5.8, 7.8),
        h.part(s.box(-8.2, -7, -29.5, -28.2), 0, 5),
        h.part(s.box(-8.2, -5, -58.5, -57.4), 0, 5),
        h.part(s.box(5.2, 9.1, -25, -8.5), 0, 3.6),
    ]
    for i in range(9):
        o = -54.5 + i * 2.75
        p.append(h.part(s.box(-8.1, -7.8, o - 0.15, o + 0.15), 0, 5))
    house = [bay[0], (-13, 27.5), (-6, 27.5), (-6, 34.4), (4.2, 34.4), (4.2, 27.5), (20.5, 27.5), (20.5, 29.6), (28.2, 29.6), (28.2, 27), (26.5, 27), (26.5, 0), (24.7, 0), (24.7, -7), (10.4, -7), (10.4, -8.5)]
    annex = [(9.1, -8.5), (9.1, -19.8), (25.1, -19.8), (25.4, -58.5), (-8.2, -58.5), (-8.2, -28.2), (5.2, -28.2), (5.2, -8.5), (-1.5, -8.5), (-1.5, -9.5), (-8, -9.5), (-8, -3)]
    mark = ['####.......',
            '.#.#.......',
            '###########',
            '#.#.#.#.###',
            '########.##',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    return {'o': [s.ring(house + annex + bay[:0:-1])], 'p': p, 'v': 305, 'g': mark}
