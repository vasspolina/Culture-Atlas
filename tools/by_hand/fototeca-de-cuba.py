"""Fototeca de Cuba: the national photographic archive, museum and gallery, Mercaderes 307 on the east side of the Plaza
Vieja, Old Havana, in an eighteenth-century colonial house of two storeys, open since 16 November 1986. Its front, pale
blue and white, has an arcade (portal) of three round arches on square piers along the plaza, and above it a balcony
running the width of the front with a round-arched opening in the middle between two tall square windows. A flat roof
(azotea) closes it at about the height of its neighbours' second floors.

Sources: the EcuRed article (the photograph of the front from the plaza, the galleries on the ground and upper floors);
Cuba Business Report (18th century, two storeys, 307 Mercaderes); a guide that places it next to the Edificio Gomez Vila
with the Camara Oscura, the yellow five-storey building on the Teniente Rey corner, which the photograph shows to its
left; OpenStreetMap, whose node "Fototeca de Cuba" is the pin and stands in way 393305467 (building, blue, 2 levels),
the plot between the Gomez Vila and the three-storey house to the south (way 339052035, which OpenStreetMap tags with
the number 307; the blue colour, the two storeys, the photograph and the neighbour place the Fototeca in 393305467);
and Esri aerial imagery, which shows a red-tiled flat roof over the plot with a dark open patio about halfway back and
the grey metal roof of the house to the south.
Published: the address, the date, two storeys. From the photograph: three arches below, the balcony and three openings
above. Estimated: every height (ground storey with the arcade 5.2 m, eaves 10.6 m, parapet 11.2 m; the back range
slightly lower, 9.5 m), the arcade's depth (3.5 m), and the patio's size and place
(about 6.5 by 7 m, 16 to 23 m back), taken from the aerial image, which leans and is not sharp.
The outline is OpenStreetMap's: a front of 16 m on the plaza, about 38 m deep, narrowing to 10 m at the back.
`along` runs north along the front from its south corner (bearing 352.8) and `out` east into the house, away from the plaza.
"""

RING = [[-82.3497449, 23.1361463], [-82.3494805, 23.1361831], [-82.3493602, 23.1361945], [-82.3493351, 23.1361071],
        [-82.3493828, 23.1360917], [-82.3497258, 23.1360036], [-82.3497449, 23.1361463]]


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
    s = h.site(352.8, RING[5][1], RING[5][0])
    part = h.part
    plot = [s.of(p) for p in RING[:-1]]

    def band(o0, o1, a0=-99, a1=99):
        q = clip(plot, lambda p: p[1] - o0)
        q = clip(q, lambda p: o1 - p[1])
        q = clip(q, lambda p: p[0] - a0)
        q = clip(q, lambda p: a1 - p[0])
        return s.ring(q)

    p = []
    # The arcade on the plaza: four square piers carrying three round arches, 5.2 m to the floor above.
    for a in (0.6, 5.7, 10.5, 15.3):
        p.append(part(s.box(a - 0.45, a + 0.45, 0.1, 1.0), 0, 5.2))
    # The upper storey over the arcade, with the balcony's level.
    p.append(part(band(0, 3.5), 5.2, 10.6))
    p.append(part(band(0, 3.5), 10.6, 11.2))
    # The front range behind the arcade, both storeys, under the flat roof and its parapet.
    p.append(part(band(3.5, 16), 0, 10.6))
    p.append(part(band(3.5, 16), 10.6, 11.2))
    # Round the patio (out 16 to 23): the ranges on its south and north sides; the patio itself stays open.
    p.append(part(band(16, 23, -99, 6.0), 0, 10.0))
    p.append(part(band(16, 23, 12.5, 99), 0, 10.0))
    # The back range, a little lower, to the end of the plot.
    p.append(part(band(23, 40), 0, 9.5))
    # Its mark: the front, a cornice, the balcony storey with its middle arch, the three arches of the portal.
    mark = ['###########',
            '###########',
            '#..##.##..#',
            '#..#...#..#',
            '#..#...#..#',
            '###########',
            '#..##.##..#',
            '#..#...#..#',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    # Seen from the Plaza Vieja, looking east at the front.
    return {'o': [RING], 'p': p, 'v': 83, 'g': mark}
