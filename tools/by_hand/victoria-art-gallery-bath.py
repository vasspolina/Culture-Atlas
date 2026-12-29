"""Victoria Art Gallery, Bath: John McKean Brydon, begun 1897, opened 1900; lending library opened 1912 (list entry).

A two-storey stone range along Bridge Street with a balustraded parapet and a hipped, top-lit roof behind it; at the
corner facing Pulteney Bridge a round tower with paired columns on the upper floor, a low drum and a lead dome; then
one bay on Grand Parade, as high as the street range.
Measured: the outline (OpenStreetMap) and the roof levels (Environment Agency 1 m lidar), taken from the pavement at
the corner; Bridge Street climbs about 2 m to the far end, which the model does not show. Read off photographs: the
levels of the floors and of the drum, the columns, the porch. The low rear parts are known from above only.

`along` runs up-river end to bridge (east-north-east) with Bridge Street, `out` away from that street, in metres.
"""
from math import cos, radians, sin


def draw(h):
    s = h.site(69, 51.38272, -2.35854)
    part = h.part
    FLOOR, EAVE, TOP = 6.3, 14.3, 15.4
    C = (14.9, -0.2)

    def poly(pts, base, top, roof=0, shape=''):
        return part(s.ring(pts), base, top, roof, shape)

    def rim(outer, inner, base, top):
        q = poly(outer, base, top)
        q[0].append(s.ring(inner))
        return q

    def rect(a0, a1, o0, o1):
        return [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]

    p = [
        # Bridge Street range, its cornice and parapet, the roof behind.
        poly(rect(-18.4, 12.7, -6.9, 4.7), 0, EAVE - .5),
        poly(rect(-18.7, 12.7, -7.3, 4.7), EAVE - .5, EAVE),
        rim(rect(-18.4, 12.7, -6.9, 4.7), rect(-18.0, 12.3, -6.5, 4.3), EAVE, TOP),
        poly(rect(-17.4, 11.6, -5.9, 4.0), EAVE, 18.1, 3.6, 'hipped'),
        # The lower bay towards the Guildhall, and the rear parts.
        poly([(-25.5, -6.3), (-18.4, -6.3), (-18.4, 7.1), (-24.4, 7.2), (-23.6, -4.4), (-25.5, -4.5)], 0, 13.5),
        poly([(-18.1, 4.7), (-11.7, 4.7), (-12.0, 11.8), (-18.1, 11.3)], 0, 11.3),
        poly([(3.7, 4.7), (16.6, 4.7), (16.8, 6.4), (12.5, 6.7), (8.2, 12.2), (1.8, 7.8)], 0, 11.9),
        # The bay on Grand Parade.
        poly([(16.2, .2), (20.6, -1.4), (22.8, 4.9), (16.4, 6.5)], 0, EAVE - .5),
        poly([(16.2, .0), (20.8, -1.8), (23.3, 5.1), (16.4, 6.9)], EAVE - .5, EAVE),
        rim([(16.2, .2), (20.6, -1.4), (22.8, 4.9), (16.4, 6.5)],
            [(16.6, .5), (20.4, -.9), (22.3, 4.6), (16.8, 6.0)], EAVE, TOP),
        poly(rect(12.0, 18.0, -1.0, 5.0), 0, EAVE),
        # The corner tower: rusticated base, upper floor, entablature, drum, dome.
        part(s.circle(*C, 5.9, 48), 0, FLOOR),
        part(s.circle(*C, 5.2, 48), FLOOR, 11.6),
        part(s.circle(*C, 5.9, 48), 11.6, 12.8),
        part(s.circle(*C, 5.2, 48), 12.8, 15.4),
        part(s.circle(*C, 4.8, 48), 15.4, 20.3, 4.7, 'dome'),
    ]
    # Paired columns between the three upper windows, from the Bridge Street end round to Grand Parade.
    for d in (-88, -60, -30, -2):
        for e in (-4, 4):
            t = radians(d + e)
            p.append(part(s.circle(C[0] + 5.55 * cos(t), C[1] + 5.55 * sin(t), .28, 12), FLOOR, 11.6))
    # The entrance on the corner, with its balcony, and the porch in the middle of Bridge Street.
    t = radians(-45)
    n, w = (cos(t), sin(t)), (-sin(t), cos(t))

    def corner(r0, r1, half, base, top):
        return poly([(C[0] + r * n[0] + k * w[0], C[1] + r * n[1] + k * w[1])
                     for r, k in ((r0, -half), (r1, -half), (r1, half), (r0, half))], base, top)
    p += [corner(4, 6.7, 2.5, 0, FLOOR - .4), corner(4, 7.1, 2.9, FLOOR - .4, FLOOR + .6),
          corner(6.7, 7.5, 1.6, 0, 3.9)]
    p += [poly(rect(-4.9, -1.3, -7.6, -6.9), 0, FLOOR), poly(rect(-4.6, -1.6, -7.3, -6.9), FLOOR, 12.0)]
    mark = ['...###.....',
            '..#####....',
            '.#######...',
            '.#.#.#.####',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '.##.##.#.#.',
            '.##.##.#.#.',
            '###########']
    outline = [(12.7, -6.8), (15.4, -6.2), (17.7, -4.8), (19.5, -3.0), (20.8, -1.1), (21.9, 1.5), (22.8, 4.9),
               (14.7, 6.8), (12.5, 6.7), (8.2, 12.2), (1.8, 7.8), (3.7, 4.6), (-11.7, 4.7), (-12.0, 11.8),
               (-18.1, 11.3), (-17.9, 7.0), (-24.4, 7.2), (-23.6, -4.4), (-25.5, -4.5), (-25.5, -6.9)]
    # From the end of Pulteney Bridge.
    return {'o': [s.ring(outline)], 'p': p, 'v': 200, 'g': mark}
