"""Artspace, The Gunnery, 43-51 Cowper Wharf Roadway, Woolloomooloo, Sydney: a three-storey brick warehouse of about
1900 to 1910 (sources differ: a bulk store for the Sydney Morning Herald c. 1900, a bond store of 1906, or a naval
gunnery school of 1910), used by the Navy as a gunnery training centre from the Second World War, squatted by artists
in the 1980s, renovated as an arts centre and opened to Artspace in 1992 (State Heritage Register, 1999), and made
over by DunnHillam Architecture + Urban Design with GML Heritage in 2020 to 2023 inside the old walls.

The record is the building OpenStreetMap maps as way 271040459 ("The Gunnery", 43-51 Cowper Wharf Roadway, 3 levels,
brick); the pin stands on it. Its outline is used as mapped: about 41 m along Cowper Wharf Roadway (to the north) and
23 to 25 m deep to the lane on Bland Street (to the south). The 57 Cowper Wharf Roadway apartments abut its east end.

Sources: Wikipedia "The Gunnery, Woolloomooloo"; the Architecture AU and GML pages on the 2023 work (three storeys,
ironbark timber frame, flat insulated roof with solar panels). Photographs seen: Wikimedia Commons "The Gunnery, 43-51
Cowper Wharf Road, Woolloomooloo" (the long north front from the east: three storeys of arched windows under a
cornice and parapet, a raised corner pier at the north-east corner), and GML's photograph of the reopened building
(the west end, five bays under ARTSPACE lettering: corner piers and two inner piers rising above the parapet, the two
end bays raised with twin arches, a lower parapet in the middle, the entrance arch at the south end, the Tilbury Hotel
beyond the lane). Plan of the roof from Esri World Imagery at zoom 19: two flat white roofs side by side, divided
about half way along by a wall, skylights and panels on both.

No heights are published. Estimated from the west-end photograph, scaled by its mapped width of 22.6 m: the cornice
at 12.7 m, the middle parapet at 14.0 m, the raised end bays at 14.7 m, the piers at 15.2 m. The piers are taken as
1.8 m square; the north-east and south-east corner piers are assumed like the west ones.

Frame: h.site(100) at the pin. `along` runs east-south-east along the Cowper Wharf Roadway front, from the west end
(along about -20.5) to the east end (about +20.6); `out` runs south-south-west, from the road front (out about -9 to
-10) to the Bland Street lane (out about +14 to +15).
"""

BEARING = 100

# The mapped outline (way 271040459), [lon, lat], from the north-west corner anticlockwise round by the south.
OUTLINE = [[151.2204895, -33.869401], [151.2204535, -33.8695646], [151.2204455, -33.8696008], [151.2205003, -33.8696097],
           [151.2208766, -33.8696706], [151.2208987, -33.8695782], [151.2209282, -33.8694512], [151.2207016, -33.8694285],
           [151.2204895, -33.869401]]


def draw(h):
    s = h.site(BEARING)
    part = h.part
    pts = [s.of(q) for q in OUTLINE[:-1]]
    nw, sw, se, ne, bend = pts[0], pts[2], pts[4], pts[6], pts[7]
    # Where the dividing wall meets the south side: the point of the south wall (sw corner node 3 to se node 4) at the
    # same `along` as the bend in the north front.
    a3, o3 = pts[3]
    a4, o4 = pts[4]
    t = (bend[0] - a3) / (a4 - a3)
    cut = (bend[0], o3 + t * (o4 - o3))
    p = []
    # The two halves of the warehouse, three storeys to the top of the parapet, flat roofs behind it.
    p.append(part(s.ring(pts[0:4] + [cut, bend]), 0, 14.0))
    p.append(part(s.ring([cut] + pts[4:7] + [bend]), 0, 14.0))
    # The west end: corner piers and two inner piers to 15.2 m, the two end bays raised to 14.7 m (twin arches).
    da, do = sw[0] - nw[0], sw[1] - nw[1]
    def strip(f0, f1, top, depth=1.8):
        a0, b0 = nw[0] + da * f0, nw[1] + do * f0
        a1, b1 = nw[0] + da * f1, nw[1] + do * f1
        return part(s.ring([(a0, b0), (a1, b1), (a1 + depth, b1), (a0 + depth, b0)]), 13.0, top)
    for f0, f1 in ((0.0, 0.08), (0.19, 0.27), (0.73, 0.81), (0.92, 1.0)):
        p.append(strip(f0, f1, 15.2))
    for f0, f1 in ((0.08, 0.19), (0.81, 0.92)):
        p.append(strip(f0, f1, 14.7, 0.7))
    # The east end's corner piers (the north-east one is seen rising above the parapet from the road).
    for a, o, sa, so in ((ne[0], ne[1], -1, 1), (se[0], se[1], -1, -1)):
        p.append(part(s.box(min(a, a + 1.8 * sa), max(a, a + 1.8 * sa), min(o, o + 1.8 * so), max(o, o + 1.8 * so)),
                      13.0, 15.2))
    # Its mark: the west end, piers above the parapet, twin arches in the raised end bays, a cornice, three storeys of
    # windows.
    mark = ['#.#.....#.#',
            '###########',
            '#.#######.#',
            '###########',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########',
            '#.##.#.##.#',
            '#.##.#.##.#',
            '###########']
    # Seen from Cowper Wharf Roadway to the north-west, looking south-east at the west end and the long road front.
    return {'o': [OUTLINE], 'p': p, 'v': 130, 'g': mark}
