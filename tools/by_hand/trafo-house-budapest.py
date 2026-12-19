"""Trafó House of Contemporary Arts, Liliom utca 41, Ferencváros, Budapest (transformer house of the south Pest
electricity network, designed 1909 by the Gerstenberg and Arvé partnership, industrial Art Nouveau; an arts centre since
1998).

From two photographs from the corner of Liliom utca (Wikimedia Commons, "Trafó 01.JPG" and "Trafó 02.JPG", June 2012),
and OpenStreetMap's footprint (way 261325188, tagged Trafó), which is right: a near rectangle 27.3 m along Liliom utca
and 26.4 m deep. The photographs show the hall as a tall box: the street front is red brick in five bays between
pilasters over a stone plinth, its cornice under a short roof slope that rises to a level top. The south end wall is
plain grey render with the neon TRAFÓ sign, and its top is level, with no gable. Behind it on the south side is a
lower five-storey wing with a flat roof and a railing, set slightly back, with the café at its foot. Published figures:
the design year and the footprint. Estimated from the photographs (door heights for scale): cornice 15.5 m, top of
the hall 16.5 m, wing 14 m, the hall's depth 19 m (the wing taking the rest of the plot to the east). The wing's
extent at the back of the plot was not seen. `along` runs up Liliom utca to the north-north-east, from the south end
wall (along = -16.4) to the neighbour at no. 43-45 (along = 10.9); `out` runs from the street front (out = -13.2) into
the plot.
"""


def draw(h):
    s = h.site(19.4)
    part = h.part
    a0, a1 = -16.4, 10.9           # south end wall, north party wall
    front, back, wing = -13.2, 13.2, 5.8
    p = []
    # The hall: brick front to the cornice, then the short roof slope (one set-back step) up to the level top.
    p.append(part(s.box(a0, a1, front, wing), 0, 15.5))
    p.append(part(s.box(a0, a1, front + 1.0, wing), 15.5, 16.5))
    # The stone plinth along the street, a little proud of the brick.
    p.append(part(s.box(a0, a1, front, front + 0.4), 0, 3.4))
    # The five-storey wing behind the hall, flat-roofed.
    p.append(part(s.box(a0 + 0.6, a1, wing, back), 0, 14.0))
    # The rooftop plant and railing enclosure on the wing.
    p.append(part(s.box(a0 + 3.0, a0 + 9.0, wing + 1.5, back - 1.5), 14.0, 15.2))
    corners = [(10.9, -13.2), (-16.4, -13.1), (-16.4, 9.2), (-16.2, 13.2), (-1.2, 13.2), (10.5, 13.2)]
    o = [s.at(a, b) for a, b in corners]
    # Its mark: the street front, five brick bays under the cornice, the tall window in the end bay.
    mark = ['.#########.',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '###########']
    # Seen from the corner of Liliom utca, as in the photographs: the brick front and the grey end wall with its sign.
    return {'o': [o + [o[0]]], 'p': p, 'v': 75, 'g': mark}
