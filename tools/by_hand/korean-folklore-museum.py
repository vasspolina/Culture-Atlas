"""Korean Folklore Museum, Pyongyang (north side of Somun Street, between Kim Il Sung Square and the Taedong Gate;
the museum opened in February 1956; architect and building date not published).

Which building: OpenStreetMap names one building here, way 289986468, "조선민속박물관" (Folklore Museum of Korea, linked
to the museum's Wikidata entry), 150 m north of the Korean Central History Museum, and Wikidata's own coordinates
(39.0215, 125.7549) fall inside it. The record's pin (39.022, 125.755) is rounded and lies 58 m further north, in the
yard of the housing behind; the building is drawn where it is mapped, centred on 39.02149, 125.75488. The footprint is
OpenStreetMap's: a block 41 m long and 18 m deep with a bay at each end of the street front, 9 m and 10 m wide,
standing 3 m forward. Two floors of that size give the 1,800 square metres of display space the Encyclopedia of
Korean Culture publishes, and the bays are probably why it calls the plan U-shaped.

Published: three storeys (Encyclopedia of Korean Culture), the display space, the opening date. Nothing else.

Seen: two views only. The encyclopedia's photograph, taken from across the street, of the middle of the street
front: pale walls, a ground floor behind a canopy carried on piers with the door at the middle, an arched window
above the door, two rows of windows over the canopy, and at the left the end bay standing forward. And the 2018
panorama from the Juche Tower on Wikimedia Commons, where the building shows as a sliver between the housing towers
and the block across the street: a low hipped roof in red tile, the long street wall and the east end. The back and
the west end were not seen; they follow the mapped outline.

Estimates, all of them: the eaves at 17 m (the canopy is about 4.5 m up against the people at the door and the two
floors above are each a little over 5 m; OpenStreetMap's tags say four levels and 25 m, which the photograph does not
bear out), the roof 3 m high, the end bays at the height of the eaves, the canopy 2 m deep, and six piers (four can
be made out before the trees).

`along` runs east-south-east with the street front, towards the Taedong Gate; `out` runs south-south-west, to Somun
Street. The block lies between along = -21 and 20.3, out = -11 and 7.1; the end bays reach out = 9.8 and 10.2.
"""

def draw(h):
    s = h.site(106.2, 39.02149, 125.75488)
    part = h.part
    EAVES, RIDGE, CANOPY = 17.0, 20.0, 4.5
    p = []
    # The block, under its low hipped roof.
    p.append(part(s.box(-21.0, 20.3, -11.0, 7.1), 0, RIDGE, RIDGE - EAVES, 'hipped'))
    # The two end bays of the street front, standing forward.
    p.append(part(s.box(-21.0, -12.2, 7.1, 9.8), 0, EAVES))
    p.append(part(s.box(10.4, 20.3, 7.1, 10.2), 0, EAVES))
    # Between them, the ground floor's canopy on its piers; the door is in the middle bay.
    p.append(part(s.box(-12.2, 10.4, 7.1, 9.1), CANOPY, CANOPY + 0.8))
    for i in range(6):
        a = -11.9 + i * 4.22
        p.append(part(s.box(a, a + 0.9, 8.1, 9.0), 0, CANOPY))
    # Its mark: the hipped roof, two rows of windows with the arched one over the door, the piers under the canopy.
    mark = ['..#######..',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.#.....#.#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##']
    # Seen from Somun Street, looking north-north-east at the street front.
    return {'o': OUTLINE, 'p': p, 'v': 16, 'g': mark}


# The ground the building covers, as OpenStreetMap outlines it (way 289986468).
OUTLINE = [[[125.754615, 39.021458], [125.754713, 39.021436], [125.754722, 39.021459], [125.754972, 39.021403],
            [125.754962, 39.021376], [125.755072, 39.021351], [125.755141, 39.021534], [125.754682, 39.021637],
            [125.754667, 39.021595], [125.754622, 39.021476], [125.754615, 39.021458]]]
