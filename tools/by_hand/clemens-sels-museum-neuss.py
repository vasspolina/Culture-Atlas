"""Clemens Sels Museum, Am Obertor, Neuss: the brick and concrete building of Harald Deilmann (competition 1963, built
1973 to 1975; sosbrutalism.org/cms/16945425), and the Obertor, the medieval town gate beside it, which belongs to the
museum and is joined to it by a covered bridge.

Terraced storeys step back above a low glazed base, each lit by bands of high windows, with square lanterns on the top
roof. The gate is a tall block under a steep hipped roof between two round towers with cone roofs on the field side.

Measured: outlines and roof levels from North Rhine-Westphalia's open building model and 0.5 m surface heights, with
the state aerial (roofs at about 4.6, 9.2, 13.7 and 15.5 m, stair head 18.5 m; gate eaves 20 m, ridge 31 m, towers 19.5
and 26.7 m). Estimated: the underside of the bridge (9.2 m, from OpenStreetMap's storeys), the depth of the glazed base,
and the height of the low wing at the west corner, which trees hide.
Photographs: the museum's own on that page, from the park (south-east and south) and from the street. None shows the
gate's passage, so it is not drawn.

`along` runs north-east (bearing 41.2), from the museum to the gate; `out` runs south-east, to the park.
"""


def draw(h):
    s = h.site(41.2, 51.194246, 6.698378)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    def poly(pts, base, top):
        p.append(h.part(s.ring(pts), base, top))

    # the low wings on the west side
    box(-31.7, -24.5, -4.3, 8.3, 0, 4.6)
    box(-25.6, -17.0, -12.0, -4.5, 0, 5.7)
    # first terrace
    poly([(-17.0, -10.0), (-16.4, -10.0), (-16.4, -12.0), (2.0, -12.0), (2.0, -4.7), (-2.0, -4.7), (-17.0, -4.7)], 0, 9.2)
    box(-25.5, -16.6, 8.3, 14.0, 0, 9.1)
    box(-24.5, -22.5, 1.5, 8.3, 0, 9.1)
    box(-17.4, 1.4, 12.0, 17.4, 0, 3.4)
    box(-17.4, 1.4, 12.0, 18.7, 3.4, 9.2)
    # the main body
    poly([(3.3, 3.0), (3.3, 12.9), (-4.4, 12.9), (-4.4, 16.4), (-17.3, 16.4), (-17.3, 10.4), (-22.8, 10.4), (-22.8, 1.5), (-21.2, 1.5),
          (-21.2, -4.5), (-17.0, -4.5), (-17.0, -9.0), (-2.0, -9.0), (-2.0, 3.0)], 0, 13.7)
    # the lanterns and the stair head
    box(-17.2, -7.9, -2.7, 6.6, 13.7, 15.5)
    box(-15.4, -7.9, 9.2, 14.5, 13.7, 15.2)
    box(-5.4, 2.1, 5.2, 10.6, 13.7, 15.2)
    box(-6.8, -2.3, -.1, 4.0, 13.7, 18.5)
    # the bridge to the gate
    box(-2.0, 19.6, -3.4, -1.0, 9.2, 12.7)
    # the Obertor
    box(19.4, 32.5, -6.9, 8.8, 0, 30.9, 10.6, 'hipped')
    box(19.9, 24.8, -9.8, -6.5, 0, 16.5)
    for a, o in ((18.0, 7.4), (31.9, 9.0)):
        p.append(h.part(s.circle(a, o, 4.25), 0, 19.5))
        p.append(h.part(s.circle(a, o, 4.25), 19.5, 26.9, 7.4, 'cone'))

    outline = [s.ring([(-31.7, -4.3), (-25.6, -4.5), (-25.6, -12.0), (2.0, -12.0), (2.0, 3.0), (3.3, 3.0), (3.3, 12.9), (1.4, 12.9),
                       (1.4, 18.7), (-17.4, 18.7), (-17.4, 14.0), (-25.5, 14.0), (-25.5, 8.3), (-31.7, 8.3)]),
               s.ring([(19.4, -6.9), (19.9, -9.8), (24.8, -9.8), (24.8, -6.9), (32.5, -6.9), (32.5, 5.0), (36.1, 9.0), (31.9, 13.2),
                       (27.7, 9.5), (22.2, 8.8), (18.0, 11.6), (13.8, 7.4), (18.0, 3.2)])]
    # The mark: stepped terraces, and the gate with its two pointed towers.
    mark = ['.......#...',
            '......###..',
            '.....#.#.#.',
            '.....#####.',
            '.##..#####.',
            '####.#.#.#.',
            '####.#####.',
            '##########.',
            '####.#####.',
            '#.#..#####.',
            '#.#..#####.']
    return {'o': outline, 'p': p, 'v': 311, 'g': mark}
