"""Museo Nacional de Artes Decorativas, Calle 17 No. 502, at the corner of Calle E, Vedado, Havana.

The house of María Luisa Gómez-Mena, Countess of Revilla de Camargo, designed in Paris by P. Virad and M. Destugue
(also spelled Destuque) and built 1924 to 1927 in the manner of a French hôtel particulier; a museum since 1964. English
Wikipedia gives two floors of masonry. Sources: the one photograph on Wikimedia Commons ("Museum of Decorative Arts of
Havana (Cuba).jpg": a long two-storey front of dressed stone under a cornice and roof balustrade, a concave bay with an
oculus, and a portico of four columns carrying a balustraded terrace at first-floor level) and an aerial image (Esri
World Imagery), which shows a flat red roof over a main block on Calle 17, a narrower rear wing, a lower strip along the
southwest side and a projection at the middle of the Calle 17 front.

No heights or dimensions are published. All heights are estimates scaled from the photograph (window and door openings
of about 3 m): the main block 13 m to the cornice and 14 m to the top of the balustrade, the rear wing 12 m, the lower
southwest strip 7.5 m, the portico 7 m with its terrace balustrade to 8 m. The outline is OpenStreetMap's (way
230116692, named for the museum), which matches the roof in the aerial image; the pin sits on it.

`along` runs southwest with Calle 17, from the east corner at Calle E (along 0) to the south corner (along 37.9); `out`
runs northwest, from the Calle 17 front (out 0) into the plot (the rear wing reaches out 38.2). The portico stands
forward of the front, out -3 to 0.
"""


def draw(h):
    s = h.site(231.3, 23.1374176, -82.3924907)
    part = h.part
    # The ground the building covers, as OpenStreetMap maps it (along, out of each corner).
    outline = [(0.0, 0.0), (37.9, 0.0), (37.9, 22.5), (29.3, 22.5), (29.3, 38.2), (10.1, 38.2), (10.1, 22.8),
               (0.0, 22.8)]
    ring = s.ring(outline)
    p = []
    # The main block on Calle 17: two storeys to the cornice, then the roof balustrade set just inside it.
    p.append(part(s.box(0, 32.5, 0, 22.8), 0, 13.0))
    p.append(part(s.box(0.3, 32.2, 0.3, 22.5), 13.0, 14.0))
    # The narrower rear wing.
    p.append(part(s.box(10.1, 29.3, 22.5, 38.2), 0, 12.0))
    # The lower strip along the southwest side, over the garden.
    p.append(part(s.box(32.5, 37.9, 0, 22.5), 0, 7.5))
    # The columned portico on the Calle 17 front and the balustraded terrace on it.
    p.append(part(s.box(14.0, 24.0, -3.0, 0.0), 0, 7.0))
    p.append(part(s.box(14.2, 23.8, -2.8, 0.0), 7.0, 8.0))
    # Its mark: the two-storey stone front under its balustrade, with the columned portico in the middle.
    mark = ['.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.###.###.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The Calle 17 front faces southeast: the camera looks northwest at it.
    return {'o': [ring], 'p': p, 'v': 321, 'g': mark}
