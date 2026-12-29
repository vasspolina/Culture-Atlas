"""Grounds for Sculpture, 80 Sculptors Way, Hamilton, New Jersey: its two exhibition halls.

The sculpture park took over the former New Jersey State Fairgrounds; its architect Brian Carey (AC/BC Associates) turned
old fair buildings into galleries (the park's memorial notice). Two of them are drawn: the Museum Building, a long hall
under one steep green metal roof whose sides bend down at the eaves, and the Domestic Arts Building 80 m south of it, a wide
low gabled hall crossed by a second gable, with a raised middle to its north front.

Sources: the 2015 laser survey of the Delaware valley (USGS 3DEP), for every height, above the lawn between them (17.2 m
above sea). OpenStreetMap ways 124954358 and 124954351 for the outlines: the survey agrees in size and lies up to 1 m off,
so the halls stand on the map. Photographs of both halls (gfsmap.org, thevendry.com, sideofculture.com) and Esri's aerial.
Measured: museum ridge 10.8, roof bends at 7.2 and 6.0, roof edge 4.0; Domestic Arts ridge 8.9, eaves 5.0, cross gable 8.1
with eaves 7.3, raised front 9.7 with shoulders at 8.3.
Estimated: how far the raised front stands out, and the steepest strip at the foot of the museum's roof.
Left out: the park, its sculpture and courts; roof vents and solar panels; the Motor Exhibits Building (studios, no public
access) and the Seward Johnson Center (welcome centre, shop and offices at the park's other end).

`along` runs with the museum's ridge, toward the south-east (bearing 155.9); `out` runs toward the south-west. The Domestic
Arts Building has a frame of its own, `along` running south (bearing 184).
"""


def draw(h):
    p = []

    def slope(s, B, a0, a1, o0, o1, z0, z1, base=0):
        """A strip of roof over a wall: height z0 along o0, z1 along o1."""
        q = h.part(s.box(a0, a1, min(o0, o1), max(o0, o1)), base, max(z0, z1), abs(z1 - z0), 'skillion')
        q[5] = (B + (90 if (z0 > z1) == (o1 > o0) else 270)) % 360
        p.append(q)

    # Museum Building
    B = 155.9
    s = h.site(B, 40.23569, -74.71761)
    A0, A1, C, W = -25.6, 21.2, .4, 7.6
    for k in (-1, 1):
        for d0, z0, d1, z1 in ((W, 4, 7, 6), (7, 6, 5.6, 7.2), (5.6, 7.2, 0, 10.8)):
            slope(s, B, A0, A1, C + k * d0, C + k * d1, z0, z1)
    o1 = s.box(A0, A1, C - W, C + W)
    # Domestic Arts Building
    D = 184
    t = h.site(D, 40.234935, -74.718045)
    N, S, E, V, M = -21.7, 23.2, -10.9, 10.3, -.3

    def gable(a0, a1, o0, o1, top, eave, turn, base=0):
        q = h.part(t.box(a0, a1, o0, o1), base, top, round(top - eave, 2), 'gabled')
        q[5] = (D + turn) % 360
        p.append(q)

    gable(N, S, E, V, 8.9, 5, 90)
    gable(-1.2, 4.7, E - .3, V + .3, 8.1, 7.3, 0)
    gable(N - .4, N + .5, -4.6, 4, 9.7, 8.3, 90)
    return {'o': [o1, t.box(N, S, E, V)], 'p': p, 'v': 200, 'g': [
        '...#####...',
        '..#######..',
        '.#########.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########']}
