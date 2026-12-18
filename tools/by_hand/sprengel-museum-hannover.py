"""Sprengel Museum Hannover, Kurt-Schwitters-Platz, Hanover (Peter and Ursula Trint with Dieter Quast, 1979, second
phase 1992; extension by Meili & Peter, Zurich, 2015).

A long, low museum on the north-east shore of the Maschsee, running north-north-west to south-south-east beside the
Rudolf-von-Bennigsen-Ufer. The 1979 and 1992 building: white-clad volumes over a glazed ground floor, with the
Museumsstrasse under a glass roof down its spine, roof lanterns over the galleries on the east side, cobbled earth
banks against its west front, and the entrance at the north end on Kurt-Schwitters-Platz. At the south end stands the
2015 extension, a sharp anthracite concrete box with a polished band and two large corner windows, floating over a
glazed ground storey set well back.

Sources. OpenStreetMap: way 560955703 (named Sprengel Museum Hannover, wikidata Q510144), the outline kept here as
mapped, and its building:part ways 590239749 to 590239754, 392072461 and 1556264077 to 1556264096. The mapped footprint
lines up with the roofs in Esri World Imagery. Wikimedia Commons photographs: the west front from the road
("Sprengelmuseum Panorama"), the entrance from Kurt-Schwitters-Platz (two views), the white volumes with their concrete
towers ("Sprengel Museum facade Hanover Germany"), and the extension from the south-west and from the south-east
("Sprengel Museum Rudolf-von-Bennigsen-Ufer", "Sprengel Museum extension building ... 01", "Sprengel Museum Extension -
back view"). Published: floor areas only (9,337 m2 in 1979; 2,428 m2 in 1992; 5,250 m2 in 2015), and for the
extension a basement, ground floor and upper floor, the upper floor cantilevered on three sides (Werner Sobek). No
height is published. The old building's heights are those OpenStreetMap's mappers give (12 m to the west half and the
glass roof of the Museumsstrasse, 8 m to the east galleries, 3 m to the banks, 6 to 10 m round the entrance); the
lanterns are estimated from the aerial view. The extension is mapped at 10 m, which the photographs show is too low:
here its glazed base stands to 4.5 m, set back 2.5 m, and the box above it to 15.5 m, estimated from the concrete
pour bands (3.5 m each, Baunetz Wissen) counted in the photographs.

`along` runs south-south-east (bearing 155) from the north end towards the extension; `out` runs west-south-west,
towards the road and the lake. The frame is set at the pin, which lies on the building.
"""


