"""Portland Museum of Art, Congress Square, Portland, Maine: the Charles Shipman Payson Building (Henry N. Cobb of
I. M. Pei & Partners, built 1981 to 1983), with the museum's older McLellan-Sweat Mansion (1801) and L. D. M. Sweat
Memorial Galleries (1911) behind it on High Street.

The Payson Building fronts Congress Square with a flat red-brick screen wall: four great circles cut out of its top
storey, open to the sky, and arched openings and a loggia below. Behind it the galleries are 20-foot square rooms under
octagonal lanterns, and the building steps back and down towards the rear, along the sculpture garden on High Street,
ending at about a quarter of the front's width and height. OpenStreetMap maps the museum as one relation of five
parts with no heights (no file in tools/by_hand/mapped; read from the OpenStreetMap API). The parts were checked
against Esri World Imagery: the screen wall on Congress Square, the stepped gallery roofs with their lanterns, the
link and its round stair, the taller block to the north-east, and the McLellan house's square hipped roof. Photographs
seen: Wikimedia Commons "Charles Shipman Payson Building, Portland ME.jpg", "Portland Museum of Arts.jpg" (the front
square on) and "Portland arts district 4.jpg" (the front from across Congress Square, with the lanterns showing
through the circles).

Published (Wikipedia): four storeys on the front, 20 ft gallery modules, ceilings of 12.5, 25 and 37.5 ft, the
stepping down to a quarter of the front. Plan positions come from the mapped parts (simplified). Estimated from the
photographs (door and figure heights): the screen wall 20.5 m with its four circles open from 14.5 to 19.5 m (5 m wide each), the roof behind it 13.5 m, the lower north-east end of
the front 13 m; the steps at 11, 8 and 5 m; the lanterns 2.5 m; the north-east block 13 m; the link 6 to 8 m;
the Sweat galleries 9 m and the McLellan house 11 m to the eaves. The site to the north-east (142 Free Street) was
cleared in September 2025 for the museum's expansion and is left empty.

`along` runs north-east (bearing 36.9) along the front on Congress Square, from its south-west corner on High Street
(along = 0) to 37.5; `out` runs south-east, into the block, away from the square. The pin stands on the link between
the Payson Building and the Sweat galleries, at about (32, 56).
"""

WALL = 20.5      # the screen wall on Congress Square
ROOF = 13.5      # the roof behind it


def draw(h):
    s = h.site(36.9, 43.6538066, -70.2628351)
    P = h.part
    p = []

    def lantern(a, o, base):
        p.append(P(s.circle(a, o, 1.8, n=8), base, base + 2.5, 1.0, 'pyramidal'))

    # the front: the screen wall, a return on High Street, the roof behind, the lower north-east end
    p.append(P(s.box(0, 37.5, 0, 1.2), 0, 14.5))
    p.append(P(s.box(0, 37.5, 0, 1.2), 19.5, WALL))
    edges = [0] + [x for c in (5.8, 14.2, 23.0, 31.7) for x in (c - 2.5, c + 2.5)] + [37.5]
    for a0, a1 in zip(edges[::2], edges[1::2]):    # the piers between the four circles
        p.append(P(s.box(a0, a1, 0, 1.2), 14.5, 19.5))
    p.append(P(s.box(0, 3, 0, 12.2), 0, WALL))
    p.append(P(s.box(3, 37.5, 1.2, 12.2), 0, ROOF))
    p.append(P(s.box(37.4, 43.3, 2.1, 11.6), 0, 13))
    # the galleries stepping down to the rear along the sculpture garden
    p.append(P(s.box(8.6, 38.0, 12.2, 20.9), 0, 11))
    p.append(P(s.box(18.3, 38.1, 20.9, 28.5), 0, 8))
    p.append(P(s.box(29.5, 35.8, 28.5, 35.6), 0, 5))
    # the spine on the north-east side
    p.append(P(s.ring([(38.0, 11.6), (43.3, 11.6), (40.9, 26.7), (40.0, 32.6), (42.0, 33.1), (41.5, 37.8),
                       (35.8, 37.8), (35.8, 28.6), (38.2, 28.6)]), 0, 11))
    p.append(P(s.ring([(42.0, 33.1), (45.8, 33.6), (43.4, 52.0), (39.5, 51.5)]), 0, 10))
    # lanterns on each roof
    for a in (7, 15.5, 24, 32.5):
        lantern(a, 6.7, ROOF)
    for a in (14, 23, 32):
        lantern(a, 16.5, 11)
    for a in (23, 32):
        lantern(a, 24.7, 8)
    lantern(32.6, 32, 5)
    # the link to the Sweat galleries and its round stair
    p.append(P(s.box(26.3, 41.5, 37.8, 46.3), 0, 6))
    p.append(P(s.ring([(41.0, 51.7), (39.4, 61.1), (38.5, 66.6), (31.7, 65.5), (33.1, 57.8), (26.5, 53.8),
                       (30.0, 46.3), (39.0, 46.3)]), 0, 8))
    p.append(P(s.circle(29.3, 50.2, 4.3, n=24), 0, 9, 2, 'dome'))
    # the taller block to the north-east
    p.append(P(s.ring([(43.4, 52.0), (66.3, 55.9), (64.8, 65.2), (39.4, 61.1), (41.0, 51.7)]), 0, 13))
    # the L. D. M. Sweat Memorial Galleries, with a skylight, and the McLellan house with its hipped roof
    p.append(P(s.ring([(33.1, 57.8), (25.7, 56.8), (26.5, 53.8), (16.6, 52.9), (16.4, 54.6), (9.8, 53.5),
                       (7.2, 68.9), (16.4, 70.6), (16.0, 73.7), (26.0, 78.9), (29.2, 79.7), (31.7, 65.5)]), 0, 9))
    p.append(P(s.box(16, 24, 61, 69), 9, 10.2))
    p.append(P(s.ring([(16.0, 73.7), (15.5, 77.3), (9.7, 75.7), (7.2, 90.5), (24.2, 92.4), (26.0, 78.9)]), 0, 11))
    p.append(P(s.box(8.2, 24.6, 76.5, 91.5), 11, 15, 4, 'hipped'))

    o = [s.ring([(0, 0), (37.5, 0), (37.4, 2.1), (43.3, 2.1), (43.3, 11.6), (40.9, 26.7), (40.0, 32.6),
                 (45.8, 33.6), (43.4, 52.0), (66.3, 55.9), (64.8, 65.2), (38.5, 66.6), (31.7, 65.5),
                 (29.2, 79.7), (26.0, 78.9), (24.2, 92.4), (7.2, 90.5), (9.7, 75.7), (7.2, 68.9), (9.8, 53.5),
                 (16.6, 52.9), (25.0, 53.0), (25.0, 46.5), (26.3, 37.8), (35.8, 37.8), (35.8, 35.6),
                 (29.5, 35.6), (29.4, 28.5), (18.3, 28.5), (18.3, 20.9), (8.6, 20.9), (8.6, 12.2), (0, 12.2)])]
    g = ["#..#..#..#",
         "#..#..#..#",
         "##.####.##",
         "##########",
         "##########",
         "###..##..#",
         "#.#..##..#",
         "#.########",
         "#.#.#.#.#."]
    return {'o': o, 'p': p, 'v': 127, 'g': g}
