"""Musee du quai Branly - Jacques Chirac, 37 quai Branly, Paris (Jean Nouvel, 1999 to 2006; garden Gilles Clement).

OpenStreetMap maps the site well, from the Paris cadastre with APUR heights: the long museum building, the Branly
building's comb of office bars towards the avenue de La Bourdonnais, the Universite building on the rue de
l'Universite, the curved block between them and Les Ombres' glass roof. But it stands the museum building on the ground
at 27.5 m, as a solid slab, where the building is a bridge over the garden. Here the side buildings keep their mapped
outlines and heights; the museum building is split into what the aerial view from the Eiffel Tower shows (Wikimedia
Commons, "Musee du quai Branly - 20150801 16h07 (10629).jpg") and the garden photographs show: the gallery raised on
pilotis, the coloured boxes on its north face, the wider east block that stands on the ground and carries the
restaurant's oval glass roof, and the narrow west pier.

Published (French Wikipedia, steeldoc via structurae): the gallery 200 m long and about 35 m wide, its hall 9 m high,
the bridge about 10 m above the garden on two piers and 26 steel pilotis; 31 boxes on the north face. Estimated: the
roof at 26 m (10 m clearance, the hall, floor and roof structure; APUR gives 27.5, a forum figure 25), the dome 4.5 m
above it as mapped, the boxes' sizes and places (3 to 6 m out, from 7 to 21 m up), the eight pilotis drawn of the 26,
and the glazed ground floor under the gallery's east half (the published 2,000 m2 garden-level gallery).

`along` runs east-north-east along the gallery, from the avenue de La Bourdonnais end towards the Eiffel Tower's far
side (bearing 65); `out` runs south-south-east, from the garden and the quai towards the rue de l'Universite. The
gallery's north face lies at out = -8 to -14; the east block runs from along = 6 to 79.
"""


