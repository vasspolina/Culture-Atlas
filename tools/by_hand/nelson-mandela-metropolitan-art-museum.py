"""Nelson Mandela Metropolitan Art Museum, Gqeberha: the two buildings that frame the gates of St George's Park.

The collections are kept in both (Nelson Mandela Bay Tourism): the Arts Hall of 1927, north of the gates, and the King
George VI Art Gallery, south of them, dated 1955 over its door and opened in 1956. They match: a low classical block
under a heavy cornice and a parapet, a long top-lit hall behind it, a second block at the back. The gallery has two
columns in its doorway; the Eleanor Lorimer Hall, added in 1972, stands on its park side.

Measured: both outlines from OpenStreetMap, which agree with Esri's aerial photograph to under a metre; the roofs, the
lantern of the gallery, the added hall and the gate piers from that photograph.
Seen in photographs: the gallery's front straight on (Wikimedia Commons), the gallery from the corner (Flickr), the
gate screens and one corner of the Arts Hall behind the Cenotaph (South African Military History Society).
The gallery's front heights are scaled from its measured width on the straight photograph. Estimated: every other
height; the Arts Hall is given the gallery's, which its one visible corner bears out. The Cenotaph is not drawn.

`along` runs down the gallery towards its front, to the north-north-east; `out` runs along the Arts Hall towards its
front, to the east-south-east. Both start from the pin, which stands by the Arts Hall.
"""


def draw(h):
    s = h.site(30.7, -33.9650719, 25.6110916)
    part = h.part
    q = s.ring
    added = [(-33.2, 32.6), (-33.1, 17.1), (-36.1, 14.0), (-40.6, 13.9), (-44.0, 17.0), (-44.0, 32.6)]
    p = [
        # The gallery: the front block behind its columned door, its cornice and parapet.
        part(s.box(-29.8, -23.3, 31.8, 45.9), 0, 7.2),
        part(s.box(-23.3, -21.5, 31.8, 36.6), 0, 7.2),
        part(s.box(-23.3, -21.5, 41.1, 45.9), 0, 7.2),
        part(s.box(-23.3, -21.5, 36.6, 41.1), 6.0, 7.2),
        part(s.circle(-22.1, 37.2, 0.4, 10), 1.2, 6.0), part(s.circle(-22.1, 40.5, 0.4, 10), 1.2, 6.0),
        part(s.box(-23.3, -20.4, 36.6, 41.1), 0, 1.2),
        part(s.box(-29.8, -20.9, 31.2, 46.5), 7.2, 7.6),
        part(s.box(-29.8, -21.6, 31.9, 45.8), 7.6, 8.6),
        # The long hall with its hipped roof and glazed lantern.
        part(s.box(-51.0, -29.8, 32.8, 44.4), 0, 7.4),
        part(s.box(-51.6, -27.6, 34.0, 43.4), 7.4, 9.4, 2.0, 'hipped'),
        part(s.box(-50.2, -29.2, 36.9, 41.2), 7.4, 10.2, 0.8, 'gabled'),
        # The block at the back and its low lean-to.
        part(s.box(-57.9, -50.5, 31.2, 45.7), 0, 7.8),
        part(s.box(-64.0, -57.9, 37.0, 45.8), 0, 4.2),
        # The added hall with its cut corners, and the rooms beside it.
        part(q(added), 0, 6.6),
        part(q([(-44.0, 20.9), (-44.1, 27.1), (-52.1, 27.2), (-52.1, 23.5), (-49.5, 20.9)]), 0, 4.4),
        part(s.box(-50.1, -44.0, 28.1, 32.8), 0, 4.0),
        # The Arts Hall: front block, back block, the hall between with its raised roof.
        part(s.box(-7.7, 7.6, 9.8, 18.3), 0, 7.2),
        part(s.box(-8.2, 8.1, 9.8, 18.9), 7.2, 7.6),
        part(s.box(-7.6, 7.5, 9.9, 18.2), 7.6, 8.6),
        part(s.box(-7.6, 7.6, -18.4, -10.1), 0, 7.8),
        part(s.box(-6.2, 6.0, -10.1, 9.8), 0, 6.8),
        part(s.box(-4.2, 3.4, -11.4, 12.2), 6.8, 9.9, 1.6, 'gabled'),
        # The gates: a pierced screen by each building, the piers between.
        part(s.box(-22.6, -22.0, 26.5, 31.8), 0, 4.7),
        part(s.box(-11.0, -7.7, 15.3, 15.9), 0, 4.7),
    ]
    for a, o in ((-20.0, 25.2), (-13.9, 18.7), (-11.6, 16.9)):
        p.append(part(s.box(a - 0.7, a + 0.7, o - 0.7, o + 0.7), 0, 4.9))
    gallery = q([(-21.5, 31.8), (-21.5, 45.9), (-29.8, 45.9), (-29.8, 44.4), (-50.5, 44.4), (-50.5, 45.7), (-64.0, 45.8), (-64.0, 37.0), (-57.9, 37.0),
                 (-57.9, 31.2), (-50.1, 31.2), (-50.1, 28.1), (-44.1, 28.1), (-44.1, 27.1), (-52.1, 27.2), (-52.1, 23.5), (-49.5, 20.9), (-44.0, 20.9),
                 (-44.0, 17.0), (-40.6, 13.9), (-36.1, 14.0), (-33.1, 17.1), (-33.2, 32.8), (-29.8, 32.8), (-29.8, 31.8)])
    hall = q([(7.6, -18.4), (-7.6, -18.4), (-7.6, -10.1), (-6.2, -10.1), (-6.2, 9.8), (-7.7, 9.8), (-7.7, 18.3), (7.6, 18.3), (7.6, 9.8), (6.0, 9.8),
              (6.0, -10.1), (7.6, -10.1)])
    # Its mark: the gallery's front, the parapet and cornice over two columns and a door.
    mark = ['.#########.',
            '.#########.',
            '###########',
            '.#########.',
            '.##.....##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '.##.#.#.##.',
            '###########']
    # From the Cenotaph, with a building on each side of the gates.
    return {'o': [gallery, hall], 'p': p, 'v': 240, 'g': mark}
