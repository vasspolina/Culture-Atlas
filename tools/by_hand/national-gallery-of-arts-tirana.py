"""National Gallery of Arts, Tirana (Galeria Kombetare e Arteve), Bulevardi Deshmoret e Kombit; opened 29 November 1974.

A long white block set back about 75 m behind the boulevard, across the gallery's park, its west front facing the park.
The front is the gallery's signature: seven tall stone-clad panels stand on the upper floors, with slit windows and
narrow piers between them, the piers rising slightly above the panels. They oversail a glazed ground floor set back
under them. A plain block at the north end and a lower plain block at the south end frame the panels. A flat entrance
canopy projects at the north end of the panels. Above the middle a brown-clad attic, set back from the front, carries
the skylights over the top-lit galleries. The building has been closed since 2021 for restoration and enlargement
(reopening planned for 2027). The new building going up on its east side is not drawn: it is still under construction.

Sources: OpenStreetMap (outline, way 228337575, kept as mapped; the step in it at the north end is taken as the line of
the ground-floor glazing); Esri World Imagery (the attic's extent and skylight grid, the north block flush with the
panels at roof level, the south end block); Wikimedia Commons photographs: the front head-on from the park (Tirana,
galleria nazionale d'arte, esterno 02; Tirana National Art Gallery 2015-09-26 01; National Art Gallery, Tirana), from
the north-west (esterno 01), along the front from the south (Fasada e Galerise Kombetare te Arteve) and the entrance
canopy (Art Gallery in Tirana). Published: the opening date, the address. Estimated from the photographs, scaled on
the mapped 60 m length of the front: panel tops 13.7 m, piers 14.2 m, panels from 4.6 m, north block 13 m, south block
11.4 m, attic 16 m, attic from 12 m to 48 m south of the north end; seven panels about 3.4 m wide at a 5.2 m pitch.

`along` runs north-north-west (bearing 348.5) along the front, from the south-west corner of the panelled stretch;
`out` runs east-north-east, into the building, from the panel faces. The north block spans along 36.7 to 52.6, the
south block along -7.5 to 0; the back wall is at out 21.8 to 28.1.
"""


def draw(h):
    s = h.site(348.5, 41.3253722, 19.8201459)
    part = h.part
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(part(s.box(a0, a1, o0, o1), base, top))

    # glazed ground floor, set back under the panels; solid podium at the south end
    box(0, 36.7, 3.0, 21.8, 0, 4.6)
    box(-7.5, 0, 3.0, 21.8, 0, 3.5)
    box(36.7, 52.6, 5.3, 25.1, 0, 3.8)
    # rear wing on the east side
    box(15.5, 39.2, 21.8, 28.1, 0, 10.5)
    # main body of the panelled stretch: the window wall behind the panels
    box(0, 36.7, 1.6, 21.8, 4.6, 12.6)
    # the seven panels and the piers between them
    pitch = 36.7 / 7
    for i in range(7):
        c = 36.7 - (i + 0.5) * pitch
        box(c - 1.7, c + 1.7, 0, 0.8, 4.6, 13.7)
    for i in range(8):
        a = 36.7 - i * pitch
        box(a - 0.3, a + 0.3, -0.3, 1.6, 4.4, 14.2)
    # north block, flush with the panels above the entrance level
    box(36.7, 52.6, 0.3, 25.1, 3.8, 13.0)
    # entrance canopy at the north end of the panels
    box(26.0, 38.6, -3.5, 1.6, 3.7, 4.5)
    # south end block over its podium
    box(-7.5, 0, 1.5, 21.8, 3.5, 11.4)
    # skylit attic over the middle galleries
    box(4.6, 40.6, 7.0, 21.0, 12.6, 16.0)

    o = [[19.8201209, 41.3257044], [19.8200833, 41.3258449], [19.820316, 41.32588], [19.8203475, 41.3257625],
         [19.8203835, 41.3257679], [19.8204395, 41.3255589], [19.8203656, 41.3255477], [19.82042, 41.3253446],
         [19.8201873, 41.3253095], [19.8201696, 41.3253758], [19.8201459, 41.3253722], [19.8200594, 41.3256951],
         [19.8201209, 41.3257044]]
    mark = [
        '...######..',
        '###########',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '##.#.#.#.##',
        '###########',
        '#.........#',
        '#.........#',
    ]
    return {'o': [o], 'p': p, 'v': 78.5, 'g': mark}
