"""Attenborough Centre for the Creative Arts (the Gardner Arts Centre), University of Sussex, Falmer: Sir Basil Spence, designed in
the early 1960s, opened 1969, Grade II*; refurbished by RH Partnership (the architects' project page).

A brick drum for the auditorium, wrapped by three curved walls of the same height that stand clear of it and end in sharp
corners. Low round rooms stand about its foot: a glass-roofed drum beside the entrance, a stair tower with a half-round
back, and two drums at the ends of the glazed south foyer.

Sources: photographs from the south, south-east, east and north-east (the university, the architects, press), Esri aerial,
OpenStreetMap's outline, Environment Agency 1 m lidar. Measured: all the roof levels, from the pavement at the entrance
(auditorium 13.5 m, tower 8.7, low roofs 5 to 6), and the plan: the map's outline for the low rooms, the lidar for the upper
walls. Estimated: the glazed link
between the tower and the south-east drum (3 m, off a photograph; the lidar passes through its glass), the depth of the foyer's concrete band and how far its glass stands back. The lawn rises about 1 m to
the south and 3 m to the west, which the model does not show.

Frame: h.site(90): `along` is east, `out` south of the point given, in metres.
"""


def draw(h):
    s = h.site(90, 50.8646, -0.0899293)
    P, r, c = h.part, s.ring, s.circle
    nw = [(-17.2, -4.6), (-15.7, -6.5), (-13.6, -8.8), (-11.6, -10.1), (-8.2, -11.9), (-5.4, -12.8), (-2.3, -13.3), (1.4, -13.2), (4.6, -12.7), (8.2, -11.2)]
    west = [(-14, 16.1), (-10.5, 13.1), (-11.1, 11.9), (-12, 9.3), (-12.3, 6), (-11.6, 2.9), (-10.6, .6), (-9.9, -.4)]
    top = nw + [(6.4, -4), (7.6, -2.5), (9.3, 0), (10.3, 2.5), (10.8, 5), (10.9, 8.6), (13.8, 8.8), (13.6, 11.5), (12.6, 14.5), (11, 17), (9, 18.6), (6.4, 19.6),
                (6.1, 16.6), (3, 17.7), (-.5, 18.1), (-4.3, 17.9), (-5.2, 22.1), (-7.3, 21.7), (-9.6, 20.3), (-12.6, 17.7)] + west
    south = [(-5.8, 22.3), (-7.3, 26.8), (-4.9, 30.6), (-2, 31), (1, 30.9), (3.6, 30.6), (6.1, 29.9), (8.4, 29.1), (10.9, 27.8)]
    north = [(8.9, -12.8), (9.9, -13.6), (11.3, -13.9), (12.7, -13.7), (13.3, -13.3), (13.9, -14.5), (14.4, -14.2), (15.2, -13.3), (15.6, -12.3), (15.6, -11.1), (15.2, -10.1), (13.6, -8.6)]
    tower = [(17.6, 7), (21.2, 7), (22.1, 7.2), (22.9, 7.7), (23.5, 8.3), (23.9, 9), (24.2, 10.1), (24.1, 11.4), (23.5, 12.2), (22.8, 13), (21.9, 13.4), (21, 13.6), (17.6, 13.4)]
    p = [
        P(r(top), 0, 13.5),
        P(r([(8.2, -11.2)] + north + [(13.6, 9), (10, 9), (6, -4)]), 0, 6),
        P(r([(13, -7), (18.6, -5), (18.6, 9), (13, 9)]), 0, 6), P(r([(18.6, 0), (20.4, 1), (21, 7.2), (18.6, 7.2)]), 4.2, 6),   # entrance under the band
        P(r([(13.4, 12), (17.6, 9), (17.6, 13.4), (21, 13.6), (20.3, 16), (19.5, 17.9), (18, 21), (12, 20), (9, 18)]), 0, 3),
        P(c(19.6, -3.2, 5.3, 48), 0, 5.9), P(c(19, -3.35, 3.4, 32), 5.9, 7.1, 1.2, 'cone'),
        P(r(tower), 0, 8.7),
        # the south foyer: glass under a concrete band, a drum at each end
        P(r([(-5.4, 17), (-6.6, 26), (-4.5, 29.8), (1, 30.1), (6, 29.1), (10.6, 27), (10.6, 16)]), 0, 3.8),
        P(r(south + [(13, 21), (9, 17), (-4.5, 17)]), 3.8, 5),
        P(c(14.5, 24.7, 4.9, 48), 0, 4.8), P(c(-8.4, 30.2, 3.5, 40), 0, 5.8)]
    drum = lambda x, y, q, a, b: [s.of(z) for z in s.arc(x, y, .01, q, a, b, 14)[:15]]
    o = nw + north + [(14.6, -6.5)] + drum(19.6, -3.2, 5.3, -145, 80) + tower[1:-1] + [(20.3, 16), (19.5, 17.9)] + drum(14.5, 24.7, 4.9, -45, 140)
    o += south[::-1][:7] + drum(-8.4, 30.2, 3.5, 10, 290) + [(-5.8, 22.3), (-7.3, 21.7), (-9.6, 20.3), (-12.6, 17.7)] + west
    return {'o': [r(o)], 'p': p, 'v': 342, 'g': [
        '.##.....##.',
        '.#########.',
        '.#########.',
        '.#########.',
        '.#########.',
        '###########',
        '###.#.#.###',
        '###.#.#.###',
        '###########']}
