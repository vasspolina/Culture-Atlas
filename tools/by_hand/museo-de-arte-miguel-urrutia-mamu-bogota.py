"""Museo de Arte Miguel Urrutia (MAMU), Bogota: a long white box through the block to Calle 10, with a low front on the plaza at Calle 11.

Enrique Triana Uribe and Juan Carlos Rojas Iragorri, 2004 (heritage record 003106030003 of the city's heritage institute, which
also gives a ground-floor plan and photographs of the Calle 10 front). Plan positions are traced from the Esri satellite view,
moved 1.7 m to sit with OpenStreetMap; OpenStreetMap's own block agrees. Heights are scaled from the
frontage in the record's elevation photographs: box about 11 m, garden wall 5 m; the plaza front, 5.5 m, from its glass doors
in a Wikimedia Commons photograph. The roof plant's height is an estimate. The stone cube behind the plaza front belongs to the
Sociedad Colombiana de Ingenieros, and the Museo Botero has its own record; both are left out. `along` runs east, `out` south.
"""


def draw(h):
    s = h.site(90, 4.5964, -74.0733)
    # A point of the 1000-pixel satellite picture, 0.14 m to the pixel, centred on the site above.
    px = lambda *q: s.ring([((x - 500) * 0.14 + 0.7, (y - 500) * 0.14 + 1.7) for x, y in q])
    p = []

    def add(ring, base, top):
        p.append(h.part(ring, base, top))

    # The box, and the slightly higher strip across its garden end.
    add(px((357, 487), (524, 586), (430, 742), (348, 852), (200, 758)), 0, 10.4)
    add(px((374, 455), (541, 557), (520, 588), (357, 487)), 0, 11.0)
    # The band of small rooflights down the west side.
    for i in range(12):
        x, y = 347 - i * 11.6, 512 + i * 20.2
        add(px((x - 5, y - 1), (x + 5, y + 5), (x, y + 14), (x - 10, y + 8)), 10.4, 11.3)
    # Plant and rooflights on the middle of the roof, and the edge along the east.
    add(px((400, 548), (482, 592), (468, 622), (384, 578)), 10.4, 12.2)
    add(px((384, 606), (440, 634), (396, 716), (340, 700)), 10.4, 11.5)
    add(px((466, 638), (484, 648), (436, 728), (418, 718)), 10.4, 11.3)
    # Calle 10: the wall of the front garden, the tall slot at its end, and the wall beyond the ramp to the basements.
    add(px((190, 793), (318, 872), (315, 877), (187, 798)), 0, 5.0)
    add(px((197, 760), (212, 769), (199, 794), (184, 785)), 0, 9.6)
    add(px((436, 746), (441, 749), (350, 896), (345, 893)), 0, 9.6)
    # The low front on the plaza, its line of slots, the ramp beside the Botero museum and the wall on Carrera 4.
    add(px((652, 432), (798, 516), (753, 602), (608, 505)), 0, 5.5)
    for x, y in ((626, 500), (662, 522), (700, 545), (738, 568)):
        add(px((x - 8, y - 6), (x + 8, y + 4), (x + 6, y + 7), (x - 10, y - 3)), 5.5, 6.3)
    add(px((706, 314), (712, 318), (650, 422), (644, 418)), 0, 2.6)
    add(px((893, 370), (905, 376), (765, 606), (755, 600)), 0, 3.2)
    outline = [px((374, 455), (541, 557), (441, 749), (350, 896), (184, 793), (197, 758), (357, 487)),
               px((652, 432), (798, 516), (753, 602), (608, 505))]
    # Its mark: the Calle 10 front, a white wall with a tall slot at one end and four small windows high at the other.
    mark = ['...........',
            '###########',
            '#.#########',
            '#.###.#.#.#',
            '#.#########',
            '#.#########',
            '#.#########',
            '#.#########']
    # From Calle 10, looking up the length of the box.
    return {'o': outline, 'p': p, 'v': 20, 'g': mark}
