"""Museum St. Peter an der Sperr, Wiener Neustadt: a former friary church and cloister with a new entrance building.

From west to east: the white entrance block with its set-back glass storey under one broad flat canopy, the four old wings
round the cloister court, and the tall Gothic church with a lower choir and a five-sided end.
Measured, from Austria's open 1 m laser surface model (BEV, ALS), counted from 264.0 m above the sea, the paving of the
square: cloister wings 10.5 at the ridge, church 23.6, choir 21.9. Plan: OpenStreetMap, and for the new block Austria's
open aerial (basemap.at), which shows the canopy reaching 5 m beyond the old outline.
The laser flight is older than the new block, so its heights are estimates, scaled in a square-on photograph of the garden
front: parapet 6.8, canopy 10.7. Also estimated: the eaves of the church, 15.
Seen in photographs: the garden front from three sides, the court with the clipped church gable, the choir.
Left out: the openings in the canopy, buttresses, the ridge turret, the town wall and its tower, the garden pavilion.
`along` runs east-south-east, from the garden to the choir; `out` south-south-west.
"""
import math


def draw(h):
    B = 105.5
    s = h.site(B, 47.816, 16.2435)
    p = []

    def add(pts, *r):
        p.append(h.part(s.ring(pts), *r))

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    def plane(pts, base, top, drop, a, o):
        """A sloping roof piece: `top` at its high side, falling by `drop` toward (a, o)."""
        q = h.part(s.ring(pts), base, top, drop, 'skillion')
        q[5] = round((B + math.degrees(math.atan2(o, a))) % 360, 1)
        p.append(q)

    # The entrance block: glazed ground floor, white storey jutting over it, the door set back at the south-west corner.
    box(-35.4, -14.2, -9.6, 2.7, 0, 2.8)
    box(-36, -14.2, -9.6, 2.7, 2.8, 6.8)
    box(-33.6, -14.2, 2.7, 9.6, 0, 6.8)
    box(-33, -14.2, -12.6, -9.6, 0, 6.8)
    # The glass storey behind its terrace, and the canopy over all of it.
    box(-31.5, -14.2, -9, 6.5, 6.8, 9.9)
    box(-41, -14.2, -13.4, 10.7, 9.9, 10.7)

    # The old wings round the court.
    a0, a1, o0, o1 = -14.2, 11.1, -12.9, 9.9
    c0, c1, d0, d1 = -9.7, 6.8, -7.2, 3
    r0, r1, q0, q1 = (a0 + c0) / 2, (a1 + c1) / 2, (o0 + d0) / 2, (o1 + d1) / 2
    for w in ((a0, a1, o0, d0), (a0, a1, d1, o1), (a0, c0, d0, d1), (c1, a1, d0, d1)):
        box(*w, 0, 7.6)
    for pts, a, o in [
            ([(a0, o0), (a1, o0), (r1, q0), (r0, q0)], 0, -1), ([(c0, d0), (c1, d0), (r1, q0), (r0, q0)], 0, 1),
            ([(a0, o1), (a1, o1), (r1, q1), (r0, q1)], 0, 1), ([(c0, d1), (c1, d1), (r1, q1), (r0, q1)], 0, -1),
            ([(a0, o0), (a0, o1), (r0, q1), (r0, q0)], -1, 0), ([(c0, d0), (c0, d1), (r0, q1), (r0, q0)], 1, 0),
            ([(a1, o0), (a1, o1), (r1, q1), (r1, q0)], 1, 0), ([(c1, d0), (c1, d1), (r1, q1), (r1, q0)], -1, 0)]:
        plane(pts, 7.6, 10.5, 2.9, a, o)

    # The church: nave with clipped gables, choir with a five-sided end.
    add([(11.1, -6.1), (31.2, -5.5), (30.8, 8.3), (10.7, 7.6)], 0, 23.6, 8.6, 'half-hipped')
    end = [(44.9, -3.3), (47.7, .3), (47.8, 4.4), (44.5, 7.8)]
    add([(31.2, -3.8)] + end + [(30.8, 7.2)], 0, 15)
    x, z = (31, 1.8), (42.8, 2.2)
    plane([(31.2, -3.8), end[0], z, x], 15, 21.9, 6.9, 0, -1)
    plane([(30.8, 7.2), end[3], z, x], 15, 21.9, 6.9, 0, 1)
    plane([end[0], end[1], z], 15, 21.9, 6.9, 3.6, -2.8)
    plane([end[1], end[2], z], 15, 21.9, 6.9, 1, 0)
    plane([end[2], end[3], z], 15, 21.9, 6.9, 3.4, 3.3)

    o = [s.ring([(-36, -9.6), (-33, -12.8), (11.6, -12.9), (11.2, -6.1), (31.3, -5.5), (31.2, -3.8)] + end +
                [(30.8, 7.2), (30.8, 8.3), (10.7, 7.6), (10.7, 9.9), (-33.6, 9.6), (-33.6, 2.7), (-36, 2.7)]),
         s.box(c0, c1, d0, d1)]
    # Its mark: the canopy over the glass storey, the white wall, the glazed entrance.
    mark = ['###########',
            '###########',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '.#########.',
            '.#########.',
            '.#########.',
            '.#.#.#.###.',
            '.#.#.#.#.#.']
    # From the garden, looking east at the entrance with the church behind.
    return {'o': o, 'p': p, 'v': 72, 'g': mark}
