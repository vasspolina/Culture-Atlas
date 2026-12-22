"""Jewish Museum and Tolerance Center, in the Bakhmetevsky Bus Garage, Obraztsova Street 11, Moscow
(Konstantin Melnikov, plan and architecture, with Vladimir Shukhov, steel roof, 1926-27; museum fitted out 2012).

Sources: Russian Wikipedia ("Бахметьевский гараж": a parallelogram 54 by 167 m, buses running at 127 degrees to the
axis, three naves under steel trusses, the entrance end with seven gates on Obraztsova Street, round windows over the
exit gates at the east end), Melnikov's floor plan on Wikimedia Commons, and photographs there: the entrance end
("Bus melnikov.JPG", "Moscow, facade of Bakhmetevsky Bus Garage in March 2016.jpg") and the exit end
("Moscow BakhmetevskyGarage 191 8259.jpg", "Moscow, Obraztsova 11 garage from Novosuchevsky Aug 2008 02.JPG").
Both ends run slant to the bays, so each bay stands a step out from the next and the end walls climb in steps
to the middle under the low pitched roof. The footprint is OpenStreetMap's (way 29070592, "Бахметьевский гараж"),
which matches the published size. Heights are estimated from the gates (about 4.5 m) in the photographs: about 7 m
at the long walls, about 11 m at the middle, the ridge a little above. No height is published.

`along` runs with the long walls from the Obraztsova Street end (west) to the east end; `out` runs across, from the
north wall (out = -29) to the south wall (out = 26).
"""


def draw(h):
    s = h.site(102, 55.789259, 37.608106)
    part = h.part
    o0, o1 = -29.0, 26.2

    def west(o):
        return -105.0 + (o - o0) * (42.0 / (o1 - o0))

    def east(o):
        return 58.0 + (o - o0) * (39.0 / (o1 - o0))

    def strip(oa, ob):
        return s.ring([(west(oa), oa), (east(oa), oa), (east(ob), ob), (west(ob), ob)])

    p = []
    n = 9
    w = (o1 - o0) / n
    mid = (o0 + o1) / 2
    for i in range(n):
        oa, ob = o0 + i * w, o0 + (i + 1) * w
        d = abs((oa + ob) / 2 - mid) / ((o1 - o0) / 2)    # 0 in the middle, near 1 at the long walls
        top = round(11.0 - 4.2 * d, 1)
        if i == n // 2:
            p.append(part(strip(oa, ob), 0, top + 1.0, 1.0, 'gabled'))
        else:
            p.append(part(strip(oa, ob), 0, top))
    o = [[[37.6065615, 55.7897108], [37.6066982, 55.7895275], [37.6069493, 55.7891908], [37.6070354, 55.789145],
          [37.6095367, 55.7888487], [37.6095342, 55.7889024], [37.6091043, 55.7893974], [37.6067702, 55.7896851],
          [37.6065615, 55.7897108]]]
    g = ['.....#.....',
         '...#####...',
         '.#########.',
         '###########',
         '#.##.#.##.#',
         '#.##.#.##.#',
         '#.##.#.##.#']
    return {'o': o, 'p': p, 'v': 70, 'g': g}
