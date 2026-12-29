"""Museum Reinhard Ernst, Wiesbaden, by Fumihiko Maki (Maki and Associates) with schneider+schumacher, opened in June 2024: four
windowless cubes of white granite set around an open atrium (museum-re.de, Bauwelt 8.2026).

The cubes float over a glazed ground floor that steps back under them at the south-west corner and at the entrance. A narrow glazed
joint separates the two eastern cubes from the western ones. Between the western cubes the front is recessed: a terrace behind a screen
of upright metal fins, with a glass wall and a lower roof behind it. A big sloped roof light crowns the corner cube.

Published: some 65 by 45 m and 20 m high (Bauwelt). Measured: the outline (OpenStreetMap, which the lidar confirms) and all heights and
roof steps (Hesse's open 1 m lidar surface, which already shows the finished shell), above the atrium's floor: parapets 20.2, roofs
18.6, joint and recessed roof 17.2, screen 11.4, roof light 23.4. From the plans and the section in Bauwelt: the ground floor's set-back
walls. Estimated: the underside of the cubes, 4.9. Seen in photographs: the west and south-west sides, terrace and atrium; the
north and east sides are known from plan and lidar only. The street really lies about .7 m lower.
Left out: roof plant, the flat roof light behind the parapet of the south-east cube, slit windows, the tree and sculpture.

`along` runs east (bearing 85.5) from Wilhelmstrasse, `out` runs south, towards Rheinstrasse.
"""


def draw(h):
    B = 85.5
    s = h.site(B, 50.07849, 8.24593)
    b, r, part = s.box, s.ring, h.part

    def cut(ring, hole, base, top):
        q = part(ring, base, top)
        q[0].append(hole)
        return q

    def lean(pts, low, top, fall):
        """A slope from `low` up to `top`; fall 0 = along, 90 = out."""
        q = part(r(pts), low, top, round(top - low, 2), 'skillion')
        q[5] = round((B + fall) % 360, 1)
        return q

    W, E, N, S = -33.0, 32.3, -22.8, 22.1
    atrium = b(-12.9, .9, -3.8, 7.7)
    F, R, T = 4.9, 18.6, 20.2                                                               # soffit, roofs, parapets
    notch = [(W, 8.3), (3.2, 8.3), (3.2, S), (-14.9, S), (-14.9, 17.0), (-17.1, 17.0), (-17.1, S), (W, S)]
    p = [cut(r([(W + .3, N), (E, N), (E, 20.0), (-28.4, 20.0), (-28.4, 8.3), (-23.8, 8.3), (-23.8, -4.2), (W + .3, -4.2)]), atrium, 0, F),
         part(b(W, 3.2, N, -4.2), F, R),                                                    # north-west cube
         cut(b(W, 3.2, N, -4.2), b(W + .9, 2.3, N + .9, -5.1), R, T),
         part(b(W, 3.2, 8.3, S), F, 10.9),                                                  # south-west cube, with a slot in its side
         part(r(notch), 10.9, R),
         cut(r(notch), b(W + .9, 2.3, 9.2, 16.1), R, T),
         part(b(6.9, E, N, S), F, R),                                                       # the two eastern cubes
         cut(b(6.9, E, N, -4.8), b(7.8, E - .9, N + .9, -5.7), R, T),
         cut(b(6.9, E, -4.8, S), b(7.8, E - .9, -3.9, S - .9), R, T),
         part(b(3.2, 6.9, -21.3, 21.0), F, 17.2),                                           # the joint
         part(b(.9, 3.2, -4.2, 8.3), F, 18.9),                                              # east side of the atrium
         part(b(-14.9, -12.9, -4.2, 8.3), F, 18.9),                                         # west side of it
         part(b(-26.8, -14.9, -4.2, 8.3), F, 17.2),                                         # the recessed front and its roof
         part(b(-29.3, -26.8, -4.2, 8.3), F, 15.3),
         part(b(-32.7, -29.3, -4.2, 8.3), F, 5.4),                                          # the terrace and its screen
         part(b(-32.7, -32.4, -4.2, 8.3), 5.4, 11.4)]
    # The roof light: a flat top and four slopes.
    a0, a1, o0, o1, i = -32.0, -19.2, 9.3, 21.3, 2.1
    inner = [(a0 + i, o0 + i), (a1 - i, o0 + i), (a1 - i, o1 - i), (a0 + i, o1 - i)]
    outer = [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    p.append(part(r(inner), R, 23.4))
    for k, fall in enumerate((270, 0, 90, 180)):
        n = (k + 1) % 4
        p.append(lean([outer[k], outer[n], inner[n], inner[k]], R, 23.4, fall))
    o = [r([(W, N), (E, N), (E, S), (W, S), (W, 8.3), (-29.3, 8.3), (-29.3, -4.2), (W, -4.2)]), atrium]
    # Its mark: two blank cubes over the glazed ground floor, the finned recess between, the roof light on the right one.
    mark = ['.......###.',
            '####..#####',
            '####..#####',
            '###########',
            '#####.#####',
            '####.#.####',
            '#####.#####',
            '####.#.####',
            '###########',
            '.#.#.#.#...',
            '.#.#.#.#...']
    # From the corner of Wilhelmstrasse and Rheinstrasse, on the south-west.
    return {'o': o, 'p': p, 'v': 62, 'g': mark}
