"""The Dalí Museum, One Dali Boulevard, St. Petersburg, Florida (Yann Weymouth of HOK, opened 11 January 2011).

A closed box of exposed concrete (walls 18 inches thick, against hurricanes) with a free-form geodesic glass bubble,
the Enigma, breaking out of its roof and down its east face toward the garden and the bay, and a lower glass bubble,
the Igloo, round the lobby along the north face.

Sources: the museum's page on the building (the Enigma 75 ft, 22.9 m, at its tallest point; 1,062 glass triangles;
three floors, galleries on the third), Wikipedia, STRUCTURE magazine (66,400 sq ft; galleries about 30 ft up; the
Enigma over the central atrium and the smaller Igloo over the lobby atrium); Wikimedia Commons photographs
"Dalí Museum (2026).jpg" (the east face from the northeast, the Dalí Dome at the left), "St. Pete Dali Museum03.jpg"
(the east face and the northeast corner) and "St. Pete Dali Museum06.jpg" (the north face with the Igloo, from the
northwest); Esri aerial imagery and OpenStreetMap (way 89139858 and its glass parts).

Published: the Enigma's 22.9 m. Estimated: the box at 20 m (its roof line against the Enigma's top in the photographs;
OpenStreetMap's 28.12 m is too tall), the Igloo at 11 m, the steps of the Enigma's sweep down to about 9 m at the
northeast corner, the 6 m wedge of service rooms on the south side (seen from above only), the recessed ground floor
at the northwest corner. The footprint, the roof bubble and the two glass bulges are OpenStreetMap's, which match the
aerial. The separate Dalí Dome to the east and the expansion planned on the south side are not drawn.

`along` runs up the east face from its south corner (0) to its north corner (46.4); `out` runs east, away from the
face toward the bay, so the box lies at out 0 to -42.2.
"""
import math


def draw(h):
    s = h.site(343.05, 27.7658901, -82.6312027)
    part = h.part
    p = []

    def bulge(a0, a1, depth, n=14):
        """A half-oval of glass standing out of the east face between along a0 and a1."""
        mid, half = (a0 + a1) / 2, (a1 - a0) / 2
        return s.ring([(a1, 0)] + [(mid + half * math.cos(math.pi * i / n), depth * math.sin(math.pi * i / n)) for i in range(1, n)] + [(a0, 0)])

    W, H = -42.2, 20.0
    # The box: the ground floor drawn back under the northwest corner, where the upper floors stand on pillars.
    p.append(part(s.ring([(0, 0), (46.4, 0), (46.4, -30), (40.4, -30), (40.4, W), (0, W)]), 0, 4.5))
    p.append(part(s.box(0, 46.4, W, 0), 4.5, H))
    # The wedge of service rooms and the screened plant yard on the south side.
    p.append(part(s.ring([(0, 0), (0, W), (-13.2, -41.7)]), 0, 6.0))
    # The Enigma: a long glass hump over the atrium on the roof, and its head where it breaks out over the east face.
    roof = [(29.6, -27.4), (31.0, -24.5), (32.0, -19.6), (32.7, -13.8), (32.8, -11.0), (32.4, -8.2), (31.4, -3.8),
            (30.2, -0.9), (29.5, -0.1), (25.0, -0.1), (23.9, -1.7), (22.2, -5.3), (21.2, -9.7), (20.9, -14.9),
            (21.3, -19.4), (22.6, -24.0), (24.6, -28.1), (27.8, -28.4)]
    p.append(part(s.ring(roof), H, 21.6, 1.6, 'dome'))
    p.append(part(s.circle(28.0, -2.5, 6.3, 28), H - 1.0, 22.9, 2.9, 'dome'))
    # Its body down the east face to the ground, standing out of the wall, narrowing toward the top.
    p.append(part(bulge(22.6, 35.4, 6.2), 0, 14.0))
    p.append(part(bulge(23.4, 34.6, 4.8), 14.0, H - 1.0))
    # Its sweep north along the face, falling in steps to the corner, where it meets the Igloo.
    for a1, depth, base, top in ((47.8, 3.6, 0, 9.0), (45.0, 4.0, 9.0, 11.5), (42.0, 4.4, 11.5, 14.0), (39.0, 4.8, 14.0, 16.5)):
        p.append(part(bulge(31.0, a1, depth), base, top))
    # The Igloo: the low glass bubble round the lobby, along the east part of the north face.
    igloo = [(46.4, 0.0), (48.6, -1.5), (50.5, -3.8), (51.3, -5.8), (51.9, -11.2), (51.0, -16.3), (49.7, -22.1),
             (47.9, -25.7), (46.2, -28.1), (46.0, -10.0)]
    p.append(part(s.ring(igloo), 0, 11.0, 3.5, 'dome'))

    # The ground it covers: OpenStreetMap's outline with the glass bulges and the sweep added.
    ground = [(-13.2, -41.7), (0, 0), (22.6, 0), (24.5, 3.9), (28.0, 6.2), (31.5, 5.0), (34.0, 4.6), (47.6, 3.4),
              (48.6, -1.5), (50.5, -3.8), (51.9, -11.2), (51.0, -16.3), (49.7, -22.1), (47.9, -25.7), (46.2, -28.1),
              (46.4, W)]
    # Its mark: the east face, the arched window at the left, the Enigma breaking the roof line and sweeping down right.
    mark = ['....###....',
            '...#...#...',
            '####...####',
            '###.....###',
            '###......##',
            '#.#.......#',
            '#.#........',
            '#.#........',
            '#.#........',
            '#.#........',
            '###########']
    # Seen from the garden to the northeast, looking southwest at the east face.
    return {'o': [s.ring(ground)], 'p': p, 'v': 240, 'g': mark}
