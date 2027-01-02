"""Musée Mathurin Méheut, in the national stud farm (Haras national), Lamballe-Armor, Brittany.

The museum moved here in June 2022 (architect Françoise Mauffret): an old stable, no. 12, with a tall slate roof over its
front end, joined by a long glass gallery to a low reception pavilion, which the culture ministry's page calls shared
("mutualisé"). The gatehouse at the pavilion's south corner is a different building and is not drawn.

Sources: IGN LiDAR HD (surface less terrain) and the IGN aerial, for every wall line and height but one; OpenStreetMap does not
map the stable or the gallery yet. Photographs with the museum's name on the glass (Le Télégramme, haras-lamballe.com).
Measured above the ground at the tower's door: stable eaves 5.0, ridge 10.6; tower eaves 8.3; gallery 4.0; pavilion 3.6 at the
edge, 4.9 at the point (it stands on ground 0.7 m higher).
The top of the tower roof, 15.3, is the twin tower's of the stable across the drive: the scan missed the steep point of this one
(its highest return is 11.4) and the photographs give about 15.

Stable frame: `along` runs south-east towards the tower, `out` south-west. Gallery frame: `along` runs south-east, `out` south-west.
"""


def draw(h):
    s = h.site(145.4, 48.47046, -2.51877)
    g = h.site(126.5, 48.4703, -2.51865)
    p = []

    def roof(ring, base, eave, top, shape, falls=None):
        q = h.part(ring, base, top, round(top - eave, 2), shape)
        q[5] = falls
        p.append(q)

    # the stable and the small gable over its side door
    roof(s.box(-24.2, 5.5, -12.7, 1.6), 0, 5.0, 10.6, 'gabled')
    roof(s.box(-10.3, -7.2, -12.9, -9), 0, 4.9, 6.4, 'gabled', 145.4)
    # the tower at its front end: flared skirt, steep roof, gable over the door
    p.append(h.part(s.box(5.2, 11.5, -10.8, -1.2), 0, 8.3))
    roof(s.box(4.9, 11.8, -11.1, -0.9), 8.3, 8.3, 11.2, 'hipped')
    roof(s.box(6.7, 10.1, -9.2, -2.8), 9.6, 9.6, 15.3, 'hipped')
    roof(s.box(8.4, 11.9, -8.9, -3.1), 8.3, 8.3, 11.3, 'gabled', 235.4)
    # the glass gallery, its two links to the stable, the reception pavilion
    gal = [(-44.6, 1.5), (-10, 0), (-10, -1.3), (16.5, -1.3), (30, -0.5), (30, 7.6), (-47, 8.2)]
    p.append(h.part(g.ring(gal), 0, 4.0))
    p.append(h.part(g.box(-12.3, -8.5, -8, 0), 0, 3.8))
    p.append(h.part(g.box(-29.6, -27.2, -10, 1), 0, 3.0))
    roof(g.box(16.5, 30, -13, -1.3), 0, 3.6, 4.9, 'pyramidal')
    o = [s.box(-24.2, 11.5, -12.7, 1.6), g.ring(gal), g.box(16.5, 30, -13, -1.3)]
    return {'o': o, 'p': p, 'v': 300, 'g': [
        '......#....',
        '.....###...',
        '.....###...',
        '....#####..',
        '...#######.',
        '....#...#..',
        '....#.#.#..',
        '#####...#..',
        '#.#.#.#.###',
        '#.#.#.#.#.#',
    ]}
