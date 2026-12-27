"""Museo Memorial de la Resistencia Dominicana, calle Arzobispo Nouel 210, Santo Domingo; opened May 2011. A town house with two
floors: five bays on the street, and an L of galleries round a patio behind.

Which house: OpenStreetMap writes the museum's name on the narrow house next door to the east. Photographs of the front
(Wikimedia Commons, Flickr) show five bays with a door at each end, a low arched house signed "ana" touching it on the
west and a red wall on the east, and the patio with its L of wooden galleries. That is the wider house, mapped without a
name, whose L and patio show in Esri World Imagery.
Measured: the plan, from OpenStreetMap (18.9 m of front, 30 m deep); the galleries' width from the imagery.
Estimated: heights, from the people at the door. `along` runs east with the street (bearing 76) from the northwest corner,
`out` runs south, into the block.
"""


def draw(h):
    s = h.site(75.9, 18.4716828 + 2.1 / 111320, -69.8879802 - 25.1 / 105586)
    part, box, ring = h.part, s.box, s.ring
    p = [part(box(0, 18.9, 0, 15.2), 0, 8.9),
         part(ring([(0, 15.2), (5.1, 15.2), (5.1, 30.2), (0, 30.2)]), 0, 8.6),
         part(box(-.1, 19, -.35, .5), 8.2, 8.7),          # cornice
         part(box(0, 18.9, 0, .4), 8.9, 9.7)]             # parapet
    # Cornice between the floors, pilasters, balconies.
    p.append(part(box(0, 18.9, -.2, .1), 4.4, 4.8))
    st = 18.3 / 5
    for i in range(6):
        p.append(part(box(i * st, i * st + .6, -.2, .1), 0, 8.2))
    for i in range(5):
        c = .3 + (i + .5) * st
        p.append(part(box(c - 1, c + 1, -.7, .1), 4.8, 5.8))
        p.append(part(box(c - .9, c + .9, -.35, .1), 7.6, 7.9))
    for c in (.3 + .5 * st, .3 + 4.5 * st):               # steps at the two doors
        p.append(part(box(c - .9, c + .9, -.6, .1), 0, .5))
    # Galleries: floor, roof and posts, on the two sides of the patio.
    p.append(part(box(5.1, 17.6, 15.2, 17.6), 3.9, 4.4))
    p.append(part(box(5.1, 7.4, 17.6, 30.2), 3.9, 4.4))
    p.append(part(box(5.1, 17.6, 15.2, 17.9), 7.4, 7.8))
    p.append(part(box(5.1, 7.7, 17.9, 30.2), 7.4, 7.8))
    for a in (10.4, 13.7, 17.2):
        p.append(part(box(a, a + .4, 17.1, 17.5), 0, 7.4))
    for q in (17.1, 20.3, 23.5, 26.7, 29.8):
        p.append(part(box(6.9, 7.3, q, q + .4), 4.4, 7.4))
    o = ring([(0, 0), (18.9, 0), (18.9, 15.2), (17.6, 15.2), (17.6, 17.9), (7.7, 17.9), (7.7, 30.2), (0, 30.2)])
    mark = ['###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '#.#######.#']
    return {'o': [o], 'p': p, 'v': 195, 'g': mark}
