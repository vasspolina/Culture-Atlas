"""Museo Antropológico Reina Torres de Araúz, Panama City: the old Panama Railroad station on Plaza Cinco de Mayo.

H. E. Bartlett (OpenStreetMap), built 1912, opened 1913 (La Estrella). A long two-storey front to the plaza: six tall
columns between two pavilions, each with a deep arch, a clock and a small pediment; a balustrade above; a lower open
porch at each end; two low flat blocks behind; a raised box with roof lights; and a long hall under a red hipped roof.
Closed since 2013 for restoration. The new building put up beside it on the north is left out.

Plan: OpenStreetMap's outline and parts, checked on Esri World Imagery (0.1 m a pixel), which agrees within 1.5 m.
Heights are estimates: scaled from square-on photographs of the front against its 42.5 m length (columns 8.4 m,
balustrade 12 m, pavilions 13.2 m, end porches 6 m). OpenStreetMap gives 15 m, which the photographs do not support.
The heights of the rear blocks and the hall are the least certain: they were seen only from above.

`along` runs up the front to the north-north-west (338.4 degrees); `out` runs away from the plaza.
"""


def draw(h):
    s = h.site(338.4)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    S, N, F, B = -7.5, 35.0, -8.3, 10.3               # the main block: south, north, front, back
    w = 7.5                                           # a pavilion's width
    # The main block behind the columns.
    box(S + w, N - w, F + 3.4, B, 0, 11.0)
    box(S, S + w, F + 5.0, B, 0, 11.0)
    box(N - w, N, F + 5.0, B, 0, 11.0)
    # The columns on a low step, and the entablature and balustrade they carry.
    box(S + w, N - w, F + 0.4, F + 3.4, 0, 0.6)
    for i in range(6):
        a = S + w + (N - S - 2 * w) * (i + 0.75) / 6.5
        p.append(h.part(s.circle(a, F + 1.3, 0.55, 14), 0.6, 8.4))
    box(S + w, N - w, F + 0.5, F + 3.4, 8.4, 10.3)
    box(S + w, N - w, F + 0.1, F + 3.4, 10.3, 10.8)
    box(S + w, N - w, F + 0.7, F + 1.2, 10.8, 12.0)
    # The two pavilions: piers either side of an open arch, stepped in at its top; cornice, pediment, plain attic.
    for a0 in (S, N - w):
        a1, c = a0 + w, a0 + w / 2
        box(a0, c - 1.8, F, F + 5.0, 0, 10.3)
        box(c + 1.8, a1, F, F + 5.0, 0, 10.3)
        for half, z in ((1.8, 7.3), (1.4, 6.6)):
            box(c - 1.8, c - half + 0.45, F, F + 5.0, z - 0.7, z)
            box(c + half - 0.45, c + 1.8, F, F + 5.0, z - 0.7, z)
        box(c - 1.8, c + 1.8, F, F + 5.0, 7.3, 10.3)
        box(a0 - 0.5, a1 + 0.5, F - 0.6, F + 5.0, 10.3, 10.8)
        for half, z0 in ((3.9, 10.8), (2.7, 11.3), (1.5, 11.8)):
            box(c - half, c + half, F - 0.6, F + 1.0, z0, z0 + 0.5)
        box(a0 + 0.2, a1 - 0.2, F + 1.0, B, 10.8, 13.2)
    # The balustrade along the back.
    box(S + w, N - w, B - 0.6, B, 11.0, 12.0)
    # The open porches at both ends: a flat roof on corner piers and a row of columns.
    for a0, a1, outer in ((-12.8, S, -12.8), (N, 38.9, 38.9)):
        q = -0.8 if outer > 0 else 0.0
        box(a0, a1, F + 1.0, B, 4.6, 6.0)
        for o in (F + 1.0, F + 5.4, F + 9.8, F + 14.2, B - 0.8):
            box(outer + q, outer + q + 0.8, o, o + 0.8, 0, 4.6)
    # The low rear blocks on either side of the hall.
    box(-12.8, 0.4, B, 24.0, 0, 6.0)
    box(26.0, 38.9, B, 24.0, 0, 6.0)
    # The box with roof lights over the middle, and the hall behind it.
    box(3.9, 16.3, 4.6, 16.4, 11.0, 13.0)
    box(3.9, 16.3, B, 16.4, 0, 11.0)
    for i in range(3):
        for j in range(3):
            box(5.6 + 3.4 * i, 7.2 + 3.4 * i, 6.4 + 3.2 * j, 8.0 + 3.2 * j, 13.0, 13.4)
    box(4.9, 20.6, 16.4, 40.5, 0, 11.2, 3.4, 'hipped')
    outline = [(-12.8, -8.3), (38.9, -8.3), (38.9, 24.0), (26.0, 24.0), (26.0, 10.3), (20.6, 10.3), (20.6, 40.5), (4.9, 40.5),
               (4.9, 10.3), (0.4, 10.3), (0.4, 24.0), (-12.8, 24.0)]
    # Its mark: the front, a pavilion with its arch at each end of the colonnade.
    mark = ['.#.......#.',
            '###########',
            '###########',
            '###.....###',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From Plaza Cinco de Mayo: the camera looks east-north-east.
    return {'o': [s.ring(outline)], 'p': p, 'v': 72, 'g': mark}
