"""Koryo Museum of Art, Kyoto: a three-storey stone-faced house under a hipped tile roof, with deep balconies to the street.

The founder's former house, opened as a museum in 1988; three storeys and a basement. The outline is the city's 3D model's (Project PLATEAU, 2025), which
names the building and gives it one measured height, 9.0 m; that is taken as the middle of the roof, between eaves at 8 m and a
ridge at 10.2 m, as the museum's own drawing of the front has it. The roof's hips and the lower wing on the west are drawn from the aerial.
Estimated from that drawing and one photograph from the gate: the storey heights, the first-floor balcony, and the beam on round
columns above it. Left out: the street wall, the stone figures, the gate and the garden.
`along` runs east, with the street; `out` runs south towards it.
"""


def draw(h):
    s = h.site(90, 35.054292, 135.750807)
    p = [
        h.part(s.box(-4.7, 8.7, -12.8, -2.6), 0, 2.9),                      # the ground floor, set back
        h.part(s.box(-4.7, 8.7, -12.8, -1.2), 2.9, 7.9),
        h.part(s.box(-5.4, 9.5, -13.4, -.2), 7.9, 10.2, 2.1, 'hipped'),
        h.part(s.box(-7, -4.7, -12.7, -5.9), 0, 7.6),                        # the west wing
        h.part(s.box(-7.5, -1, -13.2, -5.3), 7.6, 9.3, 1.5, 'hipped'),
        h.part(s.box(-4.7, 8.7, -2.6, 2.3), 2.9, 4.2),                       # the balcony
        h.part(s.box(-4.7, 8.9, 1.5, 2.2), 5.5, 5.9),                       # the beam above it
    ]
    for a in (-4.3, -.1, 4.1, 8.3):
        p.append(h.part(s.circle(a, 1.85, .25, 10), 4.2, 5.5))
    for a in (-4.2, 1.5, 8.2):
        p.append(h.part(s.circle(a, 1.4, .35, 10), 0, 2.9))
    o = s.ring([(-7, -5.9), (-4.7, -5.9), (-4.7, 2.3), (8.8, 2.3), (8.7, -12.8), (-7, -12.8)])
    mark = ['...#####...',
            '..#######..',
            '.#########.',
            '###########',
            '.#.#.#.#.#.',
            '.#########.',
            '.#..#..#.#.',
            '.#########.',
            '.#########.',
            '.#..#..#.#.']
    return {'o': [o], 'p': p, 'v': 15, 'g': mark}
