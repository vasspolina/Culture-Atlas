"""1 Shanthiroad Studio Gallery, Bengaluru: the Jayaram family house at the corner of Shanthi Road and Andree Road.

The ground floor was Suresh Jayaram's childhood home (1985); architect Meeta Jain added the gallery and residence
(2002) and two residency rooms (2005, 2014). The record is an organisation (VAC Trust) but it occupies this one house,
so the house is drawn. OpenStreetMap maps no building here.

Sources: the space's own Google Maps link (place at 12.96062, 77.59484, "#1, Shanthi Rd"), Esri World Imagery at
zoom 19 (footprint: a block about 28 m by 15 m on the south-east corner of the junction, with the tree-filled courtyard
south of it), and a 2017 photograph from the junction published by The South First (yellow first floor wrapping the
corner over a recessed white ground floor, a white top storey set back, a yellow frame over a south-west terrace with a spiral
stair towards the courtyard tree). No dimensions are published: every number is estimated, the footprint from the
aerial image, the heights from the three storeys in the photograph (about 3.4 m each).

`along` runs east along Andree Road from the north-west corner of the house; `out` runs south, towards the courtyard.
"""


def draw(h):
    s = h.site(93, 12.9606903, 77.5948222)
    P = h.part
    L, W = 27.7, 14.8
    parts = [
        P(s.box(0.8, L - 0.3, 0.8, W - 0.3), 0, 3.4),        # ground floor, recessed behind the yellow band
        P(s.box(0, L, 0, W), 3.4, 6.8),                       # yellow first floor, wrapping the corner
        P(s.box(0.6, L - 0.4, 0.8, 8.0), 6.8, 10.0),          # white second floor, set back, over the corner
        P(s.box(6.5, L - 0.4, 8.0, W - 0.4), 6.8, 10.0),      # its south half, east of the terrace
        P(s.box(0, 6.5, W - 1.0, W - 0.4), 9.6, 10.2),        # yellow frame over the first-floor terrace
        P(s.box(0, 0.5, W - 1.0, W - 0.4), 6.8, 9.6),         # its corner post
        P(s.circle(3.5, W + 1.0, 0.9, 12), 0, 6.8),           # spiral stair down to the courtyard
    ]
    return {
        'o': [s.box(0, L, 0, W)],
        'p': parts,
        'v': 135,
        'g': [
            '...........',
            '....######.',
            '##..#....#.',
            '.#..#....#.',
            '##########.',
            '#.#..#..##.',
            '##########.',
            '.#.......#.',
            '.#.#.#.#.#.',
            '.#.......#.',
            '###########',
        ],
    }
