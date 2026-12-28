"""Museum of Applied Art, Vuka Karadžića 18, Belgrade: built in 1927-29 as a house and offices for Jakov Čelebonović to the plans of
Stevan Belić, with a front by Nikola Krasnov; since 1950 it has been used only as the museum.

A corner house of three storeys and an attic. The long front looks at the park; the corner to Čubrina is round and carries
a bell-shaped dome on a drum; the front has two gables, the short side one, and a mansard with a steep lower slope runs between.

Measured: the outline from OpenStreetMap (Esri's pictures show the same length and depth, set about 5 m further
south-east). Solved from four photographs together: the cornice 12.2 m (0.5 m either way), the gables' points 17.0 m, the
dome's top 19.8 m, each from the pavement at the round corner; the street rises a little along the front. Read off
the same photographs: parapet, mansard, dome's foot. The balconies and their arcades are left out. Estimated: the back slope and the depth of the north-east half,
seen from the air only; low buildings in the yard behind it are left out, as whose they are is not known.

`along` runs up Vuka Karadžića (bearing 48), `out` towards the park.
"""
from math import cos, pi, sin


def draw(h):
    s = h.site(48, 44.81694, 20.45448)
    ring, box, part = s.ring, s.box, h.part

    def face(pts, base, low, top, falls):    # a roof plane falling towards the compass bearing `falls`
        q = part(ring(pts), base, top, top - low, 'skillion')
        q[5] = falls
        return q

    cx, cy, end = -9.9, -7.2, 21.8

    def plan(g):    # the outline, g further out along the two streets
        r = 4.6 + g
        curve = [(cx + r * cos(a * pi / 16), cy + r * sin(a * pi / 16)) for a in range(8, 17)]
        return [(end, -10), (end, cy + r)] + curve + [(cx - r, -17.7), (6.6, -17.7), (9.0, -15.2), (9.0, -10)]

    walls = ring(plan(0))
    p = [part(walls, 0, 12.2), part(ring(plan(.45)), 12.0, 12.5), part(ring(plan(.05)), 12.5, 13.2)]
    # The mansard: its steep slopes to the two streets, the shallow one above, the back.
    p += [face([(cx, -3.0), (end, -3.0), (end, -4.6), (cx, -4.6)], 13.0, 13.2, 15.3, 138),
          face([(-14.1, -17.7), (-14.1, cy), (-12.5, cy), (-12.5, -17.7)], 13.0, 13.2, 15.3, 228),
          face([(cx, -4.6), (end, -4.6), (end, -10), (cx, -10)], 13.0, 15.3, 16.6, 138),
          face([(-12.5, -17.7), (6.6, -17.7), (9.0, -15.2), (9.0, -10), (-12.5, -10)], 12.5, 13.0, 16.6, 318)]

    def gable(a0, a1, o0, o1, falls):    # a gabled attic front; its roof runs back into the mansard and falls to both sides
        q = part(box(a0, a1, o0, o1), 12.5, 17.0, 1.6, 'gabled')
        q[5] = falls
        return q

    p += [gable(-6.9, -1.9, -9.6, -2.7, 48), gable(9.9, 14.9, -9.6, -2.7, 48), gable(-14.4, -9.0, -14.6, -9.8, 138),
          part(box(17.4, 19.4, -5.4, -2.9), 13.2, 15.4)]
    # The round corner: drum and bell.
    p += [part(s.circle(cx, cy, r), z0, z1) for r, z0, z1 in
          ((3.9, 13.0, 14.3), (3.4, 14.3, 15.1), (3.1, 15.1, 15.7), (2.6, 15.7, 16.6), (2.2, 16.6, 17.6), (1.8, 17.6, 18.6), (1.2, 18.6, 19.4),
           (.6, 19.4, 19.8))]
    # The front from the park: the dome on its round corner, the two gables.
    mark = ['.#.........',
            '###........',
            '###.#....#.',
            '####.#..#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.##.###']
    return {'o': [walls], 'p': p, 'v': 345, 'g': mark}
