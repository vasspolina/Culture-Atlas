"""Museo Amparo, 2 Sur 708, Puebla: colonial buildings of the 17th and 18th centuries (the former Hospital de San Juan
de Letrán and the houses beside it) joined as a museum in 1991, remade by TEN Arquitectos (Enrique Norten), 2013.

Sources: OpenStreetMap's relation "Museo Amparo" (7948398), which maps only the corner block on 2 Sur and 9 Oriente;
the TEN Arquitectos drawings published by ArchDaily (axonometric, ground and roof plans, the section along 2 Sur, with
scale bars); Esri World Imagery over the block. The roof plan and the aerial view agree: one plot of about 72 m along
2 Sur by 88 m deep (wider at the back, behind the church on the 7 Oriente corner, which is not the museum), a roof
terrace with planters along 2 Sur, the steel and glass hall that rises through the middle of the corner block (the
white roof on the aerial view), three colonial courtyards roofed with glass pyramids in the ranges behind, and an
auditorium block at the back on the 9 Oriente side.
Published: the construction area (about 12,000 m2). Read off the drawings at their scale bars, so estimates: the
plot, the courts, the colonial ranges at about 10 to 11 m, the hall at about 16 m. `along` runs up 2 Sur from the
9 Oriente corner (OpenStreetMap's corner) towards 7 Oriente; `out` runs from 2 Sur into the block, along 9 Oriente.
"""


def draw(h):
    s = h.site(28, 19.040638, -98.1988033)
    part = h.part
    p = []

    def ranges(a0, a1, o0, o1, c, top):
        """Four ranges round a court c = (a0, a1, o0, o1), and the court's glass pyramid."""
        ca0, ca1, co0, co1 = c
        p.append(part(s.box(a0, a1, o0, co0), 0, top))
        p.append(part(s.box(a0, a1, co1, o1), 0, top))
        p.append(part(s.box(a0, ca0, co0, co1), 0, top))
        p.append(part(s.box(ca1, a1, co0, co1), 0, top))
        p.append(part(s.box(ca0, ca1, co0, co1), top - 2.0, top + 2.0, 3.0, 'pyramidal'))

    # The front on 2 Sur: two storeys whose roof is the terrace, with a parapet on the street.
    p.append(part(s.box(0, 58, 0, 22), 0, 10.0))
    p.append(part(s.box(0, 58, 0, 0.8), 10.0, 11.0))
    p.append(part(s.box(0, 22, 0, 0.8), 11.0, 12.0))          # the taller corner house on 9 Oriente
    # The corner block's back half, on 9 Oriente, and the terrace planters' low walls left out.
    p.append(part(s.box(0, 12, 22, 50), 0, 10.0))
    p.append(part(s.box(27, 52, 22, 50), 0, 10.0))
    # TEN's hall: steel and glass, through the middle of the corner block, its white roof above the terrace.
    p.append(part(s.box(12, 27, 8, 48), 0, 16.0))
    p.append(part(s.box(13, 26, 22, 34), 16.0, 17.5))         # the stair and lift head
    # The first court behind the terrace, next to the church.
    ranges(52, 72, 18, 48, (55, 68, 24, 40), 11.0)
    # The back: two courts side by side, and the ranges that close the block towards 7 Oriente.
    ranges(30, 56, 48, 88, (36, 51, 57, 78), 11.0)
    ranges(56, 88, 48, 88, (61, 77, 57, 78), 11.0)
    # The back on 9 Oriente: rooms and the auditorium.
    p.append(part(s.box(0, 30, 50, 68), 0, 10.0))
    p.append(part(s.box(0, 30, 68, 88), 0, 12.5))
    # The terrace's skylight boxes and the pergola over the café.
    p.append(part(s.box(38, 48, 25, 36), 10.0, 11.5))
    p.append(part(s.box(2, 10, 26, 34), 10.0, 11.0))

    o = [s.at(a, b) for a, b in ((0, 0), (72, 0), (72, 48), (88, 48), (88, 88), (0, 88))]
    mark = [
        '...#####...',
        '...#...#...',
        '...#####...',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
    ]
    return {'o': [o + [o[0]]], 'p': p, 'v': 80, 'g': mark}
