"""Museo Civico, Bassano del Grappa: the former convent beside the church of San Francesco. A grass cloister with arcades on four sides; on the south
and east an upper storey set back behind the tiled roof of the lower ones; a tall round tower where those two ranges meet; a long wing running south
from it; and a low entrance pavilion with a small pediment beside the church front.

Plan measured: OpenStreetMap's outlines (from the land register), moved 3 m to agree with the Veneto region's map sheet and its aerial of 2021;
the pavilion from the region's outlines. No surveyed height exists here. Heights scaled: the cameras of three photographs (two in the cloister, one from
the air) were found from the plan, and agree within about a metre: arcaded storeys 7.5 to the eaves, upper storey 12.3 to 13.9 (13.2 drawn), tower wall
21.8 to 23.3 (22.5 drawn), its tip 25. The pavilion, 5.4 at the eaves, is scaled from its doorway.
Estimated: the long south wing (taken level with the upper storey) and the small block beside it, known only from above.
Left out: the church, its chapels and bell tower, which are not the museum; the ranges round the second yard toward the street on the east, which no
photograph found shows; the new building to the south.

`along` runs from the entrance toward the street behind (70 degrees), `out` away from the piazza, to the south.
"""
import math


def draw(h):
    B = 70
    s = h.site(B, 45.76637, 11.7357)
    r, b = s.ring, s.box
    p = []

    def lean(quad, eave, top, base=0):
        """A single slope: the first side is the eaves, the third the ridge."""
        (a0, o0), (a1, o1), (a2, o2), (a3, o3) = quad
        na, no = o1 - o0, a0 - a1
        if na * (a0 - a3) + no * (o0 - o3) < 0:
            na, no = -na, -no
        q = h.part(r(quad), base, top, round(top - eave, 1), 'skillion')
        q[5] = (B + math.degrees(math.atan2(no, na))) % 360
        p.append(q)

    A, E, R = 7.5, 13.2, 15.6
    # arcaded storeys on the south, east and west of the cloister, solid behind the arches
    lean([(-23.1, -5.9), (-2, -4.4), (1.7, -.8), (-27.8, -2.6)], A, 9.4, 3.9)
    lean([(-2, -4.4), (-.6, -24.6), (3, -24.6), (1.7, -.8)], A, 9.4, 3.9)
    lean([(-22.1, -26), (-23.1, -5.9), (-27.8, -2.9), (-26.9, -26.4)], A, 9.4, 3.9)
    lean([(-22.1, -25.9), (-.6, -24.5), (-.5, -27.8), (-21.8, -29.4)], 3.4, 4.6, 3)
    p.append(h.part(r([(-27.8, -2.6), (1.7, -.8), (1.9, -3), (-26, -4.8)]), 0, 3.9))
    p.append(h.part(r([(.4, -3), (1.9, -3), (3, -24.6), (1.8, -24.6)]), 0, 3.9))
    p.append(h.part(r([(-27.8, -2.9), (-26.9, -26.4), (-25.6, -26.4), (-26.4, -4)]), 0, 3.9))
    # the piers of the arcades
    for (a0, o0), (a1, o1), n in (((-23, -6.1), (-2.2, -4.7), 6), ((-2.2, -4.7), (-.8, -24.3), 6), ((-22.2, -25.6), (-23, -6.1), 6)):
        for i in range(n):
            a, o = a0 + (a1 - a0) * i / n, o0 + (o1 - o0) * i / n
            p.append(h.part(b(a - .25, a + .25, o - .25, o + .25), 0, 3.9))
    for i in range(1, 6):
        a, o = -22.2 + 21.4 * i / 6, -25.7 + 1.3 * i / 6
        p.append(h.part(b(a - .2, a + .2, o - .2, o + .2), 0, 3))
    # set-back upper storey: south range, east range
    lean([(-27.8, -2.6), (5.6, -.6), (5.6, 4.1), (-27.8, 2.2)], E, R)
    lean([(-27.7, 7), (5.6, 8.8), (5.6, 4.1), (-27.8, 2.2)], E, R)
    lean([(1.7, -.8), (3, -24.6), (7.7, -24.2), (6.4, 2)], E, R)
    lean([(11.3, 2), (12.4, -23.6), (7.7, -24.2), (6.4, 2)], E, R)
    # south wing and the block beside it
    lean([(.6, 8.7), (-1.8, 33.5), (3.4, 34), (5.6, 4.1)], E, R)
    lean([(10.2, 6), (8.6, 34.4), (3.4, 34), (5.6, 4.1)], E, R)
    sw = [(-8.4, 8.2), (.6, 8.7), (-.7, 17.3), (-8.7, 16.6)]
    p.append(h.part(r(sw), 0, 10.4, 1.6, 'hipped'))
    # round tower
    p.append(h.part(s.circle(5.6, 4.3, 5.3, 32), 0, 22))
    p.append(h.part(s.circle(5.6, 4.3, 5.7, 32), 22, 25, 2.5, 'cone'))
    # entrance pavilion
    pav = [(-40.4, -27.7), (-27, -26.6), (-27.5, -20.6), (-41.2, -21.4)]
    p.append(h.part(r(pav), 0, 6.7, 1.3, 'gabled'))
    lean([(-35.9, -27.6), (-35.8, -24.4), (-33.8, -24.3), (-33.9, -27.5)], 5.4, 6.4)
    lean([(-31.9, -27.3), (-31.8, -24.1), (-33.8, -24.3), (-33.9, -27.5)], 5.4, 6.4)
    return {'o': [r([(-27.8, -2.9), (-26.9, -26.4), (-22.1, -26), (-21.8, -29.4), (-.5, -27.8), (-.6, -24.6), (12.4, -23.6), (11.3, 2), (10.2, 6), (8.6, 34.4), (-1.8, 33.5), (-.7, 17.3), (-8.7, 16.6), (-8.4, 8.2), (-27.7, 7)]), r(pav)],
            'p': p, 'v': 128,
            'g': ['##.........',
                  '##.........',
                  '...########',
                  '...#.....##',
                  '...#.....##',
                  '...#.....##',
                  '...########',
                  '...########',
                  '......#####',
                  '........##.',
                  '........##.']}
