"""Gallery MOMO, 52 7th Avenue, Parktown North, Johannesburg.

A single flat-roofed concrete box behind a brick forecourt, its whole street front glazed under a deep concrete band
that carries the name in raised letters. From a photograph of the front with the lettering (globalsouth.org, 2024) and
Esri's aerial view, where the brick forecourt and the flat roof behind it lie west of the pin. The plan is
OpenStreetMap's outline for number 52 (about 14.6 m by 14.4 m), which fits the aerial. No height is published: 4.5 m is
read from the photograph (door-high glazing of about 2.7 m on a low sill, and the band above it).
`along` runs east along 7th Avenue; `out` runs south, away from the street.
"""


def draw(h):
    s = h.site(90, -26.145102, 28.031043)
    part = h.part
    ring = [(-29.4, 0.2), (-14.8, 0.5), (-15.1, 14.9), (-29.8, 14.5)]
    p = [part(s.ring([(-29.4, -0.6), (-14.8, -0.3), (-14.8, 0.5), (-29.4, 0.2)]), 0, 0.4),
         part(s.ring(ring), 0, 4.5)]
    o = [s.ring(ring)]
    # Its mark: the box, the band of letters over the glass front.
    mark = ['###########',
            '#.#.#.#.###',
            '###########',
            '#..#..#...#',
            '#..#..#...#',
            '###########']
    return {'o': o, 'p': p, 'v': 180, 'g': mark}
