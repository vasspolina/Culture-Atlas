"""Muzeum Susch, Surpunt 78, Susch: two old white-walled houses on either side of the lane, joined by a tunnel under it, on the site of a
monastery founded in 1157. Below the lane, by the river Inn, is the long gabled house with the museum's door in its west gable; above it, against
the rock, the former brewery: four blocks of different height under nearly flat roofs, with a glazed link between them. Restored and
enlarged by Chasper Schmidlin and Lukas Voellmy, opened in 2019 (architects' project text on designboom; the plan of two buildings from a search
summary of press articles).

Measured: plan and every roof height, from swisstopo's lidar surface (2020), above the forecourt at the door in the west gable (1421.1 m above sea):
river house ridge 12.9 m, eaves 8.8 to 10; brewery front block 15.8, its upper part 19.7, east block 13.2 and 17.5
(these roofs fall by up to 0.7 m and are drawn level). OpenStreetMap's outlines lie one
to two metres to the west and are not used. The site is steep and drawn level: the river side drops 2.5 m below the forecourt, the lane climbs
4 m along the houses, and behind the brewery the hill stands 14 m above it, so its back walls are mostly underground.
The walls are drawn at the edge of the roofs, which overhang by about half a metre. Seen only from above: the back of
the brewery and the east end of the river house. Left out: the museum's other houses along the lane, the church beside it, balconies, terrace
walls and the galleries cut into the rock.

`along` runs north-east with the lane (bearing 47), `out` south-east, up the hill.
"""
import math

B = 47


def draw(h):
    s = h.site(B, 46.75055, 10.08140)
    p = []

    def wall(ring, top):
        p.append(h.part(s.ring(ring), 0, round(top, 2)))

    def plane(ring, at, z, deg, slope):
        """Walls and one roof slope over `ring`: height z at the point `at`, falling at `slope` toward `deg` (0 = along, 90 = out)."""
        u = (math.cos(math.radians(deg)), math.sin(math.radians(deg)))
        t = [z - slope * ((a - at[0]) * u[0] + (o - at[1]) * u[1]) for a, o in ring]
        lo, hi = round(min(t), 2), round(max(t), 2)
        q = h.part(s.ring(ring), 0, hi, round(hi - lo, 2), 'skillion')
        q[5] = round((B + deg) % 360, 1)
        p.append(q)

    # the river house: two slopes from one ridge
    w, e = (-12.9, .2), (14.1, -3.1)
    tilt = math.degrees(math.atan2(e[1] - w[1], e[0] - w[0]))
    plane([w, e, (12.9, -10.7), (3, -10), (-13.9, -5.8)], w, 12.9, tilt - 90, .47)
    plane([w, e, (14.9, 4.6), (-12.4, 5.5)], w, 12.9, tilt + 90, .43)
    # the brewery: front block, the part rising behind it, the link, the east block and the part rising behind that
    front = [(-12.7, 15.7), (-7.5, 15.4), (-7.5, 13.9), (-3, 12.8), (.3, 12), (1.5, 12.5), (2.5, 14), (2.5, 20.6), (-5.6, 21.6), (-5.6, 27.4), (-12.5, 27.4)]
    wall(front, 15.8)
    wall([(-5.6, 21.6), (2.6, 20.6), (3.6, 29.3), (-5.2, 30.5)], 19.7)
    wall([(2.6, 20.6), (5, 20.4), (5.6, 28.2), (3.5, 28.4)], 15.8)
    wall([(4.5, 13.9), (17.6, 12.5), (18.3, 20.3), (14.4, 20.5), (14.2, 18.8), (4.8, 19.9)], 13.2)
    wall([(4.8, 19.9), (14.2, 18.8), (15, 27.1), (5.6, 28.2)], 17.5)
    river = [(-13.9, -5.8), (3, -10), (12.9, -10.7), (14.9, 4.6), (-12.4, 5.5), w]
    upper = front[:7] + [(2.5, 20.6), (4.8, 20.4), (4.5, 13.9), (17.6, 12.5), (18.3, 20.3), (14.4, 20.5), (15, 27.1), (3.5, 28.4), (3.6, 29.3), (-5.2, 30.5),
                         (-5.6, 27.4), (-12.5, 27.4)]
    # From the bridge over the Inn, past the west gable, up to the brewery.
    return {'o': [s.ring(river), s.ring(upper)], 'p': p, 'v': 75,
            'g': ['......####.',
                  '......####.',
                  '..#..######',
                  '.###.#.##.#',
                  '###########',
                  '#.#.#######',
                  '#####.#.#.#',
                  '#.#.#######',
                  '#####.....#',
                  '##..#......']}
