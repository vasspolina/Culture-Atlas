"""Musee National de Guinee, Sandervalia, Conakry (museum founded 1960 on the compound of Aime Olivier de Sanderval,
whose masonry "case" of about 1896-97 stands in the courtyard; no architect or build dates published for the halls).

The museum is a walled compound, not one building: OpenStreetMap maps it as a museum area (way 552008098, wikidata
Q16887490) about 80 by 75 m with the pin at its middle, and inside it an L-shaped wing along the north and east walls
(way 552008101), a square block in the south-east (way 417746205), a small block in the courtyard (way 552008100) and a
round patch at the west (way 552008099) where the Sanderval case stands, to the right of the entrance. Esri satellite
imagery matches these outlines (the square block shows a tiled roof; the L wing is mostly under trees), so the mapped
rings are kept. Photographs seen (Wikimedia Commons, 2022 and earlier; a Google photo on takeyourbackpack.com): the
wing is one storey, yellow render with a maroon dado, under a red sheet roof with a veranda on posts; the square block
behind the Le Moal bust shows a taller plain wall; the case is a round masonry drum with a pointed, rounded dome, about
7 m across (from its door). No heights are published: all are estimates from those photographs (wing 3.8 m to the eaves,
6.3 m to the ridge; square block 7.5 m, 9.5 m to the top of a low hipped roof; case about 6 m). The building's 2026
rehabilitation and 8,000 m2 extension (AFD loan) is not drawn: it was not built when this was made.
`along` runs east-south-east along the north wing (bearing 100.9); `out` runs south-south-west, into the courtyard.
"""


def draw(h):
    s = h.site(100.9, 9.504622, -13.70911)
    part = h.part
    p = []
    # The L-shaped wing: north arm along the boundary wall, east arm down to the square block.
    p.append(part(s.box(-20.9, 32.6, -34.6, -23.4), 0, 6.3, 2.5, 'gabled'))
    p.append(part(s.box(32.6, 43.6, -34.6, 36.0), 0, 6.3, 2.5, 'gabled'))
    # Veranda roofs along the courtyard side of both arms (photographs: posts and a lean-to sheet roof).
    p.append(part(s.box(-20.9, 32.6, -23.4, -21.2), 0, 3.4, 0.6, 'skillion'))
    p.append(part(s.box(30.4, 32.6, -21.2, 9.8), 0, 3.4, 0.6, 'skillion'))
    # The square block in the south-east corner, the tallest hall.
    p.append(part(s.box(10.4, 32.8, 9.8, 36.3), 0, 9.5, 2.0, 'hipped'))
    # The small block in the courtyard (Sanderval's forge hangar, by the Guineenews description; not certain).
    p.append(part(s.ring([(6.4, -15.7), (16.3, -17.9), (18.8, -6.6), (8.9, -4.4)]), 0, 4.8, 1.4, 'hipped'))
    # The Sanderval case: a low round step, the drum, the pointed dome.
    ca, co = -27.0, -16.5
    p.append(part(s.circle(ca, co, 4.4, 28), 0, 0.3))
    p.append(part(s.circle(ca, co, 3.6, 28), 0, 3.4))
    p.append(part(s.circle(ca, co, 3.3, 28), 3.4, 6.0, 2.6, 'dome'))
    o = [
        s.ring([(-20.9, -34.6), (43.6, -34.6), (43.6, 36.0), (32.6, 36.0), (32.6, -21.2), (-20.9, -21.2)]),
        s.box(10.4, 32.8, 9.8, 36.3),
        s.ring([(6.4, -15.7), (16.3, -17.9), (18.8, -6.6), (8.9, -4.4)]),
        s.circle(ca, co, 4.4, 28),
    ]
    # The mark: the Sanderval case, a round drum with an arched window under its pointed dome.
    mark = [
        '...........',
        '....###....',
        '...#####...',
        '..#######..',
        '.#########.',
        '.#########.',
        '.####.####.',
        '.###...###.',
        '.###...###.',
        '.#########.',
        '###########',
    ]
    # Looking north-east from the entrance side: the case in front, the courtyard faces of the wing behind.
    return {'o': o, 'p': p, 'v': 40, 'g': mark}
