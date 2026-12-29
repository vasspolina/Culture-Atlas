"""Museu de Maricel, Sitges (Maricel de Mar, Carrer de Fonollar 2-6): the old hospital of Sant Joan on the rocks above
the sea, rebuilt from about 1910 for the collector Charles Deering by Miquel Utrillo (heritage map of the Diputacio de
Barcelona), with the house next to the Cau Ferrat, reworked by 2014.

At the south-west end stands the tower of Sant Miquel with its stepped battlements and a small tiled hip beside it;
then the long tiled range on the street, with flat-roofed rooms and terraces of several levels towards the sea; at the
other end the house beside the Cau Ferrat, with a walled machine deck standing over it.
Measured: the plan (Spanish cadastre) and roughly the roof levels (state surface model and lidar, older than the works
of 2014). Estimated from photographs (museusdesitges.cat; the sea front in 2014): the battlements, the hip, the machine
deck and the levels on the sea side. The model stands on the street, about 10 m above the sea; the walls go further
down to the rocks. The covered bridge to the Palau de Maricel, across the street, is left out with that palace.

`along` runs north-east with the coast and `out` to the sea, in metres from a point shared with the Cau Ferrat.
"""


def draw(h):
    s = h.site(50, 41.235, 1.8126)
    part = h.part

    def poly(pts, base, top, roof=0, shape='', falls=None):
        q = part(s.ring(pts), base, top, roof, shape)
        q[5] = falls
        return q

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        return part(s.box(a0, a1, o0, o1), base, top, roof, shape)

    # The tower: a frame set along its own street face.
    T = [(-45.4, -3.0), (-38.6, -2.5), (-39.5, 3.4), (-46.0, 2.8)]
    mix = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    inner = lambda f: [mix(q, (-42.4, 0.2), f) for q in T]
    p = [poly(T, 0, 12.8)]
    I = inner(0.12)
    for k in range(4):
        a, b, c, d = T[k], T[(k + 1) % 4], I[(k + 1) % 4], I[k]
        p.append(poly([a, b, c, d], 12.8, 13.4))
        for i in range(4):          # merlons, the corner one shared with the next side
            t0, t1 = i / 4, i / 4 + 0.14
            p.append(poly([mix(a, b, t0), mix(a, b, t1), mix(d, c, t1), mix(d, c, t0)], 13.4, 14.5))
    # The small room with a tiled hip on its sea side.
    p.append(poly([(-46.0, 2.8), (-39.5, 3.4), (-40.1, 5.4), (-46.2, 4.0)], 0, 10.4, 1.8, 'hipped'))
    # From the tower to the long range.
    p += [
        poly([(-40.1, 5.3), (-39.1, 0.2), (-38.6, -2.5), (-32.9, -2.1), (-31.8, 1.6), (-24.1, 3.0), (-26.1, 8.9),
              (-36.0, 6.0), (-36.1, 6.5)], 0, 13.0),
        poly([(-37.0, 1.5), (-36.1, -2.3), (-32.9, -2.1), (-33.7, 2.1)], 13.0, 14.6),
        poly([(-26.1, 8.9), (-24.1, 3.0), (-20.2, 3.8), (-22.5, 10.6)], 0, 11.6),
        # The long tiled range, falling to the sea.
        poly([(-32.9, -2.1), (-18.6, -1.5), (-16.6, 5.0), (-31.8, 1.6)], 0, 13.4, 0.7, 'skillion', 140),
        poly([(-18.6, -1.5), (-13.4, -0.7), (-4.1, 1.8), (1.6, 3.1), (0.3, 13.5), (-7.6, 10.8), (-14.4, 8.3),
              (-14.7, 9.3), (-16.6, 8.6), (-18.5, 13.6), (-22.5, 10.6), (-20.2, 3.8)], 0, 13.2, 1.0, 'skillion', 140),
        # The rooms towards the sea.
        poly([(-18.5, 13.6), (-16.6, 8.6), (-14.7, 9.3), (-14.4, 8.3), (-7.6, 10.8), (-8.9, 15.0)], 0, 9.6),
        poly([(-8.9, 15.0), (-7.6, 10.8), (-4.2, 12.0), (-4.7, 15.4)], 0, 10.8),
        poly([(-4.7, 15.4), (-4.2, 12.0), (0.3, 13.6), (-0.7, 18.9), (-4.2, 18.4)], 0, 11.6),
        # The house beside the Cau Ferrat: street strip, middle, sea front.
        poly([(1.6, 3.1), (9.2, 2.8), (9.3, 7.1), (1.1, 6.9)], 0, 12.0),
        poly([(1.1, 6.9), (9.3, 7.1), (9.5, 13.3), (0.3, 13.3)], 0, 14.6),
        poly([(0.3, 13.3), (9.5, 13.3), (9.6, 18.9), (8.6, 20.4), (-1.2, 20.3), (-0.7, 18.9)], 0, 12.3),
    ]
    # The walls round its machine deck.
    M = [(1.1, 6.9), (9.3, 7.1), (9.5, 13.3), (0.3, 13.3)]
    N = [mix(q, (5.0, 10.1), 0.09) for q in M]
    for k in range(4):
        p.append(poly([M[k], M[(k + 1) % 4], N[(k + 1) % 4], N[k]], 14.6, 16.6))
    outline = [s.ring([(-45.4, -3.0), (-32.9, -2.1), (-18.6, -1.5), (-13.4, -0.7), (-4.1, 1.8), (1.6, 3.1), (9.2, 2.8),
                       (9.5, 13.3), (9.6, 18.9), (8.6, 20.4), (-1.2, 20.3), (-1.0, 18.9), (-4.2, 18.4), (-4.7, 15.4),
                       (-8.9, 15.0), (-18.5, 13.6), (-22.5, 10.6), (-26.1, 8.9), (-36.0, 6.0), (-40.1, 5.3),
                       (-46.2, 4.0)])]
    # The tower of Sant Miquel from the south-west: battlements, the saint's niche, the window, the great arch.
    mark = ['#.#.#.#....',
            '#######....',
            '#######....',
            '###.###....',
            '###.###.#..',
            '##########.',
            '###.####.##',
            '###.####.##',
            '##...######',
            '##...######',
            '##...######']
    # From over the water, looking north-east at the tower and along the sea front.
    return {'o': outline, 'p': p, 'v': 20, 'g': mark}
