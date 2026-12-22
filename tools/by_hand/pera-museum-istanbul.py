"""Pera Museum, Meşrutiyet Caddesi 141, Beyoğlu, Istanbul: the former Hotel Bristol (Achille Manoussos, 1893),
converted to a museum by Sinan Genim, 2003-2005, who kept the facade and added a glazed gallery storey on the roof.

Sources: OpenStreetMap's footprint (way 112676117, "Pera Müzesi", Wikidata Q1662392), a near rectangle 20.3 m along
the street and 22 m deep, with the pin on it; the night view of the facade on Wikimedia Commons
("Peramuzesi_nighttime.jpg"), seen straight on from across Meşrutiyet Caddesi; a close view of the entrance
("Istanbul Beyoglu Pera museum.jpg"). The facade shows five masonry storeys: a seven-bay main front with a central
entrance, twin columns and pedimented second-floor windows, and on its right (south) end a narrower bay with an
enclosed oriel from the first to the third floor and an arched window under the cornice. Above the cornice two small
aedicules stand in front of the glass gallery, whose flat roof overhangs it; a plant box shows behind.
No heights are published: all are estimated from that photograph scaled to the 20.3 m frontage (cornice about 20 m,
gallery roof about 24.7 m, plant box about 26.5 m). The rear is not seen and is drawn at the facade's height.
`along` runs up Meşrutiyet Caddesi (north-northeast) from the building's south front corner; `out` runs from the
street front (out = 0) back into the block. The north side faces a narrow gap; the south side is party wall.
"""


def draw(h):
    s = h.site(20.8, 41.0317534, 28.9750379)
    part = h.part
    W, D = 20.34, 22.1       # frontage and depth, from the mapped footprint
    p = []
    # The masonry body, five storeys to the cornice.
    p.append(part(s.box(0, W, 0, D), 0, 19.2))
    # The cornice band, standing a little proud of the front.
    p.append(part(s.box(-0.1, W + 0.1, -0.5, D), 19.2, 20.0))
    # The south bay: the enclosed oriel over the ground floor, up to the third floor.
    p.append(part(s.box(0.9, 4.4, -0.9, 0), 4.6, 15.4))
    p.append(part(s.box(0.6, 4.7, -1.0, 0), 4.3, 4.6))
    # The main front's central entrance bay and its twin-column pilasters, a little forward.
    p.append(part(s.box(10.6, 14.6, -0.3, 0), 0, 19.2))
    p.append(part(s.box(14.6, 15.8, -0.45, 0), 4.6, 15.6))
    p.append(part(s.box(9.4, 10.6, -0.45, 0), 4.6, 15.6))
    # The balconies across the first floor.
    p.append(part(s.box(5.2, 19.6, -0.9, 0), 4.6, 5.0))
    # The two aedicules on the cornice.
    for a in (10.0, 15.2):
        p.append(part(s.box(a - 0.9, a + 0.9, -0.3, 0.9), 20.0, 21.4, 0.6, 'round'))
    # Genim's glass gallery, set back from the cornice, and its overhanging flat roof.
    p.append(part(s.box(1.2, W - 0.4, 0.9, D - 0.6), 20.0, 24.2))
    p.append(part(s.box(-0.5, W, -0.6, D - 0.3), 24.2, 24.7))
    # The plant box behind, on the gallery roof.
    p.append(part(s.box(4.5, 15.5, 9.0, 19.0), 24.7, 26.5))
    o = s.box(0, W, 0, D)
    # Its mark: the glass storey with its overhang over the five-storey front, columns and the door at the foot.
    mark = ['###########',
            '.#.#.#.#.#.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.##.#.##',
            '#.#.##.#..#',
            '#.#.##.#.##',
            '###########',
            '#.#.#.#.#.#',
            '####...####']
    # Seen from across Meşrutiyet Caddesi: the camera looks east-southeast at the street front.
    return {'o': [o], 'p': p, 'v': 111, 'g': mark}
