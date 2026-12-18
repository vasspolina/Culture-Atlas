"""Museo de la Base Esperanza (Museo Mayor Gustavo Giró Tapper), Esperanza Base, Hope Bay (Argentine Army; a hut from the
base's first years, the base founded 1952).

Which building: OpenStreetMap maps the museum as its own building (way 614560194, tourism=museum, "Museo Mayor Gustavo
Giró Tapper", Wikidata Q19889164, whose coordinates -63.39747, -56.99757 fall inside it). It stands where the 1999 base
plan (heraldicaargentina.com.ar, via the Wayback Machine) puts "Museo": north of the school, between it and the dry-food
store. It is about 120 m north-west of the record's pin, which sits on the houses of Fortín Sargento Cabral, not on the
museum. The Spanish Wikipedia article (after the base's 2003 visitor plan) calls it a semicircular building, in two
sectors of 8 x 12 m and 6 x 4 m; Wikivoyage calls it round-roofed, like an aircraft hangar.

What it looks like: a Quonset hut. Seen in the KTH history-of-science blog's 2020 photographs by Daniel Mansilla (the
museum's arched end with the "Museo" board, the CHAQ team in front of it) and in the Ministry of Culture's photographs of
18 Dec 2022 on Wikimedia Commons (Augusto Starita): "Base Esperanza, Antártida Argentina 9.jpg" shows it from beside the
Taller de Instalaciones, its end with the display board facing south-east, the larger "ESPERANZA" hut (the hangar)
behind it to the west. A semicircular barrel, black above and orange below, on a low footing; the door and board on the
south-east end.

Numbers: the plan is OpenStreetMap's outline, 12.5 m by 6.9 m (published: 12 m long; the published 8 m width does not
match the mapped 6.9 m or the photographs, where the arch is about four people wide, and is left aside). The height is
estimated: a semicircle over the 6.9 m width, 3.45 m, on a footing of about 0.35 m, so 3.8 m at the crown, which is what
the photographs show beside people. The 6 x 4 m second sector is not visible in any photograph seen and is not drawn.
`along` runs down the hut's length from its north-west end to the south-east end (bearing 141), `out` square to it,
toward the south-west; the frame's origin is the middle of the mapped outline.
"""


def draw(h):
    s = h.site(141, -63.39746735, -56.9975673)
    part = h.part
    p = []
    # The footing under the hut, and the barrel itself: a half-cylinder over the full width, crown along the length.
    p.append(part(s.box(-6.27, 6.27, -3.47, 3.47), 0, 0.35))
    p.append(part(s.box(-6.27, 6.27, -3.47, 3.47), 0.35, 3.8, 3.45, 'round'))
    # The ground the museum covers: OpenStreetMap's outline (way 614560194).
    o = [[-56.9975928, -63.397404], [-56.9977007, -63.3974434], [-56.9975418, -63.3975307], [-56.9974339, -63.3974913]]
    # Its mark: the arched end, with the board and door in the middle.
    mark = ['...#####...',
            '.#########.',
            '.#########.',
            '###.....###',
            '###.....###',
            '###.....###',
            '###########']
    # Seen as the visitors see it: the camera looks north-west at the south-east end with the board.
    return {'o': [o + [o[0]]], 'p': p, 'v': 321, 'g': mark}
