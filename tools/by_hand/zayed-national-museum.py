"""Zayed National Museum, Saadiyat Cultural District, Abu Dhabi (Foster + Partners; designed 2009, opened 3 December 2025).

Five steel "wings", modelled on a falcon's feathers and working as solar thermal chimneys, rise from the top of a faceted
man-made hill under which the lobby (Al Liwan) and the galleries lie. Sources: the Foster + Partners roof plan and long
section published by Dezeen (2 Dec 2025, with scale bars), Dezeen's and Nigel Young's photographs (the entrance with
the round fountain, seen from the south-west; a view from the gardens), Wikipedia (wings 83 to 123 m, hill about 30 m),
OpenStreetMap way 363048772 (the hill's outline, kept here as `OUT`) and Esri World Imagery at zoom 18.
Published: tallest wing 123 m, the range 83-123 m, five wings, the hill about 30 m. Estimated: the plan of each wing
(traced on the roof plan, which was fitted to the satellite image on the entrance plaza, the square light shaft, the
octagonal pavilion, the oval rooflight and the bridge, to about 3 m); the heights of the other four wings (from their
proportions on the section, scaled so the tallest is 123 m; the smallest set to the published 83 m); how each wing
swells and leans (from the photographs and the section: narrow where it leaves the hill, widest above half its height,
its tip leaning east, toward the moat); the hill's terraces (OSM gives one flat 8 m) and the top platform at 25 m.
OpenStreetMap's inner building:part (the platform round the wings) lies about 20 m east of where the roof plan and the
satellite place the wings, so it is not used.

Frame: origin at the oval rooflight between the wings; `along` runs 54.75 degrees east of north, from the entrance
plaza at the south-west end (along about -140) to the rounded north-east end over the moat; `out` runs to its right,
south-east. The wings: A north-west (105 m), B west (95 m), C east (117 m), D south-west (83 m), E south (123 m).
The building is known from the entrance plaza, so the camera looks north-east.
"""


OUT = [(-115.3, 56.9), (-113.4, 83.1), (-92.5, 94.6), (-65.2, 92.7), (67.0, 92.3), (98.4, 78.1), (120.4, 52.7),
       (131.7, 26.0), (132.6, 16.0), (109.7, 8.7), (109.1, 2.0), (131.1, -2.9), (126.2, -22.3), (114.0, -45.3),
       (94.5, -66.1), (61.8, -79.0), (31.6, -80.3), (-98.5, -82.0), (-118.2, -90.0), (-117.6, -51.1), (-107.1, -28.0),
       (-83.7, -19.8), (-76.0, -8.8), (-75.4, 2.2), (-75.6, 12.6), (-83.7, 23.6), (-104.5, 35.2)]

# The paved platform on the hill top, between and round the wings' feet (the dotted ground of the roof plan).
TOP = [(-58.9, -32.0), (-44.8, -42.3), (-24.3, -37.8), (-8.9, -59.5), (6.4, -62.7), (34.6, -53.8), (42.3, -25.6),
       (64.0, -9.0), (64.0, 14.1), (52.5, 60.1), (44.8, 67.8), (41.0, 84.5), (6.4, 83.2), (-1.3, 73.0), (-3.8, 62.7),
       (-34.5, 56.9), (-35.8, 43.5), (-39.7, 38.4), (-39.7, 14.1), (-60.2, 11.5)]

