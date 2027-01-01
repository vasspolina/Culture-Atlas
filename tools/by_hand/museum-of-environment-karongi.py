"""Museum of Environment, Karongi (opened 2015), on the shore of Lake Kivu: a long two-storey wing of yellow stone
with a band of glass above and a garden on its flat roof, a low link running off its east end, and a low glass
wing on posts that comes forward from the link towards the lake.

The outline is OpenStreetMap's (way 721062019, tagged as a museum, at the pin), which an Esri aerial picture at zoom
18 agrees with. Photographs of the lake front and the back (image search: tecosltd.com, the builder's page on the
museum; visitrwanda.com; a travel film in which the roof sign reads "Museum of Environment") show the three parts.
No height is published. They are read from storeys: the main wing, two storeys with a parapet, about 8 m; the link,
one storey, about 4.5 m; the glass wing about 5 m. The entrance frame at the east end of the main wing and the
roof pavilion are left out. The far (north-east) side of the link was not seen.
`along` runs east-south-east with the main wing (114.2 degrees), `out` runs south-south-west, towards the lake.
"""


def draw(h):
    s = h.site(114.2, -2.0605, 29.34777)
    part = h.part
    p = [
        part(s.box(-41, -3, -8.5, 5.7), 0, 8),
        part(s.ring([(-3, -10.4), (30.3, 20.7), (20.8, 29.7), (-3, 5.6)]), 0, 4.5),
        part(s.ring([(4.2, 13.2), (12.5, 21.7), (-9.2, 39.4), (-13.3, 36.1)]), 0, 5),
    ]
    mark = ['...........',
            '#########..',
            '#.#.#.#.#..',
            '#########..',
            '#.#.#.#.###',
            '#.#.#.#.###']
    o = [s.ring([(-41, -8.5), (-3, -8.5), (-3, -10.4), (30.3, 20.7), (20.8, 29.7), (12.5, 21.7), (-9.2, 39.4),
                 (-13.3, 36.1), (4.2, 13.2), (-3, 5.7), (-41, 5.7)])]
    return {'o': o, 'p': p, 'v': 24, 'g': mark}
