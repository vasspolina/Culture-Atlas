"""Real Academia de Bellas Artes de San Fernando, Calle de Alcala 13, Madrid: the palace of Juan de Goyeneche.

Built in the 1720s for Goyeneche by Jose de Churriguera; bought for the Academy in 1773, its front made plain by Diego de
Villanueva in 1774; altered under Fernando Chueca Goitia from 1973 (dates from OpenStreetMap's note, spain.info and
waymarking.com). A stone front of seven bays with a columned doorway; above it, set at the two ends,
two white attic pavilions with a terrace between them; behind, the main court under a glass roof, and further back a hall,
a second court and the range on Calle de la Aduana. The Calcografia Nacional is in the same building.
Sources: OpenStreetMap's outline, courts and parts; photographs of the front (Wikimedia Commons, Madrid Film Office) and of
the court; Esri's aerial view, from which the roofs are placed.
Measured: the plan. Estimated: the top of the front wall, 18 m, and the pavilions, 22.8 m, scaled in the front photograph
from its 35 m length; the roofs behind, by their shadows and OpenStreetMap's count of floors. No photograph of Calle de la Aduana was seen.
Left out: the balconies, courses, cornice and railings of the front, and the small skylights and lantern on the roofs.
Corners in `r` are metres east and north of the pin. In `f`, `along` runs up the front from west to east and `out` runs
to the street, so the palace lies at negative `out`.
"""


def draw(h):
    import math
    k = 111320
    e = h.site(90)
    f = h.site(67.0, h.pin[0] - 23.5 / k, h.pin[1] - 9.3 / (k * math.cos(math.radians(h.pin[0]))))
    part = h.part

    def r(*pts):
        return e.ring([(x, -y) for x, y in pts])

    def holed(ring, holes, lo, hi):
        return [[ring] + holes, lo, hi, 0, '', None, 0]
    L = 35.1
    outer = [(-9.3, -23.5), (23.0, -9.8), (19.2, 0.4), (16.8, 6.8), (8.4, 29.5), (6.0, 35.9), (6.4, 36.0), (2.8, 45.8), (-3.5, 62.5),
             (-43.3, 56.0), (-42.3, 53.1), (-36.8, 37.7), (-35.7, 34.5), (-31.9, 35.8), (-30.0, 31.0), (-33.9, 29.4),
             (-31.0, 21.2), (-27.3, 22.6), (-25.8, 18.7), (-21.7, 20.0), (-19.9, 13.5), (-13.8, -10.2)]
    court = r((-14.7, 15.6), (2.8, 22.5), (7.0, 11.7), (-10.6, 5.0))
    court2 = r((-29.5, 50.9), (-21.3, 54.0), (-18.0, 45.5), (-26.2, 42.3))
    well = r((-12.0, 29.1), (-7.7, 30.7), (-5.6, 25.4), (-10.0, 23.8))
    hall = [(-25.2, 37.1), (-2.9, 45.6), (1.6, 34.3), (-20.9, 25.7)]
    p = []
    # The front range up to the top of its cornice, and the body of the palace behind it.
    p.append(part(f.box(0, L, -8.0, 0), 0, 18.0))
    back = r(*([(-12.4, -16.1), (19.9, -2.5)] + outer[2:]))
    p.append(holed(back, [court, court2, well, r(*hall)], 0, 20.6))
    # The two attic pavilions, with the terrace between them.
    for a0, a1 in ((0.4, 11.0), (25.2, L)):
        p.append(part(f.box(a0, a1, -8.0, -0.6), 18.0, 22.8))
    # The porch at the door: two free columns and the slab they carry.
    m = L / 2 + 0.2
    for a in (m - 2.7, m + 2.7):
        p.append(part(f.circle(a, 1.1, 0.5, 12), 0, 6.4))
    p.append(part(f.box(m - 3.4, m + 3.4, 0, 1.8), 6.4, 7.4))
    # Behind the terrace: the tiled block, then the pale low-pitched roof along the court, the small tiled turret.
    p.append(part(r((-4.2, -5.9), (9.6, -0.8), (11.8, -6.7), (-2.0, -11.8)), 18.0, 23.6, 1.8, 'hipped'))
    p.append(part(r((-10.0, 3.4), (7.4, 10.2), (10.3, 3.4), (-7.3, -3.4)), 20.6, 22.6, 0.8, 'gabled'))
    p.append(part(r((8.2, 8.7), (11.7, 10.0), (13.0, 6.7), (9.5, 5.3)), 20.6, 22.8, 1.0, 'pyramidal'))
    # The glass roof of the main court, inside its kerb.
    p.append(part(court, 0, 0.3))
    p.append(part(court, 20.0, 21.2, 0.6, 'hipped'))
    # The hall behind, a little lower.
    p.append(part(r(*hall), 0, 19.2))
    # The tiled block north of the hall and the slate slope over Calle de la Aduana.
    p.append(part(r((-16.5, 51.3), (-6.9, 54.9), (-2.9, 45.8), (-12.6, 42.1)), 20.6, 25.0, 1.8, 'hipped'))
    p.append(part(r((-43.3, 56.0), (-3.5, 62.5), (-2.2, 59.0), (-42.0, 52.4)), 20.6, 22.6, 2.0, 'gabled'))
    mark = ['####...####',
            '#.##...##.#',
            '###########',
            '#.#.#.#.#.#',
            '#.........#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#..#####..#',
            '#.##...##.#',
            '#..#...#..#',
            '####...####']
    return {'o': [r(*outer)], 'p': p, 'v': 337, 'g': mark}
