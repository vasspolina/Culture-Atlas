"""Museum of Fine Arts, Houston: the Caroline Wiess Law Building (William Ward Watkin, 1924, wings 1926; Cullinan Hall,
Ludwig Mies van der Rohe, 1958; Brown Pavilion, Mies, 1974).

The record's pin stands on the Law Building, the museum's first building, at 1001 Bissonnet (the Beck and Kinder
buildings across Main Street and Bissonnet are not drawn here). OpenStreetMap outlines it well (way 45776272, checked
against Esri aerial imagery) but gives it no height. The whole plan is one fan: the curved Bissonnet front, the Watkin
front on the south lawn and both side walls all fit circles and radii about one centre (about 135 m and 64 m), which
Mies took from the angle of Watkin's two wings. Here the mapped outline stands at 10 m (the stone wings). On it: the
Watkin centre block, its six-column front on the south lawn, with the low green-tiled roof seen in the photographs;
Cullinan Hall filling the court between the wings; Brown Pavilion, the outer curved band on Bissonnet, a stone base
under a storey of glass; and the six steel roof girders, which run radially across the fan roof in the aerial view and
rise above the roof line in street photographs (Wikimedia Commons: the Bissonnet front seen across the street, and the
Watkin front across the south lawn).
Published: Cullinan Hall's 30 ft (9.1 m) ceiling and the dates. Estimated: the Bissonnet front about 11.5 m (from cars
in the photographs), the girders 1.5 m above it, the Watkin wings 10 m, its centre block 11.5 m to the cornice and
13.5 m to the tiled ridge; where the wings and the 1958/1974 joint lie comes from the aerial view.
The site is set at the fan's centre, south-south-west of the building: `along` runs out from it on the fan's axis,
bearing 17 (north-north-east, towards Bissonnet); `out` runs square to it, east-south-east. Positions are given as a
bearing from the centre and a radius in metres.
"""
import math

C_LAT, C_LON = 29.72563 - 95.06 / 111320, -95.39041 - 34.79 / (math.cos(math.radians(29.72563)) * 111320)
AXIS = 17.0
R_IN, R_OUT = 64.3, 134.9       # the Watkin front, the Bissonnet front
WEST, EAST = -2.8, 37.1         # bearings of the two side walls


def draw(h):
    s = h.site(AXIS, C_LAT, C_LON)
    part = h.part

    def pol(b, r):
        t = math.radians(b - AXIS)
        return (r * math.cos(t), r * math.sin(t))

    def sector(r0, r1, b0, b1, n=None):
        n = n or max(2, int(abs(b1 - b0) / 1.5))
        return s.arc(0, 0, r0, r1, b0 - AXIS, b1 - AXIS, n)

    def quad(pts):
        return s.ring([pol(b, r) for b, r in pts])

    # The outline as OpenStreetMap maps it (way 45776272), in [lon, lat].
    o = [[-95.3908380, 29.7259864], [-95.3907414, 29.7259864], [-95.3906522, 29.7259828], [-95.3905682, 29.7259748],
         [-95.3904949, 29.7259638], [-95.3904549, 29.7259563], [-95.3904136, 29.7259476], [-95.3903609, 29.7259346],
         [-95.3902948, 29.7259159], [-95.3902391, 29.7258963], [-95.3902099, 29.7258861], [-95.3901259, 29.7258507],
         [-95.3901186, 29.7258476], [-95.3900590, 29.7258181], [-95.3899950, 29.7257833], [-95.3899300, 29.7257439],
         [-95.3899424, 29.7257281], [-95.3900629, 29.7255750], [-95.3900763, 29.7255580], [-95.3901220, 29.7255855],
         [-95.3901700, 29.7255236], [-95.3901329, 29.7255029], [-95.3902265, 29.7253852], [-95.3902422, 29.7253940],
         [-95.3903675, 29.7252375], [-95.3904473, 29.7252861], [-95.3906937, 29.7253521], [-95.3907998, 29.7253521],
         [-95.3908011, 29.7255500], [-95.3908121, 29.7255500], [-95.3908121, 29.7256838], [-95.3908019, 29.7256840],
         [-95.3908020, 29.7257004], [-95.3907784, 29.7257006], [-95.3907785, 29.7257600], [-95.3908351, 29.7257604],
         [-95.3908351, 29.7257799], [-95.3908377, 29.7259636], [-95.3908380, 29.7259864]]
    p = [part(o, 0, 10.0)]
    # Watkin's wings, west and east, reaching north from the south front (stone, about 10 m).
    p.append(part(sector(R_IN, 103.0, WEST, 6.6), 0, 10.0))
    p.append(part(sector(R_IN, 101.6, 28.8, EAST), 0, 10.0))
    # Watkin's centre block: a straight front with the six Ionic columns, and its low green-tiled roof.
    p.append(part(quad([(6.6, 64.6), (28.8, 64.8), (28.8, 79.0), (6.6, 79.0)]), 0, 11.5))
    p.append(part(quad([(9.6, 66.5), (25.8, 66.5), (25.8, 77.5), (9.6, 77.5)]), 11.5, 13.5, 2.0, 'hipped'))
    # Cullinan Hall (1958), the fan-shaped hall in the court between the wings.
    p.append(part(sector(79.0, 106.5, 6.6, 28.8), 0, 11.5))
    p.append(part(sector(101.6, 106.5, 28.8, 34.8), 0, 11.5))
    # Brown Pavilion (1974), the outer band on Bissonnet: a stone base under a storey of glass, one roof with the hall.
    p.append(part(sector(106.5, R_OUT, WEST, 34.8, 26), 0, 11.5))
    p.append(part(sector(109.9, R_OUT, 34.8, EAST, 2), 0, 11.5))
    # The six steel girders across the roof, radial, standing above it; the two outer ones over Brown Pavilion only.
    for b, r0 in ((-0.7, 103.0), (6.4, 80.0), (13.5, 80.0), (20.6, 80.0), (27.7, 80.0), (34.5, 106.5)):
        p.append(part(sector(r0, R_OUT, b - 0.3, b + 0.3, 1), 11.5, 13.0))
    # Its mark: the Bissonnet front, girder ends above the roof, the glass storey over the stone base.
    mark = ['.#...#...#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#######.#.#',
            '#######.#.#',
            '###########']
    # Seen from Bissonnet Street, looking south-south-west at the curved glass front.
    return {'o': [o], 'p': p, 'v': 197, 'g': mark}
