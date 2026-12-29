"""Boris Georgiev City Art Gallery, Varna: the brick neo-Gothic building of the former boys' secondary school (opened
1885; sources disagree on the architect), a long range between two gabled wings.

Sources: OpenStreetMap's outline (way 225917836), which Esri's aerial view confirms; the gallery's own story on Google
Arts & Culture, with two old postcards showing the front and the south-west side, and a photograph of the front today; and a
Flickr photograph from the gate. The plan is OpenStreetMap's: 42 m along the front, wings 39 m deep. Heights are
estimated from the postcards against the 7.3 m width of the gables: eaves 10.5 m, main ridge about 17, gable shoulders
12.3, gable tops about 18. The dormers and chimneys on the postcards are gone from the aerial view and are left out,
and so is the school that adjoins the wings at the back.

`along` runs north-east with the entrance front, `out` south-east from it into the garden; 0, 0 is the record's pin.
"""


def draw(h):
    s = h.site(43.9)
    P = h.part
    p = [
        # the main range under its steep roof, hipped where it meets the wings
        P(s.box(-29.7, 12.3, -11.0, 7.0), 0, 10.2),
        P(s.box(-30.0, 12.6, -11.3, 7.3), 10.2, 17.0, 6.4, 'hipped'),
        # the entrance and its steps
        P(s.box(-10.4, -6.8, 7.0, 7.9), 0, 5.0),
        P(s.box(-12.0, -5.2, 7.9, 9.6), 0, 0.7),
    ]
    for a0, a1, f0, f1 in ((-29.7, -19.8, -29.7, -22.35), (1.9, 12.3, 5.1, 12.3)):
        # the wing behind
        p.append(P(s.box(a0, a1, -28.0, -8.0), 0, 10.2))
        p.append(P(s.box(a0 - 0.2, a1 + 0.2, -28.0, -4.0), 10.2, 15.0, 4.4, 'gabled'))
        # its front, standing 4 m forward, with the roof running back into the main one
        p.append(P(s.box(f0, f1, 5.0, 11.0), 0, 10.2))
        p.append(P(s.box(f0, f1, 1.0, 10.6), 10.2, 15.6, 5.0, 'gabled'))
        # the parapet gable: shoulders, slopes in steps, and the square top
        c = (f0 + f1) / 2
        p.append(P(s.box(f0 - 0.15, f1 + 0.15, 10.5, 11.2), 0, 12.3))
        z, w = 12.3, 3.2
        for k in range(6):
            p.append(P(s.box(c - w, c + w, 10.5, 11.2), z, z + 0.75))
            z += 0.75
            w -= 0.45
        p.append(P(s.box(c - 0.75, c + 0.75, 10.4, 11.3), z, 18.0))
    o = [s.ring([(-29.7, 11.0), (-22.35, 11.0), (-22.35, 7.0), (5.1, 7.0), (5.1, 11.0), (12.3, 11.0), (12.3, -28.0),
                 (1.9, -28.0), (1.9, -11.0), (-19.8, -11.0), (-19.8, -28.0), (-29.7, -28.0)])]
    # The garden front: two pointed gables and the roof between them.
    mark = ['.#.......#.',
            '.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.###.###.#',
            '#####.#####']
    return {'o': o, 'p': p, 'v': 330, 'g': mark}
