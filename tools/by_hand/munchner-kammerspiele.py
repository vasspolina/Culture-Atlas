"""Muenchner Kammerspiele, Schauspielhaus, Munich (Max Littmann of Heilmann & Littmann, interior Richard Riemerschmid,
1900 to 1901; the street front on Maximilianstrasse 26-28 in Friedrich Buerklein's Maximilian style, 1850s).

The theatre stands in the block's inner court, out of sight from the street: one enters through the front house on
Maximilianstrasse, which carries the lettering, and the auditorium and stage lie behind it, the stage at the far end
towards Hildegardstrasse. There was no hand-mapped file; OpenStreetMap (read from its API, Dec 2026) outlines the
Schauspielhaus as its own way, named, and the front houses 20 to 30 as one block, in which the back-wall steps mark
off numbers 26-28 (between along = -24.5 and 22.4, matching the entrances of 26 and 28). Sources: the Wikipedia
article (dates, architects, rectangular single-balcony auditorium, a tower over the main stage only), the theatre's
technical handbook (stage 12 x 13.5 m, rear stage 12 x 6.5 m, flown bars travelling to 17.0 m above the stage), a
street photograph of the Maximilianstrasse front (Wikimedia Commons, 2014) and an aerial image (Esri World Imagery):
a dark hipped auditorium roof behind the front house and a pale flat stage house at the south end with a smaller
raised block in its middle.
Estimated, not published: the front house's cornice, 19.5 m (four tall storeys, scaled from the photograph) and its
ridge, 23.5 m; the side wings, 10 m, the foyer band, 12 m; the auditorium, eaves 14 m, ridge 19 m; the stage house, 21 m, its
raised middle 23.5 m (grid above the 17 m bar travel). The Peichl rehearsal house with the Therese-Giehse-Halle on
Falckenbergstrasse, the Werkraum and the workshops belong to the theatre but are separate buildings and not drawn.
`along` runs east-south-east down Maximilianstrasse; `out` runs south-south-west, from the street front (out = -14.5)
back through the court to the stage (out = 47).
"""


def draw(h):
    s = h.site(105.7)
    part = h.part
    p = []
    # The front house, Maximilianstrasse 26-28: four storeys under a low roof running with the street.
    front = s.box(-24.5, 22.4, -14.5, 6.0)
    p.append(part(front, 0, 23.5, 4.0, 'gabled'))
    # The Schauspielhaus as OpenStreetMap outlines it, at the height of its side wings and foyers.
    house = s.ring([(17.0, 32.1), (18.2, 43.0), (18.4, 45.2), (-13.0, 48.8), (-15.2, 6.0), (12.0, 6.1), (12.5, 13.2),
                    (17.1, 12.9), (18.0, 26.6), (18.4, 32.0)])
    p.append(part(house, 0, 10.0))
    # The foyer between the front house and the auditorium (a paler, lower band of roof in the aerial image).
    p.append(part(s.box(-15.0, 12.0, 6.0, 8.5), 10.0, 12.0))
    # The auditorium under its dark hipped roof.
    p.append(part(s.box(-14.3, 12.0, 8.5, 28.0), 10.0, 19.0, 5.0, 'hipped'))
    # The stage house, flat and pale, and the raised block over the main stage.
    p.append(part(s.ring([(-13.6, 28.0), (13.0, 28.0), (13.0, 46.0), (-12.8, 48.0)]), 10.0, 21.0))
    p.append(part(s.box(-6.5, 6.5, 30.5, 41.0), 21.0, 23.5))
    # Its mark: the stage tower behind the street front, three rows of windows over the arcade.
    mark = ['....###....',
            '....###....',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # From Maximilianstrasse, looking south-south-west at the front with the lettering.
    return {'o': [front, house], 'p': p, 'v': 196, 'g': mark}
