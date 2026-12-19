"""Museo Botero, Bogota: the colonial house at Calle 11 No. 4-41, La Candelaria (Banco de la Republica).

The house was built from 1733 as the archbishops' residence (Palacio Arzobispal), partly burned in 1862 and damaged
again in the Bogotazo of 9 April 1948; the Banco de la Republica bought and rebuilt it in the 1950s and opened the
Museo Botero in it on 1 November 2000. It is a two-storey house of white rendered walls under a clay-tile hipped
roof with deep eaves on rafter tails, built round one square courtyard with two storeys of arcades. The street front
on Calle 11 faces north-east; its one stone bay holds the portal, about a quarter of the way from the east corner.
The Casa de Moneda to the north-west shares a party wall but is a separate building (its own OSM way and courtyards),
so only the Botero house is drawn here.

Sources: OpenStreetMap relation 9452217 (the outline with the courtyard as an inner ring, roof:shape hipped,
roof:material roof_tiles, one flat 8 m height), kept as the outline; Esri World Imagery (four tiled wings with hips
running to the outer corners, the open courtyard, the paved patio of the Miguel Urrutia museum to the south-east);
Wikimedia Commons photographs of the street front ("Fachada del Museo Botero, cl 11 con kr 4", "2019 Bogota -
Entrada del Museo Botero", "Outside the Botero Museum") and of the courtyard ("Patio Museo Botero Bogota").
Plan sizes are measured from the OSM outline: street front 40.7 m, depth 43.9 m, open courtyard about 10.5 by 13.3 m
inside two-storey galleries. No height is published: eaves 9 m (two tall colonial storeys, about 2.4 times the
portal door in the photographs) and ridges 12.5 m (a tile roof of about 25 degrees over 13 to 15 m wings) are
estimates.

Frame: origin at the north corner of the street front (4.596937, -74.073263); `along` runs south-east down
Calle 11 (bearing 123.2) toward Carrera 4, `out` runs south-west, from the street into the block.
"""


def draw(h):
    s = h.site(123.2, 4.596937, -74.073263)
    P = h.part
    E, T = 9, 12.5          # eaves and ridge, estimated
    R = T - E

    parts = [
        P(s.box(0.4, 40.4, 0, 12), 0, T, R, 'hipped'),        # street wing, outer half (hips to the street corners)
        P(s.box(3.0, 36.5, 6, 18.1), 0, T, R, 'hipped'),      # street wing, courtyard half with its gallery
        P(s.box(3.0, 15.4, 9, 37), 0, T, R, 'hipped'),        # north-west wing along the courtyard
        P(s.box(26.0, 36.6, 9, 37), 0, T, R, 'hipped'),       # south-east wing along the courtyard
        P(s.box(-0.6, 38.9, 29.2, 43.6), 0, T, R, 'hipped'),  # back wing
        P(s.box(0.8, 3.0, 12, 14.9), 0, E),                   # the street wing's corner by the side light well
    ]
    o = [[s.at(a, b) for a, b in ring] for ring in (
        [(0, 0), (0.8, 14.9), (2.9, 14.8), (3.2, 28.6), (-0.6, 29.0), (-0.7, 43.9), (38.8, 42.6), (39.2, 29.1),
         (36.9, 28.7), (36.4, 11.4), (40.0, 11.3), (40.7, 0), (0, 0)],
        [(15.3, 18.1), (15.6, 31.4), (26.1, 31.1), (25.5, 17.7), (15.3, 18.1)],
    )]
    return {
        'o': o,
        'p': parts,
        'v': 213,     # the street front faces north-east; the camera looks south-west
        'g': [
            '...........',
            '..#######..',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '###########',
            '#.##...##.#',
            '####...####',
            '####...####',
        ],
    }
