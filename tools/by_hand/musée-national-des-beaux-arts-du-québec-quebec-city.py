"""Musee national des beaux-arts du Quebec, Quebec City: the joined complex on the Plains of Abraham, drawn as one.

Three buildings stand joined in a row: the Pavillon Gerard-Morisset (Wilfrid Lacroix, opened 1933 as the Musee de la
province, neoclassical, stone, flat roofs), the Pavillon Charles-Baillairge (the old Quebec prison, Charles
Baillairge, 1861 to 1867, a stone block with hipped metal roofs and an octagonal lantern tower; museum since 1991) and
between them the Espace Riopelle - Pavillon Michael Audain (Les architectes FABG, opened October 2026 in place of the
1991 central pavilion with its glass pyramids: three storeys, 5,600 m2, a glass entrance hall under a grey band with a
glazed upper volume under a zinc roof). They read as one building and are drawn together. The fourth pavilion, the
Pierre Lassonde (OMA, 2016), stands apart across the park on the Grande Allee, joined only underground, and is not
drawn here (OpenStreetMap way 487158604, about 90 m north of the pin).

Sources: OpenStreetMap (ways 162042838 Gerard-Morisset, 162042839 Michael Audain, 103860528 Charles-Baillairge, inner
rings of the museum's relation 3616083; outlines taken as mapped, they match the Esri aerial); the Esri aerial (flat
roofs of the Morisset cross and the stepped low wing east of it; the Audain's hipped zinc roof and flat east block,
taken during construction); Wikimedia Commons photographs of the Baillairge from the west ("Musee national des
beaux-arts du Quebec building.jpg", "MNBAQ-Pavillon Charles-Baillairge-Quebec.jpg") and of the Morisset with the old
central pavilion; the museum's photograph of the new entrance (21 Oct 2026) and the architects' rendering.

Published: the Audain's three storeys and floor area; no heights are published for any pavilion. Estimated from the
photographs: the Morisset at 17 m with its middle to 20 m and the stepped east wing at 6 and 10 m; the Audain's
entrance level at 7 m, the glazed upper volume to 19 m under a 4 m hipped roof, the east gallery block 17 m; the
Baillairge's four-storey block to 21 m (eaves 16.5), its three-storey wing to 16 m (eaves 12.5), the tower to 29 m
with its lantern to 32 m. The tower's place at the junction of block and wing is read from the photographs.

`along` runs south-east (bearing 138), with the Baillairge's long wing and the Audain's north-west entrance front;
`out` runs south-west, towards the Morisset. The Morisset is laid out in its own frame (bearing 87: `along` east,
`out` south). Both frames sit at the pin, which stands in the open ground west of the Audain's entrance, about 30 m
from the building.
"""


def draw(h):
    part = h.part
    s = h.site(138)      # Audain and Baillairge
    m = h.site(87)       # Morisset
    p = []

    # Pavillon Gerard-Morisset: a cross of flat-roofed stone blocks, and a stepped low wing on its east side.
    morisset = m.ring([
        (-13, 103), (4, 103), (4, 77), (21, 75), (21, 79), (22, 81), (41, 80), (42, 79), (42, 55), (30, 42), (20, 42),
        (20, 63), (13, 63), (13, 57), (2, 57), (2, 31), (-14, 32), (-14, 58), (-27, 60), (-28, 50), (-35, 50),
        (-34, 54), (-36, 55), (-35, 81), (-34, 86), (-27, 85), (-27, 76), (-13, 76)])
    p.append(part(m.ring([(20, 42), (30, 42), (42, 55), (42, 79), (22, 81), (21, 63)]), 0, 6))
    p.append(part(m.box(21, 33, 50, 74), 6, 10))
    p.append(part(m.box(-14, 2, 31, 58), 0, 17))           # north arm
    p.append(part(m.box(-27, 21, 58, 77), 0, 17))          # cross arm
    p.append(part(m.box(-13, 4, 76, 103), 0, 17))          # south arm
    p.append(part(m.ring([(-28, 50), (-35, 50), (-34, 54), (-36, 55), (-35, 81), (-34, 86), (-27, 85)]), 0, 14))
    p.append(part(m.box(-14, 4, 58, 77), 17, 20))          # the raised middle

    # Espace Riopelle - Pavillon Michael Audain (2026).
    audain = s.ring([
        (111, -11), (80, -34), (75, -29), (73, -31), (73, -43), (33, -44), (32, -5), (31, 6), (28, 8), (37, 15),
        (43, 14), (59, 27), (61, 24), (45, 10), (51, 3), (69, 2), (88, 17), (90, 17)])
    p.append(part(audain, 0, 7))                                         # entrance hall and link level
    p.append(part(s.box(34, 71, -42, -6), 7, 19, 4, 'hipped'))           # glazed upper volume, zinc roof
    p.append(part(s.ring([(73, -43), (80, -34), (111, -11), (90, 17), (69, 2), (73, -6)]), 0, 17))   # galleries

    # Pavillon Charles-Baillairge, the old prison.
    baill = s.ring([
        (4, -104), (4, -72), (-2, -72), (-3, -57), (70, -56), (70, -71), (26, -72), (26, -75), (27, -87), (41, -87),
        (41, -103), (22, -103), (22, -109), (11, -109), (11, -103)])
    p.append(part(s.box(-3, 70, -72, -57), 0, 16, 3.5, 'hipped'))       # three-storey wing
    p.append(part(s.box(4, 26, -103, -72), 0, 21, 4.5, 'hipped'))       # four-storey block
    p.append(part(s.box(26, 41, -103, -87), 0, 17, 3, 'hipped'))
    p.append(part(s.box(11, 22, -109, -103), 0, 13))
    p.append(part(s.box(30, 37, -67, -61), 16, 18.5, 2.5, 'pyramidal'))  # glass roof light
    p.append(part(s.circle(29, -76, 3.6, 8), 0, 29))                     # octagonal tower
    p.append(part(s.circle(29, -76, 2.4, 8), 29, 32))                    # lantern

    return {
        'o': [morisset, audain, baill],
        'p': p,
        'v': 135,
        'g': [
            '.....#.....',
            '....###....',
            '....###....',
            '....###....',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
        ],
    }
