"""Civico Museo Sartorio, Largo Papa Giovanni XXIII 1, Trieste: the Sartorio family's villa in its garden, three floors under a tiled roof with a
gabled attic on the west, south and north sides, a terrace on arches at the west door, and low service ranges along the street behind.

Measured, from the region's open 1:5,000 map (building volumes with foot and eaves levels): the plan, the villa's eaves 13.7 m above the garden, the west
terrace 5.0, the east one 5.3, the low ranges 5.3 above the garden (8.1 above the street behind). A front photograph gives 14 m for the eaves. Ridges, hips
and attics are laid out from the region's 10 cm true orthophoto.
Estimated: the attics' walls and the ridge, 2.5 and 4.7 m over the eaves (from two photographs); the grey-roofed annex at the back, about 10 m (from
its shadow; the map counts it with the villa); the covered court beside it. The east terrace is drawn as a plain block: no photograph found shows its sides.
Left out: chimneys, the garden, the gate lodge.

`along` runs east (bearing 90), `out` south to the garden gate.
"""


def draw(h):
    s = h.site(90, 45.646209, 13.763208)
    r, b, part = s.ring, s.box, h.part
    E, AT, R, L = 13.7, 16.2, 18.4, 5.3
    N, EA, S, W = 0, 90, 180, 270

    def lean(ring, low, high, falls):
        q = part(r(ring), low, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q
    # villa, its north-west wing, and the main roof
    H = (4.2, -.2)
    p = [part(b(-12.4, 16, -11.7, 11.6), 0, E), part(b(-12.2, -3.8, -18.3, -11.7), 0, E),
         lean([(-12.6, 12), (16.3, 12), H, (-12.6, -.2), (-12.6, 6), (-7.2, 6)], E, R, S),
         lean([(-7.7, -12), (16.3, -12), H, (-12.6, -.2), (-12.6, -6.4), (-7.7, -6.4)], E, R, N),
         lean([(16.3, 12), H, (16.3, -12)], E, R, EA), lean([(-12.6, 12), (-7.2, 6), (-12.6, 6)], E, 16.1, W)]
    # gable of the west attic, under the ends of the main slopes
    p += [part(b(-12.4, -11.9, -6.3, 5.9), E, 15.9), lean([(-12.4, 5.9), (-11.9, 5.9), (-11.9, -.2), (-12.4, -.2)], 15.9, 18.2, S),
          lean([(-12.4, -6.3), (-11.9, -6.3), (-11.9, -.2), (-12.4, -.2)], 15.9, 18.2, N)]
    # roof of the north-west wing
    p += [lean([(-12.6, -18.7), (-8, -14.6), (-8, -6.4), (-12.6, -6.4)], E, 15.5, W), lean([(-3.5, -18.7), (-8, -14.6), (-8, -7), (-3.5, -12)], E, 15.5, EA),
          lean([(-12.6, -18.7), (-8, -14.6), (-3.5, -18.7)], E, 15.5, N)]
    # south and north attics
    for o0, o1, e in ((11.2, 5.5, .8), (-11.6, -5.7, -1.2)):
        p += [part(b(-2.2, 5.9, min(o0, o1), max(o0, o1)), E, AT), lean([(-2.4, o0), (1.85, o0), (1.85, e), (-2.4, o1)], AT, R, W),
              lean([(6.1, o0), (1.85, o0), (1.85, e), (6.1, o1)], AT, R, EA)]
    # west terrace on three arches, open at the ends
    p += [part(b(-15.8, -12.4, -5.2, 5.1), 4.3, 5)]
    for o0, o1 in ((-5.2, -4.2), (-1.9, -1.1), (1, 1.8), (4.1, 5.1)):
        p += [part(b(-15.8, -14.9, o0, o1), 0, 3.4), part(b(-15.8, -14.9, max(-5.2, round(o0 - .4, 2)), min(5.1, round(o1 + .4, 2))), 3.4, 4.3)]
    p += [part(b(-13.2, -12.4, o, o + .8), 0, 4.3) for o in (-5.2, 4.3)]
    p += [part(b(16, 19.7, -4.5, 4.4), 0, L)]
    # annex and covered court behind, low ranges along the street
    p += [part(b(8.3, 21, -17.9, -10.3), 0, 10), part(b(-3.8, 8.3, -18.3, -11.7), 0, L),
          part(r([(-38.8, -20.2), (-35, -13.9), (-32.2, -14.8), (-12.2, -17.1), (-12.2, -18.3), (21, -18.3), (21, -10.2), (29.1, -10.2), (29.3, -4.7), (47.4, -22.6), (-10, -23.5), (-31.3, -23.5)]), 0, L),
          lean([(21, -23.2), (47.4, -22.8), (41.5, -17), (21, -17)], L, 7, N), lean([(21, -10), (29, -10), (41.5, -17), (21, -17)], L, 7, S),
          lean([(29.1, -4.4), (47.4, -22.8), (41.5, -17), (29.1, -10)], L, 7, 135)]
    o = [(-38.8, -20.2), (-35, -13.9), (-32.2, -14.8), (-12.2, -17.1), (-12.4, -5.2), (-15.8, -5.2), (-15.8, 5.1), (-12.4, 5.1), (-12.4, 11.6), (16, 11.6), (16, 4.4), (19.7, 4.4), (19.7, -4.5), (16, -4.5), (16, -10.2), (29.1, -10.2), (29.3, -4.7), (47.4, -22.6), (-10, -23.5), (-31.3, -23.5)]
    return {'o': [r(o)], 'p': p, 'v': 62,
            'g': ['.....#.....',
                  '...#####...',
                  '...#.#.#...',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#######.#',
                  '###.#.#.###',
                  '###.#.#.###']}
