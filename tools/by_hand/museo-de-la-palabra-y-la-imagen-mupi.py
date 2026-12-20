"""Museo de la Palabra y la Imagen (MUPI), 27 Avenida Norte #1140, Urbanizacion La Esperanza, San Salvador.

A converted house, architect and date not published, used by the museum since the late 1990s. The museum's own
extension brief (elsalvadormemory.org, "MUPI Extension and Remodelling Design") describes a single street facade,
modernist with Art Deco influence, a raised platform between the street and the building, and a second floor with
offices, meeting rooms and the documentation centre; the brief's aerial (numbered 1) marks this block as the museum,
with the annex plot it bought in 2022 (2 and 3) to the north and north-east. The annex is not drawn here.

Sources: OpenStreetMap way 630810329 (named, wikidata Q1541926; its outline has the right notches but is about 2 m
too shallow on the south side), Google and Esri aerial imagery (roof plan: a big flat parapeted roof at the street
end, a ribbed sheet roof with three parapeted lanterns in the middle, a flat concrete roof at the back with a water
tank box and a small pyramid roof), and the brief's street-view sketch (a two-storey white front with a flight of
steps). The aerial was shifted 2.1 m west and 0.8 m south to sit on the OSM outline and streets.

Published: two floors, the raised platform, the plan from the aerial (about 33 m by 12 to 14 m). Estimated: every
height (front 7.5 m, middle 6.8 m, back 6.5 m, lanterns and tank 8 m, platform 1 m); no photograph of the outside
with a known scale was found.

`along` runs east (bearing 93.5) along the north wall, from the pin; `out` runs south. The street front faces west.
"""


def draw(h):
    s = h.site(93.5)
    P = h.part
    front = s.ring([(-16.2, -6.0), (-11.4, -6.0), (-11.4, -7.7), (-2.4, -7.7), (-2.4, 5.6), (-16.2, 5.6)])
    back = s.ring([(7.6, -7.7), (17.0, -7.7), (17.0, 6.8), (10.3, 6.8), (10.3, 5.6), (7.6, 5.6)])
    outline = s.ring([(-16.2, -6.0), (-11.4, -6.0), (-11.4, -7.7), (17.0, -7.7), (17.0, 6.8), (10.3, 6.8),
                      (10.3, 5.6), (-16.2, 5.6)])
    parts = [
        P(s.box(-19.7, -16.2, -6.0, 5.6), 0, 1.0),           # raised platform with the steps, street side
        P(front, 0, 7.5),                                     # two-storey front, flat parapeted roof
        P(s.box(-2.4, 7.6, -7.7, 5.6), 0, 6.8),               # middle halls under the ribbed sheet roof
        P(back, 0, 6.5),                                      # back wing, flat concrete roof
        P(s.box(-2.4, 2.8, -7.7, -5.4), 6.8, 7.8),            # raised box on the north wall
        P(s.box(1.1, 7.6, -5.0, -2.3), 6.8, 8.0),             # lanterns over the middle halls
        P(s.box(1.8, 7.6, -1.9, 0.8), 6.8, 8.0),
        P(s.box(7.5, 11.1, 0.9, 3.8), 6.5, 8.0),
        P(s.box(7.8, 10.7, -3.0, 0.4), 6.5, 8.0),             # water tank box
        P(s.box(14.4, 16.7, -6.6, -4.1), 6.5, 8.5, 2.0, 'pyramidal'),
    ]
    return {
        'o': [outline],
        'p': parts,
        'v': 94,
        'g': [
            '...........',
            '.#########.',
            '.#.......#.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#.......#.',
            '.#########.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########',
            '###########',
        ],
    }
