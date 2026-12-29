"""Jersey Museum & Art Gallery, The Weighbridge, St Helier: a merchant's house, an old warehouse and the building between.

From the Weighbridge one sees three things side by side: the flat-topped granite Merchant's House of 9 Pier Road (1818,
theislandwiki.org) on the left; in the middle the museum's front, a bay with an open three-arched balcony under a steep
gable with a clock; and on the right the gable of a rubble-stone warehouse.
Sources: OpenStreetMap's outline; Esri's aerial view; the museum's own floor plans (jerseyheritage.org), which give the
rooms' proportions; one photograph of the Weighbridge front (Wikimedia Commons, "Jersey Museum Gebäude"). No open height
data was found, and no photograph of the Pier Road side.
Measured (to about 1.5 m): the outline and the places of the house, link, bay and warehouse. Estimated, from the sash
windows and storeys in the photograph: every height. Balcony floor 8 m, bay gable 17.3 m, warehouse ridge 15.5 m, house
14.5 m. The depth of the gable beside the bay is placed by eye, and the low rooms against the hill are from the plan only.
`along` runs south from the house to the warehouse; `out` runs west, toward the Weighbridge.
"""


def draw(h):
    s = h.site(160.4, 49.1825101, -2.1070165)
    part, box, ring = h.part, s.box, s.ring
    W = 250.4
    p = []
    # The Merchant's House: a plain block with a parapet and a low roof behind it.
    p.append(part(box(-6.2, 4.5, -7.5, 8.5), 0, 13.6))
    p.append(part(box(-6.4, 4.7, -7.7, 8.7), 13.2, 13.7))
    p.append(part(box(-3.4, 3.0, -6.0, 5.8), 13.6, 14.6))
    for o in (-6.6, 5.6):
        p.append(part(box(3.3, 4.4, o - 0.9, o + 0.9), 13.6, 16.0))
    # The link with its slate roof, and the ground-floor rooms against the hill.
    p.append(part(box(4.5, 9.4, -2.0, 7.0), 0, 12.2, 2.4, 'gabled'))
    p.append(part(box(4.5, 20.8, -4.0, 4.0), 0, 4.2))
    # The gallery: a lower range, then a cross gable that faces the yard on the north, beside the bay.
    p.append(part(box(9.4, 16.2, 4.0, 15.0), 0, 13.2, 4.6, 'gabled'))
    p[-1][5] = 160.4
    p.append(part(box(9.4, 16.2, 15.0, 24.6), 0, 16.4, 5.8, 'gabled'))
    p[-1][5] = W
    # The bay: stone below, an open balcony on columns, the steep gable with its clock.
    p.append(part(box(9.4, 16.0, 24.6, 28.0), 0, 7.8))
    p.append(part(box(9.1, 16.3, 24.6, 28.3), 7.8, 8.3))
    for a in (9.75, 11.7, 13.7, 15.65):
        p.append(part(box(a - 0.22, a + 0.22, 27.5, 27.95), 8.3, 11.0))
    p.append(part(box(9.53, 9.97, 24.9, 25.4), 8.3, 11.0))
    p.append(part(box(15.43, 15.87, 24.9, 25.4), 8.3, 11.0))
    p.append(part(box(9.4, 16.0, 24.6, 28.0), 11.0, 12.3))
    p.append(part(box(9.1, 16.3, 24.6, 28.3), 12.3, 17.5, 5.2, 'gabled'))
    p[-1][5] = 160.4
    # The warehouse, its gable to the Weighbridge, with the hoist beam.
    wh = [(15.8, 25.0), (27.9, 25.1), (29.3, 4.4), (17.2, 3.8)]
    p.append(part(ring(wh), 0, 9.4))
    p.append([[ring(wh)], 9.4, 15.5, 6.1, 'gabled', 164, 0])
    p.append(part(box(21.7, 22.0, 25.0, 26.4), 12.2, 12.6))
    o = [(-6.2, -7.5), (4.5, -7.5), (4.5, -4), (20.8, -4), (20.8, 4), (29.3, 4.4), (27.9, 25.1), (16, 25), (16, 28), (9.4, 28), (9.4, 13), (6.6, 13), (6.6, 8.5), (-6.2, 8.5)]
    mark = ['.....#.....',
            '....###....',
            '...#####..#',
            '..###.#####',
            '..#######.#',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###.#.#.###',
            '###########']
    # From the Weighbridge, looking a little south of east, as in the photograph.
    return {'o': [ring(o)], 'p': p, 'v': 95, 'g': mark}
