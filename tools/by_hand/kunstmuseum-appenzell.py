"""Kunstmuseum Appenzell (opened 1998 as Museum Liner), Unterrainstrasse 5, Appenzell, by Gigon Guyer (planned and built
1996-1998, the architects' project page): one long metal-clad hall under a row of unequal saw-tooth roofs.

Measured: every height and the plan, from swisstopo's open lidar surface less its terrain model (2024, 0.5 m), read at
the pin's own level, which is the ground at the foot of the walls (the street to the west lies about 1 m lower). The
roof edges agree with swisstopo's aerial; the OpenStreetMap outline (way 194191779) is up to 2 m off at the two ends and
is not used. Photographs from the street, from the south-west and from the east confirm the six peaks, the raised
skylight on the tallest one, the big window box at the south end and the entrance box on the east side.
Estimated: nothing in the massing. The small window frames on the long walls are left out.

`along` runs north (bearing 1.5) with the long walls, `out` runs east, from the pin. The street is at the west (out < 0).
"""

W, E = -7.5, 7.5
# south foot, its height, peak, its height, north foot, its height (metres along / above the ground)
TEETH = [(-10.9, 5.7, -5.3, 10.0, -4.1, 5.9), (-4.1, 5.9, 2.3, 10.2, 3.9, 5.9), (3.9, 5.9, 9.4, 10.0, 10.9, 5.9),
         (10.9, 5.9, 14.9, 8.8, 15.9, 5.9), (15.9, 5.9, 20.2, 8.9, 21.0, 5.9)]


def draw(h):
    s = h.site(1.5, 47.328178, 9.411478)

    def slope(a0, a1, low, high, falls, base=0):
        q = h.part(s.box(a0, a1, W, E), base, high, round(high - low, 2), 'skillion')
        q[5] = falls
        return q

    south, north = 181.5, 1.5
    p = [slope(-25.5, -12.3, 4.2, 10.2, south), slope(-12.3, -10.9, 5.7, 10.2, north),
         slope(-16.3, -12.2, 9.8, 10.9, south, 8.4)]                 # the raised skylight across the tallest roof
    for a0, z0, a1, z1, a2, z2 in TEETH:
        p += [slope(a0, a1, z0, z1, south), slope(a1, a2, z2, z1, north)]
    p.append(slope(21.0, 26.7, 4.3, 5.9, north))                     # the last roof, falling to the north end
    p += [h.part(s.box(-28.3, -25.5, -0.7, E), 0, 4.2),              # window box, south end
          h.part(s.box(26.7, 28.7, W, -0.6), 0, 4.2),                # window box, north end
          h.part(s.box(-24.0, -18.7, E, 10.8), 0, 3.9)]              # entrance
    o = s.ring([(-25.5, W), (28.7, W), (28.7, -0.6), (26.7, -0.6), (26.7, E), (-18.7, E), (-18.7, 10.8), (-24.0, 10.8),
                (-24.0, E), (-28.3, E), (-28.3, -0.7), (-25.5, -0.7)])
    g = ['........##.',
         '..#...#.##.',
         '.##.#.#.##.',
         '.######.##.',
         '###########',
         '###########',
         '###########']
    return {'o': [o], 'p': p, 'v': 92, 'g': g}
