"""Tucson Museum of Art, 140 North Main Avenue (Richard "Andy" Anderson of William Wilde's firm, opened May 1975).

From the aerial view taken from the south, over West Alameda Street (Wikimedia Commons, "Tucson Museum of Art, Tucson AZ
(2007-04-02).jpg"), the views of the entrance plaza with its blue tiled gate ("Tucson Museum of Art.jpg", "Tucson May 2019
14 (Tucson Museum of Art).jpg"), and the Wikipedia article (galleries in a downward spiral round a central well; no
heights published). The aerial shows the massing: a long, low concrete wing whose blank wall runs along Alameda Street, a
taller square block behind it to the north-east whose flat roof ends in a deep dark fascia cantilevered over a red-paved
terrace, and a low entrance wing on the east, toward the plaza. The footprint is OpenStreetMap's outline (way 34616884,
named and tagged as the museum), which matches the aerial. All heights are estimates from the photograph (the low wing's
street wall about four times a passer-by, the block's fascia about half again above it): low wing 7 m, block 12 m, the
fascia 3 m deep and 2 m proud. The Kasser Family Wing (2020, 6,000 sq ft, west of the lobby) is mapped as its own small
building and the historic houses of the block as theirs; they are not drawn here.
`along` runs east-north-east with the city grid (bearing 78, the line of the north and west walls); `out` runs
south-south-east, toward Alameda Street; the origin is the pin, which stands on the building.
"""


def draw(h):
    s = h.site(78)
    part = h.part
    p = []

    def south(a):
        """The street wall on Alameda Street, which runs slant to the grid: its `out` at a given `along`."""
        return 28.1 - (a + 25.8) * (17.9 / 55.4)

    # The low wing: the west half of the lot, from Main Avenue's side to the middle of the Alameda front.
    p.append(part(s.ring([(-29.2, -9.4), (-29.2, 5.3), (-22.7, 5.5), (-23.2, 18.2), (-23.2, 20.6), (-26.0, 20.7),
                          (-25.8, 28.1), (4.0, south(4.0)), (4.0, 4.0), (-10.0, 4.0), (-10.0, -9.4)]), 0, 7.0))
    p.append(part(s.ring([(-29.4, -9.4), (-29.6, -14.6), (-28.1, -14.7), (-23.6, -15.0), (-23.4, -19.0),
                          (-23.2, -21.1), (-10.0, -21.1), (-10.0, -9.4)]), 0, 7.0))
    # The red terrace east of it, behind a low wall on the street.
    p.append(part(s.ring([(4.0, 8.0), (23.5, 8.0), (23.5, south(23.5)), (4.0, south(4.0))]), 0, 1.2))
    p.append(part(s.ring([(4.0, south(4.0) - 1.0), (27.0, south(27.0) - 1.0), (27.0, south(27.0)), (4.0, south(4.0))]), 0, 3.0))
    # The entrance wing on the east, toward the plaza.
    p.append(part(s.ring([(23.5, -0.2), (29.4, -0.2), (29.6, 10.2), (27.0, south(27.0)), (23.5, south(23.5))]), 0, 5.0))
    p.append(part(s.box(22.0, 24.1, -21.9, -0.2), 0, 7.0))
    # The block: a set-back body under a cantilevered top storey with its deep fascia.
    p.append(part(s.box(-8.0, 22.0, -21.0, 6.0), 0, 9.0))
    p.append(part(s.box(-10.0, 24.0, -21.9, 8.0), 9.0, 12.0))
    # A few roof plant boxes, as the aerial shows them.
    p.append(part(s.box(2.0, 6.0, -10.0, -7.0), 12.0, 13.2))
    p.append(part(s.box(10.0, 13.0, -4.0, -1.5), 12.0, 13.0))

    outline = [(-23.2, -21.1), (-0.6, -21.0), (-0.5, -22.1), (1.7, -22.1), (24.2, -21.9), (24.1, -19.4), (24.0, -15.7),
               (23.8, -8.7), (23.5, -0.2), (29.4, -0.2), (29.6, 10.2), (7.2, 17.2), (-25.8, 28.1), (-25.9, 26.9),
               (-26.0, 20.7), (-23.2, 20.6), (-23.2, 18.2), (-22.7, 5.5), (-29.2, 5.3), (-29.2, 1.2), (-29.4, -9.4),
               (-29.6, -14.6), (-28.1, -14.7), (-23.6, -15.0), (-23.4, -19.0)]
    # Its mark: as from Alameda Street, the block's dark fascia standing over the long low wing.
    mark = ['...........',
            '...........',
            '....#######',
            '....#######',
            '.....#####.',
            '#########..',
            '#########..',
            '#########..',
            '###########']
    # Seen from Alameda Street, as in the aerial: the camera looks north over the low wing at the block.
    return {'o': [s.ring(outline)], 'p': p, 'v': 5, 'g': mark}
