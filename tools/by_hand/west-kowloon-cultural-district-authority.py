"""WKCDA Tower, 8 Austin Road West, West Kowloon Cultural District, Hong Kong: the head office of the West Kowloon
Cultural District Authority (Herzog & de Meuron with TPF Farrells and Arup, built with M+ beside it; opened May 2021).

The record stands for the authority, which runs the whole district; its own building is WKCDA Tower, where it takes
seven of the sixteen floors (the rest: Phillips' Asia headquarters, shops). The tower is a plain concrete slab, about
32 m east-west and 52 m north-south, wrapped in a deep grid of concrete fins, with a blank concrete crown whose top is
cut into two sloping strips that run north-south, so that the north face ends in a sawtooth: each strip rises toward
the west, the eastern one higher. Against its west side stands the lower concrete block of M+'s Conservation and
Storage Facility, set back from Austin Road West, with a large window high in its north face.

Where it stands: OpenStreetMap maps the tower as way 984424587 (name tag "WKCDA Tower", 16 levels), north of M+ and
about 360 m west of the record's pin, which is the centre of the whole district (Nominatim) and lies on a building
site (Zone 2). The facility is way 1001704135 ("Conservation and Storage Facility").

Sources: the authority's photograph of the tower from the north-north-east (on e-architect.com, "WKCDA Tower
Building", 2021), showing the north and east faces, the sawtooth crown and the facility's block; Bing and Esri aerial
tiles at zoom 19 (the roof as two strips, the facility joined to the tower's west face); OpenStreetMap outlines.
Published: 16 storeys (OpenStreetMap; a leasing listing says 15). Estimated: the plan from the mapped outline (51.4 by
28.3 m), widened 3 m to the east to the 30 to 33 m width of the roof in both aerial views; the fin grid's top at 66 m
(16 floors of about 4.1 m, counted on the photograph); the crown from the photograph, in floors: the east strip 77 m
at its east edge rising to 79.5 m, the west strip 72 m rising to 74.7 m, the east strip a little over half the width;
the overall height checked against M+ (94 m, published) by the lean of both in the Bing view (about 77 m at the roof's
south edge). The facility's top at 46 m from the photograph and its lean in the Bing view; its mapped outline is
carried east to meet the tower, as the aerial views show it.

`along` runs north (bearing 356.1) up the tower's west face from its south-west corner; `out` runs east.
"""


def draw(h):
    # The south-west corner of the tower as mapped.
    s = h.site(356.1, 22.3016325, 114.1593532)
    part = h.part
    L, W = 51.4, 31.3
    tower = s.box(0, L, 0, W)
    p = []
    # The slab with its fin grid, to the top of the grid.
    p.append(part(tower, 0, 66))
    # The crown: two strips along the slab, each a slope rising toward the west (falling toward bearing 86).
    p.append([[s.box(0, L, 14.6, W)], 66, 79.5, 2.5, 'skillion', 86.1, 0])
    p.append([[s.box(0, L, 0, 14.6)], 66, 74.7, 2.7, 'skillion', 86.1, 0])
    # M+'s Conservation and Storage Facility against the west face, its mapped corners carried east to the tower.
    csf = [s.of(c) for c in ([114.1588353, 22.3016001], [114.1588172, 22.3018471], [114.158848, 22.301868],
                             [114.1592567, 22.3018936])]
    a_s, a_n = csf[0][0], csf[3][0]
    facility = s.ring([(a_s, csf[0][1]), (csf[1][0], csf[1][1]), (csf[2][0], csf[2][1]), (a_n, 0), (a_s, 0)])
    p.append(part(facility, 0, 46))
    # Its mark: the north face, the fin grid under the sawtooth crown.
    mark = ['.....#.....',
            '...###.....',
            '.#####...##',
            '######.####',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '###########']
    # Looking south-south-west from Austin Road West at the north face and its crown, M+ behind.
    return {'o': [tower, facility], 'p': p, 'v': 200, 'g': mark}
