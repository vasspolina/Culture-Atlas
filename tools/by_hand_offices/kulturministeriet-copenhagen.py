"""Nybrogade 2, Copenhagen: Assistenshuset, the former royal pawnshop, now the Danish Ministry of Culture.

Plan: OpenStreetMap's outline, 32 m along the canal, four ranges round a courtyard; each range is drawn 7.8 m deep, where the
map has 6 to 8 m.
From photographs (Commons, "Ministry of Culture, Copenhagen" and "Gammel Strand - Kulturministeriet"), scaled by the 32 m:
eaves at 12.9 m, the hipped roof 4.5 m above them, fourteen windows across and three rows of them over a basement, the brick
end bays, the arched portal under a cornice, nine windows on the side towards Gammel Strand.
Estimated: the slope of the roof on the courtyard side. The back and the courtyard walls are not drawn: no photograph found.
`along` runs northeast with the canal from the south corner, `out` runs towards the canal, so the building is at negative `out`.
"""


def draw(h):
    s = h.site(47.3, 55.676944, 12.577018)
    part, box = h.part, s.box
    plan = [(0, 0), (32, 0), (35, -20.7), (1.4, -25)]
    eave, ridge = 12.9, 17.4
    top, court = s.inset(plan, 3.9), s.inset(plan, 7.8)
    p = []
    for i in range(4):
        j = (i + 1) % 4
        p.append(part(s.ring([plan[i], plan[j], court[j], court[i]]), 0, eave))
        p.append(s.slope((plan[i], plan[j]), (top[i], top[j]), eave, ridge))
        p.append(s.slope((court[i], court[j]), (top[i], top[j]), eave, ridge))
    rows = ((0.6, 0.9), (2.7, 2.2), (6.5, 2.3), (10.3, 1.75))
    cols = [(x - 77) / 22.25 for x in (108, 155, 203, 261, 307, 354, 402, 449, 497, 544, 592, 650, 699, 749)]
    door = (cols[6] + cols[7]) / 2
    for a, b in ((0, 7.2), (24.2, 32)):
        p.append(part(box(a, b, 0, 0.12), 0, 12.3))                          # the brick end bays
    for n, x in enumerate(cols):
        at = 0.12 if n < 3 or n > 10 else 0
        for base, tall in rows:
            if n in (6, 7) and base < 6:
                continue
            p.append(part(box(x - 0.62, x + 0.62, at, at + 0.12), base, base + tall))
    # The portal: two pillars, the door with its round head, the cornice over it.
    for e in (-1, 1):
        x = door + e * 1.9
        p.append(part(box(x - 0.35, x + 0.35, 0, 0.5), 0, 5.4))
    p.append(part(box(door - 1.55, door + 1.55, 0, 0.15), 0, 3.4))
    for i in range(5):
        half = 1.55 * (1 - ((i + 0.5) / 5) ** 2) ** 0.5
        p.append(part(box(door - half, door + half, 0, 0.15), 3.4 + 0.3 * i, 3.7 + 0.3 * i))
    p.append(part(box(door - 2.3, door + 2.3, 0, 0.55), 5.4, 5.9))
    p.append(part(box(door - 2.5, door + 2.5, 0, 0.8), 5.9, 6.2))
    p.append(part(box(-0.2, 32.2, 0, 0.45), 12.3, eave))
    # The side towards Gammel Strand.
    (x0, y0), (x1, y1) = plan[1], plan[2]
    long = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    u = ((x1 - x0) / long, (y1 - y0) / long)
    def side(a, b, deep):
        return s.ring([(x0 + u[0] * t - u[1] * d, y0 + u[1] * t + u[0] * d) for t, d in ((a, 0), (b, 0), (b, deep), (a, deep))])
    for i in range(9):
        t = 1.7 + (long - 3.4) * i / 8
        for base, tall in rows:
            p.append(part(side(t - 0.62, t + 0.62, 0.12), base, base + tall))
    p.append(part(side(0, long, 0.45), 12.3, eave))
    mark = ['...#####...',
            '.#########.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    return {'o': [s.ring(plan), s.ring(court)], 'p': p, 'v': 290, 'g': mark}
