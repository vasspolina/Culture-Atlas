"""Oulu Art Museum, Kasarmintie 9: building no. 22 of the Astrom leather works (Birger Federley, 1922), an art museum since 1990 (conversion by
Jorma Teppo and Henry Metsi). A long three-storey brick block with a heavy cornice and a bay on the street; in front of it a portico, a
glass-vaulted entrance and a low arcaded pavilion; behind it, on the canal, a skylit hall and low wings.

Measured: heights and edges, from the National Land Survey of Finland's open laser scans (2018, 2023), above the street (8.9 m above sea): cornice
14.8 m, roof 15.7 to 17.0, corner turret 19.1, glazed stair tower behind 13.4, entrance vault 9.8, pavilion 5.4 with a 6.1 m parapet, portico
5.1 and 6.9, hall 6.6 with eight skylights up to 9.5, glass lean-to 8.0 to 10.0, north wings 5.1, terrace pergola 6.2.
OpenStreetMap's outline is right for the brick block and the wings; it leaves out the portico and the stair tower.
Estimated: post positions and beam depths of the portico and the pergola, from photographs and the aerial. The canal side stands about half a metre
lower; that is not drawn. Left out: roof plant, the free wall north of the entrance, flagpoles, the terrace. History from the museum's page.

`along` runs north-east with the street front (bearing 34.6), `out` south-east, to the street.
"""
B = 34.6


def draw(h):
    s = h.site(B, 65.01905, 25.4824)
    p = []

    def flat(a0, a1, o0, o1, base, top):
        p.append(h.part(s.box(a0, a1, o0, o1), base, top))

    def slope(ring, base, low, high, down):
        q = h.part(ring, base, high, round(high - low, 2), 'skillion')
        q[5] = round(down % 360, 1)
        p.append(q)

    def block(d):
        """The brick block with its bay, drawn out by d."""
        return s.ring([(-34.7 - d, -4 - d), (15.1 + d, -4 - d), (15.1 + d, 13.1 + d), (3 + d, 13.1 + d), (3 + d, 18.3 + d), (-8.5 - d, 18.3 + d),
                       (-8.5 - d, 14.8 + d), (-34.7 - d, 14.8 + d)])

    # the brick block: walls, cornice, attic, low hipped roof, the bay's roof, the turret
    p.append(h.part(block(0), 0, 14.1))
    p.append(h.part(block(.4), 14.1, 14.8))
    p.append(h.part(block(-.5), 14.8, 15.7))
    for ring, turn in ((s.ring([(-34.2, -3.5), (14.6, -3.5), (14.6, 12.6), (2.5, 12.6), (2.5, 14.3), (-34.2, 14.3)]), 90),
                       (s.box(-8, 2.5, 4, 17.8), 0)):
        q = h.part(ring, 15.7, 17, 1.3, 'hipped')
        q[5] = round(B + turn, 1)
        p.append(q)
    flat(-34.7, -28.7, -4.2, 4, 14.8, 19.1)
    # the glazed stair tower on the canal side
    p.append(h.part(s.circle(-23.9, -5.4, 2.2, 20), 0, 13.4))
    # the skylit hall, set at an angle along the canal, with the skylights: each rises to one corner
    p.append(h.part(s.ring([(-9.1, -11), (-4.3, -24.6), (20.4, -15.4), (15.1, -4), (-5.6, -4), (-5.6, -9.8)]), 0, 6.6))
    t = h.site(B + 20.3, *reversed(s.at(-5, -24)))
    for v0, v1 in ((1, 5.3), (6.4, 10.9)):
        for u0 in (1.9, 7.3, 12.7, 18.1):
            u1 = u0 + 4.1
            slope(t.ring([(u0, v0), (u1, v0), (u0, v1)]), 6.6, 7.1, 9.5, B + 20.3 + 270)
            slope(t.ring([(u1, v0), (u1, v1), (u0, v1)]), 6.6, 7.1, 9.5, B + 20.3)
    slope(s.ring([(-5, -9.5), (9, -4), (-5, -4)]), 6.6, 8, 10.1, B + 20.3 + 270)
    # the low wings
    p.append(h.part(s.ring([(-13, -11), (-9.1, -11), (-5.6, -9.8), (-5.6, -4), (-13, -4)]), 0, 5.1))
    p.append(h.part(s.ring([(20.4, -15.4), (31.2, -11.3), (31.2, 15.4), (24.9, 15.4), (24.9, 2.5), (15.1, 2.5), (15.1, -4)]), 0, 5.1))
    slope(s.box(15.1, 24.9, 2.5, 6.2), 0, 2.8, 4.2, B + 90)
    slope(s.box(21.6, 24.9, 6.2, 15.4), 0, 2.9, 4.1, B + 180)
    # the pavilion on the street and its parapet
    p.append(h.part(s.ring([(-14.7, 18.3), (3, 18.3), (3, 28.8), (-14.7, 28.8)]), 0, 5.4))
    flat(-14.4, 2.7, 28, 28.5, 5.4, 6.1)
    flat(-14.4, -13.9, 21.7, 28, 5.4, 6.1)
    flat(2.2, 2.7, 18.8, 28, 5.4, 6.1)
    # the glass entrance vault
    q = h.part(s.box(-14.1, -9.8, 14.8, 21.7), 0, 9.8, 2, 'round')
    q[5] = B
    p.append(q)
    # the portico: the tall frame at the corner and the lower beams on posts
    for a in (-39.3, -34.5):
        for o in (15.6, 21.8):
            flat(a, a + .9, o, o + .9, 0, 6)
        flat(a, a + .9, 15.6, 22.7, 6, 6.9)
    for o in (15.6, 21.8):
        flat(-38.4, -34.5, o, o + .9, 6, 6.9)
    flat(-33.6, -19.5, 21.9, 22.6, 4.4, 5.1)
    for a in (-29.6, -24.9, -20.2):
        flat(a, a + .7, 21.9, 22.6, 0, 4.4)
        flat(a, a + .7, 14.8, 21.9, 4.4, 5.1)
    # the pergola on the terrace
    for o in (-14.4, -6.8):
        for a in (-21.6, -17.9, -14.2):
            flat(a, a + .7, o, o + .7, 0, 5.4)
        flat(-21.6, -13.5, o, o + .7, 5.4, 6.2)
    for a in (-21.6, -14.2):
        flat(a, a + .7, -13.7, -6.8, 5.4, 6.2)
    o = [(-34.7, -4), (-26.2, -4), (-26.2, -7.6), (-21.6, -7.6), (-21.6, -4), (-13, -4), (-13, -11), (-9.1, -11), (-4.3, -24.6), (31.2, -11.3),
         (31.2, 15.4), (21.6, 15.4), (21.6, 6.2), (15.1, 6.2), (15.1, 13.1), (3, 13.1), (3, 28.8), (-14.7, 28.8), (-14.7, 18.3), (-14.1, 18.3),
         (-14.1, 14.8), (-34.7, 14.8)]
    return {'o': [s.ring(o)], 'p': p, 'v': 335,
            'g': ['##.........',
                  '##.........',
                  '###########',
                  '#.#.#.#.#.#',
                  '###########',
                  '#.#.#.#.#.#',
                  '######..###',
                  '#..#.#..#.#',
                  '#..#.#..#.#']}
