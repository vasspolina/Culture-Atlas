"""Astrakhan Art Gallery (Pavel Dogadin), ulitsa Sverdlova 81: the merchant Plotnikov's red brick corner house, two tall storeys
over a basement, with a pair of pediments meeting at the street corner.

Sources: OpenStreetMap way 502877193 (the outline, kept); two photographs of the corner from the west and one of the
fence and the lower house beyond it (Wikimedia Commons); Esri World Imagery for the roofs.

Measured: the plan. Estimated: every height, from the windows and the 21 m street front in the photographs (cornice
11.6 m, pediments 13.5 m). The low back wing, 8 m, is seen only from above: its height is a guess. The two-storey
house further along Sverdlova, behind the same fence, is not drawn: nothing found says the gallery uses it.

`along` runs south-east with the Sverdlova front (bearing 127.6) from the street corner; `out` runs towards that street, so the
side street's front is at along 0 and the house lies at negative `out`.
"""


def draw(h):
    s = h.site(127.6, 46.349233, 48.051685)
    part = h.part
    outline = s.ring([(0, 0), (21, 0), (21, -17), (29.4, -17), (29.4, -26), (0, -26)])
    p = [
        part(s.box(0, 21, -17, 0), 0, 13.8, 2.2, 'hipped'),
        part(s.box(0, 12.5, -26, -17), 0, 13.4, 1.8, 'hipped'),
        part(s.box(12.5, 29.4, -26, -17), 0, 8.0),
        part(s.box(-0.3, 5.6, -5.6, 0.3), 0, 11.6),           # the corner bay
        part(s.box(-0.5, 5.8, -8.5, 0.5), 11.6, 13.5, 1.9, 'gabled'),
        part(s.box(-0.5, 8.5, -5.8, 0.5), 11.6, 13.5, 1.9, 'gabled'),
        part(s.box(17.2, 21, -4, 0.3), 0, 11.6),              # the entrance bay
        part(s.box(17.0, 21.2, -5.5, 0.5), 11.6, 12.9, 1.3, 'gabled'),
        part(s.ring([(17.5, 0.3), (18.1, 1.3), (20.1, 1.3), (20.7, 0.3)]), 6.3, 10.6),     # its oriel
        part(s.ring([(18.0, 0.3), (18.5, 0.9), (19.7, 0.9), (20.2, 0.3)]), 5.6, 6.3),
        part(s.box(-0.2, 5.2, -17.6, -14.0), 11.6, 14.6, 1.0, 'round'),                    # the attic window
        part(s.box(-0.2, 1.6, -21.0, -10.6), 11.6, 12.5),
        part(s.box(-1.1, 0, -11.6, -8.2), 5.6, 6.6),          # the balcony
        part(s.box(3.4, 5.4, -5.4, -3.6), 12.0, 14.7),        # chimneys
        part(s.box(15.4, 16.8, -4.6, -3.4), 12.0, 14.0),
    ]
    return {
        'o': [outline],
        'p': p,
        'v': 72,
        'g': [
            '.....#.....',
            '...#####...',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
        ],
    }
