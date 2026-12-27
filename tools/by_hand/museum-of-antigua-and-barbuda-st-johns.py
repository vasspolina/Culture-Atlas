"""Museum of Antigua and Barbuda: the old Court House, Long Street, St John's (the date over its door is 1750; the record
gives 1747).

A square two-storey block of pale stone with a plain parapet. The front to Long Street, on the north, has a pedimented door;
on the south two short wings hold an arcade of three arches with a timber wall over it, and that is where the museum's name
hangs. From Flickr photographs of the north front, of the north front from the corner, and of the south side twice; Esri
World Imagery for the roof. The outline is OpenStreetMap's (24.2 by 17.9 m, the court between the wings 11.3 by 2.8 m), which
fits the imagery. Heights are measured off the photographs, scaled by those widths: parapet about 12 m, string course 7.5 m,
door pediment 7.5 m, arches 5.5 m. The low hipped roof behind the parapet shows only from above; its height is an estimate,
as is the depth of the porch behind the arches.
`along` runs west to east; `out` runs south. The middle of the frame is the record's pin.
"""

RING = [(-12.1, -8.1), (12.1, -8.1), (12.1, 9.8), (5.65, 9.8), (5.65, 7.0), (-5.65, 7.0), (-5.65, 9.8), (-12.1, 9.8)]


def draw(h):
    s = h.site(91.9, 17.1221899, -61.8439077)
    p = []

    def box(a0, a1, o0, o1, z0, z1, roof=0, shape=''):
        p.append(h.part(s.box(a0, a1, o0, o1), z0, z1, roof, shape))

    # The body, the porch cut into its south side, and the two wings.
    box(-12.1, 12.1, -8.1, 3.8, 0, 12)
    box(-12.1, -5.65, 3.8, 9.8, 0, 12)
    box(5.65, 12.1, 3.8, 9.8, 0, 12)
    # The porch: a raised floor and steps, columns, the three arches stepped, the timber wall above.
    box(-5.65, 5.65, 3.8, 7.0, 0, 1.0)
    box(-4.6, 4.6, 7.0, 7.7, 0, 0.7)
    box(-4.6, 4.6, 7.7, 8.4, 0, 0.35)
    for a in (-5.4, -1.88, 1.88, 5.4):
        w = 0.25
        box(a - w, a + w, 6.4, 7.0, 1.0, 3.9)
        for d, z in ((0.45, 3.9), (0.85, 4.7), (1.3, 5.2)):
            box(max(-5.65, a - d), min(5.65, a + d), 6.4, 7.0, z, 5.5)
    box(-5.65, 5.65, 3.8, 7.0, 5.5, 11.5)
    # The string course and the lip of the parapet, on the three street sides.
    for z0, z1, w in ((7.2, 7.5, 0.18), (11.7, 12.0, 0.22)):
        box(-12.1 - w, 12.1 + w, -8.1 - w, -8.1, z0, z1)
        box(-12.1 - w, -12.1, -8.1, 9.8 + w, z0, z1)
        box(12.1, 12.1 + w, -8.1, 9.8 + w, z0, z1)
        box(-12.1, -5.65, 9.8, 9.8 + w, z0, z1)
        box(5.65, 12.1, 9.8, 9.8 + w, z0, z1)
    # The low hips behind the parapet.
    box(-11.2, 11.2, -7.2, 3.2, 12, 12.7, 0.7, 'hipped')
    # The door to Long Street: columns, entablature, pediment.
    for a in (-1.6, 1.6):
        box(a - 0.3, a + 0.3, -9.0, -8.1, 0, 5.6)
    box(-1.95, 1.95, -9.1, -8.1, 5.6, 6.3)
    for w, z0, z1 in ((1.95, 6.3, 6.6), (1.35, 6.6, 6.95), (0.75, 6.95, 7.2), (0.3, 7.2, 7.4)):
        box(-w, w, -9.1, -8.1, z0, z1)
    # The south side: two wings, the timber wall between them, three arches.
    mark = ['###.....###',
            '###########',
            '#.#######.#',
            '#.#.#.#.#.#',
            '#.#######.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###.#.#.###']
    return {'o': [s.ring(RING)], 'p': p, 'v': 2, 'g': mark}
