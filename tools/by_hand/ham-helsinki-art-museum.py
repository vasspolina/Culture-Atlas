"""HAM Helsinki Art Museum, in the Tennispalatsi (Tennis Palace), Eteläinen Rautatiekatu 8, Kamppi, Helsinki.

The whole Tennispalatsi is drawn, the museum's floors and the Finnkino cinema's alike: one building, so one drawing.
Functionalist, designed by Helge Lundström; the block was completed in 1937 and the arched halls over its four tennis
courts a year later. Rebuilt as a cultural centre to plans by Nurmela-Raimoranta-Tasa, open as such since 1999.

The block is a three-storey rectangle about 100 by 58 m, flat-roofed at about 12 m, with a low roof sloping up from
its edges to two barrel vaults set end to end down the long axis, each about 45 m long and 38 m wide. Both ends of
the building show a vault's end as a tall glazed arch over the three storeys. Between the two vaults a cross spine
carries four tall white shafts in a row, lettered MUSEUM and MUSEOT. A cantilevered canopy shelters the museum's
entrance under the north-west arch, on Eteläinen Rautatiekatu. The block is bounded by Fredrikinkatu (south-west),
Jaakonkatu (north-east) and Salomonkatu (south-east, with Tennispalatsinaukio beyond).
Sources: OpenStreetMap (building relation 13251845: outline way 123978648, named Tennispalatsi, wikidata Q4117100,
with 17 parts). Its plan, its two vaults and spine, the four shafts and the canopy all agree with Wikimedia Commons
photographs: "Tennispalatsi northwestern side.jpg" (the canopy end), "Tennispalatsi Helsinki.jpg" (from above, the
north-west arch, both vaults and the shafts), "Tennispalatsi.jpg", "Tennispalatsi Helsinki2.jpg", "Tennispalatsi with
tram.jpg" and "Tennispalatsi in May.jpg" (the south-east arch from Tennispalatsinaukio). Finnish Wikipedia gives the
architect and dates. No heights are published; OpenStreetMap's (walls 12 m, edge roof to 14.5 m, vault crown 21.5 m,
spine 16 m, shafts 34 m) were checked against the photographs, scaling from the 3-storey wall, and kept. The vaults are
OpenStreetMap's round roofs, squared off to plain rectangles. The canopy's height (4 to 4.8 m) is estimated from
the photographs; OpenStreetMap maps it as a 3.5 m block ending 9 m short of the north-east face, where the two
photographs of that end show it running past the north-east corner by about 3 m, so it is drawn out to 60.5 m.
`along` runs north-west (bearing 325.5) from the south corner, along the Fredrikinkatu face to the canopy end;
`out` runs north-east across the building. The south-east arch is at along = 0, the north-west arch at along = 99.8,
the south-west face at out = 0.
"""

# OpenStreetMap's outline (way 123978648), [lon, lat], canopy included.
OUTLINE = [[24.929527, 60.169817], [24.929655, 60.16986], [24.929535, 60.169946], [24.929624, 60.169977],
           [24.930144, 60.170154], [24.930262, 60.170068], [24.930391, 60.170112], [24.931412, 60.169373],
           [24.930548, 60.169078], [24.929527, 60.169817]]

L, W = 99.8, 58.0          # the block, along and out
VO0, VO1 = 9.3, 48.1       # the vaults' sides at the ends (they narrow to 10.3 .. 47.1 at the spine)
SP0, SP1 = 45.3, 54.6      # the cross spine between the two vaults


def draw(h):
    s = h.site(325.5, 60.169078, 24.930548)

    def p(pts, base, top, roof=0, shape='', direction=None):
        return [[s.ring(pts)], base, top, roof, shape, direction, 0]

    parts = [
        # the three-storey block, flat at 12 m; at the south-east end its two corners stand open at the ground floor
        p([(0, 45.0), (0, 12.7), (3.6, 12.8), (3.6, 0), (L, 0), (L, W), (3.5, W), (3.6, 45.1)], 0, 12),
        p([(0, 0), (3.6, 0), (3.6, 12.8), (0, 12.7)], 3.5, 12),
        p([(0, 45.0), (3.6, 45.1), (3.5, W), (0, W)], 3.5, 12),
        # the low roof rising from the block's edges to the vaults, 12 to 14.5 m, sloping down outwards
        p([(SP0, 10.3), (9.3, 10.3), (0, 0), (L, 0), (89.1, 10.3), (SP1, 10.3)], 12, 14.5, 2.5, 'skillion', 235.5),
        p([(SP1, 47.1), (89.1, 47.1), (L, W), (0, W), (9.3, 47.1), (SP0, 47.1)], 12, 14.5, 2.5, 'skillion', 55.5),
        p([(9.3, 10.3), (0, VO0), (0, 0)], 12, 14.5, 2.5, 'skillion', 145.5),
        p([(0, W), (0, VO1), (9.3, 47.1)], 12, 14.5, 2.5, 'skillion', 145.5),
        p([(89.1, 47.1), (L, VO1), (L, W)], 12, 14.5, 2.5, 'skillion', 325.5),
        p([(L, 0), (L, VO0), (89.1, 10.3)], 12, 14.5, 2.5, 'skillion', 325.5),
        # the cross spine between them, its ridge across the building
        p([(SP0, 47.1), (SP0, 10.3), (SP1, 10.3), (SP1, 47.1)], 0, 16, 1.5, 'gabled'),
        # the canopy over the museum entrance on the north-west end
        p([(L, 8.6), (111.4, 8.5), (111.4, 60.5), (L, 60.5)], 4.0, 4.8),
    ]
    # the two barrel vaults over the old tennis halls, 12 m to a crown of 21.5 m, their glazed arches at both ends of
    # the building; each is longer (45 m) than wide (39 m), so the page runs the vault down the building's length
    for a0, a1 in ((0, SP0), (SP1, L)):
        parts.append(p([(a0, VO0), (a1, VO0), (a1, VO1), (a0, VO1)], 12, 21.5, 9.5, 'round'))
    # the four white shafts on the spine, 34 m
    for o in (8.1, 21.4, 34.4, 47.6):
        parts.append(p([(49.3, o), (51.6, o), (51.6, o + 2.1), (49.3, o + 2.1)], 0, 34))

    return {
        'o': [OUTLINE],
        'p': parts,
        'v': 165,
        'g': ['...#####...',
              '..#.#.#.#..',
              '.#.#.#.#.#.',
              '#.#.#.#.#.#',
              '###########',
              '#.#.#.#.#.#',
              '#.#.#.#.#.#',
              '###########',
              '#.........#',
              '###########'],
    }
