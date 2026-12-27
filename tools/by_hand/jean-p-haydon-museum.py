"""Jean P. Haydon Museum, Fagatogo: the former Navy Building 43, its fale and the two-storey extension of 2018-19.

From the museum's own photograph of the whole front from the south-west (after the renovation), a Commons photograph of the
fale, and the three photographs in the National Register file of 1972 (both long sides and the porch, when it was the post
office). The plan is OpenStreetMap's outline, with one change: it carries the extension's front only half as far east as
the photograph shows, so the front is drawn on to the step in the rear wall. No aerial picture is open here. No height is
published: they are read off the museum's photograph with a camera fitted to the mapped corners, good to about half a
metre: old eave 4.7 m, old ridge 7.5 m, extension eave 6.6 m, its ridge 9.2 m, fale 5 m. The depth of the porch, the
recess behind the arcade and the ridge of the rear wing are estimates. The ground is drawn level.

`along` runs with the street, to the east-north-east; `out` runs towards the street.
"""


def draw(h):
    s = h.site(64.3, -14.2777843, -170.687604)
    p = []

    def box(a0, a1, o0, o1, base, top, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top, roof, shape))

    # The old commissary: one storey of concrete blocks, its end to the street, under a hipped roof.
    box(-6.4, 6.4, -28.0, 2.0, 0, 4.4)
    box(-7.0, 7.0, -28.4, 2.6, 4.4, 7.5, 2.9, 'hipped')
    # The porch on the street: a lean-to roof on columns, a low wall between them.
    p.append([[s.box(-7.0, 7.0, 2.0, 5.5)], 3.0, 4.2, 1.0, 'skillion', 154.3, 0])
    for a in (-6.5, -2.2, 2.2, 6.5):
        box(a - 0.3, a + 0.3, 4.6, 5.2, 0, 3.1)
    for a0, a1 in ((-6.2, -2.5), (2.5, 6.2)):
        box(a0, a1, 4.8, 5.0, 0, 0.9)
    # The rear wing, with the mural on its front, that joins the old building to the extension.
    box(-20.5, -6.4, -26.1, -15.8, 0, 4.4)
    box(-20.5, -2.0, -26.5, -15.3, 4.4, 6.8, 2.2, 'hipped')
    # The extension: the upper floor stands forward on an arcade and, at the west end, on open galleries.
    box(-39.6, -20.5, -26.1, -15.0, 0, 3.3)
    box(-39.6, -20.5, -26.1, -12.8, 3.3, 6.4)
    box(-42.0, -39.6, -26.1, -12.8, 3.1, 3.5)
    for i in range(6):
        a = -39.4 + i * 3.7
        box(a - 0.25, a + 0.25, -13.3, -12.8, 0, 3.3)
    for o in (-25.6, -19.5, -13.3):
        box(-42.0, -41.5, o, o + 0.5, 0, 6.4)
    box(-42.4, -20.1, -26.5, -12.4, 6.4, 9.2, 2.6, 'hipped')
    # The name and the round badge over the entrance, and the balcony under them.
    box(-33.4, -28.2, -12.8, -12.2, 3.8, 7.3)
    p.append(h.part(s.ring([(-32.4, -12.8), (-29.2, -12.8), (-29.2, -12.2), (-32.4, -12.2)]), 7.3, 8.3))
    box(-33.4, -28.2, -12.2, -11.6, 3.3, 4.2)
    # The fale: a round-ended roof of shingles on posts.
    fale = [(-8.1, -6.8), (-9.2, -8.4), (-11.4, -9.1), (-13.3, -8.8), (-14.8, -7.2), (-15.2, -1.3), (-14.1, 0.2), (-12.2, 1.1),
            (-10.1, 0.6), (-8.5, -1.0)]
    ca, co = -11.7, -4.0

    def scaled(fa, fo):
        return s.ring([(ca + (a - ca) * fa, co + (o - co) * fo) for a, o in fale])

    p.append(h.part(scaled(0.98, 0.98), 0, 0.4))
    for a, o in fale:
        a, o = ca + (a - ca) * 0.86, co + (o - co) * 0.86
        box(a - 0.15, a + 0.15, o - 0.15, o + 0.15, 0.4, 2.5)
    for f, g, z in ((1, 1, 2.5), (0.84, 0.88, 3.0), (0.68, 0.78, 3.5), (0.5, 0.68, 4.0), (0.32, 0.58, 4.5)):
        p.append(h.part(scaled(f, g), z, z + 0.5))
    o = [s.ring([(-42, -26.1), (-20.5, -26.1), (-20.5, -28.4), (7, -28.4), (7, 5.5), (-7, 5.5), (-7, -15.8), (-20.5, -15.8),
                 (-20.5, -12.8), (-42, -12.8)]), s.ring(fale)]
    # Its mark: the fale, a round-shouldered roof on posts.
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '.#..#.#..#.',
            '###########']
    # Seen from across the street, as in the museum's photograph.
    return {'o': o, 'p': p, 'v': 10, 'g': mark}
