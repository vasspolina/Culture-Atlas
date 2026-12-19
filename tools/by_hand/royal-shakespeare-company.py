"""Royal Shakespeare Company: the Royal Shakespeare Theatre and the Swan Theatre, Waterside, Stratford-upon-Avon.

The company's home is one building on the west bank of the Avon: Elisabeth Scott's brick Shakespeare Memorial Theatre
(1932, Grade II*), rebuilt inside 2007-10 by Bennetts Associates (new thrust auditorium under a metal-clad drum, a glazed
rooftop band, the riverside colonnade and the 36 m viewing tower), joined at its south end to the surviving shell of the
1879 Victorian Gothic memorial theatre (Dodgshun and Unsworth), which has held the Swan Theatre since 1986. The pin
lies on the fly tower, inside the building.

Sources: OpenStreetMap (way 41312172 "Royal Shakespeare Theatre", wikidata Q1375404, and its 13 building parts with
heights: ways 686266468-686271397), English Wikipedia (36 m tower, 1,040-seat auditorium), Wikimedia Commons
photographs: the river front from the east bank, the Scott front from Bancroft Gardens (north), and a drone view from
the south over the Swan's conical roof; Esri World Imagery at zoom 19 (plan, which agrees with the mapped outline).
Published: the tower, 36 m. Taken from OpenStreetMap and borne out by the photographs: brick body 15 m, glazed rooftop
band 15-18 m, auditorium drum 21 m, fly tower 30 m, Waterside blocks 15-21 m. Estimated here from the drone view: the
Swan's apse drum 12 m to its eaves with a cone rising to the 23 m ridge of the Swan's gabled roof (OpenStreetMap draws
the Swan as one gabled block, apse included). The auditorium drum stands from the ground, not from 18 m as mapped.

The mapped rings are copied here as metres (assets/buildings/royal-shakespeare-company.json is this file's output).
Frame: origin at the pin; `along` runs 30 degrees east of north, with the river front (the Swan at along -36, the
Bancroft Gardens front at along +45); `out` runs to its right, east-south-east, from Waterside (out -36) to the river
(out +30). The building is known from across the river, so the camera looks west-north-west.
"""

OUTLINE = [(-31.8, 12.6), (-26.4, 13.2), (-26.4, 16.2), (-36.1, 16.4), (-35.5, 22.3), (-3.3, 22.3), (-3.4, 24.9),
           (10.2, 25.5), (37.2, 29.8), (39.9, 28.1), (43.0, 16.1), (45.9, 16.6), (46.6, 10.8), (46.6, 1.9),
           (45.8, -5.0), (43.0, -4.6), (41.2, -12.7), (38.9, -19.8), (32.4, -18.4), (28.8, -32.7), (21.0, -30.7),
           (22.6, -24.1), (-5.5, -17.5), (-7.5, -27.5), (-30.9, -22.8), (-28.9, -12.8), (-27.4, -13.1),
           (-26.7, -10.2), (-26.1, -2.9), (-31.2, -2.6), (-34.2, -0.7), (-35.9, 2.9), (-35.9, 7.1), (-34.7, 10.6)]

BODY = [(38.9, -19.8), (-4.3, -11.0), (-26.5, -7.7), (-26.1, -2.9), (-15.6, -2.7), (-15.6, 0.6), (-4.6, 0.9),
        (-4.6, -2.4), (10.4, -2.1), (10.5, -6.7), (19.4, -7.3), (25.3, -6.0), (29.4, -2.5), (31.5, 2.6), (31.8, 9.3),
        (30.2, 14.1), (26.1, 18.5), (18.1, 20.4), (9.7, 18.6), (9.8, 15.0), (-5.2, 14.4), (-5.0, 11.0),
        (-15.9, 10.5), (-16.0, 13.2), (-26.4, 13.2), (-26.4, 16.2), (-36.1, 16.4), (-35.5, 22.3), (-3.3, 22.3),
        (-3.4, 24.9), (10.2, 25.5), (37.2, 29.8), (39.9, 28.1), (43.0, 16.1), (43.6, 10.7), (43.5, 1.5),
        (43.0, -4.6), (41.2, -12.7)]

