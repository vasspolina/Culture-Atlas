"""Kunsthalle Würth, Lange Straße 35, Schwäbisch Hall (Henning Larsen, competition 1997, opened 2001; the brewery's
Sudhaus of 1903 joined to it in 2004; extension by Henning Larsen, Munich, opened October 2026).

Two almost windowless cubes clad in Crailsheim shell limestone stand on either side of an entrance square; a glass front
on the river side runs in one plane over both and, below the square, between them. The Sudhaus with its two low annexes
and the extension's two houses stand on the uphill side; Henning Larsen's axonometric shows all of them on the museum's
one circuit (the annexes as exhibition rooms, the two houses as the new part).

Measured: the heights of the cubes, the glass front, the square, the Sudhaus and its annexes, from the state's lidar
(LGL Baden-Württemberg, 1 m), above the terrace at the foot of the glass front: the square 8.0 m, the cubes 16.5 m, the
glass front 16.2 m, the annexes 13.3 m, the Sudhaus 23.5 m with its stair tower to 28.5 m. Plans: OpenStreetMap's outlines
for the cubes, the Sudhaus and the annexes; the glass front's depth from the lidar; the two new houses from
OpenStreetMap's outlines (tagged as under construction), which the state aerial view, with the roofs finished, confirms.
The new roofs follow that aerial view and Würth's renderings: six gables in the north house and four in the south house,
each turned against its neighbour. Their heights are estimated from the rendering of the square against the measured
cube: eaves about 6.5 m and ridges about 11.5 m above the square. The open steel frame across the square's river edge is
drawn as three posts and a rail, from photographs. The brewery's free-standing chimney is left out.

Frames: `f` and `n` run parallel to the old museum's grid (bearing 65), `out` to its south-south-east; `s` runs along the
south new house's north side (bearing 86.5).
"""


def draw(h):
    part = h.part
    P = 8.0                        # the entrance square over the terrace by the river front
    f = h.site(65.0, 49.1109, 9.7332)
    sudhaus = [[9.7329165, 49.1107593], [9.7331795, 49.1108361], [9.7332417, 49.1107448], [9.7330721, 49.1106953],
               [9.7329786, 49.110668], [9.7329165, 49.1107593]]
    annex_w = [[9.7329114, 49.1106484], [9.7329786, 49.110668], [9.7330721, 49.1106953], [9.7331254, 49.1106172],
               [9.7329646, 49.1105703], [9.7329114, 49.1106484]]
    annex_e = [[9.7330721, 49.1106953], [9.7332417, 49.1107448], [9.7332949, 49.1106667], [9.7331254, 49.1106172],
               [9.7330721, 49.1106953]]
    p = []
    # The two limestone cubes, the lower galleries in the slope included, and the galleries under the square.
    north = f.box(6.6, 22.9, -27.0, -5.9)
    south = f.ring([(6.6, 11.6), (22.9, 9.0), (22.6, 26.0), (6.6, 26.0)])
    square = f.ring([(6.6, -5.9), (26.2, -5.9), (26.2, 8.5), (22.9, 9.0), (6.6, 11.6)])
    p.append(part(north, 0, 16.5))
    p.append(part(south, 0, 16.5))
    p.append(part(square, 0, P))
    # The glass front before each cube, and the open frame across the square's edge in the same plane.
    glass_n, glass_s = f.box(22.9, 26.2, -27.0, -5.9), f.ring([(22.9, 9.0), (26.2, 8.5), (26.2, 26.0), (22.6, 26.0)])
    p.append(part(glass_n, 0, 16.2))
    p.append(part(glass_s, 0, 16.2))
    for o in (-2.3, 1.3, 4.9):
        p.append(part(f.box(25.8, 26.2, o - 0.2, o + 0.2), P, 16.2))
    p.append(part(f.box(25.9, 26.1, -5.9, 8.5), 15.4, 15.8))
    # The low terrace at the south cube's corner.
    terrace = f.box(6.6, 10.6, 26.0, 31.0)
    p.append(part(terrace, 0, 5.6))
    # The Sudhaus of 1903, its stair tower at the front, and the two low annexes.
    p.append(part(sudhaus, 0, 23.5))
    p.append(part(f.box(-17.8, -12.0, 6.0, 12.0), 23.5, 28.5))
    p.append(part(annex_w, 0, 13.3))
    p.append(part(annex_e, 0, 13.3))

    def gable(frame, a0, a1, o0, o1, eave, ridge, bearing):
        """A bay under a gable whose slopes fall to `bearing` and to the other side."""
        q = part(frame.box(a0, a1, o0, o1), 0, ridge, round(ridge - eave, 2), 'gabled')
        q[5] = bearing
        return q

    # The north new house: two rows of three bays. ew: the ridge runs along the house; otherwise it ends on the square.
    n = h.site(65.0, 49.1108551, 9.7328333)
    for a0, a1, o0, o1, ew in ((0, 9.3, -9.5, 0, True), (9.3, 18.9, -9.5, 0, False), (18.9, 28.5, -9.5, 0, False),
                               (0, 9.3, -19, -9.5, False), (9.3, 18.9, -19, -9.5, False), (18.9, 28.5, -19, -9.5, True)):
        p.append(gable(n, a0, a1, o0, o1, P + 6.5, P + 11.5, 155.0 if ew else 65.0))
    # The south new house, a little higher up the slope: four bays, each turned against the next.
    s = h.site(86.5, 49.110544, 9.7326032)
    for a0, a1, o0, o1, ew in ((0, 9.8, -14.7, -7.35, True), (9.8, 19.6, -14.7, -7.35, False),
                               (0, 9.8, -7.35, 0, False), (9.8, 19.6, -7.35, 0, True)):
        p.append(gable(s, a0, a1, o0, o1, P + 7.2, P + 12.2, 176.5 if ew else 86.5))
    outline = [north, south, square, glass_n, glass_s, terrace, sudhaus, annex_w, annex_e, n.box(0, 28.5, -19.0, 0),
               s.box(0, 19.6, -14.7, 0)]
    # Its mark: the two cubes from the river with the open frame between them.
    mark = ['####...####',
            '####...####',
            '#####.#####',
            '####.#.####',
            '####.#.####',
            '###########',
            '###########']
    # From across the Kocher, as in the photographs: the camera looks west-south-west at the glass front and the cubes.
    return {'o': outline, 'p': p, 'v': 245, 'g': mark}
