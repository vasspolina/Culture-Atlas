"""CAPC Musée d'Art Contemporain, Bordeaux: the Entrepôt Lainé, the colonial-goods warehouse on rue Ferrère.

Claude Deschamps, 1822 to 1824; converted for the CAPC by Valode et Pistre from 1973 into the 1980s, with the roof
terrace by Andrée Putman. The building is shared with arc en rêve (centre d'architecture, on the first floor); the
museum holds most of it, so the whole warehouse is drawn here, once.

Sources: the OpenStreetMap outline (way 117456213, named for the CAPC; it matches the aerial view), Esri World Imagery
of the roof, photographs on Wikimedia Commons (the rue Ferrère corner, the roof terrace), French Wikipedia and Structurae.
Published: about 91 m across, height 15 m, three levels, a double nave on a 6.5 m grid. Estimated from the photographs
and the aerial view: eaves of the stone ranges 13.5 m (three storeys, the ground floor the tallest), their low hipped
tiled roofs 3 m, the two central naves rising above them with walls to 15.5 m and tiled gables to 19 m, with the flat
roof terrace between and beside them at 13.5 m.

The plan is a rectangle on rue Ferrère (south, about 92 m) and the street on the west (85 m), cut on the north by a
diagonal side along the garden; the old main front on place Lainé (east) is hidden by the Bourse maritime, not drawn.
`along` runs east along rue Ferrère from the south-west corner; `out` runs south, so the building lies at negative out.
"""


def draw(h):
    s = h.site(82.4, 44.8481737, -0.5726597)    # the south-west corner, rue Ferrère
    P = h.part
    outline = s.ring([(0, 0), (53.4, 0), (92.5, 0), (92.5, -14.0), (92.5, -33.1), (92.5, -47.0), (72.2, -58.7),
                      (57.9, -66.8), (40.1, -77.1), (20.2, -88.5), (17.8, -89.9), (13.6, -92.3), (6.5, -96.4),
                      (5.5, -96.3), (-0.2, -84.9)])
    eave = 13.5
    parts = [
        P(outline, 0, eave),                                                                  # the stone block, terrace level
        P(s.ring([(0, 0), (16, 0), (16, -90.5), (6.5, -96.4), (5.5, -96.3), (-0.2, -84.9)]), eave, 16.5, 3, 'hipped'),  # west range
        P(s.box(16, 76, 0, -16), eave, 16.5, 3, 'hipped'),                                   # rue Ferrère range
        P(s.ring([(76, 0), (92.5, 0), (92.5, -47.0), (76, -56.5)]), eave, 16.5, 3, 'hipped'),  # east range, toward place Lainé
        P(s.ring([(16, -58), (73, -58), (20.2, -88.5), (16, -90.5)]), eave, 16.5, 3, 'hipped'),  # north range on the diagonal
        P(s.box(18, 71, -17, -36), eave, 19, 3.5, 'gabled'),                                  # south nave
        P(s.box(18, 71, -39, -57), eave, 19, 3.5, 'gabled'),                                  # north nave
    ]
    g = ['...........',
         '.#########.',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########',
         '#.#.#.#.#.#',
         '###########']
    return {'o': [outline], 'p': parts, 'v': 20, 'g': g}
