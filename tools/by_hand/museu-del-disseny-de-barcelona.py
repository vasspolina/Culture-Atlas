"""Museu del Disseny (Disseny Hub), Barcelona (MBM Arquitectes; 2013, both as credited on archdaily.com).

A long metal-clad slab set across the street on a narrower foot, its north-west end thrown out over the tram line with
a slanting prow and a rising underside, its south-east end leaning out under a cut-in terrace. A stair tower stands
against the south-west side and a corridor bulges from the north-east side.
Published: all levels and the profile, from the architects' long sections on archdaily.com, scaled by the levels they
write (+14.50 the square, about +45 the roof; Figueras also gives 45 m), and the plan of roof and floors there.
Measured: the place, by the Spanish cadastre and the state aerial photograph, which agree with the plans within 2 m.
Estimated: the stair tower's roof (25.6 m, rising to 29 at its glazed north-west end) and the corridor's height, from
two square-on photographs.
Heights are above the square, +14.50. Left out: the storeys under the square, whose glass front to the pool stands
7.5 m lower on the south-east, and the lawn, roof lights and solar panels.

`along` runs south-east (bearing 134.5) with the slab; `out` runs south-west.
"""


def draw(h):
    s = h.site(134.5, 41.40256, 2.18802)
    part = h.part
    A, B = -10.0, 10.1        # the slab's two long faces
    p = [part(s.box(-6.4, 30.3, A, B), 0, 9.7)]                       # the foot
    p.append(part(s.box(-20.1, -6.4, A, B), 9.7, 15.0))               # the glazed box over the tracks
    # The south-east end, leaning out as it rises to the terrace.
    p.append(part(s.box(-6.4, 41.9, A, B), 9.7, 13.6))
    p.append(part(s.box(-6.4, 42.6, A, B), 13.6, 17.5))
    p.append(part(s.box(-6.4, 43.3, A, B), 17.5, 20.4))
    p.append(part(s.box(42.4, 43.9, A, B), 20.4, 21.4))               # the terrace's parapet
    # The rising underside of the auditorium, in steps.
    n = 10
    for i in range(n):
        z = 15.0 + (23.3 - 15.0) * i / n
        a = -20.1 - 17.6 * (i + 0.5) / n
        p.append(part(s.box(a, -6.4, A, B), round(z, 2), round(z + 8.3 / n, 2)))
    # The slab above, its prow slanting forward.
    p.append(part(s.box(-6.4, 22.2, A, B), 20.4, 24.9))
    p.append(part(s.box(22.2, 35.0, A + 0.9, B - 0.9), 20.4, 24.9))   # the glass behind the terrace
    m = 5
    for i in range(m):
        z0, z1 = 23.3 + 7.4 * i / m, 23.3 + 7.4 * (i + 1) / m
        a = -37.7 - 3.3 * (i + 0.5) / m
        if z1 <= 24.9:
            p.append(part(s.box(a, -6.4, A, B), round(z0, 2), round(z1, 2)))
        else:
            p.append(part(s.box(a, 22.2, A, B), round(z0, 2), round(z1, 2)))
    p.append(part(s.box(22.2, 38.2, A, B), 24.9, 30.7))
    # The stair tower on the south-west side.
    p.append(part(s.box(3.0, 25.5, B, 17.3), 0, 25.6))
    p.append([[s.box(-2.6, 3.0, B, 17.3)], 0, 29.0, 3.4, 'skillion', 134.5, 0])
    for z in (3.8, 8.9, 14.0, 19.2):                                  # the open landings at its end
        p.append(part(s.box(25.5, 30.3, B, 17.0), z - 1.2, z))
    # The corridor bulging from the north-east side.
    p.append(part(s.ring([(-15.6, A), (-14.6, -11.8), (-12.6, -12.6), (6.0, -12.6), (6.0, A)]), 14.8, 19.0))
    p.append(part(s.box(6.0, 14.0, -12.6, A), 13.3, 19.0))
    outline = [s.ring([(-41, A), (43.9, A), (43.9, B), (30.3, B), (30.3, 17.3), (-2.6, 17.3), (-2.6, B), (-41, B)])]
    # The slab with its prow over the square, from the south-west.
    mark = ['##########.',
            '##########.',
            '.######.##.',
            '.##########',
            '..#########',
            '...########',
            '.....#####.',
            '.....####..',
            '.....####..',
            '.....####..']
    # From the square to the west, along the prow and the stair tower.
    return {'o': outline, 'p': p, 'v': 65, 'g': mark}
