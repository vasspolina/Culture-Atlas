"""Garage Museum of Contemporary Art, Gorky Park, Moscow (OMA, Rem Koolhaas, 2015; in the shell of the Vremena Goda
restaurant, Igor Vinogradsky, 1968).

Sources: OpenStreetMap's footprint (way 48503927, tagged Garage, Wikidata Q4504054) for the place, the bearing and the
length, 98 m; the Esri World Imagery aerial (zoom 19), where the skin is about 28.5 m wide, not the 26 m mapped; OMA's
project page (two levels, a roof terrace); ArchDaily and Designboom (the polycarbonate skin lifted 2.25 m off the ground).
Photographs of both long sides and the south-west and north-east ends (Architects' Journal, Inexhibit, Arquitectura
Viva, ARTnews, Dreamstime, Alamy). They show one wide panel of the skin slid up above the roof line over the entrance
on each long side, with the glazed double-height lobby open below it. The aerial has both panels, opposite each other,
about 11 m wide, towards the south-west end.
Scaled from the head-on photograph of the entrance (Inexhibit), with the panel at 11 m: roof line 11.2 m, panel from
5.8 to 15 m; the skin's foot comes out at 2.1 m there, against the published 2.25 m. Estimated: how far the glazing
stands behind the skin, 1.2 m. The plant and the railings on the roof are left out.
`along` runs up the long side from the south-west end (along = -63.3) to the north-east end (34.4); `out` runs square
to it, toward the south-east and the museum's square. The pin lies on the building.
"""


def draw(h):
    s = h.site(34.7, 55.727925, 37.601768)
    part = h.part
    a0, a1, o0, o1 = -63.3, 34.4, -14.2, 14.2
    d0, d1, d = -39.8, -28.8, 1.2        # the entrance with its raised panel, and the skin's depth there
    p = [
        # The glazed ground floor, set back under the lifted skin.
        part(s.box(a0 + d, a1 - d, o0 + d, o1 - d), 0, 2.25),
        # The polycarbonate box, open at the two entrances.
        part(s.box(a0, d0, o0, o1), 2.25, 11.2),
        part(s.box(d1, a1, o0, o1), 2.25, 11.2),
        part(s.box(d0, d1, o0 + d, o1 - d), 2.25, 11.2),
        # The two panels of the skin, slid up above the roof.
        part(s.box(d0, d1, o1 - .7, o1 + .2), 5.8, 15),
        part(s.box(d0, d1, o0 - .2, o0 + .7), 5.8, 15),
    ]
    # Its mark: the long box on its dark band of glass, with the panel raised over the door.
    mark = ['..###......',
            '..###......',
            '..#.#......',
            '###########',
            '###########',
            '###########',
            '##...######',
            '##...######',
            '...........',
            '#.#.#.#.#.#']
    # Seen from the square to the south-east: the camera looks north-west at the long front.
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 305, 'g': mark}
