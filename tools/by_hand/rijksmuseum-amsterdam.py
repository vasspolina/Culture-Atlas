"""Rijksmuseum, Amsterdam (Pierre Cuypers, 1876 to 1885; courts reopened by Cruz y Ortiz, 2013).

OpenStreetMap maps the building well: 30 parts, the two squares around their courts, the wings, the towers. Its outline
and most of its parts are kept (tools/by_hand/mapped/rijksmuseum-amsterdam.json). Corrected here, from photographs
(Wikimedia Commons: the front from the Stadhouderskade, 2024; the Museumplein side, 2016 and 2019; the aerial
photograph of 1921; Cuypers's own perspective drawing):
  - the two courts were mapped as 27 m gabled blocks, as high as the wings round them, so the building read as one
    solid mass; they now stand lower, under their shallow glass roofs, and the wings read as wings;
  - the two front towers end in a steep cut-off roof with a spirelet on it, not in a point;
  - the corner pavilions and the two towers on the Museumplein side also carry cut-off roofs, and stood too tall.
No height of the building is published where I could find it. All heights are estimates, measured in the photographs
against the mapped widths (the front towers 10.6 m wide and 31 m apart, centre to centre): front wings to the eaves
about 20 m and the ridge 27, front towers to the cornice 32, roof 48, tip of the spirelet 54 (the mapped 54 agrees),
corner pavilions 24 and 34, Museumplein towers 30 and 38. The plan, 135 m along the front, is the mapped one.
`along` runs south-east with the front; `out` runs south-west, from the front on the Stadhouderskade (out = -62)
through the building to the Museumplein side (out = 9) and the Night Watch extension over the passage (to out = 19).
"""


def draw(h):
    s = h.site(129.5)
    p = [list(q) for q in h.mapped['p']]

    def roof(i, top, height, shape):
        p[i][2], p[i][3], p[i][4] = top, height, shape
    # The two courts: glass roofs just above the eaves of the wings round them.
    roof(0, 22.0, 3.0, 'hipped')
    roof(1, 22.0, 3.0, 'hipped')
    # The two front towers: cornice at 32 m, a steep roof cut off at 48, and a spirelet on its platform.
    for i in (14, 15):
        roof(i, 48.0, 16.0, 'mansard')
        a = [s.of(c) for c in p[i][0][0][:-1]]
        am, om = sum(c[0] for c in a) / len(a), sum(c[1] for c in a) / len(a)
        p.append(h.part(s.box(am - 1.5, am + 1.5, om - 1.5, om + 1.5), 48.0, 54.0, 6.0, 'pyramidal'))
    # The front corner pavilions: wide cut-off roofs, lower than they were mapped.
    roof(16, 34.0, 10.0, 'mansard')
    roof(17, 34.0, 10.0, 'mansard')
    # The two towers on the Museumplein side, either side of the Night Watch extension: short cut-off roofs.
    roof(25, 38.0, 8.0, 'mansard')
    roof(26, 38.0, 8.0, 'mansard')
    # The slim stair towers at the two rear corners.
    roof(22, 40.0, 12.0, 'pyramidal')
    roof(23, 40.0, 12.0, 'pyramidal')
    # Its mark: the front, the two towers either side of the gable, the corner pavilions at the ends.
    mark = ['...#...#...',
            '..###.###..',
            '..###.###..',
            '#.#######.#',
            '###########',
            '###########',
            '#.#.#.#.#.#',
            '####.#.####']
    # Seen from the Stadhouderskade, looking south-west at the front.
    return {'o': h.mapped['o'], 'p': p, 'v': 220, 'g': mark}
