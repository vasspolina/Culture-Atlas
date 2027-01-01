"""Gapar Aitiev Kyrgyz National Museum of Fine Arts, Abdrakhmanov Street 196, Bishkek (Shailo Djekshenbaev, 1974).

Four wings round a court, about 78 by 75 m. The upper storey is a closed, flat-topped box; in the whole east half (the
street wing and the ends of the north and south wings) it stands on square pillars over an open ground level, so that
one walks in under it to the court. Four stair towers stand in the outer walls, one on each side. At the back of the
court is the entrance: a marble-clad block, wider at the foot than at the top, under a broad cantilevered slab. Behind
it are two square halls under flat roofs.

Sources: OpenStreetMap relation 2348664 (outline and court) and its parts 16779941 and 16779942, which map the east
half as raised (building:min_level 2). The Esri World Imagery aerial shows the towers, the halls, the links, the
entrance block and the low pitch of the sheet-metal roofs, which cannot be seen from the street. Photographs:
Novastan, central-asia.guide and Tumblr "socialistarchitecture" (the south-east and north-east corners), Alamy 2K5CR96,
2K5CR97, 2K5CR9K and 2K5CRGC and Dreamstime 33355940 and 33355959 (the street wing, the court and the entrance).
Read from them: the pillars' even spacing, about 12 m; the ground level a third of the height.
Estimated: the wings 10 m, scaled from the entrance doors, and with them the soffit at 3.2 m, the towers at 11.2 m, the
marble at 11.2 m and the slab from 11.4 to 13 m. The halls, 13 m, are read from their shadows on the roofs beside them.
The rise of the roofs, 1 m, is a guess.

Frame: h.site(1.76) at the outline's south-west corner: `along` runs north, `out` runs east to the street, in metres.
"""

SW = (42.8783876, 74.610398)


def draw(h):
    s = h.site(1.76, *SW)
    P = h.part
    o = [[[74.610398, 42.8783876], [74.611351, 42.8783662], [74.6113792, 42.8790391], [74.6104262, 42.8790606],
          [74.610398, 42.8783876]]]   # OpenStreetMap's outline
    L, W = 75.0, 78.0
    a0, a1, o0, o1 = 16.2, 60.2, 14.6, 61.2      # the inner edges of the wings
    half = 45.4                                  # east of this line the wings stand on pillars
    low, eave, top = 3.2, 10.0, 11.0
    p = [
        P(s.box(0, a0, 0, half), 0, eave), P(s.box(a1, L, 0, half), 0, eave), P(s.box(a0, a1, 0, o0), 0, eave),
        P(s.box(0, a0, half, W), low, eave), P(s.box(a1, L, half, W), low, eave), P(s.box(a0, a1, o1, W), low, eave),
        # the rooms between the wings, behind the court
        P(s.box(a0, a1, o0, half), 0, eave),
        # the two square halls
        P(s.box(12.9, 33.4, 14.6, 36.2), eave, 13.0), P(s.box(41.6, 62.1, 14.6, 36.2), eave, 13.0),
    ]
    # the pillars, about 12 m apart
    for k in range(7):
        for x in (62.7, 76.3):
            p.append(P(s.box(1.7 + k * 11.93 - .5, 1.7 + k * 11.93 + .5, x - .5, x + .5), 0, low))
    for a in (1.7, 14.7, 61.7, 73.3):
        p.append(P(s.box(a - .5, a + .5, 51.8, 52.8), 0, low))
    # the low roofs, falling both ways from a ridge along the middle of each wing
    out = [(0, 0), (L, 0), (L, W), (0, W)]
    inn = [(a0, o0), (a1, o0), (a1, o1), (a0, o1)]
    mid = [((a + c) / 2, (b + d) / 2) for (a, b), (c, d) in zip(out, inn)]
    for i in range(4):
        j = (i + 1) % 4
        p.append(s.slope((out[i], out[j]), (mid[i], mid[j]), eave, top))
        p.append(s.slope((inn[i], inn[j]), (mid[i], mid[j]), eave, top))
    # the four stair towers: south, east, north, west
    for b in [(-1.8, 7.2, 61.4, 66.4), (58.3, 62.6, 70.5, 80.2), (67.4, 76.8, 13.1, 18.1), (11.5, 16.2, -1.8, 8.6)]:
        p.append(P(s.box(*b), 0, 11.2))
    # the entrance at the back of the court: marble, drawn in towards the top, and its slab
    c = 37.8
    for w, x, b, t in [(8.3, 47.6, 0, 3.7), (7.9, 47.2, 3.7, 7.5), (7.5, 46.8, 7.5, 11.4)]:
        p.append(P(s.box(c - w, c + w, 38, x), b, t))
    p.append(P(s.box(c - 8.8, c + 8.8, 33, 48.8), 11.4, 13.0))
    return {
        'o': o,
        'p': p,
        'v': 290,       # from the street at the south-east corner
        'g': [
            '.......##..',
            '.......##..',
            '###########',
            '###########',
            '###########',
            '###########',
            '.#..#..##.#',
            '.#..#..##.#',
            '.#..#..##.#',
        ],
    }
