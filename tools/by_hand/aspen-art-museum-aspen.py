"""Aspen Art Museum, 637 East Hyman Avenue (Shigeru Ban Architects, opened 9 August 2014).

A cube on the southwest corner of Hyman Avenue and Spring Street: three storeys above ground (and one below) inside a
woven screen of resin-wood panels on the two street sides, the Grand Stair rising between screen and glass along
Spring Street, and on top a roof deck partly covered by the timber space-frame truss, partly an open sculpture terrace.
Sources: the night photograph from the corner (Wikimedia Commons, "Aspen Art Museum.jpg"), Esri aerial imagery
(the roof shows the truss over the northeast half of the plan, cut on the diagonal, and an open terrace over the
southwest half), OpenStreetMap way 1206775029 for the footprint, and press figures: Aspen's 47 ft height limit
(14.3 m, which the building fills), 16 ft floor to floor, 33,000 sq ft over four levels. The footprint (30.2 m along
Hyman, 30.7 m along Spring) is OpenStreetMap's; its diagonal notch on the south side traces the roof terrace, not the
ground, and is left out, as are its small jogs at the west party wall. Estimated: the screen's set-off from the glass
(1.5 m), the deck at 10 m, the truss's depth.
`along` runs west along Hyman Avenue from the Spring Street corner; `out` runs north, so the building lies at negative out
(the Hyman frontage at out = 0, the alley at out = -30.7).
"""


def draw(h):
    s = h.site(285, 39.18829, -106.816427)    # the corner of Hyman Avenue and Spring Street
    part = h.part
    L, D, H = 30.2, -30.7, 14.3
    p = []
    # The glass building inside the screen: two full storeys to the roof deck.
    p.append(part(s.box(1.5, L, D, -1.5), 0, 10.0))
    # The woven screen on the two street sides, the full height of the cube.
    p.append(part(s.box(0, L, -0.4, 0), 0, H))
    p.append(part(s.box(0, 0.4, D, 0), 0, H))
    # The plain walls on the alley and the party wall to the west, to the same height.
    p.append(part(s.box(0, L, D, D + 0.4), 0, H))
    p.append(part(s.box(L - 0.4, L, D, 0), 0, H))
    # The roof deck: the open terrace over the southwest half, the café and gallery under the truss over the northeast half.
    p.append(part(s.ring([(0.4, -0.4), (L - 0.4, -0.4), (0.4, D + 0.4)]), 10.0, 13.2))
    # The timber space frame over them, flush with the top of the screen.
    p.append(part(s.ring([(0.4, -0.4), (L - 0.4, -0.4), (0.4, D + 0.4)]), 13.2, H))
    o = s.box(0, L, D, 0)
    # Its mark on the map: the woven cube.
    mark = ['###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the corner of Hyman and Spring, as in the photographs: the camera looks southwest.
    return {'o': [o], 'p': p, 'v': 225, 'g': mark}