def draw(h):
    s = h.site(155, 52.36263, 9.7403)
    part = h.part
    p = []

    outline = s.ring([(-123.1, -22.0), (-123.1, -35.3), (-120.4, -35.3), (-120.3, -36.8), (-93.1, -36.7),
                      (-93.1, -42.7), (-92.9, -42.7), (-92.9, -46.2), (-77.7, -46.3), (-77.7, -42.7),
                      (-47.7, -42.8), (-47.6, -23.6), (25.0, -23.4), (28.2, -24.8), (32.8, -8.0), (28.9, -7.9),
                      (33.5, 11.9), (35.1, 11.9), (35.1, 9.6), (110.4, 9.7), (110.4, 33.9), (35.2, 33.8),
                      (35.1, 23.6), (-25.3, 23.6), (-25.3, 26.0), (-27.7, 26.0), (-27.7, 23.6), (-73.3, 23.6),
                      (-74.3, 24.6), (-95.3, 24.6), (-95.3, -1.3), (-94.5, -1.3), (-94.5, -3.6), (-116.3, -3.7),
                      (-116.3, -16.6), (-116.1, -18.3), (-112.1, -18.4), (-112.1, -22.1)])

    def mapped(pts, base, top, roof=0, shape=''):
        p.append(part(s.ring(pts), base, top, roof, shape))

    # The cobbled banks against the west front.
    mapped([(13.9, 20.1), (35.1, 20.0), (35.1, 23.6), (-73.3, 23.6), (-74.3, 24.6), (-95.3, 24.6), (-95.3, 23.6),
            (-93.0, 23.5), (-92.9, -3.6), (-80.5, -3.6), (-63.8, 13.2), (13.9, 13.7)], 0, 3.0)
    # The east galleries and the north-east wing, lower, at 8 m.
    mapped([(28.9, -7.9), (33.5, 11.9), (35.1, 11.9), (35.1, 13.6), (13.9, 13.5), (13.7, -8.2), (-54.5, -8.3),
            (-54.6, -22.3), (-123.1, -22.0), (-123.1, -35.3), (-120.4, -35.3), (-120.4, -35.0), (-93.1, -35.3),
            (-93.1, -42.7), (-47.7, -42.8), (-47.6, -23.6), (25.0, -23.4)], 0, 8.0)
    # The west half, with the wing that turns at the north end, at 12 m.
    mapped([(-116.3, -3.7), (-116.3, -16.6), (-116.1, -18.3), (-54.5, -18.2), (-54.4, -4.2), (13.7, -4.1),
            (13.9, 13.7), (-63.4, 13.6), (-80.5, -3.6)], 0, 12.0)
    # The glass roof of the Museumsstrasse, in two runs.
    mapped([(-54.5, -18.2), (-112.1, -18.2), (-112.1, -22.3), (-54.6, -22.3)], 0, 13.0, 1.5, 'skillion')
    mapped([(13.7, -4.1), (-54.4, -4.2), (-54.5, -8.3), (13.7, -8.2)], 0, 13.0, 1.5, 'skillion')
    # Round the entrance at the north end; the last, a low block where the old building meets the extension.
    mapped([(-93.0, 23.5), (-93.0, 19.9), (-77.6, 20.1), (-77.6, 23.6)], 0, 10.0)
    mapped([(-95.3, 24.6), (-95.3, 23.6), (-73.3, 23.6), (-74.3, 24.6)], 0, 10.0)
    mapped([(-64.9, 15.2), (-69.8, 20.2), (-95.3, 20.1), (-95.3, -1.3), (-81.5, -1.4)], 0, 6.0)
    mapped([(-81.5, -1.4), (-80.5, -3.6), (-63.8, 13.2), (-65.7, 15.2)], 0, 7.0)
    mapped([(-94.5, -3.6), (-94.5, -0.8), (-81.7, -0.9), (-80.5, -3.6)], 0, 7.0)
    mapped([(-120.4, -35.3), (-120.3, -36.8), (-93.1, -36.7), (-93.1, -35.3)], 0, 8.0)
    mapped([(35.1, 13.6), (35.1, 20.0), (13.9, 20.1), (13.9, 13.5)], 0, 7.0)

    # Lanterns over the east galleries, and the group over the north-east wing.
    for a in range(-48, 14, 9):
        p.append(part(s.box(a, a + 6, -20, -11), 8.0, 9.6))
    for a in (-104, -96, -88):
        for o in (-33.5, -27.5):
            p.append(part(s.box(a, a + 6, o, o + 4.5), 8.0, 9.4))

    # The 2015 extension: the glazed ground storey set back, the concrete box over it, its roof lights.
    p.append(part(s.box(36.0, 107.9, 12.2, 31.4), 0, 4.5))
    p.append(part(s.box(35.1, 110.4, 9.7, 33.9), 4.5, 15.5))
    for a in (40, 57, 74, 91):
        for o0, o1 in ((13.5, 20.5), (23.0, 30.0)):
            p.append(part(s.box(a, a + 12, o0, o1), 15.5, 16.4))

    # Its mark: the dark box floating on its glazed base beside the long, low old museum.
    mark = ['......#####',
            '......#####',
            '......#####',
            '......#####',
            '###########',
            '###########',
            '#.#.#.#####',
            '#.#.#..###.']
    # From the road by the lake, south-west of the extension: its south and west faces, the old museum behind.
    return {'o': [outline], 'p': p, 'v': 20, 'g': mark}
