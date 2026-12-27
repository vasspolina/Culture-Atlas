"""National Theatre, Yangon (built with Chinese aid, opened about 1990; renovated 2019 to 2022): a broad brick-faced box,
slightly bowed, that overhangs a glazed foyer on a terrace, with a wide flight of steps before it; behind it the auditorium
and a taller stage block, then lower rehearsal and dressing-room wings round planted courts.

Plan: OpenStreetMap's outline (124 x 111 m), and the roofs as nine dated Esri satellite pictures show them (2015 to 2023),
moved back for the pictures' lean. Heights are not published. The front's (terrace 3.8, underside of the box 6.7,
top 18.6) are scaled on a head-on photograph against the 43.8 m width; the stage block (24) and the hall in the
north-east (11.5) on an oblique photograph from the north-west; the hall roof, the east wing and the two courts' wings
are estimates. The front looks west.
`along` runs 87 degrees, from the front towards the back; `out` runs 177 degrees, south.
"""


def draw(h):
    s = h.site(87, 16.7837825, 96.1493481)
    p = []

    def box(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    # The bowed front: x of the facade at each point across its width.
    def bow(a, back, o=22):
        return s.ring([(a - 2.6 * (1 - (i / 5) ** 2), o * i / 5) for i in range(-5, 6)] + [(back, o), (back, -o)])

    # Steps, terrace, glazed foyer, the overhanging box.
    for i in range(6):
        box(-60 + 1.7 * i, -47, -11.5, 11.5, .62 * i, .62 * (i + 1))
    for q in (-1, 1):
        p.append(h.part(s.ring([(-59, q * 11.5), (-47, q * 11.5), (-47, q * 14), (-57, q * 14)]), 0, 4))
    p.append(h.part(bow(-46.8, -33), 0, 3.8))
    p.append(h.part(bow(-44, -33, 20), 3.8, 6.7))
    p.append(h.part(bow(-47.4, -33), 6.7, 18.6))
    # Side galleries at two storeys, the auditorium, the stage block.
    box(-33, 27, -22, 19, 0, 10)
    box(-33, 0, -17.5, 14, 10, 19.6)
    box(0, 20.5, -17, 13, 10, 24)
    box(20.5, 25, -15, 11, 10, 13)
    # South: the workshop beside the stage, and low wings round a planted court.
    box(-1, 19, 19, 27, 0, 8)
    box(-30.5, -18, 19, 50, 0, 5.5)
    box(-18, 14, 43, 50, 0, 5.5)
    box(3, 14, 27, 43, 0, 5.5)
    # North: a low pavilion and its link.
    box(-15.5, -2, -50, -35.5, 0, 5)
    box(-2, 9, -53, -34, 0, 6)
    box(-6, 4, -35.5, -22, 0, 4.5)
    # North-east: the rehearsal hall, a service end; east: the dressing-room wing, links round the second court.
    box(14, 43.5, -57.5, -30.5, 0, 11.5)
    box(43.5, 57.5, -57.5, -29, 0, 9.5)
    box(42, 60, -29, 9, 0, 8)
    box(27, 42, -30, -20, 0, 5)
    box(27, 60, 9, 18, 0, 5)
    # The front: parapet, window band, blank wall, dark foyer, steps.
    mark = ['###########',
            '#.........#',
            '###########',
            '###########',
            '###########',
            '###########',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.',
            '###########',
            '..#######..',
            '.#########.']
    o = [s.box(-60, -47, -14, 14), bow(-47.4, -33), s.box(-33, 27, -22, 19), s.box(-1, 19, 19, 27), s.box(-30.5, 14, 27, 50),
         s.box(-15.5, 9, -53, -34), s.box(14, 57.5, -57.5, -29), s.box(27, 60, -29, 18)]
    return {'o': o, 'p': p, 'v': 87, 'g': mark}
