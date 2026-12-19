"""Moderna galerija (MG+), Cankarjeva cesta 15 / Tomšičeva 14, Ljubljana (Edvard Ravnikar, designed 1936-40, completed 1948-51).

The record is MG+MSUM. This file draws MG+, Ravnikar's building between Cankarjeva cesta and Windischerjeva ulica at the
entrance to Tivoli park. +MSUM (the Metelkova barracks, about 1.5 km east) is not drawn here. The record's pin lies about
150 m east of the building, on the pedestrian part of Cankarjeva cesta by the Opera. The model is placed where the
building stands (centre about 46.05295, 14.49877), not at the pin.

Sources: OpenStreetMap's outline (relation 15308087, "Moderna Galerija": a 60.6 by 40.3 m block with the entrance
projection on its north-north-east side and the main entrance node at its tip); the Slovenian Wikipedia article (an
axially symmetrical plan, a raised central volume over the main hall, top-lit side halls, a raised ground floor reached
by a wide stair under a canopy on columns); and from archiweb.cz the night photograph of the entrance front, Ravnikar's
plan, his perspective and his elevation of the entrance. The sculptures on the lawn in front of the entrance are
mapped on the north side. Published: the plan dimensions (from the mapped outline). Estimated from the elevation,
using the 9.2 m width of the entrance projection as the scale: main block 11 m to the parapet, raised central volume
16.5 m and about 11 m wide, canopy slab at 9 to 10 m on two columns. The roof lights over the side halls are not drawn
because no view of the roof was seen. The service ramp on the back (item 12 of the plan) is left out.

`along` runs with the long entrance front, from west-north-west to east-south-east (bearing 106.4); `out` runs from the
front (out = -28.9) back towards Windischerjeva ulica (out = 11.5). The axis of the building is at along = 2.5.
"""


def draw(h):
    s = h.site(106.4, 46.0529, 14.4987)
    part = h.part
    a0, a1, front, back = -27.8, 32.8, -28.9, 11.5
    ax = 2.5
    p = []
    # The main block: a high ground floor on a low plinth and one upper floor, flat roof behind a parapet.
    p.append(part(s.box(a0, a1, front, back), 0, 11.0))
    # The raised central volume over the main hall, on the axis, from the front to the stair hall at the back.
    p.append(part(s.box(ax - 5.5, ax + 5.5, front + 0.6, back - 3.0), 11.0, 16.5))
    # The entrance on the axis: the stair landing, three flights of steps up to the raised ground floor.
    for i, (o0, z) in enumerate(((-37.6, 0.5), (-36.4, 1.0), (-35.2, 1.5))):
        p.append(part(s.box(-2.3, 6.9, o0, front), 0, z))
    # The two tall square columns at the front of the canopy, and the canopy slab that is also a balcony.
    for a in (-1.4, 6.0):
        p.append(part(s.box(a - 0.45, a + 0.45, -35.0, -34.1), 1.5, 9.0))
    p.append(part(s.box(-2.3, 6.9, -35.6, front), 9.0, 10.0))
    # The balcony's railing on the canopy, as in the night photograph: along its front and down its two sides.
    p.append(part(s.box(-2.2, 6.8, -35.5, -35.35), 10.0, 11.0))
    for a in (-2.2, 6.65):
        p.append(part(s.box(a, a + 0.15, -35.5, front), 10.0, 11.0))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [s.at(a, b) for a, b in ((a0, front), (-2.3, front), (-2.3, -37.6), (6.9, -37.6), (6.9, front), (a1, front),
                                (a1, back), (a0, back))]
    # The mark: the long stone front, the raised central volume and the canopy on its two columns.
    mark = ['...#####...',
            '...#####...',
            '###########',
            '#.#.....#.#',
            '###.#.#.###',
            '#.#.#.#.#.#',
            '###.#.#.###',
            '###########']
    # Seen from the lawn and the sculptures in front of the entrance: the camera looks south-south-west at the front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 196, 'g': mark}
