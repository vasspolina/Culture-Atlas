"""Museo de Arte de Ponce, 2325 Avenida Las Americas, Ponce (Edward Durell Stone, 1965; annex 2010).

Sources: the building's Wikipedia article and ArchDaily's "AD Classics" page (two storeys; a lobby with a double
staircase and seven rectilinear galleries below; seven hexagonal galleries above, ringed by a terrace under a deep
overhanging roof on slender columns; a skylight at the middle of each upper gallery; 40,000 sq ft; the 2010 annex
37,745 sq ft, for offices, library, archives and conservation), the Commons photograph "Museo de Arte de Ponce Edificio
Edward Durell Stone.jpg" (the south-west corner from the avenue: a white plinth wall, the terrace balustrade, the
coffered roof slab), and Esri satellite imagery (one long flat roof with a row of seven round skylight domes, the
annex block behind it to the north). OpenStreetMap's outlines fit the imagery: the Stone building 98 m by 24 m, the
annex joined to its back by a short link, and a narrow east wing of the annex. All heights are estimates from the
photograph (ground floor about 5 m, roof slab top about 13 m); the annex's height is a guess from its floor area
(about two and a half storeys over its footprint) and is the least certain figure.

`along` runs east along the avenue front from the pin (bearing 88.7); `out` runs square to it, south, towards the
avenue: the Stone building lies from out = -2 (its back) to 21.7 (its front), the annex behind it at negative out.
"""


def draw(h):
    s = h.site(88.7)
    part = h.part
    a0, a1, o0, o1 = -44.6, 53.3, -2.0, 21.7     # the roof slab, as OpenStreetMap outlines the building
    p = []
    # The ground floor: the white plinth, nearly the full length, a little inside the roof's edge.
    p.append(part(s.box(a0 + 0.5, a1 - 1.5, o0 + 1.0, o1 - 1.0), 0, 5.0))
    # The terrace floor: a slab with its balustrade, running round the upper galleries.
    p.append(part(s.box(a0 + 6.0, a1 - 1.0, o0 + 0.5, o1 - 0.5), 5.0, 6.2))
    # The upper galleries: seven hexagons in a row, walled block set back from the terrace edge.
    p.append(part(s.box(a0 + 9.0, a1 - 4.0, o0 + 3.5, o1 - 3.5), 6.2, 11.0))
    # Slender columns at the terrace's edge, front and back, carrying the roof.
    step = (a1 - 2.5 - (a0 + 7.0)) / 8
    for i in range(9):
        a = a0 + 7.0 + i * step
        for o in (o0 + 1.2, o1 - 1.2):
            p.append(part(s.box(a - 0.35, a + 0.35, o - 0.35, o + 0.35), 6.2, 11.0))
    # The roof: a deep slab over the whole, its coffered underside seen from the terrace.
    p.append(part(s.box(a0, a1, o0, o1), 11.0, 13.0))
    # Seven round skylight domes on the roof, one over each hexagonal gallery.
    mid = (o0 + o1) / 2
    first, last = a0 + 12.5, a1 - 11.0
    for i in range(7):
        a = first + i * (last - first) / 6
        p.append(part(s.circle(a, mid, 3.8, 24), 13.0, 14.6, 1.6, 'dome'))
    # The entrance platform on the avenue side, below the lobby.
    p.append(part(s.box(-30.0, 8.0, o1, o1 + 6.0), 0, 0.9))
    # The 2010 annex behind, joined by a short link at along 0.9 to 8.1, and its narrow east wing.
    annex = [(-15.5, -33.3), (-15.6, -5.6), (30.2, -5.6), (30.2, -18.5), (25.5, -18.5), (25.5, -33.3)]
    p.append(part(s.ring(annex), 0, 12.0))
    p.append(part(s.box(0.9, 8.1, -5.6, o0), 0, 5.0))
    east = [(43.7, -34.8), (31.0, -34.9), (30.9, -23.4), (33.2, -23.4), (33.2, -15.6), (41.6, -15.6), (41.6, -8.2),
            (47.5, -8.1), (47.6, -25.2), (44.9, -25.2), (44.9, -27.3), (46.9, -27.3), (46.9, -33.4), (43.7, -33.5)]
    p.append(part(s.ring(east), 0, 8.0))
    # Rooftop plant on the annex.
    p.append(part(s.box(-6.0, 12.0, -28.0, -12.0), 12.0, 14.0))
    outline = [s.box(a0, a1, o0, o1),
               s.ring([(-15.5, -33.3), (-15.6, -5.6), (0.9, -5.6), (0.9, -2.0), (8.1, -2.0), (8.1, -5.6), (30.2, -5.6),
                       (30.2, -18.5), (25.5, -18.5), (25.5, -33.3)]),
               s.ring(east)]
    # Its mark: the front, the skylight domes on the heavy roof, columns over the plinth.
    mark = ['...........',
            '.#.#.#.#.#.',
            '###########',
            '###########',
            '.#..#..#..#',
            '.#..#..#..#',
            '###########',
            '###########',
            '###########']
    # Seen from the avenue: the camera looks north at the long south front.
    return {'o': outline, 'p': p, 'v': 359, 'g': mark}
