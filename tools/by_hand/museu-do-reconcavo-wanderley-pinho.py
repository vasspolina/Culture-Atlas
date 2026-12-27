"""Museu do Recôncavo Wanderley Pinho, the great house and chapel of the Engenho Freguesia, Caboto, Candeias, Bahia.

A sugar mill's white house of three storeys at the foot of a wooded slope, under a low tiled roof with an upper room
standing out of it; the chapel rises behind its south-east corner, one storey up the slope, at the head of a long
flight of steps, with a scrolled gable between two open belfries. From Flickr photographs of the reopening of
December 2025 (two from the air, one of the front corner), three older ones, and Esri's satellite picture.

Measured on the satellite picture, to about a metre: the plan, the upper room and the rear wing. The chapel's front is
14.3 m wide by comparison with the house in three photographs. Estimated from the photographs against people and doors:
all heights (house eaves 11 m, upper room 15 m, chapel cornice 17.3 m, gable 22.9 m, chapel floor 7 m above the front).
The ground rises behind the house; here the walls run down to the level of the front. How the house and its rear wing
join on the north side is a guess, and a small light well in the front roof is left out. The ruined mill 120 m to the north-west, where the record's pin stood, is left out.

`along` runs from the front up the slope (east-south-east), `out` to the south; zero is the north-west corner.
"""


def draw(h):
    s = h.site(102.5, -12.762642, -38.498650)
    part = h.part
    p = []
    # The house, and the upper room above its roof.
    p.append(part(s.box(0, 24.7, 0, 26.0), 0, 14.0, 3.0, 'hipped'))
    p.append(part(s.box(17.3, 26.8, 5.5, 21.5), 9, 17.2, 2.2, 'hipped'))
    # Behind it: the north link, the court on the slope, the rear wing.
    p.append(part(s.box(24.7, 36.5, 0.4, 5.5), 0, 12.6, 1.6, 'gabled'))
    p.append(part(s.box(24.7, 36.0, 5.5, 21.5), 0, 7.0))
    p.append(part(s.box(36.0, 44.5, 0.6, 21.5), 0, 15.0, 2.0, 'hipped'))
    # The chapel: nave, and its front with the cornice.
    p.append(part(s.box(25.8, 45.3, 21.5, 35.8), 0, 18.8, 2.4, 'gabled'))
    p.append(part(s.box(24.8, 25.9, 21.5, 35.8), 0, 17.3))
    p.append(part(s.box(24.5, 26.0, 21.3, 36.0), 16.7, 17.4))
    # The scrolled gable in steps, and its cross.
    c = 28.65
    for half, lo, hi in ((3.3, 17.4, 18.3), (2.6, 18.3, 19.3), (1.8, 19.3, 20.6), (1.3, 20.6, 21.7), (0.7, 21.7, 22.9), (0.12, 22.9, 24.2)):
        p.append(part(s.box(24.9, 25.7, c - half, c + half), lo, hi))
    p.append(part(s.box(24.95, 25.65, c - 0.45, c + 0.45), 23.5, 23.7))
    # The two belfries, each with one open arch.
    for m in (c - 5.2, c + 5.2):
        p.append(part(s.box(24.9, 25.8, m - 1.6, m + 1.6), 17.4, 18.1))
        p.append(part(s.box(24.9, 25.8, m - 1.15, m - 0.5), 18.1, 20.0))
        p.append(part(s.box(24.9, 25.8, m + 0.5, m + 1.15), 18.1, 20.0))
        p.append(part(s.box(24.9, 25.8, m - 1.15, m + 1.15), 20.0, 20.7))
        p.append(part(s.box(24.9, 25.8, m - 0.5, m + 0.5), 20.7, 21.9))
    # The terrace before the chapel, and the ramp and steps that climb to it along the house.
    p.append(part(s.box(20.0, 24.8, 26.0, 36.6), 0, 7.0))
    for i in range(5):
        p.append(part(s.box(1.5 + 2 * i, 3.5 + 2 * i, 26.0, 31.2), 0, 0.5 * (i + 1)))
    for i in range(8):
        p.append(part(s.box(11.5 + 8.5 * i / 8, 11.5 + 8.5 * (i + 1) / 8, 26.0, 31.2), 0, 2.5 + 4.5 * (i + 1) / 8))
    # The wall beside the steps, rising with them.
    for i in range(6):
        a = 1.5 + 18.5 * i / 6
        p.append(part(s.box(a, a + 18.5 / 6, 31.2, 31.9), 0, round(1.4 + 6.4 * (i + 1) / 6, 2)))
    p.append(part(s.box(19.6, 20.0, 31.2, 36.6), 0, 7.9))
    p.append(part(s.box(20.0, 24.8, 36.2, 36.6), 7.0, 7.9))
    o = s.ring([(0, 0), (44.8, 0.4), (45.3, 21.5), (45.3, 35.8), (24.8, 36.6), (19.6, 36.6), (19.6, 31.9), (1.5, 31.9), (1.5, 26.0), (0, 26.0)])
    # Its mark: the chapel's gable and belfries above the long house.
    mark = ['........#..',
            '......#.#.#',
            '......#####',
            '......#####',
            '......#.#.#',
            '###########',
            '#.#.#.#####',
            '#######.#.#',
            '#.#.#.#####',
            '#######...#']
    return {'o': [o], 'p': p, 'v': 58, 'g': mark}
