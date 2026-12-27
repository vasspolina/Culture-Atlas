"""Vila 31, Tirana: the house of Enver Hoxha and his family, now Art Explora's residence for artists.

Two villas joined into one: to the south, on the street, a two-storey house with a tiled roof, deep flat canopies and
corner balconies on stone piers; to the north a long three-storey block with a flat roof, open balconies at its garden
corner and a set-back ground floor. A low flat-roofed range links them.

Measured: the outline, from OpenStreetMap, which maps the house in two pieces with no height; the lines of the roofs from
Esri World Imagery. The plot's west neighbour, a separate villa, and the small cafe on the street are not drawn.
Seen in photographs (Flickr): the garden front from the east, the street side, the garden corner of both parts and the
back of the north block.
Estimated: the heights, from the mapped width of the garden front on a photograph: 12.3 m for the north block, 7.6 m to
the canopies of the south one.

`along` runs with the street, to the east (towards the garden); `out` runs to the street, to the south.
"""


def draw(h):
    s = h.site(78.3, 41.3207683, 19.8170263)
    part = h.part
    p = [
        # The plinth both parts stand on.
        part(s.ring([(7.7, -7.4), (34.0, -7.4), (34.0, -24.0), (42.6, -27.0), (42.6, -44.0), (21.0, -44.0), (21.0, -46.9), (7.5, -46.9)]), 0, 0.9),
        # South house: the body, the canopy round it, the tiled roofs.
        part(s.ring([(7.7, -18.2), (18.9, -18.2), (18.9, -22.9), (31.6, -22.9), (31.6, -16.4), (28.6, -16.4), (28.6, -7.7), (7.7, -7.7)]), 0.9, 7.3),
        part(s.ring([(7.2, -18.6), (18.5, -18.6), (18.5, -23.3), (32.3, -23.3), (32.3, -16.0), (29.4, -16.0), (29.4, -7.0), (7.2, -7.0)]), 7.3, 7.7),
        part(s.box(7.6, 29.2, -18.2, -7.3), 7.7, 10.3, 2.6, 'hipped'),
        part(s.box(18.9, 32.0, -23.0, -15.0), 7.7, 9.9, 2.2, 'hipped'),
        part(s.box(15.2, 16.4, -11.6, -10.6), 8.6, 11.2),
        # Its garden corner: balcony floor, canopy and stone pier.
        part(s.box(28.6, 33.4, -15.8, -6.4), 3.9, 4.4),
        part(s.box(28.6, 33.8, -16.0, -6.0), 7.2, 7.7),
        part(s.box(32.4, 33.2, -7.6, -6.8), 0.9, 7.2),
        part(s.box(28.6, 32.6, -15.6, -11.5), 4.4, 7.2),
        part(s.box(33.2, 33.4, -11.5, -6.4), 4.4, 5.3),
        part(s.box(28.6, 33.4, -6.6, -6.4), 4.4, 5.3),
        # The porch on the street, with its balcony.
        part(s.box(11.3, 17.3, -7.7, -5.2), 3.7, 4.3),
        part(s.box(11.3, 17.3, -5.4, -5.2), 4.3, 5.2),
        part(s.box(11.1, 17.5, -7.7, -5.0), 7.1, 7.6),
        part(s.box(11.3, 12.1, -6.0, -5.2), 0, 7.1),
        part(s.box(16.5, 17.3, -6.0, -5.2), 0, 3.7),
        # The link.
        part(s.box(7.7, 18.9, -28.5, -18.2), 0.9, 7.4),
        part(s.box(18.9, 29.0, -28.5, -22.9), 0.9, 7.0),
        # North block: ground floor set back, two floors over it, the flat roof and its low upstand.
        part(s.box(8.3, 40.0, -43.0, -28.4), 0.9, 4.6),
        part(s.box(7.5, 38.6, -43.7, -27.5), 4.6, 11.8),
        part(s.box(38.6, 41.8, -43.7, -35.4), 4.6, 11.8),
        part(s.box(7.5, 21.0, -46.9, -43.7), 0.9, 11.2),
        part(s.box(7.1, 42.3, -44.1, -27.1), 11.8, 12.3),
        part(s.box(7.7, 41.4, -43.5, -27.7), 12.3, 12.7),
        # Its two balconies on the garden corner, with the pier.
        part(s.box(38.6, 42.2, -35.4, -27.1), 4.4, 4.8),
        part(s.box(42.0, 42.2, -35.4, -27.1), 4.8, 5.7),
        part(s.box(38.6, 42.2, -35.4, -27.1), 8.0, 8.4),
        part(s.box(42.0, 42.2, -35.4, -27.1), 8.4, 9.3),
        part(s.box(41.0, 41.9, -28.3, -27.4), 0.9, 11.8),
        part(s.box(41.0, 41.8, -35.8, -35.0), 0.9, 4.6),
        part(s.box(41.0, 41.8, -43.7, -42.9), 0.9, 4.6),
        # A white chimney.
        part(s.box(17.6, 18.4, -30.6, -29.8), 12.7, 14.6),
    ]
    o = s.ring([(7.7, -7.4), (11.3, -7.4), (11.3, -5.2), (17.3, -5.2), (17.3, -7.4), (28.6, -6.4), (33.8, -6.4), (34.0, -24.0), (31.0, -27.1),
                (42.2, -27.1), (42.2, -44.0), (21.0, -44.0), (21.0, -46.9), (7.5, -46.9)])
    # Its mark, from the garden: the low tiled house on the left, the tall flat block with its balconies on the right.
    mark = ['.....######',
            '.....#...##',
            '.....#...##',
            '.....######',
            '..##.#...##',
            '.#####...##',
            '###########',
            '#..#.######',
            '#..#.#.#.##',
            '######.#.##',
            '#.##.#.#.##']
    # From the garden, at the corner nearest the street.
    return {'o': [o], 'p': p, 'v': 285, 'g': mark}
