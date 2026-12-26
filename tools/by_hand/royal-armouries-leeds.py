"""Royal Armouries Museum, Leeds Dock, Leeds: Derek Walker's building with Buro Happold, opened in March 1996 (Wikipedia; the
museum's own history page). Grey brick and granite blocks along the old dock, a glazed street between them from end to end,
and at the north end the octagonal glass tower of the Hall of Steel.

The outline is OpenStreetMap's. Heights are measured on the Environment Agency's 1 m lidar surface model, above the quay (25.5 m):
the tower 37 m with its lantern and 30 m without, the street 26 m, the blocks 22 to 24 m. The roofs (skylights, the plant
well at the south-east corner) come from the lidar and Esri's aerial picture. The dock front (block, tall portal, long wall
on columns with two glass bays, end block) follows the photograph on the museum's history page, and the south entrance the
one on gpsmycity.com; the cross-section on the museum's page shows the street. Estimated from those photographs: the width of
the portals and their openings, the bays, the column spacing, the height of the arcade (6 m) and of the tower's stone base (7 m).
The east side is known only from above. `along` runs across the building from the dock to the river (bearing 77), `out` runs
south from the tower.
"""
import math


def draw(h):
    s = h.site(77, 53.7919, -1.53226)
    b, part = s.box, h.part

    def c(r):   # an octagon about the tower's axis, sides square to the building
        t = [math.radians(22.5 + 45 * i) for i in range(8)]
        return s.ring([(-22.2 + r * math.cos(x), -37.2 + r * math.sin(x)) for x in t])

    p = [
        # The Hall of Steel: stone base, glass shaft, cornice, lantern and its cap; the link to the street.
        part(c(8.7), 0, 7.0),
        part(c(8.0), 7.0, 29.0),
        part(c(8.9), 29.0, 30.2),
        part(c(5.6), 30.2, 31.2),
        part(c(4.2), 31.2, 36.2),
        part(c(5.0), 36.2, 37.2),
        part(b(-25.0, -19.2, -31.0, -25.4), 0, 25.0),
        # The dock front: the north block and the portal, two piers under one lintel.
        part(b(-45.5, -30.4, -25.8, -9.0), 0, 23.8),
        part(b(-44.0, -36.0, -27.4, -25.8), 4.0, 18.2),
        part(b(-47.6, -45.5, -20.6, -16.8), 0, 21.4),
        part(b(-47.6, -45.5, -12.8, -9.0), 0, 21.4),
        part(b(-47.6, -45.5, -20.6, -9.0), 21.4, 24.4),
        # The long wall, carried on columns, with its two glass bays; the skylights on its roof; the end block.
        part(b(-41.5, -30.4, -9.0, 27.8), 0, 6.0),
        part(b(-45.6, -30.4, -9.0, 27.8), 6.0, 21.7),
        part(b(-46.8, -45.6, 1.2, 4.8), 8.0, 19.6),
        part(b(-46.8, -45.6, 12.8, 16.4), 8.0, 19.6),
        part(b(-40.2, -34.0, -5.6, 0.8), 21.7, 23.0),
        part(b(-40.2, -34.0, 5.8, 12.2), 21.7, 23.0),
        part(b(-40.2, -34.0, 17.4, 23.8), 21.7, 23.0),
        part(b(-45.8, -30.4, 27.8, 49.6), 0, 22.2),
        # The street from the tower to the south entrance: two high walls and the glass between them.
        part(b(-30.4, -26.6, -25.4, 29.6), 0, 25.8),
        part(b(-22.4, -14.8, -25.4, 29.6), 0, 25.8),
        part(b(-26.6, -22.4, -25.4, 29.6), 0, 25.0),
        # The south entrance: two piers, the lintel, the glass set back.
        part(b(-30.4, -26.2, 29.6, 35.6), 0, 20.6),
        part(b(-20.4, -15.0, 29.6, 35.6), 0, 20.6),
        part(b(-30.4, -15.0, 29.6, 35.6), 20.6, 22.9),
        # The river side: north block with its curved bay, the great hall behind its parapets, the south-east block.
        part(b(-14.8, 8.7, -25.6, -9.0), 0, 23.8),
        part(s.ring([(-11.6, -25.6), (-9.0, -27.4), (3.0, -27.4), (5.6, -25.6)]), 0, 19.4),
        part(b(-14.8, 20.4, -9.0, 28.0), 0, 21.7),
        part(b(-14.8, 20.4, -10.8, -8.2), 0, 22.9),
        part(b(17.6, 20.4, -8.2, 15.0), 21.7, 22.9),
        part(b(20.4, 35.1, 0.2, 29.6), 0, 22.6),
        part(b(35.1, 41.8, 3.8, 14.4), 0, 22.6),
        part(b(35.1, 41.8, 14.4, 29.6), 0, 19.4),
        part(b(20.8, 25.0, 16.0, 24.4), 22.6, 24.6),
    ]
    for o in (-5.4, 1.2, 4.8, 8.8, 12.8, 16.4, 22.4):
        p.append(part(s.circle(-44.6, o, 0.5, 8), 0, 6.0))
    outline = s.ring([(-25.0, -25.4), (-45.5, -26.0), (-45.6, 19.7), (-45.7, 49.6), (-30.6, 49.5), (-30.3, 35.5), (-15.1, 35.3), (-14.6, 27.8), (20.1, 28.1),
                      (20.3, 29.6), (41.4, 29.6), (42.0, 4.0), (35.1, 3.7), (35.2, 0.5), (20.5, 0.1), (20.5, -10.8), (9.0, -11.0), (8.5, -25.9), (-19.2, -25.4),
                      (-19.2, -30.6), (-15.2, -34.7), (-14.9, -40.3), (-19.0, -45.5), (-25.3, -45.8), (-29.6, -40.4), (-29.6, -34.5), (-25.0, -30.6)])
    # The glass tower with its lantern, and the dock front running away from it, the portal standing taller.
    mark = ['.#.........',
            '###........',
            '#.#........',
            '#.#.###....',
            '#.#######..',
            '#.#####.###',
            '#.##.##.#.#',
            '#.##.##.###',
            '####.##.#.#',
            '####.#.#.##']
    return {'o': [outline], 'p': p, 'v': 112, 'g': mark}
