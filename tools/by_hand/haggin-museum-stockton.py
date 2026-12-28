"""Haggin Museum, 1201 North Pershing Avenue, in Victory Park, Stockton, California.

A brick museum with a temple front: a gabled centre over a recessed porch with four columns and a wide flight of steps,
long flat-roofed wings either side, and later flat-roofed galleries behind. The daily entrance is on the south side,
under a curved canopy.

Sources: OpenStreetMap way 287553636 (outline); two drone photographs of the front and one from the south-east
(Visit Stockton, ArrivalGuides, the museum's site), two from the ground (California Beautiful, Alamy), one of the south
entrance (Tripadvisor); Esri aerials of several dates and the national aerial (NAIP).
No open laser survey covers it. Heights were solved from five photographs together, scaled by the outline, above the
foot of the steps, to about 0.4 m: wings 9.4, porch 9.6, gable eaves 11.4, gable 13.9, south gallery 9.0, rear gallery
10.7 (0.6), porch floor 1.5. The photographs fit the outline's shape within 0.5 m, and the lean of the walls in Esri's
picture gives the same heights. The aerials put the building about 4 m south-east of the map; the map's place is kept.
From the lean of the walls and a shadow only, to about 1 m: the two north-west galleries, 9.2 and 8.3.
Estimated: flat roof between them and the north wing, depth of the porch, canopy.
Left out: urns, step walls, banners, cornices, roof machinery, the fire-escape balcony.

`along` runs 73.2 degrees (east-north-east) out through the front, `out` runs south-south-east.
"""
import math


def draw(h):
    s = h.site(73.2, 37.96064, -121.3139)
    p = []

    def flat(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # wings and the block that steps forward between them
    flat(3.4, 16.7, 6.4, 23, 9.4)
    flat(3.4, 16.8, -28.8, -12, 9.4)
    flat(3.4, 20.4, -12, 6.4, 9.5)
    # gabled centre
    p.append(h.part(s.box(3.2, 21.8, -9.4, 3.8), 9.5, 13.9, 2.5, 'gabled'))
    # porch: floor, end walls, four columns, entablature
    flat(20.4, 23.2, -7.7, 2.1, 1.5)
    flat(20.4, 22.4, 1.9, 3.8, 7.0)
    flat(20.4, 22.4, -9.4, -7.5, 7.0)
    for o in (-5.05, -4.2, -1.4, -0.55):
        p.append(h.part(s.circle(22.0, o, 0.35, 12), 1.5, 7.0))
    flat(20.4, 22.4, -9.4, 3.8, 9.6, 7.0)
    for i in range(8):
        w = 0 if i < 6 else 0.6 * (i - 5)
        flat(round(23.2 + i * 0.62, 2), round(23.82 + i * 0.62, 2), -7.7 - w, 2.1 + w, round(1.33 - i * 0.167, 2))
    # galleries behind: south and middle, rear, north-west, and the low roof between
    p.append(h.part(s.ring([(-12.3, -9.3), (3.4, -9.3), (3.4, 21.9), (0.6, 21.9), (0.6, 24.3), (-12.3, 24.3)]), 0, 9.0))
    p.append(h.part(s.ring([(-27.5, 2.3), (-15.3, 2.3), (-15.3, -9.3), (-12.3, -9.3), (-12.3, 23.1), (-27.5, 23.1)]), 0, 10.7))
    flat(-13.1, 0.5, -31, -18.4, 9.2)
    flat(-12.4, 0.5, -18.4, -9.3, 8.3)
    flat(0.5, 3.4, -28.7, -9.3, 8.3)
    # canopy over the south entrance
    p.append(h.part(s.ring([(-3 + 6 * math.cos(math.radians(t)), 24.3 + 2.2 * math.sin(math.radians(t))) for t in range(0, 181, 20)]), 3.4, 3.9))
    o = [(-27.5, 23.1), (-27.5, 2.3), (-15.3, 2.3), (-15.3, -9.3), (-12.4, -9.3), (-12.4, -18.4), (-13.1, -18.4), (-13.1, -31), (0.5, -31), (0.5, -28.8), (16.8, -28.8),
         (16.8, -12), (20.4, -12), (20.4, -9.4), (22.4, -9.4), (22.4, -8.9), (28.2, -8.9), (28.2, 3.3), (22.4, 3.3), (22.4, 3.8), (20.4, 3.8), (20.4, 6.4), (16.7, 6.4), (16.7, 23),
         (3.4, 23), (3.4, 21.9), (0.6, 21.9), (0.6, 24.3), (-12.3, 24.3), (-12.3, 23.1)]
    return {'o': [s.ring(o)], 'p': p, 'v': 253, 'g': [
        '.....#.....',
        '...#####...',
        '..#######..',
        '###########',
        '###########',
        '###.....###',
        '###.#.#.###',
        '###.#.#.###',
        '###.#.#.###',
        '..#######..']}
