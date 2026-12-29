"""Salford Museum and Art Gallery, The Crescent, Peel Park: a red-brick block with two long wings end-on to the front, a
pediment at each wing's end, arched porches before them, half-round bays on the park side and glazed roofs along the top.

Measured: parapets, glazed roofs, bays and the stair block, from the Environment Agency's open 1 m laser survey (first return).
The plan is OpenStreetMap's (way 67191154); the survey agrees in shape and size but lies about 2 m further south, and the
drawing stands on the mapped outline, as the street map does. Heights are above the car park at the front (40.5 m above sea
level); the park side lies 1 to 2.5 m lower, and the drawing is level.
Estimated from photographs: the porches' depth, columns and height, the width and depth of the blocks under the pediments.
Seen: the front, the west side and the park side in photographs, and all roofs from the air.
Left out: balustrades, carved arches, chimneys, and the buildings of the university beside it.

`along` runs along the front from west to east (bearing 103.5), `out` runs south, towards the front, metres from h.site's point.
"""


def draw(h):
    s = h.site(103.5, 53.485178, -2.271792)
    part, box, ring = h.part, s.box, s.ring

    def ns(r, base, top, roof):                             # a gable whose ridge runs from front to back
        return [[r], base, top, roof, 'gabled', 103.5, 0]
    p = [
        part(box(-16.2, 8.6, -14.2, 14.6), 0, 13.2),        # middle block
        part(box(-28, -16.2, -16.5, 16.5), 0, 13.3),        # west wing
        part(box(8.6, 20.9, -16.4, 17.2), 0, 13.3),         # east wing
        ns(box(-26.4, -17.8, -15.2, 15.2), 13.3, 17.3, 3),  # glazed roofs of the wings
        ns(box(10.4, 19.1, -15.2, 16), 13.3, 17.3, 3),
        part(box(-14.8, 7.8, -11.7, -5.9), 13.2, 16.7, 1.2, 'gabled'),      # and of the middle block
        part(box(-14.8, 7.8, 6, 11.8), 13.2, 16.7, 1.2, 'gabled'),
        part(box(-14, -5.5, -2.2, 2.4), 13.2, 15.3),
        part(box(-3, 6, -2.2, 1.6), 13.2, 15.4),
        part(box(20.9, 22.8, -1.8, 3.8), 0, 9.7),           # stair block on the east side
        part(box(22.8, 28, -1.8, 4.6), 0, 14.8),
    ]
    for c, back, front in ((-22.1, -16.5, 16.5), (14.8, -16.4, 17.2)):
        p.append(ns(box(c - 4.1, c + 4.1, front - 1.6, front), 13.3, 17.8, 2.3))        # pediments
        p.append(ns(box(c - 4.1, c + 4.1, back, back + 1.6), 13.3, 17.8, 2.3))
        p.append(part(s.arc(c, back, 0, 4.2, 180, 360, 16), 0, 6.6))                    # bay on the park side
        p.append(part(box(c - 4, c + 4, front, front + 3), 6.4, 8.2))                   # porch
        p.append(part(box(c - 4, c + 4, front, front + 3), 0, .9))
        p.append(part(box(c - 2.7, c + 2.7, front + 3, front + 4.4), 0, .45))           # steps
        for x in (-3.6, -1.35, 1.35, 3.6):
            p.append(part(box(c + x - .35, c + x + .35, front + 2.3, front + 3), .9, 6.4))
    outline = ring([(-28, -16.5), (-26.3, -16.5), (-25.5, -19.1), (-22.1, -20.7), (-18.8, -19.1), (-17.9, -16.5), (-16.2, -16.5), (-16.2, -14.2), (8.6, -14.2), (8.6, -16.4), (10.6, -16.4),
                    (11.4, -19.1), (14.8, -20.6), (18.2, -19.1), (19, -16.4), (20.9, -16.4), (20.9, -1.8), (28, -1.8), (28, 4.6), (22.8, 4.6), (22.8, 3.8), (20.9, 3.8), (20.9, 17.2),
                    (18.8, 17.2), (18.8, 20.2), (10.8, 20.2), (10.8, 17.2), (8.6, 17.2), (8.6, 14.6), (-16.2, 14.6), (-16.2, 16.5), (-18.1, 16.5), (-18.1, 19.5), (-26.1, 19.5), (-26.1, 16.5), (-28, 16.5)])
    # Two pediments with the long arched front between them and a porch under each.
    mark = ['.#.......#.',
            '###.....###',
            '###########',
            '###########',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#######.#']
    return {'o': [outline], 'p': p, 'v': 35, 'g': mark}
