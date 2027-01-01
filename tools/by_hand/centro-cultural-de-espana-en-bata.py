"""Centro Cultural de España en Bata, Paseo Lumu Matindi, on the seafront of Bata (opened 2001).

From photographs that show the building with its sign "Centro Cultural Español" (AECID's page on the centre,
Spanish Wikipedia, Ahora EG, Real Equatorial Guinea): a two-storey block, its entrance set back between two
wings at the top of a flight of steps, under a hipped roof that stands clear of the walls on steel posts and
oversails them. The plan is OpenStreetMap's rectangle, 25 by 35 m, the short side to the seafront road; the
Esri aerial view shows the hipped roof on it. Heights are read from the photographs against the people on the
steps and the two storeys: walls about 8.5 m, roof edge about 10.5 m, ridge about 13 m.
`along` runs north-east along the entrance front, `out` runs south-east, away from the seafront.
"""


def draw(h):
    s = h.site(44, 1.867858, 9.765891)
    part = h.part
    a0, a1, o0, o1 = -4.3, 20.9, -8.9, 26.5
    p = []
    # The two-storey block, the entrance recessed between the wings.
    body = [(a0, o0), (3.7, o0), (3.7, o0 + 4.5), (12.9, o0 + 4.5), (12.9, o0), (a1, o0), (a1, o1), (a0, o1)]
    p.append(part(s.ring(body), 0, 8.5))
    # The posts that carry the roof clear of the walls.
    for a in (a0 - 1.2, 3.7, 12.9, a1 + 1.2):
        for o in (o0 - 1.2, o1 + 1.2):
            p.append(part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 10.5))
    for a in (a0 - 1.2, a1 + 1.2):
        for o in (o0 + 8, o0 + 17.7, o0 + 27.4):
            p.append(part(s.box(a - 0.2, a + 0.2, o - 0.2, o + 0.2), 0, 10.5))
    # The oversailing roof.
    p.append(part(s.box(a0 - 2.4, a1 + 2.4, o0 - 2.4, o1 + 2.4), 10.3, 13.0, 2.5, 'hipped'))
    mark = ['...#####...',
            '.#########.',
            '###########',
            '.#.......#.',
            '.####.####.',
            '.#.##.##.#.',
            '.####.####.',
            '.#.##.##.#.',
            '###########']
    # Seen from the seafront road: the camera looks south-east at the steps and the entrance.
    return {'o': [s.box(a0, a1, o0, o1)], 'p': p, 'v': 134, 'g': mark}
