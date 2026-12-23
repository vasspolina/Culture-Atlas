"""TAKAEZU STUDIO, 1177 Croton Road, Quakertown (Franklin Township, Flemington post office), New Jersey: the house of
the ceramist Toshiko Takaezu (1922 to 2011), a farmhouse dated about 1800, where she set up her permanent home and
studio in 1975. Her studio was in its basement (the studio's own About page speaks of her "basement studio"); the house
is now run as a pottery studio and showroom by the Quakertown Studio Project. By the organisation rule only the house
is drawn. The long gabled outbuilding touching its north-west corner (OSM joins the two in one outline) and
the shed and garage to the south-west are not drawn: no source says which of them holds the kiln.

Identification: the New Jersey parcel layer (Parcels_Composite_NJ, PAMS_PIN 1010_37_28) puts 1177 Croton Road on a
2.46 acre lot on the west side of Croton Road, a two-storey single-family house, year built 1800. The Census geocoder
places the number on the same stretch. On that lot OpenStreetMap has Microsoft footprint way 1590321551, which joins
the house (about 22.5 by 12 m) to the outbuilding north of its west half (about 15 by 7 m). The Esri aerial view shows
two roofs on the house: a front block to the east, nearer the road, with its ridge running north-south, about
12 by 13 m; and a wing to the west with its ridge running east-west, about 11 by 11 m. A light porch roof lies along the
south front of the east block. No photograph from the ground was found, so the walls and roof pitches are estimated.

No figures are published. Estimated: the east block, two storeys over the basement, eaves 6 m, ridge 9.5 m; the
west wing eaves 4.5 m, ridge 7.5 m. Plan positions come from OSM's south and east edges and the aerial view.

The record's pin (40.563, -74.942) is about 50 m south-west of the house, in the field. The house is at 40.56335,
-74.94155.

Frame: `along` runs west (bearing 266.5) along the south front, from the south-east corner of the house. `out` runs
north, into it. The east block spans along 0 to 12, the wing along 12 to 23.
"""


def draw(h):
    s = h.site(266.5, 40.5632873, -74.9413919)
    P = h.part
    parts = [
        # the front block, nearest Croton Road: two storeys, gabled, ridge north-south
        P(s.box(0, 12, 0, 13.5), 0, 9.5, 3.5, 'gabled'),
        # the west wing, gabled, ridge east-west
        P(s.box(12, 23.2, 0.4, 11), 0, 7.5, 3.0, 'gabled'),
        # the porch along the south front of the front block
        P(s.box(1, 10.5, 0, 2.2), 0, 3.2),
    ]
    o = [s.ring([(0, 0), (12, 0), (12, 0.4), (23.2, 0.4), (23.2, 11), (12, 11), (12, 13.5), (0, 13.5)])]
    g = [
        '...........',
        '.......#...',
        '......###..',
        '.....#####.',
        '....#######',
        '#####.....#',
        '#...#.#.#.#',
        '#...#.....#',
        '#.#.#.#.#.#',
        '#...#.....#',
        '###########',
    ]
    return {'o': o, 'p': parts, 'v': 266, 'g': g}
