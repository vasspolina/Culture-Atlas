"""Leigh Yawkey Woodson Art Museum, 700 North 12th Street, Wausau, Wisconsin.

A brick house with a long steep tiled roof and cross gables stands on the east. The entrance is a separate steep brick gable at the
end of the garden, joined to the house by low links and a round bay; flat-roofed galleries and a square glass and brick stair tower
lie to the west, with a roof terrace shaded by a flat canopy.

Measured, from the open laser survey of 2021 (USGS 3DEP, WI_StWide_8_Marathon_2021), above the walk at the entrance (414.6 m
above sea): house ridge 9.5 m, eaves about 4.5, cross gables 9.3 and 7.9, south wing 8.2, north wing 7.3, entrance gable 10.3, tower 9.6,
galleries 5.0 and 4.85, links 3.6, terrace canopy about 8.2 (thin and seen patchily). The ground falls west, so the tower really
stands some 2 m taller on its garden side and the west gallery 4 m. The plan is the survey's, moved .7 m north to sit on
OpenStreetMap way 503629769, which it matches to about a metre.
Seen in photographs: the garden side from the south only; the back and the north wing are from the survey and the aerial.
Estimated: the canopy's posts, and the east end of the south wing (trees hide it; taken from the map).
Left out: chimneys, garden walls and sculpture, windows, roof machinery.

`along` runs east (bearing 88.5), `out` south towards the garden. The record's pin of December 2026 (44.962, -89.613) lies in
the lawn about 90 m south-east, so the drawing is placed from its own zero.
"""
import math

B = 88.5


def draw(h):
    s = h.site(B, 44.962006, -89.613)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def tilt(pts, low, high, da, do, base=0):
        """A roof plane falling from high to low towards (da, do)."""
        q = h.part(s.ring(pts), base, high, round(high - low, 2), 'skillion')
        q[5] = round((B + math.degrees(math.atan2(do, da))) % 360)
        p.append(q)

    def gable_a(a0, a1, o0, o1, eave, ridge):
        m = (o0 + o1) / 2
        tilt([(a0, o0), (a1, o0), (a1, m), (a0, m)], eave, ridge, 0, -1)
        tilt([(a0, m), (a1, m), (a1, o1), (a0, o1)], eave, ridge, 0, 1)

    def gable_o(a0, a1, o0, o1, eave, ridge):
        m = (a0 + a1) / 2
        tilt([(a0, o0), (m, o0), (m, o1), (a0, o1)], eave, ridge, -1, 0)
        tilt([(m, o0), (a1, o0), (a1, o1), (m, o1)], eave, ridge, 1, 0)

    # the house: long roof, three cross gables, south wing
    gable_o(-22.1, -12, -88, -66.5, 4.5, 9.5)
    gable_a(-23.4, -11.5, -88.8, -80.5, 5, 9.3)
    gable_a(-22.4, -11.8, -80.5, -75.5, 5.2, 7.9)
    gable_a(-22.4, -11.8, -73.4, -68.4, 5.2, 7.9)
    gable_a(-18.8, -7.5, -68, -60.2, 4.2, 8.2)
    box(-23.2, -18.8, -66.4, -60.6, 3.2)
    # north wing: a gable turning east at its end
    r, n = -14.9, -107.6
    tilt([(-19.3, -111.7), (r, n), (r, -88), (-19.3, -88)], 2.6, 7.3, -1, 0)
    tilt([(r, n), (-11.3, n), (-11.3, -88), (r, -88)], 3, 7.3, 1, 0)
    tilt([(-19.3, -111.7), (-11.3, -111.7), (-11.3, n), (r, n)], 2.6, 7.3, 0, -1)
    tilt([(r, n), (-11.3, n), (-11.3, n + 3.6)], 3.2, 7.3, 0, 1)
    box(-24.3, -19.3, -111.4, -98, 2.6)
    # links and the round bay
    box(-26.3, -23.2, -106.7, -80, 3.6)
    box(-23.4, -22, -91, -80, 3.6)
    box(-39.7, -26.3, -93.5, -87.8, 3.6)
    box(-29.8, -26.3, -106.7, -93.5, 3.6)
    p.append(h.part(s.circle(-23.2, -76.7, 3.2, 24), 0, 3.6))
    # entrance gable
    gable_o(-35.4, -26.2, -88.2, -80.3, 5.2, 10.3)
    # galleries
    arc = [(-46.1 + 4.1 * math.cos(math.radians(t)), -110 + 4.1 * math.sin(math.radians(t))) for t in range(0, -181, -20)]
    p.append(h.part(s.ring([(-50.2, -93.5), (-29.8, -93.5), (-29.8, -106.5), (-33.5, -106.5), (-33.5, -107.8), (-42, -107.8)] + arc), 0, 4.85))
    box(-56.3, -39, -93.5, -71.2, 5)
    box(-39, -35.4, -87.8, -81.3, 5)
    box(-56.3, -52.4, -100.2, -91.9, 8.2)
    box(-45.9, -38.6, -76.8, -68.2, 9.6)
    # canopy over the roof terrace
    box(-52.4, -41.4, -93, -86.8, 8.2, 7.9)
    for a in (-51.6, -47, -42.2):
        for q in (-92.6, -87.5):
            box(a, a + .3, q, q + .3, 7.9, 4.85)
    o = [(-56.3, -100.2), (-50.2, -100.2)] + arc[::-1] + [(-42, -107.8), (-33.5, -107.8), (-33.5, -106.5), (-24.3, -106.7), (-24.3, -111.4),
         (-19.3, -111.7), (-11.3, -111.7), (-11.5, -80.5), (-12, -68), (-7.5, -68), (-7.5, -60.2), (-23.2, -60.6), (-23.2, -66.4), (-22.1, -66.5),
         (-22.2, -73.6), (-24.4, -73.7), (-26.1, -75.5), (-26.2, -77.8), (-24.8, -79.5), (-26.2, -80.3), (-35.4, -80.3), (-35.4, -81.3), (-38.6, -81.3),
         (-38.6, -68.2), (-45.9, -68.2), (-45.9, -71.2), (-56.3, -71.2)]
    return {'o': [s.ring(o), s.box(-23.2, -19.3, -98, -91)], 'p': p, 'v': 12, 'g': [
        '.....#.....',
        '....###...#',
        '###.###..##',
        '#.######.##',
        '#.#########',
        '#.###.#####',
        '#.##...####',
        '#.##...#.#.',
        '###########']}
