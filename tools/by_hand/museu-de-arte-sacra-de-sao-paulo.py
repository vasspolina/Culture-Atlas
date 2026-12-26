"""Museu de Arte Sacra de Sao Paulo, in the Mosteiro da Luz on Avenida Tiradentes: the rammed-earth convent built in the 18th
century by Frei Galvao, two-storey tiled ranges round three courts, with an eight-sided church roof standing over them and
a bell gable on three arches in the front.

The outline, the three courts and the eight-sided church are OpenStreetMap's; satellite imagery (0.15 m a pixel) agrees
with them and gives the ridges. Heights: OpenStreetMap's 9.45 m is the eaves, as a head-on photograph of the front shows
when scaled by the mapped 12.5 m width of the church front; the bell gable (20 m, cross 22 m) comes from the same
photograph. The church's eaves (16 m) allow for its standing 3 m behind the front. The pitch of the tiled roofs
(about 25 degrees) is an estimate, and so are the heights of all ridges. The nuns' buildings to the north, the chapel
of the crib and the small lean-to on the east are left out.

along runs north-north-east with the front on the avenue; out runs east, away from it.
"""


def draw(h):
    s = h.site(14.5)
    part = h.part
    EAVE = 9.5
    N_S, E_W = 14.5, 104.5

    def wing(a0, a1, o0, o1, rise, shape='hipped'):
        lengthwise = (a1 - a0) >= (o1 - o0)
        return [[s.box(a0, a1, o0, o1)], 0, EAVE + rise, rise, shape, E_W if lengthwise else N_S, 0]

    p = [
        wing(-41.5, 35.3, 18.6, 31.4, 2.7),       # east range
        wing(26.5, 35.3, -26.1, 31.4, 2.0),       # north range
        wing(1.0, 35.3, -26.1, -17.4, 2.0),       # west range, north of the church
        wing(1.0, 35.3, -8.3, -0.5, 1.9),         # between the two north courts
        wing(0.0, 5.8, -24.0, -3.0, 1.5),         # south side of the narrow court
        wing(-11.2, 0.2, -9.0, 31.4, 2.6),        # between the east courts
        wing(-41.5, -29.2, -16.0, 31.4, 2.7),     # south range
        wing(-38.6, 3.0, -25.4, 0.6, 4.2),        # the deep range round the church
    ]
    # The church: eight sides, over the roofs.
    c, o = -18.5, -15.2
    r8 = [(-21.9, -8.0), (-15.1, -8.2), (-11.2, -12.1), (-11.3, -17.9), (-15.2, -22.0), (-21.5, -22.0), (-25.6, -18.4), (-25.8, -12.0)]
    p.append(part(s.ring([(c + (a - c) * 0.93, o + (b - o) * 0.93) for a, b in r8]), 0, 16.0))
    p.append(part(s.ring(r8), 15.9, 19.0, 2.9, 'pyramidal'))
    # Its front: three arches, a storey of windows, then the bell gable narrowing in steps.
    f0, f1 = -26.7, -25.3

    def slab(half, z0, z1, d0=f0, d1=f1):
        p.append(part(s.box(c - half, c + half, d0, d1), z0, z1))

    for a, w in ((-5.2, 1.05), (-1.4, 0.5), (1.4, 0.5), (5.2, 1.05)):
        p.append(part(s.box(c + a - w, c + a + w, f0, f1), 0, 5.0))
    slab(6.25, 4.6, 10.2)
    slab(4.9, 10.2, 11.2)
    slab(3.7, 11.2, 12.4)
    slab(2.75, 12.4, 14.2)
    for a, w in ((-2.25, 0.5), (0, 0.5), (2.25, 0.5)):
        p.append(part(s.box(c + a - w, c + a + w, f0, f1), 14.2, 16.4))
    slab(2.75, 16.4, 17.4)
    slab(1.7, 17.4, 18.6)
    slab(1.0, 18.6, 20.2)
    p.append(part(s.box(c - 0.1, c + 0.1, -26.1, -25.9), 20.2, 22.0))
    p.append(part(s.box(c - 0.55, c + 0.55, -26.1, -25.9), 21.1, 21.35))
    for a, z0, z1 in ((-5.4, 10.2, 13.0), (5.4, 10.2, 13.0), (-2.2, 17.4, 18.9), (2.2, 17.4, 18.9)):
        p.append(part(s.box(c + a - 0.4, c + a + 0.4, f0 + 0.3, f1 - 0.3), z0, z1, 1.3, 'pyramidal'))
    outline = [s.ring([(35.3, -26.1), (35.3, 31.5), (-42.0, 31.0), (-39.8, -26.1), (-26.6, -26.1), (-24.8, -26.7), (-12.2, -26.7), (-12.2, -26.1)])]
    # The bell gable over the three arches, between the long wings.
    mark = ['.....#.....',
            '....###....',
            '...#.#.#...',
            '...#####...',
            '..#######..',
            '..#######..',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': outline, 'p': p, 'v': 122, 'g': mark}
