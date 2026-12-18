"""Elbphilharmonie, Hamburg (Kaispeicher A, Werner Kallmorgen, 1963 to 1966; glass superstructure Herzog & de Meuron,
2007 to 2016).

OpenStreetMap outlines the old warehouse well (way 24981342: a wedge, 22 m wide at the Kaispitze to the west and 83 m
at the east end) but stands the glass body as one tilted slab. The waves of the roof are taken from photographs on
Wikimedia Commons: the long south-west front seen from the Elbe ("2019-05-10 Elbphilharmonie Hamburg.jpg"), the north
side from the Sandtorhafen ("Hamburg 2025 1.jpg") and the roofline from the Kehrwiederfleet ("Elbphilharmonie2026.jpg").
Published (German Wikipedia): the highest point, 110 m, at the Kaispitze; the east end about 30 m lower; the plaza,
the open joint between brick and glass, at 37 m. Estimated: the plaza band to 41 m, the place and height of the
lesser crests and troughs (read from the Elbe photograph, scaled to the published 110 m and 80 m), and the roof taken
as level across the building's width; it is drawn in 4 m slices square to the long axis.
`along` runs east down the north side, from the Kaispitze (along = 0) to the east end (108); `out` runs south, to
the river front; the north side is at out = 0.
"""


def draw(h):
    s = h.site(85.6, 53.5415472, 9.9832434)
    part = h.part
    # The warehouse's ground, as OpenStreetMap maps it.
    wedge = [(0.0, 0.0), (107.7, 0.0), (108.0, 83.1), (-0.2, 21.1)]

    def strip(a0, a1, inset=0.0):
        """The wedge between along = a0 and a1, drawn in by `inset` metres on its three long sides."""
        # north side at out = inset; south-west side from (-0.2, 21.1) to (108, 83.1), drawn in square to itself.
        def south(a):
            return 21.1 + (a + 0.2) * (62.0 / 108.2) - inset * 1.157
        return s.ring([(a0, inset), (a1, inset), (a1, south(a1)), (a0, south(a0))])

    p = []
    # The brick warehouse, to the plaza at 37 m; above it the recessed glass band of the plaza.
    p.append(part(s.ring(wedge), 0, 37.0))
    p.append(part(strip(1.5, 106.5, 2.5), 37.0, 41.0))
    # The glass body in slices, its roof following the waves: a peak near the Kaispitze, a trough, a lesser crest,
    # a deeper trough, a third crest and the low east end.
    profile = [(0, 103.0), (22, 110.0), (46, 97.0), (54, 99.0), (71, 86.0), (86, 88.0), (108, 80.0)]

    def roof(a):
        for (a0, z0), (a1, z1) in zip(profile, profile[1:]):
            if a0 <= a <= a1:
                return z0 + (z1 - z0) * (a - a0) / (a1 - a0)
        return profile[-1][1]
    edges = [0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76, 80, 84, 88, 92, 96, 100, 104, 108]
    for a0, a1 in zip(edges, edges[1:]):
        p.append(part(strip(a0, a1), 41.0, round(roof((a0 + a1) / 2), 1)))
    # Its mark: the front seen from the Elbe, the wave of glass over the plaza's dark band and the brick block.
    mark = ['.#.........',
            '###........',
            '#####......',
            '######.##..',
            '###########',
            '###########',
            '...........',
            '###########',
            '###########',
            '###########']
    # Seen from the Elbe to the south-south-west, as in the photographs: the camera looks north-north-east.
    return {'o': [s.ring(wedge)], 'p': p, 'v': 25, 'g': mark}
