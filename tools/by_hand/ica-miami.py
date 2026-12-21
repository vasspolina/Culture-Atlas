"""Institute of Contemporary Art, Miami, 61 NE 41st Street, Design District (Aranguren + Gallegos Arquitectos, 2014-2017).

From the photographs in Dezeen's article of 5 Dec 2017 (the faceted south front on 41st Street over its recessed,
glazed ground floor and the letters ICA MIAMI; the same front from the southwest, where the facets turn the corner; the
glazed north front seen from the sculpture garden) and from OpenStreetMap, whose unnamed footprint (way 999216381)
between the 45 NE 41st Street building and the street's east end is 38 m by 30 m, 1,157 m2: a third of the published
37,500 sq ft (three floors), so it is taken as the museum's outline as mapped. Published: three double-height gallery
floors, 37,500 sq ft, a 15,000 sq ft sculpture garden behind (north). Estimated from the photographs: the overall height
(about 21 m, the north front a little over half as tall as it is wide), the metal front starting about 5 m up, the
ground floor set back about 4 m under it, the north glazing set about 1.2 m inside its white frame.
`along` runs east along 41st Street; `out` runs south, toward the street; the street front is at out = +15.
"""


def draw(h):
    # The frame at the middle of the footprint, square to the street front.
    s = h.site(87.5, 25.814355, -80.194301)
    part = h.part
    W, E, N, S = -18.6, 19.3, -15.3, 15.2
    top, lift = 21.0, 5.2
    p = []
    # The ground floor: glazed, set back under the overhang; the two end walls come down to the pavement.
    p.append(part(s.box(W + 1.0, E - 1.0, N, S - 4.0), 0, lift))
    p.append(part(s.box(W, W + 1.0, N, S), 0, lift))
    p.append(part(s.box(E - 1.0, E, N, S), 0, lift))
    # The metal box: the faceted front and sides, floating over the street, closed on the south.
    p.append(part(s.box(W, E, N + 1.2, S), lift, top))
    # The north front: a white frame round glazing set back in it, three bands of glass, the floors' slabs between.
    p.append(part(s.box(W, W + 3.5, N, N + 1.2), lift, top))
    p.append(part(s.box(E - 3.5, E, N, N + 1.2), lift, top))
    p.append(part(s.box(W + 3.5, E - 3.5, N, N + 1.2), top - 2.6, top))
    for z in (10.2, 15.0):
        p.append(part(s.box(W + 3.5, E - 3.5, N + 0.4, N + 1.2), z, z + 1.0))
    # The north ground floor opens to the garden under the frame.
    p.append(part(s.box(W, E, N, N + 1.2), lift - 0.6, lift))
    # The ground the building covers, as OpenStreetMap outlines it.
    o = [[-80.1944935, 25.814488], [-80.1941107, 25.8144986], [-80.1941086, 25.814229], [-80.1944787, 25.8142075]]
    # Its mark: the faceted front, triangles cut in it, held over the recessed ground floor between its end walls.
    mark = ['###########',
            '#.#####.###',
            '##.###.####',
            '####.####.#',
            '#.######.##',
            '###.#.#####',
            '##########.',
            '###########',
            '#.........#',
            '#.........#']
    # Seen from 41st Street: the camera looks north at the faceted front.
    return {'o': [o + [o[0]]], 'p': p, 'v': 358, 'g': mark}
