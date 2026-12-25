"""MOCA Cleveland, Museum of Contemporary Art Cleveland, 11400 Euclid Avenue at Mayfield Road, Uptown, Cleveland.
Farshid Moussavi (Farshid Moussavi Architecture, design from FOA), with Westlake Reed Leskosky; built 2010-2012.

One faceted volume clad in mirror-finish black stainless steel, four storeys. It rises from a six-sided base to a
square top.
Measured: the top, from the USGS laser survey of Ohio (2019): a square of 28 m by 28 m, its sides at bearings 73 and
163, parapet 19.9 m above the pavement, and inside it a shallow roof whose ridge reaches 20.9 m. The museum's own page
gives 60 ft (18.3 m) and its Google Arts & Culture story 67 1/2 ft (20.6 m); the survey agrees with the second. The base
is OpenStreetMap way 190818686 (its six main corners); it is centred under the measured top.
The faces, checked on photographs (Wikimedia Commons: from the plaza, from the air over Euclid Avenue, and the bare
steel frame): the east and west sides of the base rise to the east and west edges of the top (trapezoids); the north and
south edges of the top narrow down to the two far points of the base (triangles standing on their tip); each of the
other four base sides rises to one corner of the top (upright triangles). The one at the north-east, by the plaza, is
glass and holds the entrance. Stacked slices draw this.
`along` runs at bearing 75 (east-north-east), `out` at 165 (south, toward Euclid). The frame stands on the building
(41.50894, -81.60475), where the record's pin also stands.
"""

LAT, LON = 41.50894, -81.60475
# Corner of the base, corner of the top, in order round the building; metres in this frame.
SW, NW, N, NE, SE, S = (-15.9, 12.8), (-17.2, -10.8), (-1.9, -18.9), (15.1, -9.9), (14.4, 12.1), (-0.5, 19.2)
TSW, TNW, TNE, TSE = (-14.5, 15.5), (-15.3, -12.4), (12.7, -13.1), (13.5, 14.8)
PAIRS = [(SW, TSW), (NW, TNW), (N, TNW), (N, TNE), (NE, TNE), (SE, TSE), (S, TSE), (S, TSW)]


def draw(h):
    s = h.site(75, LAT, LON)
    top, n = 19.9, 10
    parts = []
    for i in range(n):
        f = (i + 0.5) / n
        ring = [(b[0] + (t[0] - b[0]) * f, b[1] + (t[1] - b[1]) * f) for b, t in PAIRS]
        parts.append(h.part(s.ring(ring), round(top * i / n, 2), round(top * (i + 1) / n, 2), 0, 'flat'))
    # The shallow roof inside the parapet, its ridge running north-south.
    parts.append(h.part(s.ring([(-12.0, -11.5), (10.0, -12.1), (10.7, 13.4), (-11.3, 14.0)]), top, 20.9, 1.0, 'gabled'))
    return {
        'o': [s.ring([SW, NW, N, NE, SE, S])],
        'p': parts,
        # Seen from the plaza, looking south-south-west at the glass triangle with the entrance.
        'v': 200,
        'g': [
            '###########',
            '###########',
            '.#########.',
            '.#########.',
            '..#######..',
            '..#######..',
            '..#######..',
            '...#####...',
        ],
    }
