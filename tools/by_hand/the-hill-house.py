"""The Hill House, Upper Colquhoun Street, Helensburgh (Charles Rennie Mackintosh, 1902-04, for Walter Blackie), and
the Hill House Box over it (Carmody Groarke, 2019: a braced steel frame walled in stainless chainmail under a sheet
metal roof, put up while the harled walls dry out; to stay until about 2028).

Sources: OpenStreetMap's footprints of the house (way 225393555) and of the Box (way 1102156688, tagged building=roof);
photographs of the west entrance front (Wikimedia Commons "Glasgow the hill house01.jpg"), of the south garden front
from the southwest (geograph 3530743 and 1593928) and from the Box's walkways ("DSCN4362 Hill House under the Box.jpg").
Published: the Box's peak, 85 ft (about 26 m, Metropolis), on ground that falls to the south. Estimated from the
photographs, scaled by the footprint's 12 m west front: the main block's eaves 8.5 m and its steep slate ridge 14 m,
the west gable's tall north stack 15.5 m, the flat-topped three-storey east block 11.5 m, the lower service wing that
turns north at the east end (eaves 6.5 m, ridge 10 m), the round stair tower on the north side 9 m. The Box's roof is
set at 23-24 m over the house's ground, and its chainmail walls are drawn only as their posts so that the house stays
seen inside it.

`along` runs down the house from the west gable to the east end (bearing 110); `out` runs square to it, south toward
the garden; the frame's origin is the middle of the house (56.0170, -4.7281).
"""
import math


def draw(h):
    s = h.site(110, 56.0170, -4.7281)
    part = h.part
    p = []
    # The main block: a steep slate roof, ridge east-west, from the west gable to the east block.
    p.append(part(s.box(-17.7, 5.3, -2.0, 6.4), 0, 14.0, 5.5, 'gabled'))
    # Its north strip, flat-topped beside the west gable, behind the tall stack.
    p.append(part(s.box(-17.2, 2.3, -5.5, -2.0), 0, 8.8))
    # The round stair tower on the north side.
    p.append(part(s.circle(-10.4, -7.3, 1.9, 20), 0, 9.0))
    # South front: the two-storey bay under the eaves (with its upper bow) and the low drawing-room bay.
    p.append(part(s.box(-8.5, -2.9, 6.4, 8.0), 0, 7.6))
    p.append(part(s.circle(-5.7, 8.0, 1.5, 16), 3.8, 7.2))
    p.append(part(s.box(-1.8, 5.4, 6.4, 8.0), 0, 4.4))
    # The east block: three storeys under a flat parapet.
    p.append(part(s.box(5.3, 11.5, -3.0, 3.4), 0, 11.5))
    # The service wing, lower, turning north at the east end.
    p.append(part(s.box(2.0, 14.8, -13.5, -3.0), 0, 10.0, 3.5, 'gabled'))
    p.append(part(s.box(5.7, 16.0, -18.0, -13.4), 0, 9.0, 3.0, 'gabled'))
    # Chimneys: the tall tapering stack at the west gable's north corner, one on its apex, two on the east block.
    p.append(part(s.box(-17.7, -15.9, -3.2, -1.2), 0, 15.5))
    p.append(part(s.box(-17.4, -16.4, 1.4, 2.4), 12.0, 15.0))
    p.append(part(s.box(5.3, 6.7, -1.2, 0.4), 10.0, 13.4))
    p.append(part(s.box(10.1, 11.5, 1.6, 3.4), 10.0, 13.4))
    p.append(part(s.box(-6.0, -4.8, -1.0, 0.2), 11.0, 15.2))
    # The Box, on OpenStreetMap's outline: its roof, and the posts of its chainmail walls.
    ring = [(-35.3, -14.4), (-8.7, -15.4), (-8.9, -20.7), (18.8, -21.7), (20.1, 14.1), (-25.4, 15.7), (-25.9, 2.4), (-34.7, 2.7)]
    box = s.ring(ring)
    p.append(part(box, 23.0, 24.2))
    for i in range(len(ring)):
        (a0, o0), (a1, o1) = ring[i], ring[(i + 1) % len(ring)]
        n = max(1, round(math.hypot(a1 - a0, o1 - o0) / 9))
        for j in range(n):
            a, o = a0 + (a1 - a0) * j / n, o0 + (o1 - o0) * j / n
            p.append(part(s.box(a - 0.35, a + 0.35, o - 0.35, o + 0.35), 0, 23.0))
    # Its mark: the west gable and its stack, inside the Box's frame.
    mark = ['###########',
            '#.........#',
            '#..#......#',
            '#..#..#...#',
            '#..#.###..#',
            '#..########',
            '#.#########',
            '#.#########',
            '#.#########',
            '#.#########',
            '#.........#']
    # From the garden to the southwest, as in the photographs: the camera looks north-northeast at the south front.
    return {'o': [box], 'p': p, 'v': 30, 'g': mark}
