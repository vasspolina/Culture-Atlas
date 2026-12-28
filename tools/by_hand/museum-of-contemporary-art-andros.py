"""Museum of Contemporary Art, Andros (Basil & Elise Goulandris Foundation), Chora: the New Wing (inaugurated in 1986, by the
foundation's page), a white building stepping up from the sea road: a long blank wall to the sea, a higher block set back
behind it, and an entrance block that juts into the stepped lane.

Plan: OpenStreetMap's outline (way 1531477885); the Hellenic Cadastre's orthophoto shows the same shape some 6 m further west, as it
does for the neighbouring houses, so the outline is kept where the street map has it.
Heights: solved from two photographs from the sea road together, scaled by the outline's 18.2 m side: sea wall 7.7 m, set-back block 11.9,
entrance block 7.5, all above the foot of the sea wall; good to about 0.5 m. The lane climbs to about 2.7 m at the entrance block, so that
block stands nearly 5 m above it. How far it juts out (4.1 m) comes from the same photographs.
Estimated: the length of the entrance block, and how far back the higher block runs (at least 5 m is seen).
Left out: the pergola on the roof terrace, the relief sculpture on the sea wall, pilasters, the glazed lean-to, the flagpole. The tall
arcaded house next door is not the museum. The Old Wing (1979) is not drawn: it was not
located, and no photograph found shows its outside clearly.

`along` runs south-east from the sea wall up the lane (bearing 151), `out` south-west, across the lane; 0, 0 is the sea wall's corner on
the lane.
"""


def draw(h):
    c = h.site(118, 37.83862, 24.93930).at(-14.1, 5.3)
    s = h.site(151, c[1], c[0])
    P = h.part
    p = [P(s.box(0, 19.7, -18.2, 0), 0, 7.7),
         P(s.box(4.1, 19.7, -18.2, -9.2), 7.7, 11.9),
         P(s.box(8.6, 13.2, 0, 4.1), 0, 7.5)]
    o = [(0, 0), (0, -18.2), (19.7, -18.2), (19.7, 0), (13.2, 0), (13.2, 4.1), (8.6, 4.1), (8.6, 0)]
    return {'o': [s.ring(o)], 'p': p, 'v': 111,
            'g': ['.#####.....',
                  '.#####.....',
                  '########.##',
                  '########.##',
                  '########.##',
                  '########.##',
                  '########.##',
                  '########...']}
