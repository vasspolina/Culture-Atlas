"""Fondation de l'Hermitage, Route du Signal 2, Lausanne: the villa of the Bugnion family (Louis Wenger, 1852-1855).

A country house on the hill above the city: two storeys under a slate hipped roof with dormers, a central lantern and
tall chimneys, a curved two-storey bow on the lake front (balcony on posts over a porch), open galleries at the corners,
and, against its southeast end, a low glazed pavilion with a planted roof. The park is not drawn.

Sources: the French Wikipedia article (Wenger's plans, a hipped roof, two storeys, five bays a level on each main
front, a published width of 29.2 m), Wikimedia Commons photographs ("HermitageSud.jpg", "Lausanne Hermitage RK01.jpg"
from the lawn to the southwest, "Fondation de l'Hermitage Eingang.JPG" for the entrance front, "Fondation de
l'Hermitage + Park.JPG" for the glass pavilion under the southeast gallery, "Lausanne - panoramio (216).jpg" for an end
front), and the swisstopo SWISSIMAGE orthophoto for the roof: hips, bow roof, lantern, dormers and the green roof.
Footprint: OpenStreetMap way 46834980 (traced from the city's 2008 orthophotos), whose rectangle, bow and annex match the
orthophoto; the house is 26.3 m by 19 m there (the published 29.2 m likely counts the galleries' eaves).
Estimated from the photographs: the cornice at 10 m, the roof to 14.8 m, the lantern to 15.9 m, chimneys 15.6 m, the
pavilion 4.3 m. The 2025-2027 works renovate this house inside its walls; nothing new stands above ground.

`along` runs down the lake front from its northwest corner toward the southeast (bearing 134); `out` runs from the
house toward the lake (southwest). The house spans along -14.1..12.2, out -9.45..9.5; the bow reaches out 13.1.
"""


def draw(h):
    s = h.site(134, 46.52816, 6.6372)
    part = h.part
    p = []
    a0, a1, o0, o1 = -14.1, 12.2, -9.45, 9.5
    # The house: two storeys to the cornice, the cornice slab overhanging, then the hipped slate roof.
    p.append(part(s.box(a0, a1, o0, o1), 0, 9.6))
    p.append(part(s.box(a0 - 0.8, a1 + 0.8, o0 - 0.8, o1 + 0.8), 9.6, 10.2))
    p.append(part(s.box(a0 - 0.4, a1 + 0.4, o0 - 0.4, o1 + 0.4), 10.2, 14.8, 4.6, 'hipped'))
    # The bow on the lake front, from OpenStreetMap's curve, under its own small roof.
    bow = [(-6.4, 9.5), (-6.4, 11.5), (-4.0, 12.5), (-0.4, 13.1), (3.1, 12.5), (5.1, 11.4), (5.1, 9.5)]
    p.append(part(s.ring(bow), 0, 9.6))
    p.append(part(s.ring([(-7.0, 9.5), (-7.0, 11.9), (-4.2, 13.2), (-0.4, 13.8), (3.4, 13.2), (5.7, 11.9), (5.7, 9.5)]), 9.6, 10.2))
    p.append(part(s.ring([(-6.4, 8.0), (-6.4, 11.5), (-4.0, 12.5), (-0.4, 13.1), (3.1, 12.5), (5.1, 11.4), (5.1, 8.0)]), 10.2, 12.0, 1.8, 'hipped'))
    # The lantern at the top of the roof.
    p.append(part(s.box(-3.6, -0.6, -3.0, 0.0), 13.6, 15.9, 1.4, 'pyramidal'))
    # Dormers: three on the lake front (the middle one over the bow), three on the southeast end, two on the northwest.
    def dormer(a, o, along_wide):
        w, d = (0.9, 0.7) if along_wide else (0.7, 0.9)
        return part(s.box(a - w, a + w, o - d, o + d), 11.0, 13.4, 1.0, 'gabled')
    for a in (-9.5, -0.6, 8.0):
        p.append(dormer(a, 8.3, True))
    for o in (-5.0, 0.0, 5.0):
        p.append(dormer(11.0, o, False))
    for o in (-3.5, 3.5):
        p.append(dormer(-12.9, o, False))
    # Chimneys: four over the lake front, two behind.
    for a, o in ((-11.0, 5.0), (-4.5, 6.0), (2.5, 6.0), (9.0, 5.0), (-8.0, -5.5), (6.0, -5.5)):
        p.append(part(s.box(a - 0.5, a + 0.5, o - 0.4, o + 0.4), 12.0, 15.6))
    # The glass pavilion with its planted roof against the southeast end, and its link under the end gallery.
    p.append(part(s.box(12.2, 18.7, -16.8, 5.4), 0, 4.3))
    p.append(part(s.box(10.0, 12.2, -6.6, 2.8), 0, 4.3))
    # The ground it covers, as OpenStreetMap maps it.
    outline = [(-6.4, 11.5), (-6.4, 9.7), (-14.1, 9.8), (-14.2, -9.4), (10.0, -9.5), (10.0, -6.6), (12.2, -6.6),
               (12.2, -16.8), (18.6, -16.8), (18.8, 5.4), (12.2, 5.5), (12.2, 2.8), (10.5, 2.8), (10.5, 9.4),
               (5.1, 9.4), (5.1, 11.4), (3.1, 12.5), (-0.4, 13.1), (-4.0, 12.5)]
    # Its mark: the lake front, hipped roof and dormers over two storeys, the corner galleries and the bow's balcony.
    mark = ['...#.#.#...',
            '..#######..',
            '.#########.',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '...#####...']
    # Seen from the lawn below, as in the photographs: the camera looks northeast at the lake front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 44, 'g': mark}
