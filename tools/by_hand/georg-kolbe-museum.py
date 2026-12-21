"""Georg Kolbe Museum, Sensburger Allee 25/26, Berlin-Westend: Georg Kolbe's studio house and the house beside it
(Ernst Rentsch with Paul Linder, 1928-29; extension by AGP, 1995-96, where the war-damaged workshop wing stood;
studio restored 2015-16, the neighbouring house, now the museum's café and library, restored 2020-21).

Sources: the German Wikipedia article and the museum's architecture page (two cubic brick buildings with ribbon
windows round a sculpture garden; the extension on three floors), the photographs on Wikimedia Commons of the street
side in 1928 and 2016 and of the sculpture court in 2016, Esri aerial imagery, and OpenStreetMap's outlines (way
72509827, the studio house with its extension, and way 119731047, no. 26), which match the aerial view and are
kept as they are. No heights are published: all are estimated from the photographs, about 9.5 m for the two-storey
brick cube on the street, about 9 m for the studio wing behind it whose tall windows face the sculpture court,
about 8.5 m for the west wing, 3.8 m for the low entrance wing beside the cube, and about 7 m for the two-storey
house at no. 26 (OpenStreetMap: 2 levels).

`along` runs north (bearing 10, with the walls), from the sculpture court towards Sensburger Allee; `out` runs east,
towards no. 26. The street front of the studio house is at along = 5.1.
"""


def draw(h):
    s = h.site(10, 52.509937, 13.254902)
    part = h.part
    p = []
    # The studio house: the brick cube on the street, the studio wing behind it, the narrow link and the west wing,
    # which stand round a slot open to the street.
    p.append(part(s.box(-5.0, 5.1, -7.0, 5.4), 0, 9.5))
    p.append(part(s.box(-14.9, -5.0, -7.0, 5.4), 0, 9.0))
    p.append(part(s.box(-14.9, -6.0, -12.0, -7.0), 0, 9.0))
    p.append(part(s.box(-14.9, 5.1, -21.9, -12.0), 0, 8.5))
    # The low entrance wing against the cube's east side, flush with the street front.
    p.append(part(s.box(-3.4, 5.1, 5.4, 7.0), 0, 3.8))
    # No. 26, the second house across the garden, now the café and library.
    p.append(part(s.box(-17.7, -2.4, 24.1, 32.5), 0, 7.0))
    studio = s.ring([(-14.9, -21.9), (5.1, -21.9), (5.1, -12.0), (-6.0, -12.0), (-6.0, -7.0), (5.1, -7.0), (5.1, 7.0),
                     (-3.4, 7.0), (-3.4, 5.4), (-14.9, 5.4)])
    house = s.box(-17.7, -2.4, 24.1, 32.5)
    # The mark: the brick cube with its ribbon window, the low entrance wing and the garden wall beside it.
    mark = ['....#######',
            '....#######',
            '....#.....#',
            '....#######',
            '....#######',
            '#######...#',
            '#######...#',
            '##.########',
            '##.########']
    # Seen from Sensburger Allee, as in the photographs of 1928 and 2016: the camera looks south-southwest.
    return {'o': [studio, house], 'p': p, 'v': 200, 'g': mark}