ROOF_BAND = [(-14.1, 14.1), (9.8, 15.0), (9.7, 18.6), (18.1, 20.4), (26.1, 18.5), (30.2, 14.1), (31.8, 9.3),
             (31.5, 2.6), (29.4, -2.5), (25.3, -6.0), (19.4, -7.3), (10.5, -6.7), (10.4, -2.1), (-4.6, -2.4),
             (-4.4, -9.9), (37.6, -18.3), (40.2, -9.0), (41.7, -1.7), (41.9, 6.5), (41.7, 14.1), (40.0, 21.4),
             (37.6, 28.2), (6.3, 21.5), (-14.1, 20.8)]

DRUM = [(29.4, -2.5), (31.5, 2.6), (31.8, 9.3), (30.2, 14.1), (26.1, 18.5), (18.1, 20.4), (9.7, 18.6),
        (10.5, -6.7), (19.4, -7.3), (25.3, -6.0)]


def draw(h):
    s = h.site(30, 52.19047, -1.70404)
    P = h.part
    q = s.ring
    parts = [
        # Scott's brick body and the 2010 riverside wing, 15 m, with the glazed rooftop band on it to 18 m
        P(q(BODY), 0, 15),
        P(q(ROOF_BAND), 15, 18),
        # the metal-clad drum over the thrust auditorium
        P(q(DRUM), 0, 21),
        # the brick fly tower
        P(q([(10.4, -2.1), (9.8, 15.0), (-5.2, 14.4), (-4.6, -2.4)]), 0, 30),
        # backstage block between the fly tower and the Swan
        P(q([(-4.6, 0.9), (-15.6, 0.6), (-15.9, 10.5), (-5.0, 11.0)]), 0, 20),
        # the viewing tower (36 m, published) and its glazed link
        P(q([(28.8, -32.7), (21.0, -30.7), (22.6, -24.1), (30.6, -26.0)]), 0, 32),
        P(q([(21.0, -30.7), (22.6, -24.1), (30.6, -26.0), (28.8, -32.7)]), 32, 36),
        P(q([(22.6, -24.1), (24.4, -16.8), (32.4, -18.4), (30.6, -26.0)]), 0, 16),
        # colonnade canopy on the gardens front, and the low entrance strip along Waterside
        P(q([(43.0, -4.6), (45.8, -5.0), (46.6, 1.9), (46.6, 10.8), (45.9, 16.6), (43.0, 16.1), (43.6, 10.7),
             (43.5, 1.5)]), 3, 3.5),
        P(q([(22.6, -24.1), (-5.5, -17.5), (-27.4, -13.1), (-26.5, -7.7), (-4.3, -11.0), (24.4, -16.8)]), 0, 4),
        # Waterside: the 1879 wing with its steep slate roof, the brick stair tower, a small gabled range
        P(q([(-5.5, -17.5), (-28.9, -12.8), (-30.9, -22.8), (-7.5, -27.5)]), 0, 15, 5, 'hipped'),
        P(q([(-18.5, -8.6), (-18.3, -2.7), (-26.1, -2.9), (-26.5, -7.7)]), 0, 21),
        P(q([(-19.4, -14.6), (-18.5, -8.6), (-26.5, -7.7), (-27.4, -13.1)]), 4, 13, 5, 'gabled'),
        # the Swan: the 1879 auditorium shell, a gabled hall ending south in a brick drum under a cone
        # (the hall is wider than long here, so its ridge is set to run across, north from the apse)
        P(q([(-27.7, -2.8), (-15.6, -2.7), (-16.0, 13.2), (-27.7, 13.2)]), 0, 23, 7, 'gabled'),
        P(s.circle(-27.7, 5.2, 8.2, 32), 0, 23, 11, 'cone'),
    ]
    parts[-2][6] = 1
    return {
        'o': [q(OUTLINE)],
        'p': parts,
        'v': 300,
        'g': [
            '.........##',
            '.........##',
            '.........##',
            '....####.##',
            '....####.##',
            '.#..####.##',
            '###.####.##',
            '###########',
            '###########',
            '###########',
            '###########',
        ],
    }
