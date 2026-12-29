"""Wien Museum, Karlsplatz: Oswald Haerdtl's museum of 1959 with the glazed joint floor, the floating concrete storey and the
glass entrance pavilion that Certov and Winkler + Ruck added (reopened December 2023).

Plan: OpenStreetMap's outline, which agrees with the city's own building map (Vienna, FMZK). That map gives the roofs as
levels above the street: floating storey 25.7 m, entrance pavilion 10.2 m, plant on the roof 27.6 m, long rooflight 26.4 m.
The heights between are read off the architects' cross-section and third-floor plan, scaled by the building's 37.7 m
depth: old cornice 14.8 m, underside of the concrete 18.7 m, joint floor set back 4.9 m on the square and 5.3 m on the
two ends, flush at the back. All checked against photographs from the square and from the street behind. Left out: the
ribs under the floating storey, the glass strip at the back, the terrace railings.
`along` runs north down the front (bearing 4.4), `out` runs east, away from Karlsplatz; the front is at out = -23.8.
"""
import math


def draw(h):
    s = h.site(4.4, 48.1989, 16.3731)
    b, part, ring = s.box, h.part, s.ring

    def corner(a, o, r, d0):
        return [(a + r * math.cos(math.radians(d0 + 15 * i)), o + r * math.sin(math.radians(d0 + 15 * i))) for i in range(7)]

    joint = ring(corner(56.8, 11.6, 2.2, 0) + corner(12.0, 11.6, 2.2, 90) + corner(12.0, -16.7, 2.2, 180) + corner(56.8, -16.7, 2.2, 270))
    p = [
        # Haerdtl's block and its cornice.
        part(b(4.6, 64.2, -23.8, 13.8), 0, 14.2),
        part(b(4.3, 64.5, -24.1, 14.0), 14.2, 14.8),
        # The glazed joint floor, rounded at its corners, behind the terrace.
        part(joint, 14.8, 18.9),
        # The floating storey: its underside steps in, the parapet runs round the roof.
        part(b(7.0, 61.8, -21.4, 13.8), 18.3, 18.9),
        part(b(4.6, 64.2, -23.8, 13.9), 18.7, 25.0),
    ]
    for r in (b(4.6, 64.2, -23.8, -23.0), b(4.6, 64.2, 13.1, 13.9), b(4.6, 5.4, -23.0, 13.1), b(63.4, 64.2, -23.0, 13.1)):
        p.append(part(r, 25.0, 25.7))
    p += [
        # On the roof: the plant behind its louvres and the rooflights.
        part(b(17.3, 41.7, -10.3, -1.6), 25.0, 27.6),
        part(b(17.1, 46.7, 4.8, 9.6), 25.0, 26.6, 1.0, 'gabled'),
        part(b(54.9, 61.5, 7.0, 9.5), 25.0, 26.9),
        # The entrance: a stone neck, then the glass pavilion between four posts under a thin roof.
        part(b(41.1, 54.7, -26.7, -23.8), 0, 10.3),
        part(b(41.8, 54.0, -44.2, -26.7), 0, 9.5),
        part(b(41.1, 54.7, -45.0, -26.7), 9.5, 10.2),
    ]
    for a in (41.1, 54.1):
        for o in (-45.0, -27.6):
            p.append(part(b(a, a + 0.6, o, o + 0.6), 0, 9.5))
    outline = ring([(4.5, 13.9), (4.5, -23.9), (41.1, -23.9), (41.1, -45.0), (54.7, -45.0), (54.7, -23.8), (64.2, -23.8), (64.2, 13.9)])
    # From the square: the concrete storey floating over the old front, the glass pavilion on the left.
    mark = ['..#########',
            '..#########',
            '..#########',
            '...........',
            '..#########',
            '..#.#.#.#.#',
            '###.#.#.#.#',
            '#.#########',
            '#.#.#.#.#.#',
            '#.#########']
    return {'o': [outline], 'p': p, 'v': 60, 'g': mark}
