"""Museo de Aguascalientes: a one-storey classical school of 1903 round two courts, with a columned porch and pediment.

The record gives the date. The outline and the two courts are OpenStreetMap's; Esri's aerial picture agrees with them to
about 2 m. The front comes from a drone photograph and two visitors' photographs: a loggia of columns between two plain
end walls, four taller columns brought forward under a pediment, a stone block on its peak, and behind them flat white
roofs, the rear block a little higher. No height is published: the cornice (7.5 m) and the pediment's peak (10 m) follow
from the porch's mapped width (8.5 m) and a person beside the columns, good to about 1 m. The roofs behind (7 m and 8 m)
and the loggia's depth are estimates.

`along` runs down the front to the south-south-east; `out` runs from it towards Calle Zaragoza. Zero is the front door.
"""


def draw(h):
    m = h.site(90, 21.88581, -102.29112)
    R = lambda pts: m.ring([(e, -n) for e, n in pts])
    s = h.site(150, 21.88581 - 4.15 / 111320, -102.29112 - 32.2 / 103300)
    en = lambda a, o: (-32.2 + a * 0.5 - o * 0.866, -4.15 - a * 0.866 - o * 0.5)
    court1 = [(-22.4, 7.1), (-11.0, 14.2), (-6.8, 7.6), (-18.2, 0.5)]
    court2 = [(-1.8, 25.2), (6.2, 11.3), (18.2, 18.2), (10.2, 32.1)]
    p = []
    box = lambda a0, a1, o0, o1, top, base=0: p.append(h.part(s.box(a0, a1, o0, o1), base, top))
    # The front block round the first court, behind the loggia, and the rear block round the second.
    front = [en(-18.3, -4.5), (-29.9, 18.5), (-27.5, 14.4), (-7.5, 26.2), (3.4, -4.4), en(18.3, -4.5)]
    p.append([[R(front), R(court1)], 0, 7.0, 0, '', None, 0])
    rear = [(-7.5, 26.2), (-11.1, 32.3), (14.2, 47.3), (32.9, 15.6), (20.4, 8.2), (21.5, 6.4), (3.4, -4.4)]
    p.append([[R(rear), R(court2)], 0, 8.0, 0, '', None, 0])
    # The end walls of the front, the roof over the loggia, its cornice.
    box(-18.3, -12.4, -4.5, 0, 7.2)
    box(12.4, 18.3, -4.5, 0, 7.2)
    box(-12.4, 12.4, -4.5, 0, 7.2, 6.0)
    box(-18.4, 18.4, -0.7, 0.3, 7.5, 7.0)
    # The floor and the steps.
    box(-12.4, 12.4, -4.5, 0.6, 0.6)
    box(-5.0, 5.0, 0.6, 4.6, 0.3)
    box(-4.5, 4.5, 0.6, 4.0, 0.6)
    # The columns: the loggia's, then the porch's.
    for a in (-11.9, -9.2, -6.6, -3.7, 3.7, 6.6, 9.2, 11.9):
        p.append(h.part(s.circle(a, -0.5, 0.38, 10), 0.6, 6.0))
    for a in (-3.7, -1.25, 1.25, 3.7):
        p.append(h.part(s.circle(a, 3.0, 0.42, 10), 0.6, 6.2))
    # The porch's entablature, its pediment and the block on the peak.
    box(-4.3, 4.3, -1.0, 3.6, 7.5, 6.2)
    p.append([[s.box(-4.7, 0, -2.5, 3.9)], 7.5, 9.8, 2.3, 'skillion', 330, 0])
    p.append([[s.box(0, 4.7, -2.5, 3.9)], 7.5, 9.8, 2.3, 'skillion', 150, 0])
    box(-0.5, 0.5, 2.8, 3.8, 10.4, 9.4)
    o = [R([(-41.4, 11.7), (-29.9, 18.5), (-27.5, 14.4), (-7.5, 26.2), (-11.1, 32.3), (14.2, 47.3), (32.9, 15.6), (20.4, 8.2), (21.5, 6.4),
            (-23.1, -20.0), (-30.2, -7.9), (-32.8, -9.4), (-37.1, -2.1), (-34.2, -0.4)]), R(court1), R(court2)]
    mark = ['.....#.....',
            '....###....',
            '..#######..',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the west-south-west, facing the porch.
    return {'o': o, 'p': p, 'v': 60, 'g': mark}
