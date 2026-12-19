"""Gotoh Museum, 3-9-25 Kaminoge, Setagaya, Tokyo (Yoshida Isoya, 1960; renovated 2010-12, Horigoe Eiji supervising).

A low one-storey building in a modern take on shinden-zukuri: shallow copper-edged hipped roofs on deep eaves,
red-brown columns, lattice bands. Sources: the museum's own architecture page and its photographs (the entrance front
across the forecourt, and the garden side from the lawn to the southwest), the Japanese Wikipedia article (plan
changed during construction to fit the Daitokyu Memorial Library's stacks), and the GSI aerial photograph, which fits
OpenStreetMap's outline (way 158985443) closely. The plan is taken from that outline: a long entrance wing on the road
to the north, a link south from it, and a deeper block on the garden side, with an open court to the west between
them. No heights are published; all of them are estimated from the photographs: the entrance wing about 4 m to the
eaves, the garden block taller, about 6 m to the eaves, standing on a raised floor over the sloping garden.
OpenStreetMap's separate "Gotoh Museum Annex" to the southeast is not drawn: no photograph of it, and no source
names it as a museum building. No "Daitokan" hall was found in the sources.
`along` runs east-northeast (bearing 74.4) along the entrance front from its west corner; `out` runs south-southeast
towards the garden.
"""


def draw(h):
    s = h.site(74.4, 35.61244, 139.635127)
    part = h.part
    p = []
    def roofed(a0, a1, o0, o1, eave, rise, inset=1.4):
        # Walls set back under a deep eave, then the thin copper-edged roof over the full footprint.
        p.append(part(s.box(a0 + inset, a1 - inset, o0 + inset, o1 - inset), 0, eave))
        p.append(part(s.box(a0, a1, o0, o1), eave - 0.5, eave + rise, rise, 'hipped'))
    # The entrance wing on the road, the porch set into its middle under the one long roof.
    roofed(0, 54.5, 0, 14.9, 4.1, 1.1)
    # The low stone platform and steps of the porch, in the middle of the front under the eave.
    p.append(part(s.box(21.0, 33.5, 1.4, 5.0), 0, 0.6))
    # The link south from it to the garden block, and the narrow service strip beside it, both lower and flat.
    p.append(part(s.box(29.5, 39.7, 14.9, 34.3), 0, 4.6))
    p.append(part(s.box(39.7, 44.9, 14.9, 31.0), 0, 4.0))
    # The east part (exhibition room 2 and the stores): a flat-roofed block, a little higher.
    p.append(part(s.box(44.9, 50.4, 20.4, 31.0), 0, 5.0))
    p.append(part(s.box(39.5, 50.5, 31.0, 53.5), 0, 6.2))
    # The garden block: the tallest roof, hipped, its end towards the lawn.
    roofed(10.2, 39.7, 34.0, 55.8, 6.0, 1.6)
    # Its lower western end with the glazed corner, and the terrace edge along the garden front.
    roofed(4.9, 10.4, 44.4, 58.3, 4.6, 1.0, 1.0)
    p.append(part(s.box(10.2, 32.0, 55.8, 58.1), 0, 4.2))
    # The ground the building covers, as OpenStreetMap outlines it, in along/out.
    outline = [(10.5, 44.3), (10.2, 34.3), (29.7, 33.7), (29.4, 15.0), (0.0, 14.9), (0.0, 0.0), (54.5, 0.0), (54.4, 14.8),
               (39.7, 14.9), (39.7, 20.2), (44.9, 20.4), (44.9, 30.9), (50.3, 30.9), (50.5, 53.5), (45.2, 53.5), (39.2, 53.6),
               (39.3, 55.7), (32.0, 55.8), (32.1, 57.8), (5.1, 58.4), (4.8, 44.4)]
    # The mark: the entrance front, the long low eave over the porch columns, the garden block's roof behind.
    mark = ['..#######..',
            '###########',
            '.#########.',
            '.#.#...#.#.',
            '.#.#...#.#.',
            '###########']
    # Seen from the forecourt, as in the museum's photograph of the entrance: the camera looks south-southeast.
    return {'o': [s.ring(outline)], 'p': p, 'v': 164, 'g': mark}
