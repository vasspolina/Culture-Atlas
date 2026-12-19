"""Serralves Museum of Contemporary Art, Porto (Álvaro Siza, 1991-1999; the Álvaro Siza Wing, Siza, opened 2023).

The museum is a long white block in the Serralves park, running north to south: a central body that splits at its south
end into two wings around a patio (the U, open to the park), and to the north an L that closes the entrance patio, reached
from Rua D. João de Castro by a long covered walkway. Three levels, ceilings 2.88 to 9.50 m (Serralves' own page on the
project); white plaster on a granite base, flat roofs with skylights. The 2023 wing stands 40 m to the south-west: one
long bar, three floors (archive, then two of galleries: clear heights 3, 5 and 5.8 m, ArchDaily), with a short arm east.

Sources: OpenStreetMap's outline of the museum (way 167487344), which the aerial photograph (Esri World Imagery) matches,
and which is kept as the outline; the aerial photograph for the roofs (the raised central block with its skylight, the
two wings, the darker low piece at the end of the east wing, the grey roof of the north block, the restaurant terrace)
and for the 2023 wing, whose OpenStreetMap outline is coarse and several metres off, so it is traced from the photograph;
photographs on Wikimedia Commons (category "Museu de Arte Contemporânea de Serralves": the wing ends from the patio and
the park, the north end with the restaurant terrace, the stepped volumes seen from the parterre). No overall height is
published: the heights are estimates from those photographs against door heights (a wing end about 11.5 m with a 7 m
cantilevered box, the main body about 13 m, the central block higher), measured from the park side, where the ground is
lowest; the entrance side stands lower against the street.

`along` runs up the building's long axis, bearing 346.8 (north-north-west), from the pin; `out` runs square to it, to the
east-north-east. The main body is from along -23 to 31, out -21 to 26; the wings reach along -69; the north block along 69.
"""


def draw(h):
    s = h.site(346.8)
    part = h.part
    R = s.ring
    p = []
    # The central body, and on it the raised block round the large skylight (the atrium beside the reception).
    p.append(part(s.box(-23, 30.5, -21, 25.5), 0, 13.0))
    p.append(part(s.box(1, 21, -10, 11), 13.0, 15.5))
    # A small block on the east side, where the body meets the north end.
    p.append(part(R([(24.5, 25.5), (24.7, 27.6), (28.9, 31.4), (35.6, 26.1), (35.1, 22.1), (30.5, 22.1), (30.5, 25.5)]), 0, 9.0))
    # The east wing, and the low piece at its end (darker roof).
    p.append(part(R([(-23, 12), (-23, 25.8), (-43.3, 28.3), (-44.2, 12.6)]), 0, 12.0))
    p.append(part(R([(-43.3, 25.2), (-40.4, 28.5), (-50.4, 32.1), (-55.1, 20.0), (-51.4, 19.0), (-48.9, 25.5)]), 0, 5.0))
    # The west wing, its end turned to the south-west, and the low box beside that end.
    p.append(part(s.box(-45, -23, -21, -1), 0, 12.0))
    p.append(part(R([(-45, -21), (-45, -8), (-54, -8), (-54, -0.8), (-62.7, 0), (-68.8, -16.6), (-51.8, -23.1),
                     (-48.1, -24.5), (-46.6, -19.8)]), 0, 11.5))
    p.append(part(R([(-45, -8), (-45, 0.5), (-53.9, -0.8), (-54, -8)]), 0, 7.0))
    # The north block (grey roof) across the head of the entrance patio.
    p.append(part(R([(40, -13.5), (61, -18.5), (62.5, -15.8), (57.9, -14.6), (61.1, -0.6), (64.5, 11), (40, 11)]), 0, 8.0))
    # On its east side the restaurant terrace, and the restaurant on the upper level under its overhanging roof.
    p.append(part(R([(30.5, 11), (44, 11), (44, 21.5), (35.1, 22.1), (30.5, 22.1)]), 0, 8.0))
    p.append(part(R([(44, 11), (64.5, 11), (68.8, 19.7), (44, 21.5)]), 0, 11.5))
    # The covered walkway from the street along the west side: a roof slab on its wall.
    p.append(part(R([(33.5, -19.5), (83.9, -23.6), (88.2, -21.4), (83.0, -20.9), (33.8, -16.2)]), 3.0, 3.6))
    p.append(part(R([(33.5, -19.5), (83.9, -23.6), (83.9, -23.0), (33.5, -18.9)]), 0, 3.0))
    # The Álvaro Siza Wing (2023): the long bar, the block at its north end, the arm east, the small block at its foot.
    wing = R([(-25, -63.5), (-31, -50), (-53.5, -60), (-59, -62), (-79, -67), (-100, -70), (-94, -94), (-88, -94),
              (-89, -83.5), (-71, -79.5), (-53, -75.5), (-40, -70)])
    head = R([(-14.5, -59), (-13.5, -51), (-26.5, -47), (-28.5, -56)])
    arm = R([(-53.5, -60), (-44.5, -53), (-46.5, -42), (-56, -46), (-61, -59)])
    p.append(part(wing, 0, 12.5))
    p.append(part(head, 0, 8.0))
    p.append(part(arm, 0, 8.0))
    p.append(part(s.box(-88, -79, -93, -87.5), 0, 4.5))
    # The ground the museum covers, as OpenStreetMap outlines it (along, out), and the 2023 wing as traced.
    museum = [(31.0, 14.0), (44.0, 14.0), (42.7, 1.5), (39.8, -13.2), (57.3, -17.3), (61.6, -19.5), (62.5, -15.8),
              (57.9, -14.6), (61.1, -0.6), (68.8, 19.7), (35.1, 22.1), (35.6, 26.1), (28.9, 31.4), (24.7, 27.6),
              (27.2, 25.1), (5.4, 25.7), (-4.7, 25.7), (-40.4, 28.5), (-50.4, 32.1), (-55.1, 20.0), (-51.4, 19.0),
              (-48.9, 25.5), (-43.3, 25.2), (-44.2, 12.6), (-31.3, 11.9), (-24.1, 11.3), (-23.8, -1.7), (-37.9, -1.9),
              (-45.1, -1.2), (-53.9, -0.8), (-62.7, 0.0), (-68.8, -16.6), (-51.8, -23.1), (-48.1, -24.5),
              (-46.6, -19.8), (-42.3, -23.4), (-39.6, -21.0), (15.8, -20.9), (19.7, -18.5), (33.5, -19.5),
              (33.9, -15.0), (28.6, -14.7), (29.7, -3.4), (32.5, -1.8), (32.6, 1.2), (30.2, 3.4)]
    # Its mark: the end of a wing as it is seen from the patio, a tall white block with a low box cantilevered out over
    # a recessed door.
    mark = ['.....######',
            '.....######',
            '.....####.#',
            '.....####.#',
            '###########',
            '###########',
            '#..########',
            '#..########',
            '#..########']
    # Seen from the park to the south-east, looking up the east side towards the wing ends and the U.
    return {'o': [R(museum), wing, head, arm], 'p': p, 'v': 300, 'g': mark}
