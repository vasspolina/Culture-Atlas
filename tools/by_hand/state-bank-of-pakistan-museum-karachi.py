"""State Bank of Pakistan Museum & Art Gallery, Karachi: the former Imperial Bank of India, a low sandstone building in
Greek dress. A portico of four columns with a tall inscribed attic stands between two pavilions on the north front,
towards I.I. Chundrigar Road; a long raised roof runs over the hall behind.

Sources: OpenStreetMap way 480194563 (outline), the Esri satellite view (parapets, raised roof) and photographs of the
north front: the museum's own on Google Arts & Culture, Arab News (2024) and Flickr (when it was the bank's library).
The Arts & Culture page dates it to the 1920s. No plan or published height was found.
Measured from the outline and the satellite view: plan sizes. Estimated: every height, from the doors and people in the
photographs (columns 6.5 m, cornices 9.4 m, attic of the portico 12 m, its palmettes 13.5 m). The south side is known only
from above. The bank's tower blocks to the south are other buildings and are left out.
`along` runs east with the front, `out` runs south, away from the street; zero is the record's pin.
"""


def draw(h):
    s = h.site(83.1)
    p = [
        # the body, set back a little at the ends as mapped
        h.part(s.ring([(-32.7, -9.9), (-22.2, -11.1), (20.5, -10.8), (20.4, -9.8), (23.8, -9.6), (23.6, 5.6), (20.0, 5.5), (20.0, 14.8),
                       (-32.7, 14.7), (-32.8, 6.7), (-35.2, 6.7), (-35.7, -9.7)]), 0, 9.6),
        h.part(s.box(-23.0, 11.5, -5.8, 1.2), 9.6, 10.9),       # raised roof over the hall
    ]
    for a0, a1, f in ((-32.4, -22.2, -19.5), (10.0, 20.8, -19.5)):      # pavilions, two columns between piers
        p += [
            h.part(s.box(a0, a1, f + 1.2, -9.8), 0, 9.4),
            h.part(s.box(a0, a1, f, f + 1.2), 0, 0.9),
            h.part(s.box(a0, a0 + 2.6, f, f + 1.2), 0.9, 7.4),
            h.part(s.box(a1 - 2.6, a1, f, f + 1.2), 0.9, 7.4),
            h.part(s.circle(a0 + 3.5, f + 0.6, 0.5, 12), 0.9, 7.4),
            h.part(s.circle(a1 - 3.5, f + 0.6, 0.5, 12), 0.9, 7.4),
            h.part(s.box(a0, a1, f, f + 1.2), 7.4, 9.0),
            h.part(s.box(a0 - 0.5, a1 + 0.5, f - 0.5, -10.4), 9.0, 9.4),        # cornice
            h.part(s.box(a0 + 0.3, a1 - 0.3, f + 0.3, -10.4), 9.4, 10.8),       # parapet
        ]
    # portico
    p += [
        h.part(s.box(-12.1, 0.8, -14.6, -10.9), 0, 9.4),
        h.part(s.box(-12.1, 0.8, -18.8, -14.6), 0, 0.9),
        h.part(s.box(-11.9, 0.6, -19.6, -18.8), 0, 0.6),
        h.part(s.box(-11.9, 0.6, -20.4, -19.6), 0, 0.3),
        h.part(s.box(-12.1, 0.8, -18.8, -14.6), 7.4, 9.0),
        h.part(s.box(-12.6, 1.3, -19.3, -10.4), 9.0, 9.4),
        h.part(s.box(-11.8, 0.5, -18.5, -8.0), 9.4, 11.6),                      # inscribed attic
        h.part(s.box(-9.0, -2.3, -18.5, -17.7), 11.6, 12.0),
        h.part(s.box(-6.3, -5.0, -18.5, -17.9), 12.0, 13.5),                    # palmettes
        h.part(s.box(-11.8, -11.0, -18.5, -17.7), 11.6, 12.8),
        h.part(s.box(-0.3, 0.5, -18.5, -17.7), 11.6, 12.8),
    ]
    p += [h.part(s.circle(-11.3 + k * 3.77, -18.1, 0.6, 14), 0.9, 7.4) for k in range(4)]
    o = s.ring([(-32.3, -19.7), (-22.3, -19.3), (-22.2, -11.1), (-12.1, -11.2), (-12.0, -18.8), (0.8, -18.7), (0.7, -11.0), (10.0, -10.7),
                (10.0, -19.5), (20.9, -19.5), (20.5, -10.0), (23.8, -9.6), (23.6, 5.6), (20.0, 5.5), (20.0, 14.8), (-32.7, 14.7),
                (-32.8, 6.7), (-35.2, 6.7), (-35.7, -9.7), (-32.7, -9.9)])
    return {'o': [o], 'p': p, 'v': 188, 'g': [
        '..#..#..#..',
        '..#######..',
        '..#######..',
        '.#########.',
        '..#.#.#.#..',
        '..#.#.#.#..',
        '..#.#.#.#..',
        '..#.#.#.#..',
        '.#########.',
        '###########',
    ]}
