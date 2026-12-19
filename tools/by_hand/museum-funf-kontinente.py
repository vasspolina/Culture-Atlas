"""Museum Fuenf Kontinente, Maximilianstrasse 42, Munich (Eduard Riedel, 1859 to 1865, built for King Maximilian II as
the Bayerisches Nationalmuseum; the ethnographic museum since 1925-26).

The front on Maximilianstrasse is one long arcaded range in five blocks: a central block of eleven axes, three storeys
with its own end pavilions and a raised middle bay carrying the inscription, the coat of arms and a seated figure;
two-storey wings either side; and corner pavilions, a little higher than the wings, of which the western one, on the
Altstadtring, runs back the full depth of its side. Behind the range three short wings (west, middle, east) reach into
the garden, with open courts between them.
There was no hand-mapped file; OpenStreetMap (read from its API, Dec 2026) outlines the building as one named way with
building parts, all square to the street: a range 143.6 m long and 21 m deep, back wings at both ends and in the middle,
and a shallow entrance loggia. Its part boundaries mark the central block (along 36.2 to 106.5) and its middle bay
(63.4 to 80.0); the outline and these positions are kept. Its heights (15 to 25 m, noted as guessed from pictures) are
replaced. Sources: the German Wikipedia article (architect, dates, 147 m front of five blocks and 25 axes, central and
corner blocks three storeys, wings two); photographs on Wikimedia Commons: the front square on (2023, 2025), an
elevated view from the north over the whole front, the north-west corner from across the Altstadtring, and the
south-west corner; and an aerial image (Esri World Imagery): flat copper roofs over the western half, dark hipped slate
roofs over the middle bay and the eastern half.
Published: the front's length and the division into blocks and storeys. Estimated, scaled from the square-on photograph
(the central block's 70.3 m width from OpenStreetMap giving the scale): the central block's balustrade 25.5 m, its end
pavilions' attics 27.5 m, the middle bay's attic 28.5 m and its coat-of-arms block 29.5 m, the figure's top 31.3 m; the
wings' balustrade 19 m; the corner pavilions 20.5 m; the loggia 12 m; the hipped roofs 2.5 to 4 m.
`along` runs east-south-east down Maximilianstrasse from the north-west corner on the Altstadtring (0) to the north-east
corner (143.6); `out` runs south-south-west from the street front (0) back to the garden (41.6 at the west wing).
"""


def draw(h):
    s = h.site(106.0, 48.1378316, 11.5846918)
    part = h.part
    p = []
    # The outline as OpenStreetMap maps it: the range and its three back wings.
    outline = s.ring([(0, 0), (63.4, 0), (63.4, -1.2), (80.0, -1.2), (80.0, 0), (143.6, 0), (143.6, 30.9),
                      (123.8, 30.9), (123.8, 23.2), (121.1, 23.2), (121.1, 20.8), (80.2, 20.9), (80.3, 32.7),
                      (63.6, 32.7), (63.6, 21.2), (21.7, 21.2), (21.7, 41.6), (2.4, 41.6), (2.4, 21.5), (0, 21.5)])
    # West corner pavilion on the Altstadtring, with the wing running back along the Ring; flat copper roofs.
    p.append(part(s.box(0, 21.7, 0, 21.5), 0, 20.5))
    p.append(part(s.box(2.4, 21.7, 21.5, 41.6), 0, 20.5))
    p.append(part(s.box(0, 21.7, 0, 3.0), 20.5, 21.5))
    # West wing, two storeys under its balustrade.
    p.append(part(s.box(21.7, 36.2, 0, 21.2), 0, 19.0))
    # The central block: end pavilions with raised attics, three-axis sections, and the middle bay.
    for a0, a1 in ((36.2, 48.6), (94.1, 106.5)):
        p.append(part(s.box(a0, a1, 0, 21.0), 0, 25.5))
        p.append(part(s.box(a0 + 0.8, a1 - 0.8, 0, 5.0), 25.5, 27.5))
    p.append(part(s.box(48.6, 63.4, 0, 21.0), 0, 25.5))
    p.append(part(s.box(80.0, 94.1, 0, 21.0), 0, 25.5))
    # The middle bay and the middle back wing under one dark hipped roof.
    p.append(part(s.box(63.4, 80.0, 0, 32.7), 0, 29.5, 4.0, 'hipped'))
    # Its front attic with the inscription, the coat-of-arms block and the seated figure.
    p.append(part(s.box(63.4, 80.0, 0, 3.0), 25.5, 28.5))
    p.append(part(s.box(67.0, 76.4, 0, 2.5), 28.5, 29.5))
    p.append(part(s.box(70.9, 72.7, 0.5, 2.0), 29.5, 31.3))
    # The entrance loggia with its balcony, in front of the middle bay.
    p.append(part(s.box(63.4, 80.0, -1.2, 0), 0, 12.0))
    # East wing and east corner pavilion with its back wing, under low hipped slate roofs.
    p.append(part(s.box(106.5, 121.9, 0, 20.8), 0, 21.5, 2.5, 'hipped'))
    p.append(part(s.box(121.9, 143.6, 0, 20.8), 0, 23.0, 2.5, 'hipped'))
    p.append(part(s.box(123.8, 143.6, 20.8, 30.9), 0, 23.0, 2.5, 'hipped'))
    # Its mark: the central block, the raised middle bay with the figure, the arcade.
    mark = ['.....#.....',
            '...#####...',
            '##.#####.##',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From Maximilianstrasse, looking south-south-west at the front.
    return {'o': [outline], 'p': p, 'v': 196, 'g': mark}
