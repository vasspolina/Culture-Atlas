"""Museo de Bomberos de Santiago (MuBo), Santo Domingo 978: the fire brigade's museum in its own headquarters, the
Cuartel General on the corner of Paseo Puente, designed by Adolf Moller, begun in 1893 and opened in 1895 (Wikipedia).

The whole headquarters is drawn: the museum's door is in the wing on Santo Domingo and no source says where its rooms
end. The outline is OpenStreetMap's; the mansard range on Puente, the narrow light well behind it, the plain roofs of
the back and of the Santo Domingo wing, and the place of the tower are from an aerial photograph (Esri World Imagery),
allowing for its lean. Published: the tower is 37 m high. The stages of the tower are scaled to that from a photograph
of the corner (Flickr); the cornice at 12.6 m, the mansard and the corner turret are estimated from the same one. The
fronts were seen from the north-west only; the court side was not seen, and the number of dormers is an estimate.
`along` runs north up Puente (353.4 degrees), `out` runs east down Santo Domingo.
"""


def draw(h):
    s = h.site(353.4, -33.4362591, -70.6511572)
    part, box, ring = h.part, s.box, s.ring

    def front(d):
        """The range on Puente with its cut corner, drawn in by d metres."""
        c = 0.42 * d
        return ring([(-54.3 + d, -17.6 + d), (-0.2 - c, -17.6 + d), (2.9 - d, -14.5 + c), (2.9 - d, 3.2 - d), (-54.3 + d, 3.2 - d)])

    def square(a, o, r):
        return box(a - r, a + r, o - r, o + r)

    def turned(a, o, r):
        q = r * 1.4142
        return ring([(a - q, o), (a, o - q), (a + q, o), (a, o + q)])

    outline = ring([(-54.3, -17.6), (-0.2, -17.6), (2.9, -14.5), (3, 37.8), (-10.9, 38.1), (-10.7, 15.6), (-37.4, 15.5),
                    (-37.4, 7), (-40, 7), (-40, 15.3), (-47.6, 14.8), (-54.8, 12.5)])
    p = [
        # The range on Puente: two tall floors, the cornices, and the mansard in three steps with its flat top.
        part(front(0.3), 0, 12),
        part(front(0), 5.6, 6.2),
        part(front(-0.3), 12, 12.7),
        part(front(0.7), 12.7, 14.3),
        part(front(1.3), 14.3, 15.9),
        part(front(2.1), 15.9, 17.2),
        # The wing on Santo Domingo with the museum's door, and the back range across the light well.
        part(box(-10.6, 2.7, 3.2, 37.8), 0, 12),
        part(box(-10.8, 3.2, 3.2, 38), 12, 12.7),
        part(box(2.6, 3, 3.2, 37.8), 5.6, 6.2),
        part(box(-37.4, -10.6, 5.6, 15.5), 0, 10.5),
        part(box(-54.5, -40, 3.2, 14), 0, 10.5),
        part(box(-40, -37.4, 3.2, 7), 0, 10.5),
    ]
    # The turret on the cut corner.
    a, o = -1.5, -13.2
    p += [
        part(turned(a, o, 2.6), 0, 16.6),
        part(turned(a, o, 2.9), 16.6, 17.1),
        part(turned(a, o, 2.5), 17.1, 18.4),
        part(turned(a, o, 2.1), 18.4, 19.7),
        part(turned(a, o, 2.4), 19.7, 20.0),
        part(s.circle(a, o, 2.1, 20), 20.0, 21.5, 1.5, 'dome'),
        part(square(a, o, 0.15), 21.4, 23.4),
    ]
    # The bell tower in the middle of the Puente front.
    a, o = -28.5, -15.1
    p += [
        part(square(a, o, 2.9), 0, 21.2),
        part(square(a, o, 3.2), 17.4, 17.9),
        part(square(a, o, 3.4), 21.2, 21.9),
        part(square(a, o, 2.6), 21.9, 23.4),
        part(square(a, o, 2.15), 23.4, 25.6),
        part(square(a, o, 2.5), 25.6, 26.3),
        part(s.circle(a, o, 1.1, 8), 26.3, 29.7),
        part(s.circle(a, o, 2.15, 8), 29.7, 30.4),
        part(s.circle(a, o, 1.75, 8), 30.4, 31.2),
        part(s.circle(a, o, 1.2, 8), 31.2, 32.1),
        part(s.circle(a, o, 0.85, 8), 32.1, 33.8),
        part(s.circle(a, o, 1.0, 16), 33.8, 34.8, 1, 'dome'),
        part(square(a, o, 0.12), 34.7, 37),
    ]
    for da, do in ((-1.45, -1.45), (-1.45, 1.45), (1.45, -1.45), (1.45, 1.45)):
        p.append(part(square(a + da, o + do, 0.25), 26.3, 29.7))
    for da, do in ((-1.9, 0), (1.9, 0), (0, -1.9), (0, 1.9)):
        p.append(part(square(a + da, o + do, 0.25), 26.3, 29.7))
        # The clock gables on the four sides of the slate skirt.
        p.append(part(box(a + da * 1.1 - 0.9, a + da * 1.1 + 0.9, o + do * 1.1 - 0.9, o + do * 1.1 + 0.9), 21.9, 24.6, 0.8, 'pyramidal'))
    # The dormers on both streets.
    for d in (-51, -44.5, -38, -19.5, -13, -7):
        p.append(part(box(d - 1.3, d + 1.3, -17.5, -15), 12.7, 15.9))
        p.append(part(box(d - 1.5, d + 1.5, -17.7, -14.9), 15.9, 16.7, 0.6, 'pyramidal'))
    for d in (-8.5, -3.5, 1.4):
        p.append(part(box(0.2, 2.8, d - 1.3, d + 1.3), 12.7, 15.9))
        p.append(part(box(0.1, 3, d - 1.5, d + 1.5), 15.9, 16.7, 0.6, 'pyramidal'))
    # The corner turret on the left, the bell tower on the right.
    mark = ['........#..',
            '........#..',
            '.......###.',
            '.......#.#.',
            '..#....###.',
            '.###..#####',
            '.###..#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#']
    return {'o': [outline], 'p': p, 'v': 140, 'g': mark}
