"""Garage Museum of Contemporary Art, Gorky Park, Moscow (OMA, Rem Koolhaas, 2015; in the shell of the Vremena Goda
restaurant, Igor Vinogradsky, 1968).

Sources: OpenStreetMap's footprint (way 48503927, tagged Garage, Wikidata Q4504054): a plain rectangle of 98 by 26 m,
its long sides running 35 degrees east of north, which is the Soviet pavilion's concrete frame; OMA's project page
(5,400 m2 over two levels, a roof terrace); ArchDaily and Designboom (the double polycarbonate skin lifted 2.25 m off the
ground so the glazed ground floor opens to the park). Published: the footprint, the two storeys, the 2.25 m lift.
Estimated (no photograph was measured): the overall height, about 10.5 m to the top of the skin for two tall gallery
storeys, and the ground-floor glazing set about 1.2 m behind the skin. Nothing is drawn on the roof terrace.
`along` runs up the long side from the south-west end (along = -63.3) to the north-east end (34.4); `out` runs square
to it, toward the south-east; the walls stand at out = -13 and 13. The pin lies on the building.
"""


def draw(h):
    s = h.site(34.7, 55.727925, 37.601768)
    part = h.part
    a0, a1, o0, o1 = -63.3, 34.4, -13.0, 13.0
    p = []
    # The glazed ground floor, set back under the lifted skin: the band at the base.
    p.append(part(s.box(a0 + 1.2, a1 - 1.2, o0 + 1.2, o1 - 1.2), 0, 2.25))
    # The slab edge of the first floor, under the skin's lower edge.
    p.append(part(s.box(a0 + 0.4, a1 - 0.4, o0 + 0.4, o1 - 0.4), 2.25, 2.6))
    # The polycarbonate box: two storeys, flat, to about 10.5 m.
    p.append(part(s.box(a0, a1, o0, o1), 2.6, 10.5))
    o = s.box(a0, a1, o0, o1)
    # Its mark: the long translucent box floating on its dark band of glass.
    mark = ['...........',
            '...........',
            '...........',
            '###########',
            '###########',
            '###########',
            '###########',
            '...........',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the park side to the north-west: the camera looks south-east at the long facade.
    return {'o': [o], 'p': p, 'v': 125, 'g': mark}
