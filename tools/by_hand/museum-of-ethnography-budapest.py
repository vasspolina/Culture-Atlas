"""Museum of Ethnography (Néprajzi Múzeum), Dózsa György út 35, Budapest (NAPUR Architect, Marcel Ferencz, 2022).

Two long wings that rise out of the ground in opposite directions, like the ends of a shallow bowl, with a planted roof one
can walk up; between them a paved square, at ground level, which is the roof of the underground galleries.

Sources: OpenStreetMap relations 23142969 to 23142972: the outline of both wings, the courts sunk in the roofs, and the
height at the outer ends (22 m); an Esri World Imagery view from above, which agrees; five photographs published by
ArchDaily (both end walls, and along the roof both ways). Each wing is 107 x 56 m. The curve is an arc of a circle through
those figures. Estimated: the floor of the south-east wing's upper court. The rusted-steel memorial of 1956 on the square is
a separate monument and is left out.
`along` runs down Dózsa György út to the south-east (bearing 142.5); `out` runs towards the road.
"""
import math


def draw(h):
    s = h.site(142.5, 47.51185, 19.0813)
    O0, O1, H, L = -11.7, 44.6, 22.0, 107.2
    LOW = 0.7                                       # the kerb where the roof meets the square
    R = (L * L + (H - LOW) ** 2) / (2 * (H - LOW))
    p = []

    def wing(foot, sign, cuts, courts):
        def z(x):
            return round(LOW + R - math.sqrt(R * R - x * x), 2)
        for x0, x1 in zip(cuts, cuts[1:]):
            spans = [(O0, O1)]
            for c0, c1, o0, o1, floor in courts:
                if c0 <= x0 and x1 <= c1:
                    spans = [t for a, b in spans for t in ((a, o0), (o1, b)) if t[1] - t[0] > 0.5] if spans == [(O0, O1)] else \
                        [t for a, b in spans for t in (((a, o0), (o1, b)) if a < o0 and o1 < b else ((a, b),))]
                    p.append(h.part(s.box(foot + sign * x0, foot + sign * x1, o0, o1), 0, floor))
            for a, b in spans:
                p.append([[s.box(foot + sign * x0, foot + sign * x1, a, b)], 0, z(x1), round(z(x1) - z(x0), 2), 'skillion',
                          142.5 if sign < 0 else 322.5, 0])

    # The north-west wing, towards Heroes' Square: it falls to the square at along = -9.5.
    wing(-9.5, -1, [0, 20, 38.2, 52.9, 59.8, 77.8, 92, L],
         [(38.2, 52.9, 0.6, 11.3, 4.5), (59.8, 77.8, 12.2, 23.3, 9.0)])
    # The south-east wing, from along = 73.
    wing(73.0, 1, [0, 15, 29.8, 43, 53.8, 73.8, 79.6, 93, L],
         [(29.8, 53.8, 22.7, 33.2, 0.3), (43, 53.8, 0.5, 9.1, 0.3), (73.8, 79.6, 22.3, 33.0, 7.0)])
    o = s.box(-116.7, 180.2, O0, O1)
    mark = ['#.........#',
            '#.........#',
            '##.......##',
            '##.......##',
            '###.....###',
            '####...####',
            '###########']
    # Seen from the road, a little from the west, so that both wings rise at the ends.
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
