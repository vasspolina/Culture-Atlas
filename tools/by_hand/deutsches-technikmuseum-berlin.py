"""Deutsches Technikmuseum, Trebbiner Strasse, Berlin: the glass and steel new building with the airlift Douglas C-47 hung over
its terrace, the brick entrance building and wing beside it, the low halls, and the two engine sheds of the old Anhalter
depot with the staff house and brewery between and behind them.

Measured: plans from OpenStreetMap and Berlin's open 3D building model (LoD2, 2026 edition); every height from Berlin's open
image-based surface model (bDOM, 1 m grid), above the street for the new building and above the railway yard (about 3 m
higher) for the sheds. Estimated, from photographs: the aircraft (its plan is OpenStreetMap's; how it tilts, and the truss that
holds it, by eye), and the glazed court's roof. Left out: a cross-shaped object on the south roof that the surface model
shows and no photograph explained, the museum's Science Center Spectrum 130 m to the east, and the neighbours' offices.
`along` runs north to the Landwehrkanal, `out` runs east.
"""
import math


def draw(h):
    lat, lon = 52.498611, 13.3775
    s, s2, s3 = h.site(0, lat, lon), h.site(15, lat, lon), h.site(57.1, lat, lon)
    b, part, ring = s.box, h.part, s.ring
    p = [
        # The new building: stepped along the street, its south block lower with a cut-back top floor.
        part(ring([(-19.0, 6.1), (-12.0, 5.4), (-6.8, 0.2), (-5.0, 2.0), (3.6, -30.3), (5.8, -32.0), (10.4, -24.6), (19.2, -24.6), (19.2, -15.0),
                   (25.3, -15.0), (25.3, -5.5), (31.3, -5.5), (31.3, 4.1), (37.4, 4.1), (37.4, 13.7), (43.5, 13.7), (43.5, 19.8), (39.0, 24.0),
                   (39.0, 62.0), (37.7, 66.4), (22.6, 66.4), (18.6, 64.0), (8.4, 54.4), (0.0, 54.4), (-11.9, 43.4), (-19.0, 43.1)]), 0, 26.8),
        part(b(-50.6, -19.0, 6.1, 43.1), 0, 20.8),
        part(ring([(-19.0, 6.1), (-31.5, 6.1), (-42.0, 18.0), (-42.0, 31.0), (-30.0, 43.1), (-19.0, 43.1)]), 20.8, 26.8),
        # Its roof: the raised cross band with two corner towers, and long rooflights.
        part(b(-12.0, -2.5, 6.0, 43.5), 26.8, 30.4),
        part(ring([(-19.0, 6.1), (-12.0, 6.1), (-12.0, 14.0)]), 26.8, 30.0),
        part(ring([(-19.0, 43.1), (-12.0, 43.1), (-12.0, 35.0)]), 26.8, 30.0),
        part(ring([(-11.0, 4.6), (-6.8, 0.2), (0.4, 3.0), (-5.4, 9.4)]), 26.8, 33.8),
        part(ring([(-11.0, 44.4), (-6.0, 49.0), (-1.0, 45.6), (-5.6, 40.0)]), 26.8, 33.8),
        part(b(13.0, 38.5, 31.5, 36.5), 26.8, 30.2),
        part(b(13.0, 38.5, 50.5, 55.5), 26.8, 30.2),
        # The two glass stair towers.
        part(s.circle(42.2, 24.2, 4.3, 24), 0, 33.8),
        part(s.circle(42.2, 62.4, 3.5, 24), 0, 33.8),
        part(s.circle(42.2, 24.2, 2.6, 16), 33.8, 35.2),
        part(s.circle(42.2, 62.4, 2.2, 16), 33.8, 35.2),
        # The glass prow to the canal, its floor plate standing out over it, with the terrace on top.
        part(ring([(39.0, 28.5), (46.5, 28.5), (56.0, 43.4), (46.5, 58.5), (39.0, 58.5)]), 0, 16.8),
        part(ring([(39.0, 28.2), (48.9, 26.3), (59.6, 43.4), (49.0, 60.5), (39.0, 58.8)]), 16.8, 18.6),
        part(ring([(48.9, 26.3), (59.6, 43.4), (49.0, 60.5), (48.6, 59.8), (58.8, 43.4), (48.5, 27.0)]), 18.6, 19.6),
        # The steel frame that carries the aircraft: twin beams along the roof, a mast, the arm.
        part(b(-2.0, 38.0, 41.6, 42.4), 26.8, 31.0),
        part(b(-2.0, 38.0, 44.6, 45.4), 26.8, 31.0),
        part(b(36.0, 38.2, 40.6, 46.4), 26.8, 33.0),
        part(b(38.0, 53.5, 42.0, 42.6), 28.2, 29.2),
        part(b(38.0, 53.5, 44.6, 45.2), 28.2, 29.2),
        part(b(52.7, 53.5, 42.0, 45.2), 28.2, 29.2),
        # The aircraft, nose to the canal and a little down.
        part(b(42.4, 46.0, 43.4, 44.8), 24.6, 26.0),
        part(b(46.0, 51.0, 42.9, 45.3), 23.6, 26.0),
        part(b(51.0, 57.5, 42.8, 45.4), 22.8, 25.5),
        part(b(57.5, 60.6, 43.1, 45.1), 22.7, 24.8),
        part(b(60.6, 62.0, 43.6, 44.6), 22.9, 24.0),
        part(ring([(42.4, 43.6), (42.4, 44.6), (45.6, 44.6), (45.6, 43.6)]), 26.0, 28.2),
        part(ring([(42.6, 40.0), (44.8, 40.0), (46.0, 44.1), (44.8, 48.0), (42.6, 48.0)]), 25.2, 25.6),
        part(ring([(52.0, 44.1), (52.8, 30.2), (54.6, 29.4), (57.0, 38.9), (57.2, 44.1), (57.0, 48.6), (54.3, 58.3), (52.8, 57.6)]), 22.8, 23.4),
        part(b(56.4, 60.0, 39.2, 41.0), 22.4, 24.0),
        part(b(56.4, 60.0, 47.0, 48.8), 22.4, 24.0),
    ]
    # The brick entrance building round its glazed court, and the wing along the lane.
    q = s2.box
    p += [
        part(q(-29.5, -20.8, -25.0, 0.6), 0, 23.8, 3.4, 'gabled'),
        part(q(-12.6, -4.3, -25.0, 2.8), 0, 23.8, 3.4, 'gabled'),
        part(q(-25.2, -8.4, -25.0, -16.4), 0, 23.8, 3.4, 'gabled'),
        part(q(-25.2, -8.4, -6.0, 2.6), 0, 23.8, 3.4, 'gabled'),
        part(q(-20.8, -12.6, -16.4, -6.0), 0, 16.6),
        part(q(-31.0, -28.6, -20.0, -16.0), 0, 23.0),
        part(s3.box(-71.0, -23.8, -30.2, -19.6), 0, 24.6, 4.0, 'gabled'),
        # The low halls behind, and the bridges between the houses.
        part(ring([(-27.7, -10.8), (-21.9, -32.0), (-4.1, -25.2), (-1.6, -34.1), (-14.2, -56.2), (-24.5, -69.5), (-38.3, -20.0), (-40.1, -13.6)]), 0, 9.2),
        part(q(-41.8, -31.0, -58.0, -9.4), 9.2, 11.0, 1.8, 'gabled'),
        part(ring([(-32.5, 6.1), (-35.7, 6.1), (-31.2, -8.9), (-28.6, -7.5)]), 6.0, 9.0),
        part(ring([(-38.3, -20.0), (-39.7, -14.9), (-54.8, -19.2), (-53.5, -24.2)]), 4.6, 8.0),
        part(q(-70.0, -58.0, -32.4, -4.0), 0, 9.4, 3.0, 'gabled'),
    ]

    # The engine sheds: rings of a circle, low outside, a raised roof along the stalls.
    def shed(cn, ce, r0, r1, d0, d1):
        n = max(6, int(abs(d1 - d0) / 6))
        p.append(part(s.arc(cn, ce, r0, r1, d0, d1, n), 0, 6.2))
        p.append(part(s.arc(cn, ce, r0 + 3.0, r1 - 3.5, d0, d1, n), 6.2, 7.3))
        p.append(part(s.arc(cn, ce, r0 + 7.0, r1 - 6.5, d0, d1, n), 7.3, 8.5))
    one, two = (-107.5, -51.6), (-194.5, -110.0)
    shed(*one, 26.1, 43.6, -150, -32)
    shed(*one, 26.1, 43.8, -8, 40)
    p.append(part(s.arc(*one, 43.6, 54.4, -124, -44, 14), 0, 5.8))
    p.append(part(s.arc(*one, 40.6, 43.9, -32, -8, 4), 0, 4.6))
    shed(*two, 26.2, 44.6, -133, 38)
    p.append(part(s.arc(*two, 44.6, 50.5, -133, -60, 12), 0, 5.8))
    p.append(part(s.arc(*two, 44.6, 55.4, -60, -20, 7), 0, 5.8))
    p.append(part(s.arc(*two, 44.6, 50.5, -20, -11, 2), 0, 5.8))
    # Between them: the staff house, the shed's water tower block and its lean-to, and the brewery.
    p += [
        part(ring([(-142.6, -129.1), (-126.9, -118.7), (-111.0, -108.7), (-108.9, -106.6), (-112.2, -101.6), (-124.4, -99.3), (-143.5, -112.1),
                   (-145.9, -124.3)]), 0, 14.8, 1.4, 'hipped'),
        part(ring([(-145.3, -94.9), (-138.5, -90.3), (-143.7, -82.6), (-150.5, -87.2)]), 0, 14.4),
        part(ring([(-140.9, -80.7), (-145.2, -75.0), (-159.3, -84.6), (-155.2, -90.4)]), 0, 10.8),
        part(ring([(-123.6, -147.4), (-115.8, -146.8), (-117.3, -129.4), (-124.9, -131.5)]), 0, 12.3),
    ]
    def arc(c, r, d0, d1, n):
        return [(c[0] + r * math.cos(math.radians(d0 + (d1 - d0) * i / n)), c[1] + r * math.sin(math.radians(d0 + (d1 - d0) * i / n))) for i in range(n + 1)]
    outline = [
        ring([(-50.6, 6.1), (-35.7, 6.1), (-31.2, -8.9), (-40.1, -13.6), (-24.0, -70.0), (-23.3, -72.7), (-12.2, -74.6), (12.4, -36.4), (5.8, -32.0),
              (10.4, -24.6), (19.2, -24.6), (19.2, -15.0), (25.3, -15.0), (25.3, -5.5), (31.3, -5.5), (31.3, 4.1), (37.4, 4.1), (37.4, 13.7),
              (43.5, 13.7), (43.5, 19.8), (46.5, 24.2), (48.9, 26.3), (59.6, 43.4), (49.0, 60.5), (45.6, 62.4), (42.2, 65.8), (37.7, 66.4),
              (22.6, 66.4), (18.6, 64.0), (8.4, 54.4), (0.0, 54.4), (-11.9, 43.4), (-50.6, 43.1)]),
        ring(arc(one, 26.1, -150, 40, 24) + arc(one, 43.8, 40, -44, 12) + arc(one, 54.4, -44, -124, 12) + arc(one, 43.6, -124, -150, 4)),
        ring(arc(two, 26.2, -133, 38, 20) + arc(two, 44.6, 38, -11, 7) + arc(two, 53.0, -11, -133, 16)),
    ]
    # The aircraft over the glass prow, between the two round towers.
    mark = ['.....#.....',
            '.....#.....',
            '###########',
            '.#...#...#.',
            '##.......##',
            '##.#####.##',
            '###########',
            '##.#.#.#.##',
            '####.#.####',
            '##.#.#.#.##',
            '##.#.#.#.##']
    return {'o': outline, 'p': p, 'v': 205, 'g': mark}
