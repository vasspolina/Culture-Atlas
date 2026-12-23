"""Delfina Foundation, London: 29 and 31 Catherine Place, Victoria (two Edwardian brick townhouses in a terrace;
joined and remodelled by Studio Octopi with Shahira Fahmy Architects, competition 2012, opened 2014).

The record is an arts residency organisation; by the organisation rule it is drawn as the building it occupies, which
it owns and fills: both houses, basement to attic. Nothing else in the terrace is drawn (No. 33 next door, offices
under the same mansard line, belongs to someone else).

Where the houses stand: the foundation's own contact page gives 29/31 Catherine Place, SW1E 6DY. That postcode
(postcodes.io centroid 51.49926, -0.14014) is the north side of the street's east-west arm; the odd numbers 3 to 27
are the terrace on the west side of the north-south arm (OpenStreetMap way 868687653, 'building=terrace',
'3-27'), so 29 and 31 are the first houses round the corner, on the north side of the east-west arm. Esri World
Imagery (zoom 19, an oblique view leaning north-west) shows there a terrace block with a pale lead mansard, a row of
dormers and shutters along its south face and a rooflight at the middle of the western half, which agrees with the
architects' central light shaft. The Studio Octopi photograph (Julien Lanoo, on e-architect) is taken from that
corner: the west-side terrace stands forward on the left. OpenStreetMap maps the block only as one large Bing outline
(way 129705844), so the footprint here is my own, placed from the imagery and the corner node of Catherine Place
(OSM node at 51.4992613, -0.1407392).

The record's pin (51.499, -0.141) is about 40 m south-west, in the west-side terrace; the houses stand at about
51.49933, -0.14058.

Massing from the photograph and the architects' section drawing (e-architect): lower ground floor below a front area
with railings; ground, first and second floors in red brick, four bays, shutters; a white cornice over the second
floor; a slate mansard with four white dormers; chimney stacks on the party walls; at the back, a brick-paved
lower-ground courtyard. Published: two houses, the floor count, about 4,564 sq ft (architects). Estimated: each house
5.6 m wide and 10.5 m deep; cornice 11.2 m, mansard stepping back to a flat top at 15.4 m, stacks to 16.6 m (read
from the section, scaled by the figures in it). The rear courtyard is below ground and not drawn.

Frame: the site is the corner node of Catherine Place; `along` runs east-south-east along the north side of the
street (bearing 115.7, the line of the street's east-west arm), `out` runs south-south-west towards the street, so
the houses lie at negative `out`. The front wall is at out -6, the back wall at -16.5; No. 29 is along 1.5 to 7.1,
No. 31 along 7.1 to 12.7. The imagery leans: the roof shows about 4 m north and 2 m west of the walls' feet, so the
walls are placed south-east of the roof seen there, with the front line about 3 m behind the parked cars (pavement and
front area).
"""

LAT, LON = 51.4992613, -0.1407392   # the corner node of Catherine Place
B = 115.7                           # the east-west arm of the street

A0, A1 = 1.5, 12.7                  # the two houses
AM = (A0 + A1) / 2                  # the party wall between 29 and 31
F, R = -6.0, -16.5                  # front and back walls (out)


def draw(h):
    s = h.site(B, LAT, LON)
    P = h.part
    parts = [
        # brick body: ground, first and second floors, to the cornice
        P(s.box(A0, A1, R, F), 0, 11.2),
        # the mansard, stepping back from the front; the back wall runs up nearly straight
        P(s.box(A0, A1, R + 0.2, F - 0.9), 11.2, 12.7),
        P(s.box(A0, A1, R + 0.4, F - 1.8), 12.7, 14.2),
        P(s.box(A0, A1, R + 0.7, F - 2.8), 14.2, 15.4),
    ]
    # chimney stacks on the party walls (photograph: at both ends and between the houses)
    for a in (A0 + 0.5, AM, A1 - 0.5):
        parts.append(P(s.box(a - 0.5, a + 0.5, F - 6.2, F - 3.4), 14.2, 16.6))
    # the central rooflight over the light shaft (imagery, section)
    parts.append(P(s.box(AM - 3.4, AM - 1.6, F - 6.0, F - 4.0), 15.4, 16.0))
    return {
        'o': [s.box(A0, A1, R, F)],
        'p': parts,
        'v': 26,
        'g': [
            '#....#....#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.##.#.##',
            '###########',
        ],
    }
