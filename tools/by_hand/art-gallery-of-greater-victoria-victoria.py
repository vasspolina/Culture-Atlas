"""Art Gallery of Greater Victoria, 1040 Moss Street, Victoria (Spencer Mansion "Gyppeswyk", William Ridgeway Wilson,
1889; modernist exhibition galleries added in phases 1955-1978).

Sources: the gallery's Wikipedia article (dates, architect, belvedere on the mansion); Wikimedia Commons photographs
"Art Gallery of Greater Victoria 01 (20479023876).jpg" (the concrete entrance canopy and the low brick and concrete
galleries) and "Victoria Art Gallery front ... panoramio.jpg" (the canopy with the mansion behind it: hipped roof,
gabled bays, a domed cupola, tall brick chimneys); Esri satellite imagery; the OpenStreetMap footprint (way 1280087704,
from Microsoft's building footprints), which matches the imagery and is kept as the outline. The planned Moss Street
expansion was postponed and never built, so the complex is drawn as it stands.
No heights are published: all are estimated from the photographs (galleries about 6 m, a raised clerestory strip 8.5 m,
the mansion's eaves about 9 m, ridge 15 m, cupola 18 m). Plan positions come from the footprint and the imagery.
`along` runs north-northeast (bearing 12), with Moss Street; `out` runs east-southeast toward the street. The galleries
fill along -34..27 at out -12..13; the mansion stands to the north-west, at along 4..27, out -41..-14.
"""


def draw(h):
    s = h.site(12)
    part = h.part
    p = []
    # The exhibition galleries: a long low block with a raised clerestory strip on its west side.
    p.append(part(s.ring([(-33.2, -10.2), (-34.3, -2.0), (-33.8, 9.9), (-20.8, 8.6), (-19.6, 15.5), (-6.8, 13.3),
                          (-7.2, 11.0), (15.0, 12.0), (15.0, -12.5), (6.5, -13.7), (3.1, -11.0)]), 0, 5.5))
    p.append(part(s.box(-18, 13, -11.5, -4.5), 5.5, 8.5))
    p.append(part(s.box(-4, 8, 1, 7), 5.5, 7.0))
    # The north galleries and lobby by the entrance, with the skylit hall.
    p.append(part(s.ring([(15.0, 12.0), (27.4, 12.5), (26.1, 0.0), (30.4, -0.7), (28.5, -11.6), (25.1, -11.1),
                          (24.4, -13.0), (15.0, -12.5)]), 0, 6.0))
    p.append(part(s.box(17, 27, -12, -3), 6.0, 7.5))
    # The concrete entrance canopy facing Moss Street.
    p.append(part(s.box(14, 27, 9, 15.5), 2.9, 3.8))
    for a in (15, 20, 25.5):
        p.append(part(s.box(a - 0.3, a + 0.3, 14.6, 15.2), 0, 2.9))
    # The connecting wing between galleries and mansion.
    p.append(part(s.box(4, 20, -16, -11.5), 0, 4.5))
    # Spencer Mansion: two storeys and an attic under a hipped roof, gabled bays, a domed cupola, brick chimneys.
    p.append(part(s.box(7, 24, -35, -16), 0, 15.0, 6.0, 'hipped'))
    p.append(part(s.box(9, 17, -41, -34), 0, 12.5, 4.5, 'gabled'))
    p.append(part(s.box(24, 27.5, -30, -21), 0, 12.0, 4.0, 'gabled'))
    p.append(part(s.box(4, 7.5, -27, -19), 0, 12.0, 4.0, 'gabled'))
    p.append(part(s.box(14.0, 17.0, -27.0, -24.0), 15.0, 18.0, 1.4, 'dome'))
    p.append(part(s.box(10.0, 11.0, -21.0, -20.0), 11.0, 17.0))
    p.append(part(s.box(21.0, 22.0, -31.0, -30.0), 11.0, 17.0))
    # The ground the complex covers: OpenStreetMap's footprint (way 1280087704).
    o = [[-123.3478608, 48.4216217], [-123.3477543, 48.4215965], [-123.3475963, 48.4215781], [-123.3475773, 48.421695],
         [-123.3474819, 48.4216925], [-123.3474749, 48.4218098], [-123.3475071, 48.4218106], [-123.3473896, 48.4221117],
         [-123.3475582, 48.4221235], [-123.3475559, 48.4221626], [-123.3477059, 48.4221665], [-123.3477078, 48.4221353],
         [-123.347763, 48.4221368], [-123.3477614, 48.4221644], [-123.3481176, 48.4221737], [-123.3481225, 48.4220904],
         [-123.3480528, 48.4220863], [-123.3480654, 48.4219836], [-123.3477949, 48.4219766], [-123.3477932, 48.4220055],
         [-123.3477591, 48.4220065], [-123.3478608, 48.4216217]]
    # Its mark: the mansion's cupola and hipped roof rising behind the low flat gallery and its canopy.
    mark = ['.......#...',
            '......###..',
            '..#...#.#.#',
            '..#######.#',
            '.#########.',
            '###########',
            '.#.......#.',
            '###########',
            '#.#..#..#..',
            '#.#..#..#..',
            '###########']
    # Seen from Moss Street: the camera looks west-northwest at the entrance canopy, the mansion behind on the right.
    return {'o': [o], 'p': p, 'v': 282, 'g': mark}
