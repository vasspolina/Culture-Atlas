"""Train World, Schaerbeek / Schaarbeek station, Brussels: the Belgian railway museum, opened in 2015.

The museum starts in the ticket hall of the old station and goes on in a long row of new exhibition halls beside the
tracks, 77 m further north-east. The station is Franz Seulen's, in Flemish neo-Renaissance brick, built in two stages: the
west pavilion with its clock tower about 1887-1890, the great hall in 1913 (Heritage Days, ERIH and other pages found by
search; read in extracts only).

Sources: OpenStreetMap way 228752744 (station) and 228752636 (halls), both inside the museum's own mapped area (way
471602226), outlines used as they are; the building between them (way 228752634) lies outside that area and is left out,
as are the platform roofs and the glass access to the platforms. Heights read in this frame from the open DHMV II 1 m
surface and terrain models (flown 2013-2015). Photographs of the square front, the west pavilion, the track side and one
corner of the new halls (insidebrussels.be, petitweb.lu, museozoom.be, euroreizen.be, whichmuseum.com, garesbelges.be).
Measured, from the forecourt: roof ridges 11.6 m on the wings, 16.6 m on the side gables, 19.4 m on the middle gable, about
25 m where the steep hall roof meets its lantern, 19.3 m on the west pavilion, 27.6 m near the top of the clock tower;
halls sloping between 10.8 and 15.6 m. The fourth hall was still a steel frame in the survey: its roof, rising from about
11.8 to 17.6 m, is taken from those frames and from the shadow on the newest Flemish aerial. Estimated from
photographs: the lantern and onion top (33.5 m, needle left out) and the brick part of the clock tower.

Frame: origin at 50.8781, 4.37944; `along` runs at bearing 48.6 with the tracks, `out` south-east, to the square.
"""
import math


def draw(h):
    s = h.site(48.6, 50.8781, 4.37944)
    P, B, R = h.part, s.box, s.ring

    def slope(ring, low, high, down):       # a hall with one sloping roof; down: the bearing it falls to
        q = P(ring, 0, high, round(high - low, 1), 'skillion')
        q[5] = down
        return q

    station = [(-58.6, 0.7), (39.3, 0.8), (39.4, 13.8), (30.1, 13.8), (30.1, 23.5), (24.7, 23.5), (24.7, 24.4), (14.9, 24.3),
               (14.9, 25.4), (3.2, 25.4), (3.2, 24.3), (-6.7, 24.4), (-6.7, 23.5), (-12.0, 23.5), (-11.8, 10.9), (-28.9, 10.9),
               (-28.9, 13.5), (-41.6, 13.5), (-41.6, 13.8), (-45.4, 13.8), (-45.5, 10.9), (-58.7, 10.9)]
    halls = [(116.1, 0.6), (167.5, 0.6), (167.3, -3.8), (199.5, -3.5), (199.6, -6.1), (231.9, -5.5), (285.4, 4.9), (285.2, 10.2),
             (291.4, 11.4), (291.4, 16.2), (285.2, 15.0), (285.1, 24.4), (265.0, 22.4), (262.2, 22.1), (262.0, 24.1),
             (257.2, 24.9), (171.8, 24.9), (171.8, 28.9), (115.2, 28.9)]
    parts = [
        # the great hall of 1913: side gables, middle gable, the cross roof, the steep roof and its lantern
        P(B(-8, 0, 0.8, 24.4), 0, 16.6, 5.2, 'gabled'),
        P(B(18, 26, 0.8, 24.4), 0, 16.6, 5.2, 'gabled'),
        P(B(0, 18, 0.8, 24.6), 0, 12.6),
        P(B(1.5, 17, 0.8, 25.4), 0, 19.4, 6.6, 'gabled'),
        P(B(-6.5, 24.5, 5.5, 19.5), 0, 20.0, 7.0, 'gabled'),
        P(B(1.2, 17.8, 4.2, 20.8), 13, 31, 18, 'pyramidal'),
        P(s.circle(9.5, 12.5, 1.9, 8), 21, 28.5),
        P(s.circle(9.5, 12.5, 2.2, 16), 28.5, 33.5, 5, 'onion'),
        # the lower corners of the hall on the square
        P(B(-12, -8, 14, 23.5), 0, 11.2, 3, 'hipped'),
        P(B(26, 30.1, 13.8, 23.5), 0, 11.2, 3, 'hipped'),
        P(B(-12, -8, 0.8, 14), 0, 9.6),
        # the wings along the platform
        P(B(-28.9, -12, 0.7, 10.9), 0, 11.6, 4, 'gabled'),
        P(B(25.9, 39.4, 0.8, 13.8), 0, 11.7, 4, 'gabled'),
        P(B(-58.7, -45.4, 0.7, 10.9), 0, 11.4, 3.8, 'gabled'),
        # the west pavilion and its clock tower
        P(B(-45.4, -28.9, 0.7, 13.5), 0, 19.3, 6.8, 'hipped'),
        P(B(-45.4, -41.4, 9.8, 13.8), 0, 20.5),
        P(s.circle(-43.4, 11.8, 1.8, 8), 20.5, 24),
        P(s.circle(-43.4, 11.8, 2.0, 16), 24, 28, 4, 'onion'),
        # the new halls, each under one sloping roof, with a low strip on the street side
        P(B(116.1, 122, 0.6, 24.9), 0, 6.2),
        slope(B(122, 167.4, 0.6, 24.9), 10.8, 14.8, 48.6),
        slope(B(167.4, 199.6, -3.7, 21.8), 11.7, 15.6, 228.6),
        slope(B(199.6, 231.4, -6.0, 21.8), 11.6, 15.3, 228.6),
        slope(R([(231.4, -5.6), (285.4, 4.9), (285.1, 24.0), (231.4, 21.5)]), 11.8, 17.6, 228.6),
        P(B(115.2, 171.8, 24.9, 28.9), 0, 6.3),
        P(B(171.8, 257.2, 21.4, 24.9), 0, 5.0),
        P(R([(285.2, 10.2), (291.4, 11.4), (291.4, 16.2), (285.2, 15.0)]), 0, 5.0),
    ]
    g = ['.....#.....',
         '.....#.....',
         '....###....',
         '.....#.....',
         '.#..###..#.',
         '###.###.###',
         '###########',
         '####...####',
         '#.#.#.#.#.#',
         '####...####',
         '#.##...##.#']
    return {'o': [R(station), R(halls)], 'p': parts, 'v': 318, 'g': g}
