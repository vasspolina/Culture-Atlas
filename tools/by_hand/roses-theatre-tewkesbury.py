"""The Roses Theatre, Sun Street, Tewkesbury: by the Preece Payne Partnership (foundation stone 1974, opened 1975).

A brick theatre of two low storeys wrapped round its hall, belted by two projecting bands, at first-floor level and
at the roof. The entrance is on the cut-off corner facing the roundabout, with a strip of windows over it. The blank fly
tower, now clad in metal, stands at the library end.

Measured: the outline (OpenStreetMap way 221998536, its entrance corner corrected) and the outer roofs (Environment
Agency 1 m lidar: flat, 7.8 m above the mean pavement; the street falls about 0.8 m towards the library). The lidar misses
the dark roofs of the hall and tower but catches the tower's walls up to 16 m, taken as its height. The hall's low roof just
clears the parapet in the photographs: 9.4 m is a guess. The bands and the slight lean of the tower's walls come from
photographs of the corner (1975 and later) and of the Sun Street side.

`along` runs with Sun Street away from the library (bearing 112), `out` towards the street.
"""


def draw(h):
    s = h.site(112, 51.995972, -2.154861)
    part, box, ring = h.part, s.box, s.ring
    p = []

    def plan(d):
        """The outer walls, moved out by d."""
        return ring([(-21.3 - d, -13.3 - d), (17.6 + d, -13.3 - d), (17.6 + d, 3 + d), (15 + d, 3 + d), (15 + d, 5.6 + d * .4),
                     (8.9 + d * .4, 11.7 + d), (5 + d, 11.7 + d), (5 + d, 12.4 + d), (-15.9 - d, 12.4 + d), (-15.9 - d, 3 + d), (-21.3 - d, 3 + d)])

    p.append(part(plan(-.5), 0, 7.2))
    p.append(part(plan(0), 3.2, 4.3))
    p.append(part(plan(0), 6.6, 7.8))
    # The hall and the fly tower, its walls leaning in a little.
    p.append(part(box(-7.8, 11.5, -12.8, 3.6), 7.8, 9.4, 1.2, 'hipped'))
    p.append(part(box(-16.3, -7.6, -13.2, 3.8), 0, 11))
    p.append(part(box(-16, -7.9, -12.9, 3.5), 11, 16))

    # The entrance corner: the fly tower behind, the two bands, the windows between them, the doors.
    mark = ['..####.....',
            '..####.....',
            '..####.....',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '####...####',
            '####...####']
    # From the roundabout, towards the entrance.
    return {'o': [plan(0)], 'p': p, 'v': 325, 'g': mark}