def draw(h):
    s = h.site(65, 48.86099, 2.29797)
    part = h.part
    p = []
    roof = 26.0

    # The side buildings as OpenStreetMap maps them, with their APUR heights: the curved block south of the gallery,
    # the Universite building on its street and its two ends, the Branly building with the Auvent's patterned roof,
    # the Branly comb's north bars by the quai, and the narrow lattice strip between the Auvent and the gallery.
    curved = [(-84.5, 29.6), (-81.4, 34.7), (-78.9, 37.6), (-76.3, 39.8), (-73.7, 41.3), (-70.5, 42.3), (-67.3, 42.5),
              (-64.1, 42.5), (-59.9, 41.5), (-57.6, 40.8), (-54.1, 38.9), (-50.4, 36.3), (-45.0, 31.6), (-40.3, 25.8),
              (-36.0, 18.7)]
    universite = [(-100.1, 55.9), (-101.7, 56.0), (-100.5, 59.2), (-46.2, 57.8), (-46.3, 49.9), (-89.0, 44.9), (-89.7, 55.7)]
    universite_w = [(-94.8, 44.2), (-98.9, 33.5), (-101.1, 34.4), (-98.1, 43.7)]
    universite_e = [(-98.1, 43.7), (-105.6, 46.4), (-103.1, 53.0), (-101.4, 52.3), (-100.1, 55.9), (-89.7, 55.7), (-89.0, 44.9)]
    branly = [(-95.6, -4.2), (-96.0, -5.7), (-100.8, -4.5), (-104.6, -3.2), (-103.9, -1.5), (-124.4, 4.9), (-122.3, 10.3),
              (-105.8, 4.0), (-104.1, 8.7), (-120.6, 14.9), (-118.4, 20.5), (-102.1, 14.3), (-99.5, 21.2), (-115.8, 27.3),
              (-114.6, 30.5), (-96.7, 23.7), (-95.4, 27.3), (-110.1, 32.8), (-108.7, 36.3), (-62.9, 19.4), (-71.7, -5.6),
              (-92.5, -1.4), (-94.0, -4.5)]
    branly_n = [(-113.2, 1.5), (-115.4, -4.4), (-108.5, -7.6), (-109.2, -9.5), (-97.7, -14.6), (-100.8, -22.9), (-112.8, -19.1),
                (-113.5, -21.0), (-131.9, -14.9), (-130.0, -10.0), (-126.5, -11.3), (-125.0, -7.2), (-128.5, -5.9),
                (-125.9, 0.6), (-118.8, -2.8), (-116.6, 2.5)]
    strip = [(-64.2, 15.7), (-62.2, 15.1), (-68.8, -3.8), (-70.8, -3.2)]
    p.append(part(s.ring(curved), 0, 15.5))
    p.append(part(s.ring(universite), 0, 27.0))
    p.append(part(s.ring(universite_w), 0, 21.0))
    p.append(part(s.ring(universite_e), 0, 29.5))
    p.append(part(s.ring(branly), 0, 31.5))
    p.append(part(s.ring(branly_n), 0, 27.5))
    p.append(part(s.ring(strip), 0, 30.5, 2.0, 'skillion'))

    # The west pier: the tall slot between the Auvent and the curved block, on the ground to the roof.
    p.append(part(s.ring([(-108, 37), (-63, 19), (-60, 23.9), (-91, 31), (-99, 33)]), 0, roof))
    # The gallery: a bridge from 10 m to the roof, its north face curving out towards the garden.
    gallery = [(-72, -8.6), (-64, -10), (-28, -13), (-18, -14), (2, -13), (6, -13), (10, 8), (-60, 23.9), (-63, 19),
               (-62, 15), (-71, -3)]
    p.append(part(s.ring(gallery), 10.0, roof))
    # Under its west end the pier that carries it, and under the east half the glazed hall at garden level.
    p.append(part(s.ring([(-72, -8.6), (-56, -11), (-56, 21), (-60, 23.9), (-63, 19), (-62, 15), (-71, -3)]), 0, 10.0))
    p.append(part(s.ring([(-22, -10.5), (4, -10), (7, 6), (-22, 13.5)]), 0, 6.0))
    # The pilotis under the open part, where the garden runs beneath.
    for a, o in ((-50, -6), (-49, 14), (-42, -7), (-38, 10), (-33, 2), (-30, -9), (-27, 13), (-24, -2)):
        p.append(part(s.box(a - 0.6, a + 0.6, o - 0.6, o + 0.6), 0, 10.0))
    # The east block: on the ground, wider, with a spur to the south-west; the restaurant's oval glass roof on top.
    p.append(part(s.ring([(6, -13), (14, -12), (49, -8), (79, 0), (77, 27), (19, 18), (-7, 15), (10, 10), (10, 8)]), 0, roof))
    dome = s.ring([(33, -1), (29, 5), (29, 8), (33, 14), (41, 18), (51, 20), (59, 20), (67, 18), (71, 13), (71, 10),
                   (68, 4), (59, -1), (49, -4), (39, -3)])
    p.append(part(dome, roof, roof + 4.5, 3.0, 'dome'))
    # The boxes on the north face: (along from, along to, how far out, bottom, top). The face is at out = face(a).
    def face(a):
        pts = [(-72, -8.6), (-64, -10), (-28, -13), (-18, -14), (2, -13), (6, -13)]
        for (a0, o0), (a1, o1) in zip(pts, pts[1:]):
            if a0 <= a <= a1:
                return o0 + (o1 - o0) * (a - a0) / (a1 - a0)
        return pts[-1][1]
    for a0, a1, depth, lo, hi in ((-68, -61, 4, 9, 19), (-58, -50, 5.5, 7, 17), (-47, -42, 3, 12, 21), (-39, -31, 6, 8, 18),
                                  (-28, -22, 4, 11, 20), (-19, -10, 5, 7, 16), (-8, -3, 3.5, 13, 21), (0, 5, 4.5, 9, 18)):
        f = min(face(a0), face(a1)) + 1.0
        p.append(part(s.box(a0, a1, f - depth, f), lo, hi))

    # The ground the buildings cover, as OpenStreetMap outlines it (museum building, Branly, Auvent, Universite).
    outline = [(-98.1, 43.7), (-105.6, 46.4), (-103.1, 53.0), (-101.4, 52.3), (-100.1, 55.9), (-101.7, 56.0), (-100.5, 59.2),
               (-46.2, 57.8), (-46.3, 49.9), (-94.8, 44.2), (-98.9, 33.5), (-90.8, 31.0), (-84.5, 29.6), (-81.4, 34.7),
               (-78.9, 37.6), (-76.3, 39.8), (-73.7, 41.3), (-70.5, 42.3), (-67.3, 42.5), (-64.1, 42.5), (-59.9, 41.5),
               (-57.6, 40.8), (-54.1, 38.9), (-50.4, 36.3), (-45.0, 31.6), (-40.3, 25.8), (-36.0, 18.7), (-30.2, 17.1),
               (10.0, 8.2), (10.3, 9.7), (-6.9, 15.0), (19.0, 18.1), (77.2, 27.3), (79.4, -0.4), (48.7, -8.0), (30.7, -10.5),
               (14.4, -12.3), (-17.9, -13.9), (-27.7, -13.3), (-63.7, -10.0), (-78.2, -8.1), (-95.6, -4.2), (-96.0, -5.7),
               (-104.6, -3.2), (-103.9, -1.5), (-113.2, 1.5), (-115.4, -4.4), (-108.5, -7.6), (-109.2, -9.5), (-97.7, -14.6),
               (-100.8, -22.9), (-112.8, -19.1), (-113.5, -21.0), (-131.9, -14.9), (-130.0, -10.0), (-126.5, -11.3),
               (-125.0, -7.2), (-128.5, -5.9), (-125.9, 0.6), (-118.8, -2.8), (-116.6, 2.5), (-124.4, 4.9), (-122.3, 10.3),
               (-105.8, 4.0), (-104.1, 8.7), (-120.6, 14.9), (-118.4, 20.5), (-102.1, 14.3), (-99.5, 21.2), (-115.8, 27.3),
               (-114.6, 30.5), (-96.7, 23.7), (-95.4, 27.3), (-110.1, 32.8), (-108.3, 37.3), (-101.1, 34.4)]
    # Its mark: the long gallery raised on pilotis, boxes hanging from its face, the east block with its glass roof.
    mark = ['........##.',
            '.......####',
            '###########',
            '###########',
            '#.##.###.##',
            '#..#..#..##',
            '.#...#...##',
            '.#...#...##',
            '.#...#...##']
    # Seen from the garden and the quai, looking south-south-east at the north face and its boxes.
    return {'o': [s.ring(outline)], 'p': p, 'v': 155, 'g': mark}
