"""Museo Napoleónico, Calle San Miguel 1159 at the corner of Ronda, Vedado, Havana, below the University hill.

La Dolce Dimora, the house of Orestes Ferrara, built 1926 to 1929 by Evelio Govantes and Félix Cabarrocas in the manner
of a Florentine Renaissance palazzo; a museum since December 1961, restored by the Office of the City Historian and
reopened in 2011. Sources: Spanish and English Wikipedia (architects, dates, style), the Wikimedia Commons photographs
"Museo Napoleonico DSC00003 Habana.jpg" (the west front from across Ronda: two square stone towers, each with an open
columned loggia at the top under a low hipped tile roof with deep eaves, joined by a lower recessed centre with a tiled
porch roof, a pergola terrace above it, and a high ground floor with tall arched windows over the street wall) and
"Museo Napoleónico (La Habana) 20250829_002.jpg" (inside a tower loggia: columns on three sides), and an aerial image
(Esri World Imagery): two hipped tower roofs side by side along the west, a long hipped roof over an east block.

No heights or dimensions are published. All heights are estimates scaled from the west-front photograph (shuttered
windows about 1.2 m wide, a loggia storey of about 4.5 m): ground floor 7.3 m, the tower window storey to 12.6 m, the
loggia to 17.1 m, the tower roofs to 19 m; the recessed centre 7.3 m with its porch roof to 9.3 m and the terrace block
behind to 12.5 m; the east block 15 m to the eaves and 17.5 m to the ridge. The outline is OpenStreetMap's (way
23905399, named for the museum, 22 by 30 m), which the roofs in the aerial image fit once its eastward shift is allowed
for; the split into towers, centre and east block is estimated from that image. The pin sits on the building.

`along` runs north (bearing 358), from the south-west corner (along 0) to the San Miguel front (along 30); `out` runs
east, from the Ronda (west) front (out 0) to the east side (out 22-23).
"""


def draw(h):
    s = h.site(358, 23.1359118, -82.3809275)
    part = h.part
    ring = s.ring([(0, 0), (29.94, 0.1), (29.85, 23.12), (0, 22.23)])
    p = []
    W = 11.5  # depth of the tower band on the west front
    # The east block behind the towers: hipped tile roof, ridge running north-south.
    p.append(part(s.box(1.0, 29.0, W, 22.4), 0, 17.5, 2.5, 'hipped'))
    # The recessed centre between the towers: ground floor, tiled porch roof, terrace block with its pergola.
    p.append(part(s.box(12.0, 18.0, 0, W), 0, 7.3))
    p.append(part(s.box(12.0, 18.0, 0.2, 3.0), 7.3, 9.3, 1.2, 'skillion'))
    p.append(part(s.box(12.0, 18.0, 3.0, W), 7.3, 12.5))
    p.append(part(s.box(12.0, 18.0, 0.4, 3.0), 12.5, 13.0))
    # The two towers, south and north: solid lower storeys, an open loggia of corner piers round a recessed core,
    # a cornice, and a low hipped roof with deep eaves.
    for a0, a1 in ((0.0, 12.0), (18.0, 30.0)):
        p.append(part(s.box(a0, a1, 0, W), 0, 12.6))
        p.append(part(s.box(a0 + 2.0, a1 - 2.0, 2.0, W - 2.0), 12.6, 16.3))
        for pa, po in ((a0, 0), (a1 - 1.2, 0), (a0, W - 1.2), (a1 - 1.2, W - 1.2)):
            p.append(part(s.box(pa, pa + 1.2, po, po + 1.2), 12.6, 16.3))
        p.append(part(s.box(a0, a1, 0, W), 16.3, 17.1))
        p.append(part(s.box(a0 - 1.2, a1 + 1.2, -1.2, W + 1.2), 17.1, 19.0, 1.9, 'hipped'))
    # Its mark: the two towers under their broad roofs, open loggias at the top, the lower centre between them.
    mark = ['####...####',
            '#.#.....#.#',
            '###.....###',
            '#.#.###.#.#',
            '###.....###',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # The west front on Ronda faces the University: the camera looks east at it.
    return {'o': [ring], 'p': p, 'v': 95, 'g': mark}
