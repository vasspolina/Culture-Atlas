"""National Art Museum of the Republic of Belarus, vulica Lienina 20, Minsk (Mikhail Baklanov, 1957; rear exhibition
building opened 5 December 2006).

Sources: OpenStreetMap's way 25327627 (named, Wikidata Q2584571), one flat block over both buildings; Esri World Imagery
over it, which shows the 1957 building's roof as one glazed field inside a parapet and, behind a step in the outline, the
2006 building's flat roof with four fields of skylights split by a cross of glazed ridges; photographs on Wikimedia
Commons: the Lienina Street front head-on ("Minsk Lenina20 001 3437.jpg", "National Arts Museum of the Republic of
Belarus 2019.jpg"), from the north with the glass roof behind the attic ("20260918 Minsk 002.jpg") and the south flank
("Minsk. Lienina u lipieni 2019 (18).jpg"). Published: the architect, the dates, two storeys of halls. Estimated from
the photographs (no published heights): cornice 15 m, attic 18.8 m, the low pediment to 21 m and its sculpture ("Slava",
Andrei Bembel) to 23.5 m; the glazed roof to 23.5 m; the 2006 building at 19.5 m, which shows above the old flank's
cornice from the south. Plan sizes are OpenStreetMap's: front 49.5 m, old building 36.4 m deep, the 2006 building
52.2 by 36.3 m behind it. The colonnade is set in antis: six columns between the two end bays with their niches, the
wall behind them recessed. `along` runs down the Lienina Street front from its north corner to its east corner
(bearing 143); `out` runs back from the street into the block, to the south-west.
"""


def draw(h):
    s = h.site(143.06, 53.8987511, 27.5608619)
    part = h.part
    p = []
    W, D, D2, W2 = 49.5, 36.4, 72.7, 52.2
    # The 1957 building to the cornice: two end bays flush with the street, the middle wall recessed behind the columns.
    p.append(part(s.box(0, 15.5, 0, D), 0, 15.0))
    p.append(part(s.box(34.0, W, 0, D), 0, 15.0))
    p.append(part(s.box(15.5, 34.0, 4.0, D), 0, 15.0))
    # The steps and stylobate, and six columns carrying the entablature over the loggia.
    p.append(part(s.box(14.0, 35.5, -3.0, 4.0), 0, 1.5))
    for a in (16.75, 19.95, 23.15, 26.35, 29.55, 32.75):
        p.append(part(s.circle(a, 1.6, 0.75, 16), 1.5, 12.5))
    p.append(part(s.box(15.5, 34.0, 0, 4.0), 12.5, 15.0))
    # The attic across the front, returning a little down each flank, and the low stepped pediment with its sculpture.
    p.append(part(s.box(0, W, 0, 6.0), 15.0, 18.8))
    p.append(part(s.box(12.0, 37.5, 0, 4.0), 18.8, 20.0))
    p.append(part(s.box(19.0, 30.5, 0, 3.0), 20.0, 21.0))
    p.append(part(s.box(23.5, 26.0, 0.5, 2.5), 21.0, 23.5))
    # The glazed roof over the halls: steep at the eaves, flattening to a railed top.
    p.append(part(s.box(3.0, 46.5, 6.0, 34.0), 15.0, 23.5, 8.5, 'mansard'))
    # The 2006 exhibition building behind, flat-roofed, with a plant block at its front and a cross of glazed ridges.
    p.append(part(s.ring([(0, D), (W2, D), (W2, D2), (0, D2)]), 0, 19.5))
    p.append(part(s.box(8.0, 30.0, D + 0.5, D + 5.5), 19.5, 21.5))
    p.append(part(s.box(24.5, 27.5, D + 6.5, D2 - 1.0), 19.5, 21.2, 1.7, 'gabled'))
    p.append(part(s.box(4.0, 48.0, 54.0, 57.0), 19.5, 21.2, 1.7, 'gabled'))
    # The ground both buildings cover, as OpenStreetMap outlines it.
    outline = s.ring([(0, 0), (W, 0), (W, D), (W2, D), (W2, D2), (0, D2)])
    # Its mark: the Lienina Street front, the columns between the end bays, the pediment and the glass roof behind.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '###########',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########']
    # Seen from Lienina Street: the front faces north-east, so the camera looks south-west.
    return {'o': [outline], 'p': p, 'v': 233, 'g': mark}
