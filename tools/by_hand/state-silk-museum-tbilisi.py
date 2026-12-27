"""The State Silk Museum, 6 Giorgi Tsabadze Street, Tbilisi: the main building of the Caucasian Sericulture Station, by
Alexander Szymkiewicz, 1890-1892 (the museum's own dates); restored 2020-2024.

A long two-storey brick house over a basement, its middle and its two ends a little forward, with an arched porch before
the door, a parapet, and a stair bay at the back. The first roof had a swelling mansard over the middle and a spire on
each front corner; they are gone. It is drawn as it stands: a hipped metal roof, a plainer raised roof over the middle,
low pyramids with a small dormer on the front corners, and the lift added behind it in the restoration.

Measured: the outline from OpenStreetMap (way 135869289); the porch, the middle and the ends from the building's first
plan (Tbilisi Architecture Archive), which agrees with it; the roofs' plan from satellite imagery, 2015 to 2026.
Estimated: every height, from the photograph of the whole front in that archive, by the man standing before it. Seen: the
front, whole and in parts, before and after the restoration, and the west end. The back is known only from above.

`along` runs with the front from west to east (bearing 60.8); `out` runs south, away from the front, which is at +8.
"""


def draw(h):
    s = h.site(60.8, 41.7218827, 44.7882046)
    part, box = h.part, s.box
    p = []

    def roof(ring, base, top, rise, shape, to=None, across=0):
        p.append([[ring], base, top, rise, shape, to, across])

    A0, A1, B, F = -20.5, 20.9, -8.4, 7.6
    # The body on its plinth, the middle and the ends a little forward, the cornice between the storeys.
    p.append(part(box(A0, A1, B, F), 0, 13.2))
    p.append(part(box(A0 - .3, A1 + .3, B - .3, F + .3), 0, 1.6))
    p.append(part(box(A0 - .2, A1 + .2, B - .2, F + .2), 7.1, 7.6))
    m = .2
    fronts = ((A0 - .2, A0 + 5.6), (m - 6, m + 6), (A1 - 5.6, A1 + .2))
    for a0, a1 in fronts:
        p.append(part(box(a0, a1, B - .1, F + .5), 0, 13.2))
    # The top cornice and the parapet; the middle stands higher.
    p.append(part(box(A0 - .5, A1 + .5, B - .5, F + .5), 13.2, 13.7))
    for a0, a1 in ((A0, m - 6), (m + 6, A1)):
        p.append(part(box(a0, a1, F - .3, F + .1), 13.7, 14.3))
    p.append(part(box(m - 6.3, m + 6.3, 3, F + .8), 13.2, 14.7))
    # The hipped roof, the raised roof over the middle, the pyramids on the front corners with their dormers.
    roof(box(A0 + .6, A1 - .6, B + .2, F - 1), 13.7, 16.6, 2.9, 'hipped')
    roof(box(m - 5.2, m + 5.2, -1.6, F - .4), 13.7, 17.1, 2.4, 'mansard')
    p.append(part(box(m - 2, m + 2, .8, 3), 16.4, 17.5))
    for a0, a1 in ((A0 + .3, A0 + 5), (A1 - 5, A1 - .3)):
        roof(box(a0, a1, 2.8, F), 13.7, 16.9, 3.2, 'pyramidal')
        a = (a0 + a1) / 2
        p.append(part(box(a - .8, a + .8, F - 1.2, F + .3), 13.7, 14.9))
        roof(box(a - 1.1, a + 1.1, F - 1.4, F + .5), 14.9, 15.8, .9, 'gabled', None, 1)
    # The porch: four piers, the balcony over it and its parapet, on a flight of steps.
    p.append(part(box(m - 2.6, m + 2.6, F + .5, 11.6), 0, 1.5))
    for a in (m - 2.4, m + 1.5):
        p.append(part(box(a, a + .9, 10.6, 11.5), 1.5, 5.4))
        p.append(part(box(a, a + .9, F + .5, F + 1), 1.5, 5.4))
    p.append(part(box(m - 2.5, m + 2.5, F + .5, 11.6), 5.4, 6.9))
    p.append(part(box(m - 2.8, m + 2.8, F + .5, 11.9), 6.9, 7.3))
    p.append(part(box(m - 2.5, m + 2.5, 11.2, 11.6), 7.3, 8.3))
    for a in (m - 2.5, m + 2.1):
        p.append(part(box(a, a + .4, F + .5, 11.6), 7.3, 8.3))
    p.append(part(box(m - 2.6, m + 2.6, 11.6, 12.6), 0, .8))
    # The stair bay at the back, and the lift and its landing beside it.
    p.append(part(box(-2.3, 2.9, -11.4, B), 0, 13.4))
    roof(box(-2.5, 3.1, -11.6, -6), 13.4, 15.4, 2, 'pyramidal')
    p.append(part(box(2.9, 10.4, -11.2, B), 0, 9))

    outline = s.ring([(A0, B), (-2.3, B), (-2.3, -11.4), (2.9, -11.4), (2.9, -11.2), (10.4, -11.2), (10.4, B), (A1, B), (A1, F),
                      (m + 2.6, F), (m + 2.6, 11.6), (m - 2.6, 11.6), (m - 2.6, F), (A0, F)])
    # The long front: the raised middle, a point on each end, two rows of windows, the porch.
    mark = ['.....#.....',
            '#...###...#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 318, 'g': mark}
