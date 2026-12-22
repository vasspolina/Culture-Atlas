"""Tjibaou Cultural Centre (ADCK), Tina peninsula, Nouméa (Renzo Piano Building Workshop, 1991-1998).

Ten "cases", curved shells of vertical iroko ribs, stand in a row along the south-east side of a low spine of galleries
and offices, their tall backs to the trade wind off the sea. Published (Fondazione Renzo Piano): four small cases 8 m
across and 20 m high (one RPF sheet says 18 m), three medium 11 m across and 22 m high, three large 13.5 m across and
28 m high. Where each case stands, and the spine and the square hall north-west of it, are OpenStreetMap's mapping
(ways 62112116, 62111927 and the ten case circles, read in December 2026); the three large circles are the ones mapped
wider (Case 2, the Mwa Vee library, Case 9). Which of the other seven are medium is estimated, as are the spine at 5 m,
the hall at 9 m, and the split of each case into an enclosed drum and open ribs above it. Points are metres east and
north of the pin. In the frame, `along` runs down the spine from north-east (Case 1) to south-west (Case 10); `out`
runs north-west, away from the sea, so the open ribs face out < 0.
"""

# The spine and the hall, as OpenStreetMap outlines them (metres east, north of the pin).
SPINE = [(-97.5, -87.2), (-94.7, -92.9), (-102.0, -99.5), (-100.8, -102.5), (-104.8, -106.1), (-102.3, -110.0),
         (-91.3, -101.3), (-89.1, -99.8), (-77.6, -90.7), (-71.9, -86.3), (-65.6, -81.3), (-61.1, -77.4), (-57.8, -74.7),
         (-39.9, -59.1), (-38.4, -57.7), (-35.4, -55.0), (-26.4, -46.8), (-20.7, -41.8), (-14.4, -36.1), (-9.6, -31.5),
         (-7.4, -29.5), (-3.3, -25.5), (10.0, -12.8), (15.7, -7.2), (17.4, -5.4), (28.2, 5.8), (31.2, 9.1), (32.9, 10.9),
         (40.8, 19.7), (46.8, 26.9), (48.4, 28.8), (59.8, 42.2), (61.4, 44.0), (66.2, 50.0), (62.2, 53.0), (59.1, 48.8),
         (55.9, 51.5), (52.5, 47.0), (47.0, 51.4), (43.4, 47.6), (38.2, 51.8), (34.1, 47.8), (31.7, 50.0), (13.6, 30.1),
         (10.1, 26.3), (18.2, 18.4), (-7.4, -7.5), (-2.7, -12.8), (-7.3, -17.6), (-14.9, -10.1), (-18.9, -13.5),
         (-21.3, -11.1), (-32.9, -22.6), (-31.0, -25.3), (-56.6, -48.7), (-49.8, -56.6), (-58.6, -64.8), (-63.9, -59.9),
         (-67.5, -62.8), (-70.1, -60.2), (-74.0, -63.2), (-76.2, -60.2), (-83.3, -66.0), (-81.0, -68.6), (-96.1, -81.3),
         (-94.6, -83.9)]
HALL = [(-6.3, 44.5), (-31.9, 18.5), (-7.4, -7.5), (18.2, 18.4), (10.1, 26.3)]
# The cases from north-east to south-west: middle (east, north) and size, S small, M medium, L large.
CASES = [(65.3, 40.0, 'S'), (54.9, 23.5, 'L'), (35.7, 6.1, 'M'), (20.3, -10.1, 'S'), (-5.0, -34.4, 'M'),
         (-18.0, -49.8, 'L'), (-33.7, -60.9, 'S'), (-55.4, -79.9, 'S'), (-68.8, -93.6, 'L'), (-85.3, -103.8, 'M')]
SIZE = {'S': (8.0, 20.0), 'M': (11.0, 22.0), 'L': (13.5, 28.0)}


def draw(h):
    s = h.site(226)
    part = h.part

    def ring(pts):
        r = [[round(s.lon + e / s.k, 6), round(s.lat + n / 111320, 6)] for e, n in pts]
        return r + [r[0]]

    p = [part(ring(SPINE), 0, 5.0), part(ring(HALL), 0, 9.0)]
    o = [ring(SPINE), ring(HALL)]
    for e, n, size in CASES:
        a, o_ = s.of([s.lon + e / s.k, s.lat + n / 111320])
        d, top = SIZE[size]
        r = d / 2 + 0.8                      # to the outer face of the ribs
        drum = round(top * 0.5, 1)
        # The enclosed lower part: a drum of slatted walls under its own roof.
        o.append(s.circle(a, o_, r, 24))
        p.append(part(s.circle(a, o_, r, 24), 0, drum))
        # The ribs above it: a horseshoe open to the spine, narrowing and curling in towards the top.
        z, bands = drum, 4
        for i in range(bands):
            f = i / bands
            ro = r * (1 - 0.35 * f)
            span = 230 - 90 * f
            z1 = round(drum + (top - drum) * (i + 1) / bands, 1)
            p.append(part(s.arc(a, o_, ro - 1.0, ro, 270 - span / 2, 270 + span / 2, 16), z, z1))
            z = z1
    # Its mark: the row of shells seen from the sea, large and small, over the spine.
    mark = ['....#......',
            '...##...#..',
            '..###..##..',
            '..##..###.#',
            '#.##.####.#',
            '#.##.###.##',
            '###########',
            '###########']
    # Seen from the sea side, as in the photographs: the camera looks north-west across the row of cases.
    return {'o': o, 'p': p, 'v': 316, 'g': mark}
