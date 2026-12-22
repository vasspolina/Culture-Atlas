"""Museo para la Identidad Nacional, Tegucigalpa: the former Palacio de los Ministerios (Palacio Nacional).

Built from 1880 under President Marco Aurelio Soto as the Hospital General, one storey round a courtyard; a second
storey was added under Tiburcio Carias Andino (the frontispiece reads 1924 and 1934); later the seat of the
ministries; the museum since the 2000s (Spanish Wikipedia). Sources: the OpenStreetMap footprint (way 262914626,
named, 76.6 x 31.9 m, the long sides on Avenida Cristobal Colon to the north and the pedestrian Paseo Liquidambar to
the south) and three Wikimedia Commons photographs: the entrance bay ("Museo_para_la_Identidad_Nacional.jpg"), the
long facade along the pedestrian street ("Museo_de_la_Identidad_nacional_Tegucigalpa.jpg") and the two-storey arcaded
courtyard under a glass roof ("Museo_para_la_Identidad_Nacional_de_Honduras_patio.jpg"). The plan is published only
as the OSM outline; every height is estimated from the photographs: two tall storeys to a cornice at about 12.5 m,
the central bay with paired columns and an arched pediment holding the national arms to about 17 m, the courtyard
about 20 m by 15 m (five arches a side) with its glass hipped roof. `along` runs east along the south facade from
the southwest corner; `out` runs south, so the building lies at out = 0 (south front) to -31.9 (north side).
"""


def draw(h):
    s = h.site(101.1, 14.1066995, -87.2084811)
    part = h.part
    L, D = 76.6, -31.9
    pa0, pa1, po0, po1 = 28.3, 48.3, -8.5, -23.5     # the courtyard
    p = []
    # The two-storey block round the courtyard.
    p.append(part(s.box(0, pa0, 0, D), 0, 12.5))
    p.append(part(s.box(pa1, L, 0, D), 0, 12.5))
    p.append(part(s.box(pa0, pa1, 0, po0), 0, 12.5))
    p.append(part(s.box(pa0, pa1, po1, D), 0, 12.5))
    # Parapet line above the cornice.
    p.append(part(s.box(0.3, L - 0.3, -0.3, D + 0.3), 12.5, 13.3))
    # The courtyard: open below, its glass hipped roof at the level of the cornice.
    p.append(part(s.box(pa0, pa1, po0, po1), 11.8, 14.6, 2.8, 'hipped'))
    # The central bay on the south front: paired columns standing slightly forward, the arched pediment above.
    c = L / 2
    p.append(part(s.box(c - 5.0, c + 5.0, 0.9, -1.0), 0, 13.8))
    p.append(part(s.box(c - 2.8, c + 2.8, 0.6, -0.8), 13.8, 17.0, 2.8, 'round'))
    # Small pinnacles on the bay's corners.
    for a in (c - 4.4, c + 4.4):
        p.append(part(s.box(a - 0.6, a + 0.6, 0.6, -0.6), 13.8, 15.6, 1.0, 'pyramidal'))
    return {
        'o': [s.box(0, L, 0, D)],
        'p': p,
        'v': 11,
        'g': [
            '.....#.....',
            '....###....',
            '...#####...',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '###########',
            '#.#.###.#.#',
            '#.#.#.#.#.#',
            '###########',
        ],
    }
