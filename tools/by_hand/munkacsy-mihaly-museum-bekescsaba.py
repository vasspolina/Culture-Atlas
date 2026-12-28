"""Munkacsy Mihaly Museum, Szechenyi utca 9, Bekescsaba: a low columned museum on the main street by the canal.

Sources: the OpenStreetMap outline (it agrees with the Esri aerial once the picture's shift of about 2 m is taken out),
and photographs of the street front straight on (mizumiskolc.hu), from the left (utazik.hu, bekesvidek.hu) and after the
repair of 2026 (koroshircentrum.hu). No open height survey covers Hungary, so the heights of the front were solved from
three photographs together on the mapped plan: porch floor 2.1 m, underside of the beam 7.9 m, tip of the porch gable
11.9 m, eaves of the front wing 7.9 m and its ridge 10.2 m; right to about half a metre.
Estimated: the hall behind. No photograph of its far side was found; the aerial shows a hipped roof with a skylight, and
one photograph shows its eaves a little below those of the front wing. Eaves 7.2 m and top 10.6 m are guesses.
Ornament on the gable, vases, statue, fence, chimneys and windows are left out.

`along` runs along the street front towards the east-north-east (bearing 73.3), `out` away from the street into the plot.
"""


def draw(h):
    s = h.site(73.3, 46.6819, 21.0999)
    W, E, BACK = -9.4, 18.4, 39.6
    p = []

    # the front wing, gabled at both ends
    p.append(h.part(s.box(W, E, .8, 9.0), 0, 10.2, 2.3, 'gabled'))

    # the hall: walls, a hipped roof cut flat round the skylight
    lo, hi = 7.2, 10.6
    p.append(h.part(s.box(W, E, 9.0, BACK), 0, lo))
    a0, a1, o1 = .5, 8.5, 31.5
    for ring, down in (
        ([(W, 6), (a0, 6), (a0, o1), (W, BACK)], 253.3),
        ([(a1, 6), (E, 6), (E, BACK), (a1, o1)], 73.3),
        ([(a0, o1), (a1, o1), (E, BACK), (W, BACK)], 163.3),
    ):
        ring = [(a, max(o, 9.0)) for a, o in ring]
        q = h.part(s.ring(ring), lo, hi, hi - lo, 'skillion')
        q[5] = down
        p.append(q)
    p.append(h.part(s.box(a0, a1, 7.0, o1), lo, hi))
    p.append(h.part(s.box(1.5, 7.5, 13.5, 27.0), hi, hi + .5))

    # the porch: floor on its basement, four columns, beam and gable
    p.append(h.part(s.box(-1.6, 10.6, -3.1, .8), 0, 2.1))
    for a in (-1.0, 2.67, 6.33, 10.0):
        p.append(h.part(s.circle(a, -2.5, .42, 14), 2.1, 7.9))
    p.append(h.part(s.box(-1.5, 10.5, -3.0, .8), 7.9, 9.2))
    q = h.part(s.box(-2.2, 11.2, -3.6, 6.8), 9.2, 11.9, 2.7, 'gabled')
    q[6] = 1          # the gable faces the street
    p.append(q)
    # the steps
    for i in range(6):
        p.append(h.part(s.box(2.9, 6.1, -3.1 - .55 * (i + 1), -3.1 - .55 * i), 0, 2.1 - .33 * (i + .5)))

    outline = [(-1.6, -3.1), (-1.6, .8), (W, .8), (W, BACK), (E, BACK), (E, .8), (10.6, .8), (10.6, -3.1)]
    return {
        'o': [s.ring(outline)],
        'p': p,
        'v': 190,
        'g': ['.....#.....',
              '...#####...',
              '.#########.',
              '###########',
              '.#..#.#..#.',
              '.#..#.#..#.',
              '.#..#.#..#.',
              '.#..#.#..#.',
              '###########',
              '####...####',
              '###.....###'],
    }
