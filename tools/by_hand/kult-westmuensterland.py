"""kult Westmünsterland, Vreden: museum, archives and culture offices of the district and the town in one row of gabled brick houses
between the Kirchplatz and the river Berkel, by Pool Leber Architekten with Bleckmann Krys Architekten (completed 2018 per Baunetz Wissen).
New ranges at the west end join two museum buildings of the 1970s and 1980s and the old poorhouse on Gasthausstrasse.

Measured: North Rhine-Westphalia's open surface model (0.5 m), terrain model and 20 cm aerial; the plan also from OpenStreetMap,
which agrees with the aerial. Heights are above the Kirchplatz, 38.6 m above the sea: ridges 14.8, 16.4, 11.5, 10.5, 10.6 and 10.6 m from
west to east, valleys 12.5, 7.1 and about 8, low roofs 4.4 and 7.2, poorhouse ridge 6.5. The river side lies about 2 m lower and
is drawn from the same level.
Photographs seen: the Kirchplatz front, the river side and the court (architects' press pictures), the poorhouse from the street
(Bing image search thumbnails).
Estimated: the glazed ground floor under the overhanging west end (3.3 m high; its set-back) and the poorhouse's eaves.
Left out: roof lights, vents, the river wall, the steps, and the house at Gasthausstrasse 7, which adjoins and is listed separately.

Frame: h.site(135, 52.034729, 6.822537), the middle of the row: `along` runs south-east down Gasthausstrasse, `out` south-west to the
river.
"""


def draw(h):
    s = h.site(135, 52.034729, 6.822537)
    w, e = 311.2, 131.2        # square to the slightly turned ridges of the west end
    W, E, N = 315, 135, 45

    def lean(pts, base, top, fall, bearing):
        q = h.part(s.ring(pts), base, top, fall, 'skillion')
        q[5] = bearing
        return q

    P = [
        # west end, over a glazed ground floor
        h.part(s.ring([(-46, -2.6), (-26.4, -5.5), (-25.6, 13.4), (-41.6, 13.4)]), 0, 3.3),
        lean([(-46.8, -3), (-38.9, -4.5), (-37.5, 17), (-45, 17.7)], 3.3, 14.8, 2.9, w),
        lean([(-38.9, -4.5), (-31.4, -4.6), (-30, 16.7), (-37.5, 17)], 3.3, 14.8, 2.3, e),
        lean([(-31.4, -4.6), (-26, -6.1), (-24.5, 16.4), (-30, 16.7)], 3.3, 16.4, 3.9, w),
        lean([(-26, -6.1), (-15.7, -6.3), (-14.2, 16.4), (-24.5, 16.4)], 0, 16.4, 8.2, e),
        lean([(-15.7, -6.3), (-8, -6.5), (-8, 16.4), (-14.2, 16.4)], 0, 8.2, 1.1, E),
        # third gable, with the tiled strip of the old house along the street
        lean([(-8, -6.5), (-2.4, -6.5), (-2.4, 16.4), (-8, 16.4)], 0, 11.5, 4.4, W),
        lean([(-2.4, -6.5), (3.7, -6.5), (3.7, 16.4), (-2.4, 16.4)], 0, 11.5, 4.5, E),
        lean([(-8, -8.8), (3.9, -8.8), (3.9, -6.5), (-8, -6.5)], 0, 6.3, 2.2, N),
        # low link, then three gables on the river
        h.part(s.ring([(3.7, 1.7), (12.5, .9), (12.5, 11.9), (3.7, 14)]), 0, 4.4),
        lean([(12.5, .9), (21.6, .3), (21.6, 11), (12.5, 11.9)], 0, 10.5, 6.1, W),
        lean([(21.6, .3), (26.4, .3), (26.4, 10.5), (21.6, 11)], 0, 10.5, 2.2, E),
        lean([(26.4, 1), (30.8, 1), (30.8, 12.2), (26.4, 12.3)], 0, 10.6, 2.2, W),
        lean([(30.8, 1), (35.3, .9), (35.3, 11.7), (30.8, 12.2)], 0, 10.6, 2.7, E),
        lean([(35.3, .9), (39.9, .5), (39.9, 13.3), (35.3, 13.7)], 0, 10.6, 2.6, W),
        lean([(39.9, .5), (43.7, .3), (44.8, 12.8), (39.9, 13.3)], 0, 10.6, 2.9, E),
        h.part(s.ring([(19.9, -3.8), (36.9, -5), (37.4, .9), (20.2, 1)]), 0, 7.2),
        # poorhouse
        lean([(3.9, -8.7), (22, -9.2), (22, -6.5), (3.9, -6.4)], 0, 6.5, 2.7, N),
        lean([(3.9, -6.4), (22, -6.5), (22, -3.8), (3.9, -4)], 0, 6.5, 2.7, 225),
        lean([(22, -9.2), (42.7, -10.8), (42.9, -8.3), (22, -6.5)], 0, 6.5, 2.7, 40),
        lean([(22, -6.5), (42.9, -8.3), (43.2, -5.8), (22, -3.8)], 0, 6.5, 2.7, 220),
    ]
    o = s.ring([(-46.8, -3), (-31.4, -4.6), (-26, -6.1), (-8, -6.5), (-8, -8.8), (3.9, -8.7), (22, -9.2), (42.7, -10.8), (43.2, -5.8),
                (36.9, -5), (37.4, .7), (43.7, .3), (44.8, 12.8), (35.3, 13.7), (35.3, 11.7), (26.4, 12.3), (26.4, 10.5), (12.5, 11.9),
                (3.7, 14), (3.7, 16.4), (-30, 16.7), (-45, 17.7)])
    return {
        'o': [o],
        'p': P,
        'v': 60,
        'g': ['..#........',
              '..##...##..',
              '.###.######',
              '.##########',
              '.######.###',
              '###########',
              '###########',
              '##.#.#.#.#.',
              '##.#.#.#.#.'],
    }
