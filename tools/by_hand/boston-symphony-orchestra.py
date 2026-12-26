"""Symphony Hall, Boston, home of the Boston Symphony Orchestra (McKim, Mead & White, completed 1900, as Wikipedia gives it).

Plan: OpenStreetMap's outline, its inner part for the hall and its Cohen Wing, the white office building joined to the
hall on the south-west; all fit the aerial photograph (Esri World Imagery). Photographs on Wikimedia Commons show the
front on Huntington Avenue, with its tall gable over a porch of eight Ionic columns, both long sides, and the whole from
the Prudential tower: a green pitched roof on a high hall with lunette windows, between two low flat-roofed aisles.
OpenStreetMap gives 12 m (taken here for the aisles) and 9.1 m for the Cohen Wing. Structurae gives 18.6 m for the hall,
which is its inside height; the eaves (19.8 m) and the ridge (25.8 m) are estimated from the photograph of the front
against the width of the gable. How far the porch stands out (2.6 m) is a guess. `along` runs south-east, towards
the front, and `out` south-west, from the middle of the building.
"""


def draw(h):
    s = h.site(132.4, 42.34281 + 3.75 / 111320, -71.08572 + 3.2 / 82290)
    part = h.part
    L, W, H = 31.7, 22.9, 11.5

    def e(*pts):        # corners read off the aerial, in metres east and north of the first reference point
        r = [[round(-71.08572 + x / 82290, 6), round(42.34281 + y / 111320, 6)] for x, y in pts]
        return r + [r[0]]

    porch = (L, L + 2.6)
    p = [part(s.box(-L, L, -W, -H), 0, 12.0), part(s.box(-L, L, H, W), 0, 12.0)]
    # The aisles' corner blocks stand forward a little and carry a low parapet.
    for a, b in ((-W, -W + 7.2), (W - 7.2, W)):
        p.append(part(s.box(L - 6, L + .5, a, b), 0, 12.5))
        p.append(part(s.box(-L - .3, -L + 6, a, b), 0, 12.5))
    # The hall and its gabled roof, with the square blocks at the point and the feet of each gable.
    p.append(part(s.box(-L, L, -H, H), 0, 25.8, 6.0, 'gabled'))
    for a in (-L + .7, L - .7):
        p.append(part(s.box(a - .7, a + .7, -1.3, 1.3), 24.6, 26.8))
        for o in (-H + .8, H - .8):
            p.append(part(s.box(a - .7, a + .7, o - .8, o + .8), 19.4, 21.2))
    # The porch: steps, eight columns (two by two at the ends), entablature and attic.
    p.append(part(s.box(L, L + 4.6, -H - 3, H + 3), 0, .7))
    p.append(part(s.box(L, L + 3.4, -H - 1.6, H + 1.6), .7, 1.3))
    for o in (-10.7, -8.9, -5.3, -1.8, 1.8, 5.3, 8.9, 10.7):
        p.append(part(s.circle(L + 1.8, o, .62, 12), 1.3, 9.6))
    p.append(part(s.box(porch[0], porch[1], -H, H), 9.6, 12.0))
    p.append(part(s.box(porch[0], porch[1] - .5, -H + .3, H - .3), 12.0, 13.4))
    # Plant on the south-west aisle roof.
    p.append(part(s.box(-12, 2, 15, 19), 12.0, 13.6))
    p.append(part(s.box(16, 22, 14.5, 20), 12.0, 14.0))
    # The Cohen Wing.
    wing = e((-19.2, -17.5), (-14.6, -21.7), (-12.4, -19.4), (-9.6, -21.9), (-6.6, -18.6), (11.3, -34.6), (-18.4, -66.7), (-43.2, -44.1))
    p.append(part(wing, 0, 9.1))
    outline = e((41.9, -0.6), (11.3, -34.6), (-18.4, -66.7), (-43.2, -44.1), (-19.2, -17.5), (-14.6, -21.7), (-12.4, -19.4), (-9.6, -21.9), (-6.6, -18.6), (-35.7, 8.1), (-4.9, 42.1))
    # The gable over the row of columns.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.....#..',
            '..#######..',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    return {'o': [outline], 'p': p, 'v': 292, 'g': mark}
