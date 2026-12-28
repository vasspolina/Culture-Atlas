"""Nouveau Musée National de Monaco, Villa Paloma, 56 boulevard du Jardin Exotique: a square white villa of four storeys under a flat roof with a
projecting cornice, joined by a narrow link to the white lift tower with one cut-off corner. The museum's other house, Villa Sauber, is not drawn: the
record's pin and address are here.

Plan and heights: IGN's LiDAR HD, which covers this edge of Monaco, with OpenStreetMap's outlines (ways 586521034, 586521048), its aerial, and
photographs of the sea front, the garden side and the tower. Heights are above the terrace on the sea side (114.2 m above sea): cornice 14.3 m, parapet
15.2 m, tower and link 15.2 m. The street behind lies about 7 m higher, so the villa shows less there.
Estimated: how far the cornice stands out (0.7 m, from the lidar's edge against the mapped walls).
Left out: balconies, balustrades, flags, plant and solar panels on the roof, the terrace.

`along` runs east to the sea (bearing 97), `out` south; the sea front stands at along 6.9.
"""


def draw(h):
    s = h.site(97, 43.7327923, 7.413788)
    r, part = s.ring, h.part

    def villa(e):       # the villa's plan, grown by e
        return r([(-5.5 - e, -8.6 - e), (6.9 + e, -8.6 - e), (6.9 + e, 10.2 + e), (-2 - e, 10.2 + e), (-2 - e, 8.5 + e), (-5.5 - e, 8.5 + e)])
    tower = [(-8.8, 13.7), (3.1, 13.7), (3.1, 16.2), (.5, 20.1), (-8.8, 20.1)]
    p = [part(villa(0), 0, 13.9), part(villa(.7), 13.9, 14.3), part(villa(-.1), 14.3, 15.2),
         part(s.box(-2, 1.2, 10.2, 13.7), 0, 15.2), part(r(tower), 0, 15.2)]
    o = [(-5.5, -8.6), (6.9, -8.6), (6.9, 10.2), (1.2, 10.2), (1.2, 13.7), (3.1, 13.7), (3.1, 16.2), (.5, 20.1), (-8.8, 20.1), (-8.8, 13.7), (-2, 13.7), (-2, 8.5), (-5.5, 8.5)]
    return {'o': [r(o)], 'p': p, 'v': 312,
            'g': ['....#######',
                  '###..#####.',
                  '#.#..#.#.#.',
                  '#.#..#####.',
                  '#.####.#.#.',
                  '#.########.',
                  '#####.#.#..',
                  '##########.',
                  '#####.#.#..',
                  '##########.']}
