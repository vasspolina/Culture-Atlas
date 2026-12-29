"""Beaverbrook Art Gallery, 703 Queen Street, Fredericton, New Brunswick. The gallery Lord Beaverbrook opened in 1959 is the plain
block behind; the Harrison McCain Pavilion by KPMB Architects (opened September 2022) runs along Queen Street in front of it
as a concave line of tall concrete fins; at the river end stands the pavilion finished a few years earlier, a closed brick box
that overhangs a glass ground floor.

Sources: Natural Resources Canada's open lidar (HRDEM, Fredericton 2024, 1 m), from which all roofs and walls are
read; the Esri aerial for the parapets and the curve of the front; photographs in Architectural Record and on Flickr of the
fins and of the brick box; dates from the project listings and press.

Measured (lidar): roof heights 8.0 to 10.6 m above the ground on Queen Street, all outer walls. Estimated: the number of fins (30 on
the street here; the real ones stand closer), how far the glass stands back behind them, the height and
set-back of the glass floor under the brick box. OpenStreetMap's outline (way 34964091) is close but a few metres off at both ends.

Frame: h.site(134.7) at the point below: `along` runs south-east with Queen Street, `out` runs toward the street, in metres.
"""

LAT, LON = 45.9598, -66.6356


def front(a):
    """The outer line of the fins: furthest out at the ends, drawn in between."""
    t = (a + 22) / 36
    return 10.0 + 1.6 * t * t if a > -22 else 10.0 + 1.0 * ((a + 22) / 32) ** 2


def draw(h):
    s = h.site(134.7, LAT, LON)
    p = []

    def box(a0, a1, o0, o1, top, base=0):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def poly(pts, top, base=0):
        p.append(h.part(s.ring(pts), base, top))

    # The gallery of 1959 and the wings behind it.
    box(-33.5, 4.5, -24.6, -3.3, 9.4)
    box(-28.8, -20.2, -15.5, -6.5, 11)
    box(-1, 7.6, -13.6, -6.6, 10.6)
    box(-22.3, -3.6, -39.4, -24.6, 8)
    box(4.5, 29, -24.4, -3.3, 8.3)
    # The north-west end.
    box(-54.6, -33.5, -24.4, -3.3, 8.5)
    box(-58.8, -54.6, -24, -14.6, 6.8)
    box(-47, -35.5, -24.4, -18.4, 9.5)
    box(-43.5, -36.5, -18.4, -14.4, 10.9)

    # The pavilion on Queen Street: glass set back, a deep roof edge, and the fins.
    line = [-54.2 + 68.4 * i / 30 for i in range(31)]
    def edge(d):
        return [(min(max(a, -54.2), 14.2), front(a) - d) for a in line]
    poly([(12.6, -3.3), (-52.8, -3.3)] + [(min(max(a, -52.8), 12.6), o) for a, o in edge(2.2)], 7.6)
    poly([(14.4, -3.3), (-54.4, -3.3)] + edge(-.1), 8.8, 7.4)
    for a in line:
        box(a - .22, a + .22, front(a) - 1.1, front(a), 7.4)
    for i in range(7):
        o = -2.6 + 1.85 * i
        box(13.3, 14.4, o - .22, o + .22, 7.4)
    for i in range(3):
        o = 3.6 + 2.2 * i
        box(-54.4, -53.3, o - .22, o + .22, 7.4)

    # The brick pavilion at the river end: a closed box over a glass floor, with the lower strip that joins it on.
    box(29, 34.5, -23.6, -1.4, 9.6)
    top = [(27, -1.4), (27, 8.6), (51.7, 8.6), (51.7, -16), (46, -21.2), (40.5, -23.6), (34.5, -23.6), (34.5, -1.4)]
    poly([(29.5, -1.4), (29.5, 6), (48.6, 6), (48.6, -15), (45, -18.5), (34.5, -18.5), (34.5, -1.4)], 3.4)
    poly(top, 10.6, 3.4)
    box(35, 39, -19.4, -11.4, 12)

    o = [s.ring([(-54.6, -3.3), (-54.6, -14.6), (-58.8, -14.6), (-58.8, -24), (-54.6, -24), (-54.6, -24.4), (-22.3, -24.4), (-22.3, -39.4),
                 (-3.6, -39.4), (-3.6, -24.4), (40.5, -23.6), (46, -21.2), (51.7, -16), (51.7, 8.6), (27, 8.6), (27, -3.3), (14.4, -3.3)]
                + edge(0)[::-1])]
    # Its mark: the row of fins, and the brick box over its glass floor.
    mark = ['.......####',
            '.......####',
            '######.####',
            '#.#.#######',
            '#.#.##.####',
            '#.#.##..##.',
            '#.#.##..##.',
            '###########']
    # From the south along Queen Street: the fins to the left, the brick box to the right.
    return {'o': o, 'p': p, 'v': 22, 'g': mark}
