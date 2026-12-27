"""National Museum of Chinese Writing, Anyang: the main hall of 2009 and the two halls added behind it in 2022.

The main hall is a square of about 86 m after the palaces of the Shang: a columned ground floor, a deep band that flares
outwards over it, then two storeys with sloping sides set back one above the other, each with a bay in the middle of its
sides, and a glass dome on the flat top. Behind it the two new halls, a mirrored pair, each join a square block round a
court, a tall block and a curved wing that opens to the main hall. From the museum's own photographs (wzbwg.com: the front
from the air, the whole site from the south-west, the main hall across the snow) and Esri's satellite picture. The
places are OpenStreetMap's. The main hall's 32.5 m is published on a travel site and agrees with the photographs; its
other levels are scaled from the photographs. The new halls' heights (wings about 16 m, tall blocks about 28 m) are
estimated from the far view of the front and from how far the roofs lean on the satellite picture. The character gate, the
stone tablets and the water round the hall are left out.
`along` runs east, `out` runs south; the main hall's front is at out = 67.
"""

C = (4.3, 23.9)     # the middle of the main hall


def draw(h):
    s = h.site(90, 36.1141, 114.3876)
    x, y = C

    def cross(half, bay, reach):
        """A square with a bay standing out from the middle of each side."""
        q = [(-half, -half), (-bay, -half), (-bay, -reach), (bay, -reach), (bay, -half), (half, -half), (half, -bay), (reach, -bay),
             (reach, bay), (half, bay), (half, half), (bay, half), (bay, reach), (-bay, reach), (-bay, half), (-half, half),
             (-half, bay), (-reach, bay), (-reach, -bay), (-half, -bay)]
        return s.ring([(x + a, y + b) for a, b in q])

    def square(half):
        return s.box(x - half, x + half, y - half, y + half)

    # The base with the steps to the front, and the ground floor behind its columns.
    p = [h.part(square(42), 0, 1.8), h.part(s.box(x - 13, x + 13, y + 42, y + 49), 0, 1), h.part(square(32), 1.8, 8.4)]
    n = 8
    for i in range(n):
        t = -37 + 74 * i / (n - 1)
        for a, b in {(t, -37), (t, 37), (-37, t), (37, t)}:
            if abs(b) == 37 or abs(t) < 36:
                p.append(h.part(s.box(x + a - 0.8, x + a + 0.8, y + b - 0.8, y + b + 0.8), 1.8, 8.4))
    # The band that flares outwards over the columns.
    n = 4
    for i in range(n):
        f = i / (n - 1)
        p.append(h.part(cross(39 + 4 * f, 15.5 + f, 43 + 4 * f), 8.4 + 7.2 * i / n, 8.4 + 7.2 * (i + 1) / n))
    # The second storey, its sides sloping in.
    for i in range(n):
        f = i / (n - 1)
        p.append(h.part(cross(36 - 4 * f, 14 - 3 * f, 41 - 4 * f), 15.6 + 6.9 * i / n, 15.6 + 6.9 * (i + 1) / n))
    # The top storey, and the dome on it.
    for i in range(n):
        f = i / (n - 1)
        p.append(h.part(square(31 - 5 * f), 22.5 + 10 * i / n, 22.5 + 10 * (i + 1) / n))
    p.append(h.part(s.circle(x, y, 11, 32), 32.5, 35, 2.5, 'dome'))

    # The new halls: the block round a court, the tall block over it, and the curved wing.
    o = [cross(43, 16.5, 47)]
    for ring, wing, court, inner in (
            (WEST, WEST_WING, (-106, -91, -195, -154), (-91, -37)), (EAST, EAST_WING, (97, 111, -195, -154), (43, 97))):
        q = h.part(s.ring(ring), 0, 16)
        q[0].append(s.box(*court))
        p += [q, h.part(s.ring(wing), 0, 16)]
        a0, a1 = inner
        for i in range(3):
            p.append(h.part(s.box(a0 + 1.2 * i, a1 - 1.2 * i, -193 + 1.2 * i, -139 - 1.2 * i), 16 + 2 * i if i else 0, 18 + 2 * i))
        for i in range(3):
            p.append(h.part(s.box(a0 + 4 + i, a1 - 4 - i, -189 + i, -143 - i), 22 + 2 * i, 24 + 2 * i))
        o += [s.ring(ring), s.ring(wing)]
    mark = ['...#####...',
            '..#######..',
            '...........',
            '..#######..',
            '.#########.',
            '...........',
            '###########',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#.#.#.#.#.']
    return {'o': o, 'p': p, 'v': 0, 'g': mark}


# The new halls as OpenStreetMap maps them, in this frame, each cut where the curved wing begins.
WEST = [(-124.4, -213.3), (-42.4, -212.4), (-41, -189.6), (-30.4, -188.7), (-29.3, -154.7), (-34.7, -155.3), (-33, -127.3), (-43.3, -127.6),
        (-83.9, -120.4), (-122.4, -123.3)]
WEST_WING = [(-43.3, -127.6), (-42.1, -110.2), (-81.6, -88.2), (-94.1, -77.3), (-125.3, -48.4), (-148.1, -50.4), (-132.1, -78.2),
             (-110.1, -97.9), (-83.9, -120.4)]
EAST = [(47.9, -207.6), (48.4, -191), (35.6, -191), (36.1, -151), (41.9, -151), (41, -123.3), (51, -122.4), (96.1, -120.1), (128.4, -120.4),
        (128.4, -208.7)]
EAST_WING = [(51, -122.4), (50.1, -105.3), (65, -99.3), (76.1, -92.4), (89.8, -83), (110.4, -66.2), (118.4, -58.7), (127.3, -58.7),
             (133.3, -46.7), (161.5, -47.3), (143.6, -77), (121.3, -99.3), (96.1, -120.1)]
