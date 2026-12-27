"""Sochi Art Museum, Kurortny prospekt 51: a tall temple front of four columns on a square, set across a long low wing
with a small pediment at each side.

The plan is OpenStreetMap's (84.6 m long); on Esri's satellite picture the middle block is about 16 m wide at its roof,
not the 19.6 m mapped, and is drawn so. The heights are scaled from a frontal and an oblique photograph (Flickr), using
those widths: steps 1.4 m, columns to 13.6 m, eaves about 16 m, top of the pediment about 20 m, side wings 9 m to the
eaves and about 12.5 m to the ridge. They are estimates; OpenStreetMap's 10 and 13 m are too low for the columns.
The back is known only from above, and the depth of the porch is read from the oblique photograph.
`along` runs south-east from the square to the back (135.9 degrees); `out` runs south-west along the front.
"""


def draw(h):
    s = h.site(135.9, 43.576192, 39.728377)
    part, box = h.part, s.box
    m, w = -10.1, 8.0                    # axis and half width of the middle block
    front, back = -33.5, 3.2
    p = [
        # The long wing, and the two pedimented fronts that step out of it.
        part(box(-10.7, back, -52.5, 32.1), 0, 12, 3.2, 'hipped'),
        part(box(-18.6, -3.7, -40.8, -27.9), 0, 12.6, 3.6, 'gabled'),
        part(box(-18.6, -3.7, 8.6, 20.8), 0, 12.6, 3.6, 'gabled'),
        # Middle block: hall behind the porch, then one roof over hall and porch.
        part(box(front, -28.6, m - w, m + w), 0, 1.4),
        part(box(-28.6, back, m - w + 0.5, m + w - 0.5), 0, 13.6),
        part(box(front, back, m - w + 0.3, m + w - 0.3), 13.6, 15.5),
        part(box(front - 0.5, back + 0.4, m - w - 0.4, m + w + 0.4), 15.5, 16.1),
        part(box(front - 0.5, back + 0.4, m - w - 0.4, m + w + 0.4), 16.1, 20, 3.9, 'gabled'),
    ]
    # The steps, spreading in front.
    for i in range(4):
        p.append(part(box(front - 0.9 * (i + 1), front - 0.9 * i, m - w, m + w), 0, 1.4 - 0.28 * (i + 1)))
    # Four columns in front and one more behind each corner one.
    for a, k in [(front + 1.1, (-1, -1 / 3, 1 / 3, 1)), (-29.6, (-1, 1))]:
        for x in k:
            o = m + x * (w - 1.3)
            p.append(part(s.circle(a, o, 0.75, 12), 1.4, 12.2))
            p.append(part(box(a - 0.95, a + 0.95, o - 0.95, o + 0.95), 12.2, 13.6))
    outline = [(front - 3.6, m - w), (front - 3.6, m + w), (-10.7, m + w), (-10.7, 8.6), (-18.6, 8.6), (-18.6, 20.8),
               (-10.7, 20.8), (-10.7, 32.1), (back, 32.1), (back, -52.5), (-10.7, -52.5), (-10.7, -40.8), (-18.6, -40.8),
               (-18.6, -27.9), (-10.7, -27.9), (-10.7, m - w)]
    # The high pediment on its columns between the two low wings.
    mark = ['.....#.....',
            '...#####...',
            '..#######..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '..#.#.#.#..',
            '###.#.#.###',
            '###.#.#.###',
            '###########']
    return {'o': [s.ring(outline)], 'p': p, 'v': 150, 'g': mark}