# Each wing: its outline as the roof plan shows it from above, where it leaves the hill, where its tip stands, its top.
WINGS = {
    'A': ([(-6.4, -43.5), (-1.3, -49.9), (9.0, -51.9), (19.2, -48.7), (26.9, -42.9), (30.7, -37.8), (26.9, -29.5),
           (24.3, -19.2), (20.5, -11.5), (14.1, -7.7), (6.4, -8.3), (-0.6, -9.0), (-5.1, -19.2), (-7.0, -32.0)],
          (3.9, -35.9), (19.2, -11.5), 105.0),
    'B': ([(-51.2, -16.7), (-48.0, -26.9), (-40.9, -30.7), (-29.4, -29.5), (-19.2, -24.3), (-12.8, -17.9), (-15.3, -9.0),
           (-17.9, 1.3), (-19.8, 10.2), (-25.6, 16.0), (-33.3, 16.0), (-42.2, 12.8), (-46.7, 8.9), (-49.9, -1.3)],
          (-38.4, -19.2), (-23.0, 12.8), 95.0),
    'C': ([(17.9, -1.3), (21.8, -11.5), (30.7, -16.7), (42.3, -15.4), (52.5, -10.3), (58.9, -3.9), (57.6, 8.9),
           (58.9, 21.7), (57.6, 32.0), (51.2, 38.4), (42.3, 39.7), (32.0, 34.5), (24.3, 28.1), (19.2, 15.3)],
          (29.5, -6.4), (52.5, 34.5), 117.0),
    'D': ([(-30.7, 17.9), (-26.9, 10.2), (-16.6, 8.3), (-3.8, 11.5), (6.4, 16.6), (9.0, 21.7), (9.0, 34.5),
           (9.6, 47.3), (7.7, 58.9), (1.3, 64.0), (-7.7, 62.7), (-19.2, 57.6), (-26.9, 52.5), (-29.4, 37.1)],
          (-19.2, 19.2), (3.9, 60.1), 83.0),
    'E': ([(7.7, 35.8), (14.1, 32.0), (25.6, 30.7), (35.9, 34.5), (44.8, 40.9), (44.2, 47.3), (42.3, 57.6),
           (43.5, 70.4), (41.0, 80.6), (34.6, 83.8), (24.3, 81.9), (14.1, 75.5), (10.3, 66.6), (8.3, 51.2)],
          (17.9, 40.9), (38.4, 80.6), 123.0),
}

# How a wing swells with height: (fraction of its height, size against its plan outline). The plan outline takes in the
# open arch of ribs that stands off each wing's lattice cone, so the solid never fills it.
SWELL = [(0.0, 0.25), (0.2, 0.5), (0.4, 0.68), (0.6, 0.8), (0.75, 0.76), (0.86, 0.58), (0.94, 0.34), (1.0, 0.08)]


def draw(h):
    s = h.site(54.75, 24.533639, 54.406764)
    part = h.part
    p = []
    # The hill: OpenStreetMap's outline, then terraces stepping in toward the wings, then the platform on top.
    ca, co = 5.0, 10.0
    def shrink(pts, f):
        return [(ca + (a - ca) * f, co + (o - co) * f) for a, o in pts]
    p.append(part(s.ring(OUT), 0, 8))
    p.append(part(s.ring(shrink(OUT, 0.85)), 8, 15))
    p.append(part(s.ring(shrink(OUT, 0.7)), 15, 21))
    p.append(part(s.ring(TOP), 21, 25))
    # The wings: slices of each outline, scaled about a point that moves from the wing's foot to its tip.
    z0 = 25.0
    for pts, foot, tip, top in WINGS.values():
        for i in range(len(SWELL) - 1):
            (t0, f0), (t1, f1) = SWELL[i], SWELL[i + 1]
            t, f = (t0 + t1) / 2, (f0 + f1) / 2
            ma, mo = foot[0] + (tip[0] - foot[0]) * t, foot[1] + (tip[1] - foot[1]) * t
            ring = s.ring([(ma + (a - ma) * f, mo + (o - mo) * f) for a, o in pts])
            lo, hi = z0 + (top - z0) * t0, z0 + (top - z0) * t1
            last = i == len(SWELL) - 2
            p.append(part(ring, round(lo, 1), round(hi, 1), round(hi - lo, 1) if last else 0, 'pyramidal' if last else ''))
    o = s.ring(OUT)
    # Its mark: the five wings over the long low hill, as from the entrance plaza.
    mark = ['.......#...',
            '......##...',
            '..#..###...',
            '.##.####.#.',
            '.##.####.##',
            '###.#######',
            '###########',
            '###########']
    return {'o': [o], 'p': p, 'v': 55, 'g': mark}
