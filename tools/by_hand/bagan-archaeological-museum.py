"""Bagan Archaeological Museum, Old Bagan (opened 1998, Department of Archaeology).

A long hall on an east-west line between two square wings, each round a small court. The ground floor is a white
arcade that carries a terrace; the upper floor stands back on it under red roofs that climb in tiers to a row of
spired towers on the hall's ridge. The entrance porch faces the garden and fountain to the east.

Sources: Esri's aerial (zoom 18) for the plan; OpenStreetMap maps the grounds (way 161764113, named) and the wings as
eleven plain blocks (ways 243007908 to 243007926), which agree with the aerial within 4 m and give the turn of the
axis, 6.5 degrees north of east. Photographs: the garden front from the fountain (vivutravel.com, alamy.com), the
north-east corner (asiatravelandleisure.com), the west side with its steps (gnlm.com.mm), a far view of a long side
(istockphoto.com).
Heights: none is published. Read from the photographs: the arcade is one tall storey (6.5 m, people and doors beside
it), the upper floor another (eaves 10.5 m); the tiers and spires above are in proportion to those on the far view
(hall ridge 21, spires 26) and may be 3 m out.

`along` runs east by north (bearing 83.5) from the middle of the hall; `out` runs south.
"""


def draw(h):
    s = h.site(83.5, 21.167791, 94.856059)
    p = []

    def B(a0, a1, o0, o1, b, t, r=0, sh='', both=True):
        p.append(h.part(s.box(a0, a1, o0, o1), b, t, r, sh))
        if both:
            p.append(h.part(s.box(a0, a1, -o1, -o0), b, t, r, sh))

    half = [(-63, 0), (-63, -16), (-60, -16), (-60, -27), (-44, -27), (-44, -51), (-30, -51), (-30, -59), (6, -59),
            (6, -51), (20, -51), (20, -35), (35, -35), (35, -16), (43, -16), (43, 0)]
    o = half + [(a, -u) for a, u in reversed(half)]
    p.append(h.part(s.ring(o), 0, 6.5))                       # the arcade and its terrace
    # the hall: upper floor, then three roofs one on another, then the towers on the ridge
    B(-40, 38, -11, 11, 0, 14.5, 4, 'gabled', False)
    B(-30, 28, -8, 8, 14.5, 18.5, 3, 'gabled', False)
    B(-16, 14, -5.5, 5.5, 18.5, 21, 2, 'gabled', False)
    for a in (-10, 8):
        B(a - 2.5, a + 2.5, -2.5, 2.5, 20, 22.5, 0, '', False)
        B(a - 1.8, a + 1.8, -1.8, 1.8, 22.5, 26, 3.5, 'pyramidal', False)
    B(38, 47, -6, 6, 0, 12, 3, 'gabled', False)              # entrance porch
    # the two wings (drawn once, mirrored): two bars, two cross bars, the lower corner blocks
    B(-39, -25, 11, 46, 0, 13.5, 3, 'hipped')
    B(1, 15, 11, 46, 0, 13.5, 3, 'hipped')
    B(-25, 1, 11, 27, 0, 13.5, 3, 'hipped')
    B(-27, 3, 38, 54, 0, 13.5, 3, 'hipped')
    B(-19, -5, 41, 51, 13.5, 16.5, 2, 'hipped')
    B(-13.5, -10.5, 44.5, 47.5, 16, 19.5, 2.5, 'pyramidal')
    B(15, 30, 11, 30, 0, 12, 2.5, 'hipped')
    B(-55, -39, 11, 22, 0, 12, 2.5, 'hipped')
    return {'o': [s.ring(o)], 'p': p, 'v': 263.5, 'g': [
        '.....#.....',
        '....###....',
        '...#####...',
        '..#######..',
        '.#.#####.#.',
        '###########',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#']}
