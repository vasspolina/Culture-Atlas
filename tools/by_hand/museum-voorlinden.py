"""Museum Voorlinden, Buurtweg 90a, Wassenaar (Dirk Jan Postel, Kraaijvanger Architects; opened 10 September 2016).

The record stands for the museum building on the Voorlinden estate: a long single-storey box of sand-coloured stone
walls and glass under one flat light roof that runs past the walls on every side, on slender white columns set in
pairs. The old country house (1912, now the restaurant) stands about 100 m to the south-west and is not drawn.

Sources: OpenStreetMap way 265721334 (BAG pand 0629100000021915, 2016), a 121.9 by 54.6 m rectangle, which matches the
white roof on the Esri World Imagery aerial to about 0.5 m; BAG draws the roof seen from above, so the outline is the
canopy, not the walls. The aerial also shows an open rectangle cut in the canopy near the south-east edge, with a
small square box and a dark square opening inside it: James Turrell's Skyspace (2016), whose room has a square
opening in the roof (the museum's page). Photographs seen: Wikimedia Commons "Museum Voorlinden 2020 1" (the glazed
entrance between two stone walls), "Museum Voorlinden 2020 2", "Voorlinden2016-3" and "Angular 2018 Museum Voorlinden"
(corners from the lawn: the canopy's thin edge, the column pairs a metre or so in from it, stone walls set well back
behind a paved terrace), "Voorlinden2016-1" and "Museum Voorlinden (46435522171)" (full-height glass from inside).
Published: the one storey above ground is seven metres high (nl.wikipedia), galleries 5.3 m high, the real roof about
2 m below the light-roof screen (RIBA). Estimated: the screen 0.7 m deep (6.3 to 7.0 m), the walls to 5.6 m, the
walls set back 6 m from the canopy's edge, the column spacing, the Turrell room's size and its box 1 m above the roof.

Frame: h.site(40.5) at the canopy's west corner: `along` runs north-east up the long side (0 to 121.9), `out` runs
south-east across it (0 to 54.6), in metres.
"""

LAT, LON = 52.1189722, 4.3467221
L, W = 121.9, 54.6          # the canopy, from the mapped outline
SCREEN = (6.3, 7.0)         # the light roof
WALL_TOP = 5.6
SET = 6.0                   # the walls' setback from the canopy's edge
CUT = (92.5, 105.5, 45.0, 52.4)   # the opening over the Skyspace, measured on the aerial


def draw(h):
    s = h.site(40.5, LAT, LON)
    part = h.part
    p = []
    # The stone and glass box under the roof, and the Turrell room that reaches out under the opening.
    p.append(part(s.box(SET, L - SET, SET, W - SET), 0, WALL_TOP))
    p.append(part(s.box(91.0, 99.5, W - SET - 2, 53.0), 0, WALL_TOP))
    # The Skyspace's box with its square opening, standing in the cut.
    p.append(part(s.box(92.0, 98.0, 46.0, 52.0), WALL_TOP, 6.6))
    # The light roof: one thin slab with the rectangle cut out.
    a0, a1, o0, o1 = CUT
    lo, hi = SCREEN
    p.append(part(s.box(0, L, 0, o0), lo, hi))
    p.append(part(s.box(0, a0, o0, W), lo, hi))
    p.append(part(s.box(a1, L, o0, W), lo, hi))
    p.append(part(s.box(a0, a1, o1, W), lo, hi))
    # The column pairs, about a metre in from the edge.
    def pair(a, o, along_edge):
        if along_edge:
            return part(s.box(a - 0.45, a + 0.45, o - 0.12, o + 0.12), 0, lo)
        return part(s.box(a - 0.12, a + 0.12, o - 0.45, o + 0.45), 0, lo)
    for i in range(10):
        a = 6.0 + i * (L - 12.0) / 9
        p.append(pair(a, 1.2, True))
        p.append(pair(a, W - 1.2, True))
    for o in (6.0, 20.2, 34.4, 48.6):
        p.append(pair(1.2, o, False))
        p.append(pair(L - 1.2, o, False))
    # Its mark: the thin flat roof on paired columns over the low stone walls.
    mark = ['###########',
            '.#.......#.',
            '.#.##.##.#.',
            '.#.##.##.#.',
            '.#.##.##.#.']
    # Seen from the lawn to the south-east, looking north-west at the long side, as in the photographs.
    return {'o': [s.box(0, L, 0, W)], 'p': p, 'v': 330, 'g': mark}
