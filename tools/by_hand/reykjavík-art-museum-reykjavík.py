"""Reykjavík Art Museum (Listasafn Reykjavíkur): of its three sites (Hafnarhús, Kjarvalsstaðir, Ásmundarsafn) the
record's pin stands on Hafnarhús (Hafnarhúsið), Tryggvagata 17, and that is the building drawn. The pin is the
OpenStreetMap museum node, inside the building's south wing.

Hafnarhús was built for the Port of Reykjavík as offices and a warehouse on harbour landfill, in stages in 1933 to
1939 and 1957 to 1958, designed by Sigurður Guðmundsson with the harbour master Þórarinn Kristjánsson; Studio Granda
(Margrét Harðardóttir and Steve Christer) converted it for the museum in 1998 to 2000, cutting the entrance into the
south face under a concrete awning (museum's history page). The museum keeps the open inner courtyard with halls on
both sides.

Sources. OpenStreetMap relation 1363434 (Hafnarhúsið, Tryggvagata 17, 4 levels): an outer ring about 70 m by 44.5 m
whose long sides run at bearing 120, with an inner courtyard 56 m by 10 m, and two half-round bulges on the north
(harbour) face; kept as it is. Photographs on Wikimedia Commons (category Hafnarhús): the south face on Tryggvagata
with the diagonal awning; the north face on Geirsgata with the lettering, a rounded stair tower near its west end
that starts above the ground-floor door and rises about a storey above the roof, and a slightly higher block west of
the tower; the west end from Tryggvagata. Published: four storeys (OSM), the plan (OSM). Estimated: 15.5 m to the
parapet (a tall warehouse ground floor and three upper floors, read from the windows and doors in the photographs),
16 m at the west and east end blocks, the stair towers 18.5 m. The eastern bulge is drawn as a second stair tower
like the western one, which the photographs show; its height is assumed the same.

`along` runs east-south-east along the Tryggvagata (south) face from the south-west corner (lat 64.1491484,
lon -21.9411725); `out` runs south-south-west, so the building lies at negative `out` (0 is Tryggvagata, -44.4 is
the harbour face).
"""


def draw(h):
    s = h.site(120, 64.1491484, -21.9411725)
    part = h.part
    N = -44.4   # the harbour (north) face
    H = 15.5
    p = [
        # south wing on Tryggvagata, courtyard behind it at out -17.1 .. -27.2
        part(s.box(7.8, 64.2, -17.1, 0.2), 0, H),
        # north wing on the harbour
        part(s.box(7.8, 64.2, N, -27.2), 0, H),
        # west range, a little higher, and east range
        part(s.box(0, 7.8, N, 0), 0, 16),
        part(s.box(64.2, 69.8, N, 0.4), 0, 16),
        # the two rounded stair towers on the harbour face, starting above the ground-floor doors
        part(s.circle(10.8, N, 2.5, 24), 3.8, 18.5),
        part(s.circle(62.2, N, 2.5, 24), 3.8, 18.5),
        # roof cap over each tower
        part(s.circle(10.8, N, 2.8, 24), 18.5, 18.8),
        part(s.circle(62.2, N, 2.8, 24), 18.5, 18.8),
    ]
    o = [[-21.9407139, 64.1494934], [-21.9411725, 64.1491484], [-21.9409298, 64.1490866], [-21.9399995, 64.1488495],
         [-21.9399334, 64.1488326], [-21.9395119, 64.1491492], [-21.939472, 64.1491811], [-21.9395694, 64.149206],
         [-21.939598, 64.1492378], [-21.9396592, 64.1492273], [-21.9404869, 64.1494377], [-21.9405155, 64.1494694],
         [-21.9405767, 64.149459], [-21.9407139, 64.1494934]]
    mark = [
        '...........',
        '.........#.',
        '........###',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.#.#',
        '###########',
        '#.#.#.#.###',
    ]
    return {'o': [o], 'p': p, 'v': 210, 'g': mark}
