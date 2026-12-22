"""Nezu Museum, Minami-Aoyama 6-5-1, Tokyo (Kengo Kuma & Associates, opened October 2009).

From photographs on Wikimedia Commons ("2018 Nezu Museum 1.jpg", the entrance front seen across the forecourt;
"Nezu museum entrance tokyo 2014.jpg"; "Nezu Museum Outside access 201805.jpg" and "Nezu Museum1.jpg", the bamboo
approach) and OpenStreetMap, whose outline (way 139972313, tagged Nezu Museum, height 14.26 m, two storeys, gabled)
is right and is kept as the outline here. What the photographs show: a tall block under one big pitched roof with a
steep rake on the garden side, a separate low eave (hisashi) that runs along the street side over the approach and
wraps the entrance front, and a glazed lobby that stands forward of the front, its roof rising toward the garden.
The approach runs from the gate at the corner of Miyuki-dori along the street front, between a bamboo fence and the
building's bamboo-clad wall, under an eave whose ceiling falls toward the street.
Published: the total height (OpenStreetMap's 14.26 m) and two storeys above ground. Estimated from the photographs:
the ridge line (off-centre, nearer the garden), the eave heights (tall block 7.8 m and 8.3 m, approach eave 4.6 m
falling to 2.8 m, entrance canopy 5 m), the lobby (10 m) and the garden wing (11 m).
`along` runs north-east with the street front (Kasumigaseki-Shibuya road) from the forecourt toward the gate;
`out` runs from the street (out = -36) toward the garden; the frame's origin is the record's pin.
"""


def draw(h):
    s = h.site(40, 35.662, 139.717)
    part = h.part
    p = []

    def lean(ring, base, top, roof, falls):
        # A single-pitch roof that falls toward a compass bearing.
        return [[ring], base, top, roof, 'skillion', falls, 0]

    # The tall block: one pitched roof, its ridge at out = -6, 14.26 m, the long slope to the street, the steep one to the garden.
    p.append(lean(s.box(3, 54, -26, -6), 0, 14.26, 6.5, 310))
    p.append(lean(s.box(3, 54, -6, 6), 0, 14.26, 6.0, 130))
    # The lower eave on the garden side of the block.
    p.append(lean(s.box(3, 56, 6, 11), 0, 6.0, 1.2, 130))
    # The approach: a thin eave over the walk, its ceiling falling toward the bamboo fence by the street.
    p.append(lean(s.box(-3, 61, -31.5, -26), 2.8, 4.6, 1.4, 310))
    # The entrance front: the deep canopy across the forecourt side, on slim columns.
    p.append(part(s.box(-4, 3, -31.5, -4), 4.4, 5.0))
    # The glazed lobby standing forward of the front, its roof rising toward the garden.
    p.append(lean(s.box(-10, 3, -4, 8), 0, 10.0, 4.0, 310))
    # The wing that runs out into the garden, under its own gabled roof (ridge running into the garden), and its low tail.
    p.append(part(s.ring([(34, 9), (56, 12), (58, 45), (37, 46)]), 0, 11.0, 3.5, 'gabled'))
    p.append(part(s.ring([(47, 45), (59, 45), (60, 56), (48, 57)]), 0, 5.0))

    # The ground it covers, as OpenStreetMap outlines it.
    o = [[139.717323, 35.662183], [139.717129, 35.662007], [139.716989, 35.661888], [139.7169, 35.661957],
         [139.716991, 35.662034], [139.716806, 35.662178], [139.717185, 35.662501], [139.717417, 35.662321],
         [139.717443, 35.662343], [139.717488, 35.662303], [139.7175, 35.662317], [139.717899, 35.662087],
         [139.717825, 35.662002], [139.717719, 35.662063], [139.717655, 35.661991], [139.717323, 35.662183]]
    # Its mark: the big pitched roof over the long low eave of the approach.
    mark = ['.......#...',
            '.....#####.',
            '...########',
            '.##########',
            '###########',
            '...........',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # Seen from the forecourt, as in the photographs: the camera looks north-east at the entrance front.
    return {'o': [o], 'p': p, 'v': 40, 'g': mark}
