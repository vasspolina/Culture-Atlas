"""Kursk State Picture Gallery named after A. A. Deineka: its exhibition hall at ulitsa Radishcheva 85, Kursk.

A two-storey brick annex at the foot of a nine-storey block of flats, with its own entrance under a wide metal sign.
Only the annex is the gallery's, so only the annex is drawn; the flats, which join its south side, are left out. The
gallery's own site gives this address for visitors; ulitsa Sovetskaya 3 is another place, 2.4 km to the south.

Measured: the plan, from OpenStreetMap (way 62283925), which matches the satellite picture. Estimated: every height,
from the one photograph, taking about 3.8 m for a storey: 8 m, and 8.8 m for the piece with the windows. The photograph
is older than the repairs of 2026, which renewed the porch. Seen: the west (entrance) front, and from above.

`along` runs north, `out` runs east, away from ulitsa Radishcheva.
"""


def draw(h):
    s = h.site(0, 51.7460306, 36.1907111)
    part, box = h.part, s.box
    body = [(-4.1, -10.6), (-4.1, -14), (5.6, -14), (4.2, 14.9), (-6.8, 14.8), (-5.7, -3), (-5.6, -10.6)]
    p = [
        part(s.ring(body), 0, 7.7),
        part(s.ring([(-4.1, -14.2), (5.8, -14.2), (4.4, 15.1), (-7, 15), (-5.9, -3), (-5.8, -10.6), (-4.1, -10.6)]), 7.7, 8),
        # The taller piece with the windows, nearest the flats.
        part(box(-4.1, -.9, -16.1, -10.6), 0, 8.5),
        part(box(-4.2, -.7, -16.3, -10.4), 8.5, 8.8),
        # The porch: steps, pillar, and the sign that serves as its roof.
        part(box(-.9, 2.6, -16.4, -14), 0, .5),
        part(box(2, 2.8, -16.3, -15.5), 0, 3.6),
        part(box(-3.8, 2.9, -16.6, -14), 3.6, 4.4),
        # The slanted banner over the porch.
        part(s.ring([(-.9, -16), (1.8, -14.2), (1.8, -14), (-.9, -14)]), 4.6, 7.4),
    ]
    outline = s.ring([(-5.6, -10.6), (-4.1, -10.6), (-4.1, -16.1), (-.9, -16.1), (-.9, -14), (5.6, -14), (4.2, 14.9),
                      (-6.8, 14.8), (-5.7, -3)])
    # The entrance front: the taller piece on the right, the sign, the doorway.
    mark = ['......#####',
            '#######...#',
            '#.....#.#.#',
            '#.....#.#.#',
            '#.....#...#',
            '###########',
            '#.##..#...#',
            '#.##..#.#.#',
            '#.##..#.#.#',
            '#####.#####']
    return {'o': [outline], 'p': p, 'v': 110, 'g': mark}
