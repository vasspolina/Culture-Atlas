"""MICAS, Malta International Contemporary Art Space, Ospizio, Floriana (Ipostudio Architetti, Florence; structure AEI
Progetti; built 2020-2024, opened 25 October 2024).

The new building is one gesture: a flat roof of welded steel beams on a 3 m grid, 55 by 45 m with no column inside
(published, AEI Progetti), carried over the San Salvatore and La Vittoria bastions and the Barbara arch. On the
southeast it folds down and becomes the facade, a deep grid of square frames; on the other three sides the roof
overhangs a glass case. The galleries step down inside on four levels between the old walls, to the ditch; only the
part above the terrace the building opens on is drawn. Sources: AEI Progetti's project page and its photographs (the
southeast grid facade at its corner, the glass case under the overhang from the terrace, the aerial view from Msida
Creek), MaltaToday and Paint & Painting articles, Esri imagery of the roof's grid, and OpenStreetMap's outline (way
1448581797, named "Malta International Contemporary Art Space"), which matches the roof's 54 by 46 m and is kept.
Estimated: the roof's underside at 10 m above the terrace (three 3 m frames of the facade and a plinth, read from the
photographs), the 1.2 m roof depth (the published beam height), the glass case set 2 m in under the overhang.
`along` runs southwest along the grid facade from the roof's east corner; `out` runs northwest, into the building.
"""


def draw(h):
    s = h.site(240.3, 35.894159, 14.501122)     # the roof's east corner, OpenStreetMap's outline
    part = h.part
    L, D = 54.2, 46.3          # along the facade, and deep
    under, top = 10.0, 11.2    # the roof's underside and top
    p = []
    # The roof: one flat steel slab over everything.
    p.append(part(s.box(0, L, 0, D), under, top))
    # The glass case under it, set in from the overhang on the three glazed sides.
    p.append(part(s.box(2.0, L - 2.0, 1.0, D - 2.0), 0, under))
    # The southeast facade: the roof's grid turned down, piers every 3 m and three rails, standing proud of the glass.
    n = 18
    for i in range(n + 1):
        a = i * L / n
        p.append(part(s.box(max(0, a - 0.35), min(L, a + 0.35), 0, 1.2), 0, under))
    for z in (0.0, 3.4, 6.7):
        p.append(part(s.box(0, L, 0, 1.2), z, z + 0.5))
    # The ground it covers: OpenStreetMap's outline as mapped.
    o = [[14.500867, 35.894521], [14.500344, 35.894279], [14.500581, 35.893943], [14.500599, 35.893917],
         [14.501122, 35.894159], [14.501113, 35.894172]]
    # Its mark: the slab over the grid of frames.
    mark = ['###########',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#']
    # The grid facade faces southeast, to the terrace and Triq Joseph Mangion: the camera looks northwest at it.
    return {'o': [o + [o[0]]], 'p': p, 'v': 330, 'g': mark}
