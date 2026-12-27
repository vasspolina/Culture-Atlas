"""Galleria Spada, Rome: Palazzo Spada, a cardinal's palace round a square court, on the piazza Capo di Ferro.

Four tall ranges stand round the arcaded court: a street range with a tiled slope to the piazza and a terrace behind it,
two side ranges, and a deep garden range under a hipped roof with a small roof hut. The gallery wing runs back from it
along the garden. Borromini's false-perspective colonnade is the low piece beside the small citrus court.

Measured: the outline, both courts and the colonnade's place, from OpenStreetMap (where the whole is one block with no height).
Seen in photographs: the street front (Flickr), the court from three sides (Flickr), a section and plan of the colonnade
(Wikimedia Commons), and the roofs from above (Esri World Imagery).
Estimated: every height. The court walls were scaled from the court's mapped width on a photograph, about 19 m to the
eaves; the lower wings were compared with them by how far their walls lean on the aerial photograph. The small houses
along the street to the south-east are inside the mapped outline of the palace and are drawn as plain blocks.

`along` runs with the street front, to the south-east; `out` runs from the piazza back to the garden, to the south-west.
"""


def draw(h):
    s = h.site(132, 41.894194, 12.471944)
    part = h.part

    def lean(ring, base, top, roof, down):
        q = part(ring, base, top, roof, 'skillion')
        q[5] = down
        return q

    p = [
        # The street range: a tiled slope to the piazza, a terrace behind it.
        part(s.ring([(-22.1, -5.7), (13.0, -5.3), (13.8, 7.3), (-23.4, 7.3)]), 0, 19.0),
        part(s.ring([(-22.6, -6.3), (13.5, -5.9), (13.5, -5.0), (-22.6, -5.4)]), 18.3, 19.3),
        lean(s.ring([(-22.1, -5.5), (13.0, -5.1), (13.3, 1.6), (-22.8, 1.6)]), 19.0, 21.6, 2.4, 42),
        # The side ranges of the court.
        part(s.ring([(-23.4, 7.3), (-6.7, 7.3), (-6.7, 23.6), (-25.0, 23.6)]), 0, 21.8, 2.6, 'gabled'),
        lean(s.box(7.4, 14.4, 1.6, 45.0), 0, 21.2, 2.0, 132),
        lean(s.box(5.0, 7.4, 7.3, 45.0), 0, 21.2, 0.9, 312),
        # The garden range, and the hut on its roof.
        part(s.ring([(-25.0, 23.6), (5.0, 23.6), (5.0, 44.9), (-27.1, 44.2)]), 0, 23.0, 3.8, 'hipped'),
        part(s.box(-20.5, -14.8, 26.5, 31.5), 19.0, 24.4, 1.2, 'pyramidal'),
        # Its short return at the west corner.
        part(s.ring([(-27.1, 44.2), (-13.7, 44.2), (-14.0, 53.3), (-27.9, 52.8)]), 0, 12.0),
        # The gallery wing along the garden.
        part(s.ring([(14.4, 31.0), (28.6, 31.0), (28.6, 46.9), (28.4, 68.2), (21.3, 68.0), (21.8, 54.0), (14.5, 53.8)]), 0, 14.8),
        part(s.box(14.4, 28.6, 31.0, 53.8), 14.8, 18.0, 3.2, 'hipped'),
        part(s.box(21.4, 28.5, 50.0, 68.0), 14.8, 17.2, 2.4, 'hipped'),
        # Borromini's colonnade, and the low range under the roof garden beside the citrus court.
        part(s.ring([(27.4, 14.1), (40.2, 14.4), (40.1, 17.5), (27.3, 17.2)]), 0, 6.5),
        part(s.ring([(27.3, 17.2), (35.4, 17.4), (34.5, 41.9), (28.6, 41.7), (28.6, 31.0), (27.1, 31.0)]), 0, 8.0),
        # Low sheds behind.
        part(s.ring([(28.6, 46.9), (45.2, 47.2), (44.5, 68.8), (28.4, 68.2)]), 0, 7.5, 1.5, 'hipped'),
        part(s.ring([(37.7, 26.3), (51.6, 26.7), (51.2, 37.7), (45.5, 37.5), (45.2, 47.2), (37.0, 47.1)]), 0, 4.5),
        # The small houses on the street.
        part(s.ring([(13.0, -5.3), (20.0, -4.7), (20.0, 8.9), (14.4, 8.9)]), 0, 14.0, 1.5, 'gabled'),
        part(s.ring([(20.0, -4.7), (39.0, -3.1), (39.0, 9.1), (20.0, 8.9)]), 0, 14.5, 2.0, 'gabled'),
        part(s.ring([(27.4, 9.1), (39.0, 9.1), (40.2, 14.4), (27.4, 14.1)]), 0, 10.0),
        part(s.ring([(39.0, -3.1), (56.1, -1.6), (55.6, 12.6), (55.5, 15.1), (40.2, 14.4), (39.0, 9.1)]), 0, 13.5, 1.8, 'hipped'),
    ]
    o = s.ring([(44.6, 67.2), (45.5, 37.5), (51.2, 37.7), (51.6, 26.7), (37.7, 26.3), (37.0, 47.1), (29.5, 46.9), (29.7, 41.7),
                (34.5, 41.9), (35.4, 17.4), (40.1, 17.5), (40.2, 14.4), (55.5, 15.1), (56.1, -1.6), (13.0, -5.3), (-22.1, -5.7),
                (-27.9, 52.8), (-14.0, 53.3), (-13.7, 44.2), (14.8, 45.1), (14.5, 53.8), (21.8, 54.0), (21.3, 68.0), (44.5, 68.8)])
    court = s.ring([(-6.6, 7.3), (-6.8, 23.5), (4.9, 23.6), (5.1, 7.4)])
    citrus = s.ring([(16.3, 8.9), (15.9, 30.9), (27.1, 31.0), (27.4, 9.1)])
    # Its mark: cornice, attic windows, statues between tall windows, plain base with the door.
    mark = ['###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '.#########.',
            '.#.##.##.#.',
            '.####.####.',
            '.####.####.']
    # From the piazza, across the street.
    return {'o': [o, court, citrus], 'p': p, 'v': 205, 'g': mark}
