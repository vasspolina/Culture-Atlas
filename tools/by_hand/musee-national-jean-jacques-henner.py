"""Musée national Jean-Jacques Henner, Paris: a painter's town house of 1876-1878 in a terrace on the avenue de Villiers,
by Nicolas-Félix Escalier.

A stone and brick front of three storeys to the cornice, and above it two steep slated storeys, one behind the other,
each with a wide studio window in the middle. The house stands between two taller neighbours, which are left out.

Sources: the French cadastre and IGN's building layer for the plot; heights measured in the national laser survey (IGN
LiDAR HD, surface level less the street, 43.2 m); photographs of the front (structurae.net, lasourisglobe-trotteuse.fr,
ticketac.com, paris1972-versailles2003.com). Architect and dates: pariszigzag.fr.
Measured: 10.9 by 16.4 m; the front part 23.8 m to its flat roof, the back part 21.0 m, the step between them 8 m behind
the front, a low roof block on the back part to 23 m. Estimated from the photographs: the cornice at 12.6 m, the top of
the first slated storey at 18.3 m, the setbacks, and the size of the dormers and studio windows. The plot runs on behind
the house as a low wing; the survey cannot read it under the trees and no photograph shows it, so it is left out.

`along` runs with the avenue, west to east (bearing 108); `out` runs from the avenue to the back. The front is at -14.4.
"""


def draw(h):
    s = h.site(108, 48.88293, 2.30764)
    W, E, F = -4.3, 6.6, -14.4
    m = (W + E) / 2
    p = [h.part(s.box(W, E, F, 2.0), 0, 12.2),
         h.part(s.box(W, E, F - 0.4, 2.0), 12.2, 12.8),          # cornice
         h.part(s.box(W, E, F + 0.5, 2.0), 12.8, 17.9),          # first slated storey
         h.part(s.box(W, E, F + 0.2, 2.0), 17.9, 18.4),          # its cornice
         h.part(s.box(W, E, F + 1.0, 2.0), 18.4, 21.0),
         h.part(s.box(W, E, F + 1.0, -6.4), 21.0, 22.6),
         h.part(s.box(W, E, F + 1.4, -6.4), 22.6, 23.8),
         h.part(s.box(W, 3.4, -6.4, -3.8), 21.0, 23.0)]
    # The studio window of each slated storey, and the stone dormers beside the lower one.
    p.append(h.part(s.box(m - 2.0, m + 2.0, F + 0.1, F + 1), 12.8, 17.4))
    p.append(h.part(s.box(m - 2.0, m + 2.0, F + 0.5, F + 2), 18.4, 22.4))
    for a in (m - 3.5, m + 3.5):
        q = h.part(s.box(a - 0.75, a + 0.75, F, F + 1), 12.8, 16.6, 0.7, 'gabled')
        q[6] = 1
        p.append(q)
    return {'o': [s.box(W, E, F, 2.0)], 'p': p, 'v': 198, 'g': [
        '.#########.',
        '.###...###.',
        '###########',
        '.#.#...#.#.',
        '###########',
        '#.#.#.#.#.#',
        '#.#.#.#.#.#',
        '###########',
        '#.#.....#.#',
        '#.#.#.#.#.#',
        '####...####']}
