"""Royal Heritage Museum (Tower of Trongsa Museum), Trongsa: Ta Dzong, the watchtower of 1652 on the spur above Trongsa
Dzong, a museum since 2008. A tall round tower with a wide roof and a gilt lantern, two wings running from it in a V
towards the valley, each ending in a lower round tower.

The place and the plan are OpenStreetMap's: the round tower is way 664274909 (named Ta-Dzong, 19 m across the eaves),
the wings and end towers are the four roofs mapped beside it (ways 664274906, 664274905, 1061701564, 664274910). Esri
World Imagery is too coarse here to check them closer than a few metres. The massing comes from photographs from the
valley side (4directionsexpedition, Yumla Nirvana Travel, Windhorse Tours), from the court between the wings
(Tripadvisor) and of an end tower with a person at its door (Alamy). Nothing is published for the heights beyond
"five storeys". Read from the photographs, from the level of the court: wings two storeys to the court and three to the valley, eaves
8.5 m; their round ends a little higher (four openings one above another, against the door); great tower about two
storeys above the wings, eaves 16 m. Estimated: the walls under the mapped roofs (set in 1.5 to 2 m), the taper of the towers, and the
ground, which falls away under the end towers and is drawn level.

`along` runs east, `out` runs south, from the pin, which is on the great tower. The valley and the dzong are to the west.
"""
import math


def draw(h):
    s = h.site(90)
    p = []

    def bar(a, b, half, z0, z1, roof=0, shape=''):
        size = math.hypot(b[0] - a[0], b[1] - a[1])
        n = (-(b[1] - a[1]) / size * half, (b[0] - a[0]) / size * half)
        ring = [(a[0] + n[0], a[1] + n[1]), (b[0] + n[0], b[1] + n[1]), (b[0] - n[0], b[1] - n[1]), (a[0] - n[0], a[1] - n[1])]
        p.append(h.part(s.ring(ring), z0, z1, roof, shape))

    def tower(c, r, eaves, over, roof):
        # Walls that draw in as they rise, a wide low roof.
        for k in range(3):
            p.append(h.part(s.circle(c[0], c[1], r - .4 * k, 32), eaves * k / 3, eaves * (k + 1) / 3))
        p.append(h.part(s.circle(c[0], c[1], r - .8 + over, 32), eaves, eaves + roof, roof - .3, 'cone'))

    c = (0, 1.1)
    # The two wings, from the great tower to the end towers.
    for end in ((-25.7, 12.4), (-19.8, -26.8)):
        bar(c, end, 3.8, 0, 8.5)
        bar(c, end, 5.2, 8.5, 10.1, 1.6, 'hipped')
        tower(end, 4.8, 9.3, 1.7, 1.5)
    # The great tower, its roof and the lantern.
    tower(c, 8, 16, 2.6, 2.4)
    p.append(h.part(s.circle(c[0], c[1], 1.6, 16), 18, 19.4))
    p.append(h.part(s.circle(c[0], c[1], 2.6, 16), 19.4, 20.6, 1.1, 'cone'))

    outline = [s.circle(c[0], c[1], 8, 32),
               s.ring([(-3, -2), (-25.7, 7.4), (-30.7, 12.4), (-25.7, 17.4), (-1, 4.5)]),
               s.ring([(-3, 2), (-24.8, -26.8), (-19.8, -31.8), (-14.8, -26.8), (2.5, -1)])]
    # The great tower under its wide roof and lantern, a lower round tower at either hand.
    mark = ['.....#.....',
            '....###....',
            '.#########.',
            '...#####...',
            '...##.##...',
            '...#####...',
            '####.#.####',
            '.#########.',
            '.#.#####.#.',
            '.#########.']
    return {'o': outline, 'p': p, 'v': 90, 'g': mark}
