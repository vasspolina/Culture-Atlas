"""Patricia & Phillip Frost Art Museum, Florida International University, Miami: a tall closed wall that curves away on the south, turns
45 degrees at a glass entrance on both sides and ends in a sharp point on the north. Under the long straight wall the ground floor is glass,
set back behind round columns.

Plan and heights: measured on Miami-Dade County's open laser survey of 2021 (NOAA, dataset 10338), which agrees with the aerial and puts the
walls 1 to 3 m outside OpenStreetMap's outline (way 112768020). Metres above the pavement at the front door: top of the wall 18.7, roof 17.7,
skylights 19.1, the two pointed canopies 16.5, the glass bays 13.4, the low block to the lake 8.9, the ledge in the notch 4.4.
Estimated from photographs (hok.com, bniengineers.com, rightwayplumbing.com, lincolnroad.com, frost.fiu.edu): the underside of the upper
walls 2.7, the undersides of the canopies 14.3 and of the glass bays, how far the ground floor stands back 2.6, the columns.
Left out: sculpture, the service yard's walls, the terrace over the lake, windows, roof machinery, banners.

`along` runs north-east, `out` south-east to the entrance; 0, 0 is 25.753745, -80.37315.
"""


def draw(h):
    s = h.site(45, 25.753745, -80.37315)
    P = lambda pts, b, t: h.part(s.ring(pts), b, t)
    curve = [(15, 10), (10, 14.1), (5, 17.8), (0, 20.2), (-5, 21.6), (-10, 22.3), (-15, 22.4), (-20, 22), (-25, 20.8), (-30, 18.9),
             (-35, 16), (-40, 11.5), (-45, 6.4), (-50.8, 0.5)]
    north = [(5, 0.5), (32, -26.9), (51.5, -26.9), (45.8, -21.2), (42.2, -21.2), (42.2, -17.3)]
    wall = north + curve

    def rim(pts, w, base, top):
        """A parapet of thickness w just inside the outline."""
        n = len(pts)
        side = 1 if sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)) > 0 else -1
        inner = []
        for i in range(n):
            a, b, c = pts[i - 1], pts[i], pts[(i + 1) % n]
            nn = []
            for p, q in ((a, b), (b, c)):
                d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
                nn.append((-(q[1] - p[1]) / d * side, (q[0] - p[0]) / d * side))
            k = 1 + nn[0][0] * nn[1][0] + nn[0][1] * nn[1][1]
            inner.append((b[0] + (nn[0][0] + nn[1][0]) / k * w, b[1] + (nn[0][1] + nn[1][1]) / k * w))
        return [P([pts[i], pts[(i + 1) % n], inner[(i + 1) % n], inner[i]], base, top) for i in range(n)]

    p = [P([(5, 0.5)] + curve, 0, 2.7),                                                     # the south wing stands on the ground
         P([(5, 0.5), (8.7, 0.5), (32.6, -24.3), (46, -24.3), (36, -14.7), (11.4, 9.9), (11.4, 13), (5, 17.8)], 0, 2.7),   # the glass ground floor
         P(wall, 2.7, 17.7),
         P([(42.2, -17.3), (42.2, -21.2), (45.8, -21.2)], 2.7, 4.4),                          # the ledge across the notch
         # The canopies on both sides of the bend, and the glass bay under the front one.
         P([(5, 17.8), (15, 10), (15, 17.8)], 14.3, 16.5), P([(4.4, 0.6), (4.4, -8.4), (13.7, -8.4)], 14.3, 16.5),
         P([(5.9, 17.1), (9, 17.2), (14.6, 12.6), (14.6, 10.3)], 0, 14.3),
         # The two pointed glass bays and the low block over the lake side.
         P([(-41.3, 10.2), (-45, 6.4), (-45.2, 11.3), (-40.2, 11.3)], 4.3, 13.4), P([(20.3, -15), (20.3, -19.8), (25, -19.8)], 2.7, 13.4),
         P([(-41.3, 0.6), (-41.3, -2.7), (-13.2, -2.7), (-13.2, 0.6)], 3, 8.9)]
    p += rim(wall, 0.7, 17.7, 18.7)
    # Skylights: two square ones on the south wing, three set cornerwise on the north wing.
    p += [h.part(s.box(-11.6, -7.6, o - 2.1, o + 2.1), 17.7, 19.1) for o in (5.9, 15.9)]
    p += [P([(a - 3.3, o), (a, o - 3.3), (a + 3.3, o), (a, o + 3.3)], 17.7, 19.1) for a, o in ((19.2, -4), (27.8, -12.6), (36.8, -21.2))]
    # The columns under the straight wall, 6.3 m apart up to the point.
    p += [h.part(s.circle(50 - 4.45 * i, -26 + 4.45 * i, 0.4, 12), 0, 2.7) for i in range(8)]
    return {'o': [s.ring(wall)], 'p': p, 'v': 300,
            'g': ['..........#',
                  '........###',
                  '...########',
                  '.##########',
                  '####...####',
                  '###.###.###',
                  '###.#.#.###',
                  '###.#.#.###',
                  '###.#.#.#.#',
                  '###.#.#.#.#']}
