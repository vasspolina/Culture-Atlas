"""Knoxville Museum of Art: a pale stone block with a deep glazed entrance, a raised court at the back and side walls that climb in steps.

Measured: heights and plan come from the open USGS laser survey of 2016 (TN_Eastern_2_16_B16_Del2_2016), moved 0.8 m to agree with
OpenStreetMap: roof 10.1 m above the entrance plaza, court floor 4.4 m, entrance porch 3 m, the stepped side walls from 7.9 m down
to the ground. Photographs of the front, the north side and the railway side show the same shapes. The land falls 4 m to the gardens at
the sides and 10 m to the railway behind, so the lower floor seen from there is not drawn; the real side walls have about twice as many
steps, going on down to the gardens. The plant enclosure, low rooflights and garden pergolas are left out.

`along` runs south-south-east with the front on World's Fair Park Drive, `out` west-south-west to the street; the zero is
35.9625, -83.9253, the record's pin of December 2026.
"""


def draw(h):
    s = h.site(154.7, 35.9625, -83.9253)
    p = []
    add = lambda ring, base, top: p.append(h.part(ring, base, top))
    N, S = -9.1, 24.7
    body = [(N, 12), (N, -21.6), (2.8, -20.6), (2.8, -11.9), (12.6, -11.9), (12.6, -20), (S, -19.3), (S, 12), (12.8, 12), (12.8, 8.6), (2.8, 8.6), (2.8, 12)]
    add(s.ring(body), 0, 10.1)
    add(s.box(2.8, 12.6, -20.3, -11.9), 0, 4.4)
    add(s.box(5.8, 9.8, 8.6, 11.3), 0, 3)
    # the side walls, in steps
    n = 7
    for a0, a1 in ((-10.7, N), (S, 26.5)):
        for k in range(n):
            t = 12 - 2.4 * k
            add(s.box(a0, a1, t - 2.4, t), 0, round(7.9 - 1.1 * k, 1))
    f = 12 - 2.4 * n
    o = [(-10.7, 12), (-10.7, f), (N, f), (N, -21.6), (2.8, -20.6), (12.6, -20), (S, -19.3), (S, f), (26.5, f), (26.5, 12), (12.8, 12), (12.8, 8.6), (2.8, 8.6), (2.8, 12)]
    return {'o': [s.ring(o)], 'p': p, 'v': 90, 'g': [
        '.####.####.',
        '.####.####.',
        '.#########.',
        '####...####',
        '####...####',
        '####...####',
        '#####.#####',
        '#####.#####']}
