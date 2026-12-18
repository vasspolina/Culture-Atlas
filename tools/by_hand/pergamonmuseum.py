"""Pergamonmuseum, Museum Island, Berlin (Alfred Messel, designed 1907 to 1909; built by Ludwig Hoffmann, 1910 to 1930).

Three wings around a deep court that opens south-west to the Kupfergraben canal, entered over a bridge: a tall
windowless central block at the head of the court, with a stepped attic and two small turrets on its front corners,
and two long wings lined with giant Doric pilasters, each ending at the canal in a widened head with half-columns
under a pediment. OpenStreetMap outlines the building well and gives it five parts (central block 30 m hipped, wings
25 m gabled, a 10 m block in the court); the outline is kept here and the parts are redrawn from it. Sources: the
German Wikipedia article and two photographs on Wikimedia Commons (the court seen from the bridge, and the wing heads
and central block seen across the canal in May 2026). No outside heights are published: the only published figure is
the altar hall inside the central block, 18 m clear and about 34 by 36 m. Every height here is an estimate, read off
the photographs against the two-storey glazed entrance and kept close to the mapped 30 m and 25 m. The plan
dimensions come from the mapped outline (the building is 120 m across, the court 45 m wide and 85 m deep). The
entrance pavilion in the court is left out: the old glass one is gone and the new one is a building site.
`along` runs south-east with the canal front, from the north wing to the south wing; `out` runs south-west, from the
central block down the court to the canal. The court lies between along = -21.5 and 24, from out = -29.
"""


def draw(h):
    s = h.site(138.8, 52.52090, 13.39640)
    part = h.part
    p = []
    # The two wings: cornice at 22 m under a low pitched roof, the ridge running down to the canal.
    p.append(part(s.box(-56.2, -21.5, -65.0, 36.0), 0, 24.5, 2.5, 'gabled'))
    p.append(part(s.box(24.0, 58.4, -64.0, 36.0), 0, 24.5, 2.5, 'gabled'))
    # Their heads on the canal: a little wider, a little higher, each under its pediment.
    p.append(part(s.box(-58.0, -20.5, 5.0, 55.2), 0, 27.5, 4.5, 'gabled'))
    p.append(part(s.box(23.0, 60.5, 5.0, 56.0), 0, 27.5, 4.5, 'gabled'))
    # The south wing's widened end beside the central block.
    p.append(part(s.box(52.0, 61.2, -64.0, -31.6), 0, 22.0))
    # The central block: a windowless wall to 28 m, a set-back attic, a higher middle and two corner turrets.
    p.append(part(s.box(-21.6, 24.0, -71.0, -29.0), 0, 28.0))
    p.append(part(s.box(-19.6, 22.0, -69.0, -31.0), 28.0, 30.5))
    p.append(part(s.box(-7.0, 9.4, -67.0, -32.0), 30.5, 32.5))
    p.append(part(s.box(-19.6, -12.6, -38.0, -31.0), 30.5, 34.0))
    p.append(part(s.box(15.0, 22.0, -38.0, -31.0), 30.5, 34.0))
    # The low block behind, towards the railway.
    p.append(part(s.box(-11.4, 13.5, -83.0, -71.0), 0, 15.0, 3.5, 'gabled'))
    # Its mark: the two pedimented wing heads, the taller central block with its turrets between them.
    mark = ['...#...#...',
            '...#####...',
            '.#.#####.#.',
            '####...####',
            '#.#######.#',
            '#.##...##.#',
            '#.##...##.#',
            '####...####']
    # Seen from across the Kupfergraben, looking north-east up the court.
    return {'o': h.mapped['o'], 'p': p, 'v': 49, 'g': mark}
