"""Yayoi Kusama Museum, Bentencho, Tokyo (opened 2017): a narrow white tower with rounded corners, cut by bands of glass.

By Kume Sekkei (web guides; opening date from wwdjapan.com and bijutsutecho.com), five storeys above ground.
Measured: outline and 27.7 m middle height from the city's 3D model (Project PLATEAU, 2025), where the building is named. The
two openings in the roof are placed from the aerial of Japan's mapping agency. Photographs show the east front, the south
side and the west side from the south-west. Read off them, so estimated: the levels of the glass bands (0 to 4.3, 13 to 18 and
18 to 22.5 m), drawn 0.4 m behind the white wall so that they show; the entrance recess under the north-east corner;
the four escape balconies at the back; the depth of the roof openings.
`along` runs east to the street (92 degrees), `out` runs south.
"""
import math


def draw(h):
    s = h.site(92, 35.7032, 139.72648)
    back = [(-5.8, -0.4), (-5.8, -5.5)]
    ne = [(3.6, -5.6), (4.5, -5.2), (5.2, -4.5), (5.8, -3.7), (5.9, -3.1)]
    se = [(5.6, 5.1), (5.4, 5.8), (4.9, 6.4), (4.3, 6.9), (3.8, 7.1)]
    sw = [(-1.1, 6.9), (-2.3, 6.6), (-3.4, 5.9), (-4.2, 5.0), (-4.5, 4.3)]
    full = back + ne + se + sw

    def cut(pts):                                   # the same points 0.4 m further in
        r = []
        for a, o in pts:
            x, y = a - 0.2, o - 0.6
            d = math.hypot(x, y)
            r.append((a - 0.4 * x / d, o - 0.4 * y / d))
        return r

    ground = back + [(1.9, -5.6), (1.9, -2.2), (5.5, -2.2)] + cut(se) + [(1.5, 6.6), (1.5, 7)] + sw
    south = back + ne + [(5.75, 2), (5.35, 2)] + cut(se + sw)
    east = back + [(3.0, -5.6), (3.0, -5.2)] + cut(ne + se) + [(1.5, 6.6), (1.5, 7)] + sw
    pits = [[(-1.2, -4.8), (3.4, -4.8), (4.8, -3.4), (4.8, -2.4), (-1.2, -2.4)], [(-3.3, 0.4), (2.4, 0.4), (2.4, 4.5), (-2.2, 4.5), (-3.3, 3.4)]]
    p = [
        h.part(s.ring(ground), 0, 4.3),
        h.part(s.ring(full), 4.3, 13),
        h.part(s.ring(south), 13, 18),
        h.part(s.ring(east), 18, 22.5),
        h.part(s.ring(full), 22.5, 23.5),
        [[s.ring(full)] + [s.ring(q) for q in pits], 23.5, 27.6, 0, '', None, 0],
        h.part(s.ring(pits[1]), 23.5, 26.3),
        h.part(s.arc(2.3, -2.6, 3.2, 3.5, -90, -25, 8), 0, 3.4),
    ]
    p += [h.part(s.box(-7.1, -5.8, -5.4, -0.5), z, z + 1.1) for z in (8.5, 13, 17.5, 22)]
    mark = ['.#######.',
            '#########',
            '#########',
            '#####....',
            '#####....',
            '.....####',
            '.....####',
            '#########',
            '#########',
            '####.#.#.',
            '#####.#.#']
    return {'o': [s.ring(full)], 'p': p, 'v': 315, 'g': mark}
