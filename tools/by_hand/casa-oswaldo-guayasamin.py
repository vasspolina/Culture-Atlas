"""Casa Oswaldo Guayasamin: the house museum of the Ecuadorian painter, Obrapia 111 between Oficios and Mercaderes, Old
Havana, opened on 18 January 1992 by the Office of the City Historian with Guayasamin, who paid for its restoration.
The house is eighteenth-century (first documented in a will of 1785) and was reworked late in that century. It has two
tall storeys round a central patio. Its cream front on the south side of Obrapia has a tiled base, tall blue-shuttered
openings under fanlights on both floors, and a black iron balcony that runs the whole width of the upper floor under a
moulded cornice. The patio has round arches on columns below and a gallery with a blue railing above.

Sources: the EcuRed article (address, dates, upper and lower floors, the central patio, and its photograph of the patio
arcades); the cubadecentel.com guide page (two storeys, the full-width balcony, and its 2018 photograph of the street
front looking west along Obrapia); OpenStreetMap, whose node "Museo Casa de Guayasamin" stands inside multipolygon
1290817 (building; outer way 38575862, patio way 86839653), the plot east of the Parque Simon Bolivar; and Esri aerial
imagery, which shows a red-tiled roof over the front range and round a dark open patio where OpenStreetMap draws it.
The watchtower (mirador) that EcuRed says was added in the 1790s shows in neither the photograph nor the aerial view,
so it is not drawn.
Published: the address, the two storeys, the patio. From the photograph: the balcony and cornice. Estimated: every
height (eaves 11.5 m, the front range's tiled roof to 13.3 m, the ranges round the patio 11 m, the back 10.5 m, the
balcony at 6.2 m), from the storeys' proportions against the neighbours in the photograph.
The outline is OpenStreetMap's: about 17 m on Obrapia, 29 m deep, the patio about 8 by 11 m.
`along` runs east along the Obrapia front from its west corner (bearing 83.6) and `out` south into the house.
"""

O = [[-82.3495833, 23.1385445], [-82.3495317, 23.1385566], [-82.3495866, 23.1387054], [-82.349596, 23.1387061],
     [-82.3496149, 23.1387613], [-82.3497825, 23.138744], [-82.3497701, 23.1386785], [-82.3497292, 23.138686],
     [-82.3497024, 23.1384913], [-82.3496055, 23.1385132], [-82.3495765, 23.1385169], [-82.3495833, 23.1385445]]


def clip(poly, keep):
    """Sutherland-Hodgman: the part of a polygon (list of (along, out)) where keep(point) >= 0, keep linear."""
    out = []
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        ka, kb = keep(a), keep(b)
        if ka >= 0:
            out.append(a)
        if (ka >= 0) != (kb >= 0):
            t = ka / (ka - kb)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def draw(h):
    s = h.site(83.6, O[5][1], O[5][0])
    part = h.part
    plot = [s.of(p) for p in O[:-1]]

    def band(o0, o1, a0=-99, a1=99):
        q = clip(plot, lambda p: p[1] - o0)
        q = clip(q, lambda p: o1 - p[1])
        q = clip(q, lambda p: p[0] - a0)
        q = clip(q, lambda p: a1 - p[0])
        return s.ring(q)

    p = []
    # The front range on Obrapia, two tall storeys under a tiled roof behind the cornice.
    p.append(part(band(0, 7.5), 0, 11.5))
    p.append(part(band(0, 7.5), 11.5, 13.3, 1.8, 'hipped'))
    # The full-width iron balcony of the upper floor, standing out over the street.
    p.append(part(s.box(0.8, 16.6, -0.9, 0), 6.0, 6.2))
    # West range beside the patio, to the back of the plot.
    p.append(part(band(7.5, 29, -99, 11.3), 0, 11.0))
    p.append(part(band(7.5, 29, -99, 11.3), 11.0, 12.4, 1.4, 'hipped'))
    # The range between the front and the patio.
    p.append(part(band(7.5, 13.5, 11.3), 0, 11.0))
    # The narrow east side of the patio (a gallery against the party wall) and the back range.
    p.append(part(band(13.5, 24.5, 19.4), 0, 10.5))
    p.append(part(band(24.5, 29, 11.3), 0, 10.5))
    # Its mark: the front with its cornice, the upper windows, the long balcony, and the tall openings below.
    mark = ['###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '#.##.#.##.#']
    # Seen from Obrapia, looking south at the front.
    return {'o': [O], 'p': p, 'v': 173.6, 'g': mark}
