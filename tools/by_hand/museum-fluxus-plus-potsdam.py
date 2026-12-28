"""museum FLUXUS+, Schiffbauergasse 4f, Potsdam: a former hussars' stable on the Schirrhof (2008 museum). The museum's white
range with its raised roof closes the yard on the east.

Measured: plan from Brandenburg's open aerial and LoD2 model (they agree within 1 m), heights from the state's surface model above the yard's
paving: museum range eaves 7.3, ridge 9.6, its first bay beside the north range 8.5.
Worked out from photographs: the line at 4.9 m where the white cladding begins.
Estimated: the length of the cafe's glazed front on the garden side, which stands under trees (measured there about 2.5 m high).
Left out: the yellow-brick north range, because no source says who uses it; doors and windows, skylights, the artworks on the walls. The hall at the west end (no. 5) and the ranges to the south (4e, 4g) adjoin
but are other houses.

The record's pin stands on another house, about 130 m north of the museum range. `along` runs across the yard to the garden (bearing 122.5), `out` runs south-west.
"""


import math


def draw(h):
    B = 122.5
    s = h.site(B, 52.4026, 13.07336)
    r, b, part = s.ring, s.box, h.part

    def face(*pts):
        """One roof plane from its corners (along, out, height)."""
        nx = ny = nz = 0
        for (x, y, z), (X, Y, Z) in zip(pts, pts[1:] + pts[:1]):
            nx, ny, nz = nx + (y - Y) * (z + Z), ny + (z - Z) * (x + X), nz + (x - X) * (y + Y)
        if nz < 0:
            nx, ny = -nx, -ny
        lo, hi = min(p[2] for p in pts), max(p[2] for p in pts)
        q = part(r([p[:2] for p in pts]), lo, hi, round(hi - lo, 2), 'skillion')
        q[5] = round(B + math.degrees(math.atan2(ny, nx))) % 360
        return q

    # the first bay of the east range, still brick, with the lower roof
    p = [part(b(9.3, 20.7, 9.3, 16.5), 0, 7.3),
          face((9.3, 9.3, 7.3), (9.3, 16.5, 7.3), (15.2, 16.5, 8.5), (15.2, 9.3, 8.5)),
          face((20.7, 9.3, 7.3), (20.7, 16.5, 7.3), (15.2, 16.5, 8.5), (15.2, 9.3, 8.5))]
    # the museum's range: rendered ground floor, cladding above, and a roof that steps up on the yard side
    p += [part(b(9.3, 20.7, 16.5, 58.8), 0, 4.9), part(b(9.15, 20.85, 16.5, 58.8), 4.9, 7.3),
          face((9.15, 16.5, 7.3), (9.15, 58.8, 7.3), (12.5, 58.8, 8.1), (12.5, 16.5, 8.1)),
          part(b(12.5, 15.3, 16.5, 58.8), 7.3, 8.6),
          face((12.5, 16.5, 8.6), (12.5, 58.8, 8.6), (15.3, 58.8, 9.6), (15.3, 16.5, 9.6)),
          face((20.85, 16.5, 7.3), (20.85, 58.8, 7.3), (15.3, 58.8, 9.6), (15.3, 16.5, 9.6))]
    # the cafe's winter garden
    p.append(part(b(20.7, 23.2, 24.0, 38.0), 0, 2.5))
    o = [(9.3, 9.3), (20.7, 9.3), (20.7, 24.0), (23.2, 24.0), (23.2, 38.0), (20.7, 38.0), (20.7, 58.8), (9.3, 58.8)]
    mark = ['.##########',
            '###########',
            '#.#######.#',
            '###########',
            '#.##...##.#',
            '####...####']
    # From the yard: the museum's front.
    return {'o': [r(o)], 'p': p, 'v': 95, 'g': mark}
