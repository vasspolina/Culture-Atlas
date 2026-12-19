"""Harvard Art Museums, 32 Quincy Street, Cambridge (Fogg Museum: Coolidge, Shepley, Bulfinch and Abbott, 1925-27;
renovation and Prescott Street wing: Renzo Piano Building Workshop with Payette, 2008-14).

From Renzo Piano Building Workshop's project sheet (fondazionerenzopiano.org): the aerial views from the south-east and
the north-east (Lesvants, Vanderwarker), photographs of the Quincy and Prescott Street fronts (Lehoux), the level 1 plan,
the west-east section and the four elevations of April 2014. The sheet publishes the maximum height, 35.29 m, and six
floors over two basements. OpenStreetMap's outline (way 29821531, "Harvard Art Museums") matches the plan and is kept.
Measured from the elevations at the scale of that outline, so estimates: the brick front range on Quincy Street 14.3 m to
its parapet; its two end pavilions to 17.5 m under low hipped roofs; the brick block round the Calderwood Courtyard
22 m; the cedar-clad Prescott Street wing 18.5 m, its box set on a recessed glazed storey; the glass roof a truncated
pyramid from about 20 m to its flat top at 33.8 m, its gentle slope to the west and steep slope to the east, with the
lantern and vents to 35.3 m. `along` runs up Quincy Street, north-north-east towards Broadway; `out` runs east, from
the Quincy front (out = -28.5) to the Prescott Street front (out = 28.2).
"""


def draw(h):
    s = h.site(10.5, 42.3741, -71.11411)
    part = h.part
    p = []
    # The Fogg on Quincy Street: the front range between its two end pavilions, which have low hipped roofs.
    p.append(part(s.box(-15.5, 23.0, -28.5, -12.6), 0, 14.3))
    p.append(part(s.box(-32.0, -15.5, -30.6, -12.6), 0, 17.5, 3.0, 'hipped'))
    p.append(part(s.box(23.0, 39.5, -30.5, -12.3), 0, 17.5, 3.0, 'hipped'))
    # The brick block round the courtyard, behind the front range.
    p.append(part(s.box(-17.0, 25.0, -12.6, 9.0), 0, 22.0))
    # The Prescott Street wing: a glazed ground storey set back under the cedar-clad box, and the bay at its north end.
    p.append(part(s.box(-21.0, 25.0, 9.0, 25.0), 0, 5.5))
    p.append(part(s.box(-23.2, 26.7, 9.0, 28.0), 5.5, 18.5))
    p.append(part(s.box(26.7, 33.6, 9.3, 21.0), 0, 15.0))
    # The glass roof: a truncated pyramid in bands, from the courtyard block and the wing's roof up to its flat top.
    a0, a1, o0, o1 = -17.0, 25.0, -12.6, 21.0      # its foot
    b0, b1, q0, q1 = -4.0, 11.0, 2.0, 10.0          # its top
    z0, z1, n = 20.0, 33.8, 7
    for i in range(n):
        f = (i + 0.5) / n
        lo, hi = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n
        p.append(part(s.box(a0 + (b0 - a0) * f, a1 + (b1 - a1) * f, o0 + (q0 - o0) * f, o1 + (q1 - o1) * f),
                      round(lo, 2), round(hi, 2)))
    # The lantern over the courtyard and the vents along the top.
    p.append(part(s.box(-1.0, 8.0, 3.5, 8.5), z1, 35.3))
    o = [s.at(a, b) for a, b in [(4.5, -28.5), (23.0, -28.5), (23.0, -30.4), (39.4, -30.5), (39.5, -12.3), (25.0, -12.0),
                                  (24.8, 9.1), (33.6, 9.3), (33.6, 12.5), (31.1, 12.5), (31.1, 21.3), (27.0, 21.1),
                                  (26.7, 26.1), (26.7, 28.2), (-23.2, 27.8), (-23.2, 25.6), (-23.0, 9.0), (-17.2, 8.8),
                                  (-16.9, -12.6), (-32.0, -12.6), (-31.5, -30.6), (-23.0, -30.4), (-15.6, -30.4),
                                  (-15.4, -28.5)]]
    # Its mark: the Quincy Street front, the glass pyramid rising behind the brick range and its two pavilions.
    mark = ['...#####...',
            '..#.#.#.#..',
            '.#..#.#..#.',
            '.#########.',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from Quincy Street: the camera looks east-south-east at the brick front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 100, 'g': mark}
