"""National Museum of Unity, Aleshinloye, Ibadan (Frank Mbanefo; built by 1992, opened to the public in 2002, both as the
Canadian Centre for Architecture gives them in "Weaving Modernity and Tradition").

From a satellite picture of June 2025 (Esri), OpenStreetMap's outline, which it matches, two photographs from the gate
(gazettengr.com and connectciti.com) and one under the entrance canopy (aroundus.com). The museum is a low
building of octagons: eight-sided pavilions with sloping roofs open in the middle, joined by flat-roofed halls about a
small square court; a covered drive leads to an eight-sided auditorium at the north-east, and a second long building with
two open wells stands at the south-west.

Measured on the satellite picture: every plan position and width (the pavilions about 19 m across). Estimated: all heights;
the gate photographs show only a low building with a deep plain band, higher at the auditorium than over the drive.
`along` runs north-east on the building's axis (bearing 55), `out` south-east; the axis is at out = 1.6.
"""
import math


def draw(h):
    s = h.site(55, 7.384937, 3.868776)
    part = h.part
    p = []

    def octagon(a, o, r):
        return s.ring([(a + r * math.cos(math.radians(22.5 + 45 * i)), o + r * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)])

    def pavilion(a, o, r, eave, well=2.6):
        """Walls, a roof rising inwards in steps, and the raised rim of the opening at its middle."""
        p.append(part(octagon(a, o, r), 0, eave))
        for k in (0.80, 0.60):
            p.append(part(octagon(a, o, r * k), eave, eave + (1 - k) * 2.2))
        for d in (22.5, 202.5):
            p.append(part(s.arc(a, o, well, r * 0.42, d, d + 180, 4), eave + 0.88, eave + 1.5))

    # The halls: a wide one to the north-east, one to the south-west, and the links on either side of the court.
    p.append(part(s.box(-6, 25.3, -8.6, 11.8), 0, 5.0))
    p.append(part(s.box(-4, 9, -14.6, 17.8), 0, 4.7))
    p.append(part(s.box(-48, -30.6, -9.2, 12.6), 0, 4.8))
    p.append(part(s.box(-31, -18, -14.4, 17.6), 0, 4.7))
    p.append(part(octagon(2.0, 1.6, 3.4), 0, 5.5))                         # the rim of the opening over the main hall
    # The four lower pavilions at the ends, and the three higher ones about the court.
    for a, o in ((17.0, -12.4), (17.0, 15.8), (-39.3, -12.2), (-39.3, 16.0)):
        pavilion(a, o, 10.2, 4.8)
    for a, o in ((-11.6, -12.7), (-25.8, 1.6), (-11.6, 16.2)):
        pavilion(a, o, 10.2, 5.4)
    # The covered drive and the auditorium with the lower rooms wrapped round its far side.
    p.append(part(s.box(25.3, 48, -6.4, 7.6), 3.4, 4.4))
    for a in (30, 36, 42):
        for o in (-5.8, 6.4):
            p.append(part(s.box(a - 0.3, a + 0.3, o, o + 0.6), 0, 3.4))
    p.append(part(s.arc(57.8, 0.2, 9.0, 15.8, -62, 62, 5), 0, 3.8))
    p.append(part(octagon(57.8, 0.2, 10.8), 0, 8.0, 2.0, 'pyramidal'))
    # The second building: two octagons run together, each with an open well.
    c = 9.8 * math.tan(math.radians(22.5))
    body = [(-78, -9.2 - c), (-78, 12.3 + c), (-68 - c, 22.1), (-68 + c, 22.1), (-58.2, 12.3 + c), (-58.2, -9.2 - c), (-68 + c, -19), (-68 - c, -19)]
    p.append(part(s.ring(body), 0, 4.8))
    p.append(part(octagon(-68, -9.2, 4.4), 4.8, 5.5))
    p.append(part(octagon(-68, 12.3, 4.4), 4.8, 5.5))
    p.append(part(s.box(-58.2, -48, 0.4, 3.2), 0, 3.2))                    # the covered way to it
    outline = [(-49.5, -8), (-43.3, -21.6), (-35.3, -21.6), (-30, -15), (-15.8, -22.1), (-7.4, -22.1), (-2, -14.8), (7.6, -16.5), (13, -21.8),
               (21, -21.8), (26.4, -16.4), (26.4, -6.4), (48, -6.4), (53.4, -9.8), (62, -13.5), (73.5, -4), (73.5, 4), (62, 13.8), (53.4, 10.2),
               (48, 7.6), (26.4, 7.6), (26.4, 19.8), (21, 25.2), (13, 25.2), (7.6, 19.8), (-2, 18), (-7.4, 25.6), (-15.8, 25.6), (-21, 18),
               (-30, 18), (-35.3, 25.4), (-43.3, 25.4), (-49.5, 19.8)]
    mark = ['..###.###..',
            '.#########.',
            '.##.###.##.',
            '.####.####.',
            '..##...##..',
            '.####.####.',
            '.##.###.##.',
            '.#########.',
            '..###.###..']
    return {'o': [s.ring(outline), s.ring(body)], 'p': p, 'v': 145, 'g': mark}
