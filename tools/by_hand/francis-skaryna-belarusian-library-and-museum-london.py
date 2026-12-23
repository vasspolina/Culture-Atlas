"""Francis Skaryna Belarusian Library and Museum, 37 Holden Road, North Finchley, London N12 8HS. An Edwardian house
(about 1905-1910, builder unknown) bought for the library by a fundraising campaign of 1969 and opened on 15 May
1971. The charitable trust owns the whole house; the library, archive and the one museum room fill it, with one
flat in it let out (organisation rule: it has a building of its own, so it is drawn).

The house is the western half of a semi-detached pair on the south side of Holden Road, facing north, opposite
Marian House and the timber church of St Cyril of Turau. Red brick ground floor, pebble-dashed first floor, a tiled
roof; on its free west side a front gable with mock half-timbering over a two-storey bay, the gable roof running
back from the street; on the east side, by the party wall, the front door in a recessed porch under a red timber
canopy with a jettied first-floor window above it.

Sources: Wikipedia (history; coordinates 51.6162, -0.1848, which fall on Marian House across the road); the
library's site (address); propertypassport.uk (37 Holden Road, UPRN 200199262, and the other addresses of
postcode N12 8HS: 27, 29, 33, 35 and 41 Lily Court); postcodes.io (N12 8HS centroid 51.61613, -0.18478, on this row);
Barnet Post, Jan 2022 (the church is just opposite the library). Photograph seen: Wikimedia Commons
"Belarusian library London.jpg" (the front, door numbered 37, from the north-east). Aerial seen: Esri World Imagery
at zoom 19. OpenStreetMap maps no building on this side of Holden Road, so the outline is drawn from the aerial.

Which pair is No. 37 is an estimate: the row opposite Marian House holds three hipped-roof pairs, about 13 m wide
each, between a larger grey block on the west (taken to be Lily Court, No. 41) and No. 27 further east; numbers
rise westward (No. 47, Minerva Court, is west of the railway), and the photograph shows No. 37 as the west half of
its pair with a gap to the next house west. So No. 37 is taken as the west half of the westernmost pair,
51.61614, -0.18502. It may be one pair (about 13 m) further east. All heights are estimated from the photograph:
eaves 5.6 m, gable ridge 9.5 m, ground-floor bay 3.2 m. Plan from the aerial: the pair 12.9 by 12.9 m, the half 6.5 m wide.

Frame: origin at the north-west front corner of the pair; along runs east (bearing 90) along the Holden Road front;
out runs south, into the house.
"""

BEARING = 90
LAT, LON = 51.616195, -0.185075   # north-west corner of the pair, from the aerial
W = 6.5        # the half's width
D = 12.9       # depth front to back, from the aerial
EAVE = 5.6
RIDGE = 9.5


def draw(h):
    s = h.site(BEARING, LAT, LON)
    P = h.part
    p = [
        # the gabled west wing, its ridge running back from the street, with the half-timbered gable to the front
        P(s.box(0.0, 4.4, 0.0, D), 0, RIDGE, RIDGE - EAVE, 'gabled'),
        # the door bay by the party wall, under the lower slope of the main roof
        P(s.box(4.4, W, 0.6, D), 0, 8.4, 8.4 - EAVE, 'gabled'),
        # the square ground-floor bay window under the gable
        P(s.box(0.8, 3.8, -0.7, 0.0), 0, 3.2),
        # the porch canopy over the front door
        P(s.box(4.5, 6.3, -0.2, 0.6), 2.5, 2.9),
    ]
    return {
        'o': [s.ring([(0.0, 0.0), (4.4, 0.0), (4.4, 0.6), (W, 0.6), (W, D), (0.0, D)])],
        'p': p,
        'v': 180,
        'g': [
            '...#.......',
            '..###......',
            '.#####.....',
            '#######....',
            '.#.#.#####.',
            '.#####...#.',
            '.#...#.#.#.',
            '.#####.#.#.',
            '.#...#.#.#.',
            '.#####.#.#.',
            '###########',
        ],
    }
