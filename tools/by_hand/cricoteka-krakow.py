"""Cricoteka, Nadwiślańska 2-4, Kraków (IQ2 Konsorcjum: nsMoonStudio and Wizja, 2014; the Podgórze tram power
station beneath it, 1900).

A long box clad in rusted steel mesh, held up by two legs, bridging over the brick halls of the old power station on
the Vistula embankment. In plan it is two spans that start together at the south-west leg and open into a V towards the
north-east: one runs along the river, the other along Nadwiślańska Street. The roof is one flat plane.

Sources: OpenStreetMap's mapping of the site (way 294258929 and its building parts, fetched December 2026), whose rings
are used as they are; the architects' north (river) elevation and plans on ArchDaily; photographs by Iñigo Bujedo
Aguirre (face-on from across the river, and from the north-east) and Wojciech Kryński (from the boulevard below the
flood wall); the competition model. Published: the footprint (1640 m2), floor area (3567 m2), five storeys above
ground. Estimated from the elevation, scaled by the two legs (14 and 22.5 m wide, as OpenStreetMap maps them): the roof
at 21 m (OpenStreetMap says 18), the bridge's underside at 13 m, the old halls' eaves at about 6 m and ridges at about
10.5 m, the power station chimney at about 28 m (OpenStreetMap says 24; in the elevation and photographs it stands
well above the roof). The mirrored, faceted soffit under the bridge is left out.

Positions are OpenStreetMap's [lon, lat]; the chimney's frame `s` runs along the river face (bearing 52), `out` towards
the street.
"""

OUTLINE = [[19.9508732, 50.0470468], [19.9508349, 50.0470982], [19.9507939, 50.0471535], [19.9511034, 50.0473554],
           [19.9511788, 50.0473913], [19.9511726, 50.0473992], [19.951226, 50.047427], [19.9512755, 50.0474373],
           [19.9514676, 50.0475287], [19.9516225, 50.0476017], [19.951674, 50.0475605], [19.9517325, 50.0475137],
           [19.9517277, 50.0475114], [19.9517597, 50.0474631], [19.9516969, 50.0474458], [19.9516982, 50.0474436],
           [19.9516209, 50.0474236], [19.9516042, 50.0474515], [19.9515508, 50.0474256], [19.9515684, 50.0473961],
           [19.9515982, 50.0474038], [19.9516123, 50.0473822], [19.9516173, 50.0473744], [19.9516729, 50.0472865],
           [19.9516837, 50.0472693], [19.9516857, 50.0472662], [19.9513454, 50.0471793], [19.9513434, 50.0471824],
           [19.9511578, 50.0471351], [19.9508732, 50.0470468]]

# The legs: the broad one at the south-west end (stair and lift core with the entrance), the narrower one at the
# north-east end of the river span, and the thin wall that carries the street span's north-east end.
LEG_SW = [[19.9508349, 50.0470982], [19.9508711, 50.0470496], [19.9508732, 50.0470468], [19.9511578, 50.0471351],
          [19.9511198, 50.0471867], [19.9508349, 50.0470982]]
LEG_NE = [[19.9514676, 50.0475287], [19.9515161, 50.0474866], [19.951674, 50.0475605], [19.9516225, 50.0476017],
          [19.9514676, 50.0475287]]
LEG_STREET = [[19.9515977, 50.0473784], [19.9516123, 50.0473822], [19.9516837, 50.0472693], [19.9516706, 50.0472658],
              [19.9515977, 50.0473784]]
# The two spans, as one ring with the notch of the V between them.
BRIDGE = [[19.9508349, 50.0470982], [19.9507939, 50.0471535], [19.9511034, 50.0473554], [19.9511788, 50.0473913],
          [19.9514676, 50.0475287], [19.9515161, 50.0474866], [19.951674, 50.0475605], [19.9517325, 50.0475137],
          [19.9517277, 50.0475114], [19.9516042, 50.0474515], [19.9515508, 50.0474256], [19.9512855, 50.0472973],
          [19.9515814, 50.0473742], [19.9515977, 50.0473784], [19.9516706, 50.0472658], [19.9511578, 50.0471351],
          [19.9511198, 50.0471867], [19.9508349, 50.0470982]]
# The old power station: the hall along the street, the double hall towards the river (two skillion halves meeting at a
# ridge), a low gabled annex round the chimney and a one-storey link.
HALL_STREET = [[19.9516857, 50.0472662], [19.9513454, 50.0471793], [19.9512632, 50.0472839], [19.9515858, 50.0473669],
               [19.9516173, 50.0473744], [19.9516729, 50.0472865], [19.9516837, 50.0472693], [19.9516857, 50.0472662]]
HALL_RIVER_N = [[19.9515484, 50.0474297], [19.9515163, 50.0474839], [19.951435, 50.0474648], [19.951432, 50.0474697],
                [19.9512755, 50.0474373], [19.951226, 50.047427], [19.9511726, 50.0473992], [19.9511788, 50.0473913],
                [19.9512089, 50.047353], [19.9515484, 50.0474297]]
HALL_RIVER_S = [[19.9515484, 50.0474297], [19.9515508, 50.0474256], [19.9515684, 50.0473961], [19.9515814, 50.0473742],
                [19.9515858, 50.0473669], [19.9512632, 50.0472839], [19.9512089, 50.047353], [19.9515484, 50.0474297]]
ANNEX = [[19.9515861, 50.0474816], [19.9516042, 50.0474515], [19.9516209, 50.0474236], [19.9516982, 50.0474436],
         [19.9516969, 50.0474458], [19.9517597, 50.0474631], [19.9517277, 50.0475114], [19.9517224, 50.0475188],
         [19.9515861, 50.0474816]]
LINK = [[19.9515684, 50.0473961], [19.9515982, 50.0474038], [19.9516123, 50.0473822], [19.9515977, 50.0473784],
        [19.9515814, 50.0473742], [19.9515684, 50.0473961]]

TOP, UNDER = 21.0, 13.0


def draw(h):
    part = h.part
    p = []
    for leg in (LEG_SW, LEG_NE, LEG_STREET):
        p.append(part(leg, 0, TOP))
    p.append(part(BRIDGE, UNDER, TOP))
    p.append(part(HALL_STREET, 0, 10.5, 4.3, 'gabled'))
    p.append([[HALL_RIVER_N], 0, 10.5, 4.3, 'skillion', 340, 0])
    p.append([[HALL_RIVER_S], 0, 10.5, 4.3, 'skillion', 160, 0])
    p.append(part(ANNEX, 0, 5.3, 2.1, 'gabled'))
    p.append(part(LINK, 0, 3.2))
    # The power station's brick chimney, in the annex's yard, standing above the bridge.
    s = h.site(52, 50.0474399, 19.9516305)
    p.append(part(s.circle(0, 0, 1.7, 16), 0, 18.0))
    p.append(part(s.circle(0, 0, 1.4, 16), 18.0, 26.5))
    p.append(part(s.circle(0, 0, 1.8, 16), 26.5, 28.0))
    # Its mark: the river front, the box on its two legs (the narrower to the north-east, the chimney behind it) and
    # the old hall standing in the opening.
    mark = ['.#.........',
            '.#.........',
            '###########',
            '###########',
            '###########',
            '##......###',
            '##..##..###',
            '##.####.###',
            '##.####.###',
            '##.####.###']
    # Seen from across the Vistula: the river front faces north-west, so the camera looks south-east.
    return {'o': [OUTLINE], 'p': p, 'v': 142, 'g': mark}
