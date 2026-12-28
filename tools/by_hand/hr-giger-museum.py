"""HR Giger Museum, in the Château Saint-Germain, Rue du Château 2, Gruyères.

Two ranges meet at an angle round a small court: the main block with the museum's door, and a narrower range that runs over the
village street on an arch and swells into a round outer wall where they meet. A lower wing stands behind the main block. The
federal register of buildings lists the house as "Musée Giger", a museum with no dwellings in it; H. R. Giger bought it in 1997
(the museum's own account, through a search summary). Left out: the Giger bar and the houses joined to the range beyond the
street (Rue du Château 3), the house to the east, and the terrace walls in the garden.

Measured: every roof plane, ridge and eaves height, from swisstopo's lidar surface (2024), above the street at the court
(817.6 m above sea), read against the swisstopo aerial photograph and OpenStreetMap's outline, with the wall lines under the
broad eaves from the cadastral map. Photographs show the court side only. Seen only from above: the garden side and the wing.
Estimated: the height of the passage over the street (4.2 m). The stair and balconies on the court are left out.

`along` runs east, `out` south.
"""
import math


def draw(h):
    s = h.site(90, 46.584094, 7.082362)
    part = h.part

    def wall(pts, lo, hi):
        p.append(part(s.ring(pts), lo, hi))

    def lean(pts, lo, hi, fall):
        """A roof plane falling from hi to lo toward `fall`, given as (along, out); solid below it to the walls."""
        if lo > 11.1:
            wall(pts, 10.6, lo)
        q = part(s.ring(pts), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round((90 + math.degrees(math.atan2(fall[1], fall[0]))) % 360, 1)
        p.append(q)

    def bow(r, k=12):
        """The round corner: a sector of a circle about its middle."""
        return [(-7 + r * math.cos(math.radians(205 - 139 * i / k)), .6 + r * math.sin(math.radians(205 - 139 * i / k))) for i in range(k + 1)]
    p = []
    # Walls: the two ranges, the round corner and the wing behind.
    inner = [(-4, 6.1), (4.7, 10.1), (9.1, 6.7), (13.4, 2.2), (12.7, .2), (7.5, -8.5), (-2.5, .1), (-3.6, .7), (-4.5, -.6), (-5.8, -4.1), (-13.2, -1.2)]
    wall(bow(6.3) + inner, 0, 10.6)
    wall([(9.1, 6.7), (12.2, 11.4), (16.2, 11.5), (17.7, 9.7), (13.6, 2.2)], 0, 10.5)
    # The range over the street: a passage under it, with the wall of the far side.
    wall([(-14.1, -3.6), (-13.2, -1.2), (-5.8, -4.1), (-8.3, -6.9)], 4.2, 11)
    wall([(-14.4, -4.3), (-14.1, -3.6), (-8.3, -6.9), (-8.7, -7.2)], 0, 11)
    # The skirt of roof over the round corner.
    for r, lo, hi in ((6.6, 10.6, 10.9), (5.5, 10.9, 11.5), (4.5, 11.5, 12)):
        wall(bow(r) + [(-7, .6)], lo, hi)
    # Roof of the main block: court side, garden side, and a clipped gable at the east end.
    j, r = (1.6, 5.2), (9.3, -1.5)
    lean([(-1.7, -1.8), (7.6, -9.4), (9.9, -5), r, j], 10.9, 18, (-.633, -.774))
    lean([j, r, (12.2, -.7), (13.6, 1.9), (9.1, 6.9), (4.7, 10.4)], 11.2, 18, (.633, .774))
    lean([(9.9, -5), (12.2, -.7), r], 15.4, 18, (.88, -.47))
    # Roof of the range over the street: steep above, flatter at the eaves on the court; one plane outside.
    c = (-7.2, 1.8)
    lean([(-11.2, -5.9), (-8.7, -7.1), (-4.65, -.2), c], 12.7, 18, (.863, -.505))
    lean([(-8.7, -7.1), (-6.7, -8.1), (-2.9, -1.6), (-4.65, -.2)], 11, 12.7, (.863, -.505))
    lean([(-11.2, -5.9), c, (-9.6, 4.3), (-12.7, -2.1), (-14.5, -4.3)], 11, 18, (-.899, .438))
    # Roof between the two, round the corner.
    d = (-4, 4.1)
    lean([c, d, j, (.46, 2.8), (-5.4, .4)], 13.1, 18, (.383, -.924))
    lean([(-5.4, .4), (.46, 2.8), (-1.7, -1.8), (-2.9, -1.6)], 11, 13.1, (.383, -.924))
    lean([c, d, (-4.6, 6.4), (-9.6, 4.3)], 11.6, 18, (-.5, .85))
    lean([d, j, (4.7, 10.4), (-4.6, 6.4)], 11.2, 18, (-.426, .905))
    # Roof of the wing behind.
    e, f = (10.5, 3.3), (14.3, 9.2)
    lean([e, f, (12.1, 11.7), (9, 6.8)], 10.8, 13.6, (-.84, .54))
    lean([e, f, (17.9, 9.7), (13.8, 2.3)], 10.5, 13.6, (.875, -.484))
    lean([f, (12.1, 11.7), (16.3, 11.8), (17.9, 9.7)], 10.7, 13.6, (.3, .95))
    outer = s.ring(bow(6.3) + inner[:3] + [(12.2, 11.4), (16.2, 11.5), (17.7, 9.7)] + inner[3:10] + [(-8.7, -7.2), (-14.4, -4.3), (-13.2, -1.2)])
    mark = ['..#######..',
            '.#########.',
            '###########',
            '###########',
            '##.#.##.#.#',
            '###########',
            '##.#.##.#.#',
            '#######...#',
            '##..###...#',
            '##..###...#']
    # Down the street into the court, looking south.
    return {'o': [outer], 'p': p, 'v': 180, 'g': mark}
