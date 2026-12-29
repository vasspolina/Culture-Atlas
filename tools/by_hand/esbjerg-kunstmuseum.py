"""Esbjerg Kunstmuseum, the former Esbjerg Kunstpavillon in the town park, built for the museum (Jytte and Ove Tapdrup, 1962).

Since 1997 it is joined on its south-east side to the Musikhuset (Jan and Joern Utzon); the music house is another
institution and is left out. Plan: OpenStreetMap's outline (which draws both as one), cut where the museum ends, and dated Esri
pictures of 2017 to 2022 for the roofs, good to about 1 m. From photographs (a drone view from the south-west,
migogesbjerg.dk 2025; the street front, esbjergcity.dk): a white block along the street and the park under a flat roof
of small skylights; the taller hall inside it, its roof falling from a north-west window band to the south-east and
carried on by a glass roof; a smaller block behind it; the lower range on the harbour side with a long raised rooflight.
No height is published: all are estimates, from the windows, a door and a car in the photographs and the shadow in the picture of
12 May 2022 (street block 6.6 m at the corner by the square). The ground rises about 1 m along the street and is drawn flat. The skylights, the
chimney and the painted street front are left out.
`along` runs with the street front toward the music house (east-south-east), `out` away from the street, toward the harbour.
"""


def draw(h):
    B = 96.5
    s = h.site(B, 55.4642399, 8.4505741)
    p = []

    def box(a0, a1, o0, o1, *r):
        p.append(h.part(s.box(a0, a1, o0, o1), *r))

    def slope(a0, a1, o0, o1, top, drop):
        """Walls and a roof falling by `drop` along the street front."""
        q = h.part(s.box(a0, a1, o0, o1), 0, top, drop, 'skillion')
        q[5] = B
        p.append(q)

    # The white block: along the street, and along the park.
    box(-16.8, 15.8, -19.9, -14.3, 0, 6.6)
    box(-16.8, -7.3, -14.3, 10.8, 0, 6.6)
    # The hall, the glass roof beside it, the smaller block behind it.
    slope(-7.3, 6.3, -14.3, 5.4, 9.6, 1.9)
    slope(6.3, 15.8, -14.3, 5.4, 7.6, .8)
    slope(-7.3, 2, 5.4, 10.8, 8.7, 1.3)
    box(2, 15.8, 5.4, 10.8, 0, 5.6)
    # The harbour range, its raised rooflight, the small block at its park end.
    box(-14, 15.8, 10.8, 19.5, 0, 5.4)
    box(-12, 10, 13.8, 18.2, 5.4, 6.5)
    box(-16.8, -14, 11.7, 17.2, 0, 5.4)
    o = [s.ring([(-16.8, -19.9), (15.8, -19.9), (15.8, 19.5), (-14, 19.5), (-14, 17.2), (-16.8, 17.2)])]
    mark = ['.......#...',
            '.....####..',
            '...#######.',
            '###########',
            '#..#.#.#.##',
            '###########',
            '##.#.######',
            '###########']
    # From the square: the street front on the right, the hall above it.
    return {'o': o, 'p': p, 'v': 220, 'g': mark}
