"""Fondation Vasarely, Aix-en-Provence: the "architectonic centre" Victor Vasarely conceived with the architects Jean
Sonnier and Dominique Ronsseray; opened in 1976.

Sixteen six-sided cells of one size packed like a honeycomb, three rows deep: five make the zigzag front to the pond,
the middle one all glass, the others blind metal panels (each with a great disc) over a glazed ground floor. Fourteen
carry a glass pyramid; one is an open court; one, at the south end, is a plant room.

Sources: photographs of the front (fondationvasarely.org, centrepompidou.fr); the Pompidou's article (sixteen cells
14 m wide); IGN's aerial photograph, which shows every cell; IGN LiDAR HD. Measured: the honeycomb, fitted to the
pyramids' points (14.6 m from centre to centre, to about 0.1 m); the roof at 9.4 m, the points at 11.3 m, the plant
room at about 11.5 m and the court's floor at 4.8 m, above the ground at the north end (it falls 1.5 m to the south).
Estimated from the photographs: the glazed ground floor's height, 2.4 m, and how far the panels stand out over it.
OpenStreetMap's outline has the right shape but lies about 4 m too far north and is not used.

Frame: h.site(335.4, 43.521154, 5.424693): `along` runs north-north-west with the front, `out` runs away from the
pond, in metres.
"""
import math

L = 14.6            # centre to centre
H = L * math.sqrt(3) / 2


def draw(h):
    s = h.site(335.4, 43.521154, 5.424693)
    P = h.part

    def hexa(a, o, apothem):
        R = apothem / math.cos(math.pi / 6)
        return [(a + R * math.cos(math.radians(30 + 60 * k)), o + R * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    a0, o0 = -12.56, 9.0        # centre of the front row's south cell
    p = []
    for j in range(3):
        for i in range(5):
            a, o = a0 + i * L + (L / 2 if j == 1 else 0), o0 + j * H
            ring = s.ring(hexa(a, o, L / 2))
            if (j, i) == (1, 1):
                p.append(P(ring, 0, 4.8))                       # open court
                continue
            if (j, i) == (0, 2):
                p.append(P(ring, 0, 9.4))                       # glass entrance cell
            else:
                p.append(P(s.ring(hexa(a, o, L / 2 - 0.35)), 0, 2.4))
                p.append(P(ring, 2.4, 9.4))
            p.append(P(s.ring(hexa(a, o, 5.2)), 9.4, 11.3, 1.9, 'pyramidal'))
    p.append(P(s.ring(hexa(a0 - L / 2, o0 + H, L / 2)), 0, 11.5))    # plant room
    # outline: the outer corners of the honeycomb, walked from the south end of the front
    R = L / 2 / math.cos(math.pi / 6)
    front = []
    for i in range(5):
        a = a0 + i * L
        front += [(a - L / 2, o0 - R / 2), (a, o0 - R)]
    end = a0 + 4 * L
    north = [(end + L / 2, o0 - R / 2), (end + L / 2, o0 + R / 2), (end + L, o0 + H - R / 2), (end + L, o0 + H + R / 2),
             (end + L / 2, o0 + 2 * H - R / 2), (end + L / 2, o0 + 2 * H + R / 2)]
    back = []
    for i in range(4, -1, -1):
        a = a0 + i * L
        back += [(a, o0 + 2 * H + R), (a - L / 2, o0 + 2 * H + R / 2)]
    south = [(a0 - L / 2, o0 + H + R), (a0 - L, o0 + H + R / 2), (a0 - L, o0 + H - R / 2), (a0 - L / 2, o0 + H - R)]
    return {
        'o': [s.ring(front + north + back + south)],
        'p': p,
        'v': 58,
        'g': [
            '###########',
            '##...#...##',
            '#..#.#.#..#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#..#.#.#..#',
            '##...#...##',
            '###########',
            '#.#.#.#.#.#',
        ],
    }
