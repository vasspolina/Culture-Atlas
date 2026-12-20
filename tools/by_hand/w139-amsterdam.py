"""W139, Warmoesstraat 139, Amsterdam: the building the artists' initiative has held since it was squatted in 1979.

W139 is an organisation, and it occupies one building of its own: the rijksmonument Warmoesstraat 139 with what lies
behind it, one BAG building (pand 0363100012171952). A 16th-century house, refronted in the 19th century with a plastered
three-bay cornice front (lowered in 1958, its upper floors put back in the renovation of 2004 to 2007); to its left a
lower gate building with a plastered gable, once the entrance to the theatre; behind them the theatre hall with its
stage tower, built in 1880 for the volkstheater De Vereeniging and rebuilt by Dolf van Gendt in 1904 (nl.wikipedia, W139).
The hall now stands in the inner court of the Blaauwlakenblok, and the building's back reaches towards the
Oudezijds Voorburgwal.

Sources: the front from photographs on Wikimedia Commons ("W139.jpg", 2018; "W139 1.jpg", 2019; Stadsarchief
Amsterdam 010122058520, 2009), which show the three tall bays, the cornice over the shop front and the lower gate
building, but not the roof. Plan and heights come from 3DBAG (pand 0363100012171952, LoD 1.3 and 2.2, from the AHN5
point cloud of 2023): each part below is one of its roof faces, at its height above the ground (NAP 1.04 m). These
are measured, not published: the front house 20.1 m, the wing behind the gate building 14.9 m, the gate building 9.9 m,
the stage tower 14.7 m, the low back buildings 6.3 and 7.7 m. The hall is drawn from the LoD 2.2 roof: eaves at about
9 m, a gabled roof whose ridge (12.6 m) runs from the street towards the back; its box is simplified to a rectangle.
3DBAG leaves out a strip on the south-west side and the far corner that the BAG outline includes (other buildings of
the Blaauwlakenblok stand there), so the outline here is the reconstructed ground only.

`along` runs north-east along the Warmoesstraat (bearing 44); `out` runs south-east, into the block, away from the
street. The street front is at out = -4.4: the house from along -9.3 to -1.0, the gate building from -1.0 to 2.8.
The hall lies at out 20 to 42, the stage tower at its far end. The pin is in the front house, 4 m behind the front.
"""

HOUSE = [(-9.3, -4.3), (-3.6, 12.9), (1.1, 11.3), (2.3, 12.3), (4.0, 11.6), (-0.3, -2.0), (-1.0, -4.4), (-1.1, -4.4)]
GATE = [(1.2, -1.3), (1.8, -1.3), (2.2, -3.0), (3.4, -2.6), (2.8, -4.3), (2.8, -4.5), (-0.9, -4.5), (-1.0, -4.4),
        (-0.3, -2.0)]
WING = [(7.6, 14.8), (8.8, 14.5), (9.1, 15.3), (9.4, 15.2), (9.3, 14.7), (3.4, -2.6), (2.2, -3.0), (1.8, -1.3),
        (1.2, -1.3), (-0.3, -2.0), (4.0, 11.6), (2.3, 12.3), (1.1, 11.3), (-3.6, 12.9), (-2.7, 15.8), (-1.3, 15.4),
        (-0.2, 16.6), (1.1, 16.3), (2.4, 14.5), (3.8, 14.1), (4.6, 15.0), (4.3, 14.0), (6.9, 13.3)]
YARD = [(-4.2, 21.5), (1.2, 19.7), (1.3, 21.4), (1.9, 23.0), (5.4, 22.2), (4.7, 19.8), (5.5, 18.3), (6.0, 18.2),
        (5.8, 17.8), (6.4, 17.3), (6.3, 16.7), (7.8, 15.8), (9.1, 15.3), (8.8, 14.5), (7.6, 14.8), (6.9, 13.3),
        (4.3, 14.0), (4.6, 15.0), (3.8, 14.1), (2.4, 14.5), (1.1, 16.3), (-0.2, 16.6), (-1.3, 15.4), (-2.7, 15.8),
        (-1.7, 18.8), (-3.0, 19.2), (-2.6, 20.4), (-4.4, 21.0)]
HALL = [(1.2, 19.7), (-4.2, 21.5), (-4.4, 21.0), (-11.5, 23.4), (-11.3, 23.9), (-5.0, 42.2), (5.5, 38.6),
        (3.9, 35.8), (9.4, 33.9), (8.0, 29.8), (8.1, 29.7), (6.8, 26.2), (5.4, 22.2), (1.9, 23.0), (1.2, 21.4)]
TOWER = [(-3.4, 47.0), (7.4, 43.5), (7.9, 42.8), (5.5, 38.6), (-5.0, 42.2)]
BACK = [(2.9, 62.9), (2.4, 63.3), (18.5, 58.0), (16.3, 51.3), (13.2, 41.9), (13.0, 41.4), (8.8, 29.5), (8.0, 29.8),
        (9.4, 33.9), (3.9, 35.8), (5.5, 38.6), (7.9, 42.8), (7.4, 43.5), (-3.4, 47.0), (-3.0, 48.2), (-2.3, 48.0)]


def draw(h):
    s = h.site(44)
    P = h.part
    rings = [s.ring(r) for r in (HOUSE, GATE, WING, YARD, HALL, TOWER, BACK)]
    house, gate, wing, yard, hall, tower, back = rings
    parts = [
        P(house, 0, 20.1),
        P(gate, 0, 9.9),
        P(wing, 0, 14.9),
        P(yard, 0, 7.7),
        P(hall, 0, 9.0),
        P(s.box(-9.0, 4.0, 22.5, 40.5), 9.0, 12.6, 3.6, 'gabled'),
        P(tower, 0, 14.7),
        P(back, 0, 6.3),
    ]
    return {
        'o': rings,
        'p': parts,
        'v': 134,
        'g': [
            '....#######',
            '....#.#.#.#',
            '....#.#.#.#',
            '....#######',
            '.#..#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#######',
            '#...#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.###.#',
            '###########',
        ],
    }
