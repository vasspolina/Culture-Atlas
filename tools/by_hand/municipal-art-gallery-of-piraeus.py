"""Municipal Art Gallery of Piraeus, Filonos 29: the old Post Office of 1900, two tall storeys round a glazed court, with a gabled centre bay
on each of its two street fronts and a tiled roof behind the parapet.

Measured: the plan of the main block, 35.2 by 30.6 m, its tiled wings 6.5 m deep and the court, from Esri's aerial pictures of 2022 and 2026;
OpenStreetMap (relation 3585199) has the same shape about 5 per cent larger, and gives the place, the rear wings and the court's glazed roof.
Heights come from no survey (none is open for Piraeus): they were solved from three photographs together against that plan, about 0.6 m either
way: string course 6.1, main cornice 12.5, parapet 13.7, tips of the gables 15.1, the low wing on Filonos 6.8, in metres above the front door.
Estimated: the ridge at 15.2, the south rear wing at the height of the parapet (its edge lines up with it from the air), the glazed roof over
the court. Date and first use from the inscription quoted on OpenStreetMap. Not drawn: windows, pilasters, balustrade, plant on the roof.

`along` runs north-east with the front on Filonos (bearing 33.8), `out` south-east, away from that street. The other front is the north-east end.
"""


def draw(h):
    s = h.site(33.8, 37.945195, 23.64687)
    a0, a1, o0, o1 = -10.45, 24.75, -13.5, 17.1
    k0, k1, q0, q1 = -2.8, 16.9, -5.7, 9.4          # the court
    p = []
    B = lambda a, b, c, d, lo, hi: p.append(h.part(s.box(a, b, c, d), lo, hi))

    # four wings round the court
    for a, b, c, d in ((a0, a1, o0, q0), (a0, a1, q1, o1), (a0, k0, q0, q1), (k1, a1, q0, q1)):
        B(a, b, c, d, 0, 12.1)
    # the main cornice, then the parapet round the four outer sides
    e = .5
    for a, b, c, d in ((a0 - e, a1 + e, o0 - e, o0 + .4), (a0 - e, a1 + e, o1 - .4, o1 + e), (a0 - e, a0 + .4, o0 + .4, o1 - .4), (a1 - .4, a1 + e, o0 + .4, o1 - .4)):
        B(a, b, c, d, 12.1, 12.5)
    for a, b, c, d in ((a0, a1, o0, o0 + .4), (a0, a1, o1 - .4, o1), (a0, a0 + .4, o0 + .4, o1 - .4), (a1 - .4, a1, o0 + .4, o1 - .4)):
        B(a, b, c, d, 12.5, 13.7)
    # the tiled roof: each side falls outwards from a level strip along the court to the gutter behind the parapet
    t = 1.3
    A0, A1, C0, C1 = a0 + .4, a1 - .4, o0 + .4, o1 - .4
    i0, i1, j0, j1 = k0 - t, k1 + t, q0 - t, q1 + t

    def slope(pts, falls):
        p.append([[s.ring(pts)], 12.1, 15.2, 2.7, 'skillion', falls % 360, 0])
    slope([(A0, C0), (A1, C0), (i1, j0), (i0, j0)], 303.8)
    slope([(A1, C0), (A1, C1), (i1, j1), (i1, j0)], 33.8)
    slope([(i0, C1), (A1, C1), (i1, j1), (i0, j1)], 123.8)
    slope([(A0, C0), (i0, j0), (i0, -1.5), (A0, -1.5)], 213.8)
    B(i0, i1, j0, q0, 12.1, 15.2)
    B(i0, i1, q1, j1, 12.1, 15.2)
    B(k1, i1, q0, q1, 12.1, 15.2)
    B(i0, k0, q0, q1, 12.1, 15.2)
    # flat roof at the south-west end
    B(A0, i0, -1.5, C1, 12.1, 12.6)
    # the gabled centre bays: on Filonos, and on the north-east front
    c, w = 7.15, 2.95
    B(c - w, c + w, o0 - .6, o0, 0, 13.3)
    p.append([[s.box(c - w - .4, c + w + .4, o0 - 1.0, o0 + 3.0)], 13.3, 15.1, 1.4, 'gabled', 33.8, 0])
    c = 1.8
    B(a1, a1 + .6, c - w, c + w, 0, 13.3)
    p.append([[s.box(a1 - 3.0, a1 + 1.0, c - w - .4, c + w + .4)], 13.3, 15.1, 1.4, 'gabled', 123.8, 0])
    # the glazed roof over the court hall
    p.append([[s.box(1.0, 12.1, -2.6, 6.3)], 0, 7.4, 1.2, 'gabled', None, 0])
    # rear: the low wing on Filonos and the taller one on the other street
    B(-16.6, a0, o0, -6.4, 0, 6.8)
    B(-16.6, a0, 6.2, o1, 0, 13.4)
    outline = [s.ring([(-16.6, -6.4), (-16.6, o0), (a1, o0), (a1, o1), (-16.6, o1), (-16.6, 6.2), (a0, 6.2), (a0, -6.4)])]
    mark = ['.....#.....',
            '....###....',
            '###########',
            '#.........#',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    return {'o': outline, 'p': p, 'v': 165, 'g': mark}
