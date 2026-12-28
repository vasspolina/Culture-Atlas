"""Malvern Theatres, Grange Road, Great Malvern: Festival Theatre, Forum Theatre (the old Winter Gardens) and cinema in one complex.

Rebuilt in the late 1990s round the older halls. To Priory Park: a glazed entrance under a gable between two white bays, the long
tiled roof of the Forum to the left, the Festival Theatre with its fly tower to the right. To Grange Road: a glazed first-floor
room of the 2020s on posts over the entrance (Glazzard Architects).

Seen: the theatre's own panorama from the park, three drone photographs of November 2023 (Burrell Foley Fischer Architects), the
Grange Road side (Glazzard Architects), a drone photograph of January 2026 (Speller Metcalfe), satellite picture. Measured in the
Environment Agency's 1 m lidar, above the park terrace: fly tower 20.7 m, Festival Theatre ridge 15, entrance gable 13.4, Forum
ridge 14.1, cinema 14.5, white bays 9. The ground on Grange Road is about 3 m higher than the terrace, so that side is drawn 3 m too tall.
Estimated: the height and depth of the glazed room, the inner flat roofs (full of plant). OpenStreetMap's outline gives the
position. Not drawn: the new studio theatre on the park side, under construction until autumn 2027; the low white range it
affects is drawn as it stood before the works.

Frame: h.site(129.5) at 52.110549, -2.326826: `along` runs south-east from Grange Road to the park, `out` south-west along the front, in metres.
"""


def draw(h):
    s = h.site(129.5, 52.110549, -2.326826)
    P, G = h.part, 2                                      # figures below are in the lidar's own scale and frame

    def b(a0, a1, o0, o1):
        return s.box(a0 - 1, a1 - 1, o0 - 1.5, o1 - 1.5)  # from the lidar to the map's outline

    def f(a0, a1, o0, o1, top, base=G):
        return P(b(a0, a1, o0, o1), round(base - G, 2), round(top - G, 2))

    def roof(a0, a1, o0, o1, eaves, ridge, down, shape='gabled', base=G):
        q = P(b(a0, a1, o0, o1), round(base - G, 2), round(ridge - G, 2), round(ridge - eaves, 2), shape)
        q[5] = down                                       # 129.5: ridge runs with `out`; 219.5: with `along`
        return q

    p = [f(-16.5, -2.7, -28.8, -16.5, 14.2), f(-16.5, -8.5, -16.5, -3, 14.7), f(-8.5, 1, -16.5, -.3, 22.7),
         roof(1, 25, -17, 0, 13.6, 17, 219.5), f(-2.7, 17, -21, -17, 9.8), f(17, 24.5, -22.5, -17, 13.1),
         f(24.5, 28.5, -18.5, -15, 10.4), f(24.5, 32, -15, 1.5, 10.4), f(25, 35, 1.5, 9, 11),
         f(-5.5, 1, 0, 28, 9.3), f(-5, .8, 17, 21, 13.2), f(1, 25, 0, 11, 11.7), f(1, 10, 11, 28, 11.7), f(25, 30, 9, 11.2, 10.9),
         roof(9.5, 29.8, 11.2, 22.4, 12.9, 15.4, 219.5), roof(29.8, 32, 11.2, 22.4, 12.9, 15.4, 219.5, base=12.3),
         f(10, 29, 22.4, 25, 11.8), f(25.5, 35, 24.8, 31.3, 11),
         roof(12, 29, 25, 58, 11, 16.1, 129.5, 'half-hipped'), f(7, 12, 28, 58, 11.2), f(7.5, 29, 58, 64.8, 9.7), f(13.5, 28.5, 64.8, 68.8, 6.2),
         roof(-5.2, 7, 28, 51, 14, 16.5, 129.5), f(29, 33.3, 31.3, 50, 6.6),
         f(-7.8, -3.5, 2, 31, 11.3, 8)]                   # glazed room on Grange Road
    for o in (13.6, 20):
        p.append(P(s.circle(31.3 - 1, o - 1.5, .4, 10), 0, 10.3))
    for o in (3, 10, 17, 24, 30):
        p.append(P(b(-7.6, -7.2, o - .2, o + .2), 0, 6))
    ring = [(-17.5, -30.3), (-3.7, -30.3), (-3.7, -22.5), (16, -22.5), (16, -24), (23.5, -24), (23.5, -20), (27.5, -20), (27.5, -16.5), (31, -16.5), (31, 0), (34, 0), (34, 7.5), (29, 7.5), (29, 9.7), (31, 9.7),
            (31, 20.9), (28, 20.9), (28, 23.3), (34, 23.3), (34, 29.8), (32.3, 29.8), (32.3, 48.5), (28, 48.5), (28, 63.3), (27.5, 63.3), (27.5, 67.3), (12.5, 67.3), (12.5, 63.3), (6.5, 63.3), (6, 49.5), (-6.2, 49.5),
            (-6.2, 29.5), (-8.8, 29.5), (-8.8, .5), (-6.5, .5), (-6.5, -1.8), (-9.5, -1.8), (-9.5, -4.5), (-17.5, -4.5)]
    return {'o': [s.ring(ring)], 'p': p, 'v': 318, 'g': [
        '.......###.',
        '.......###.',
        '....#..###.',
        '###.##.####',
        '###########',
        '###########',
        '####...####',
        '####.#.####',
        '####.#.####',
        '####.#.####']}
