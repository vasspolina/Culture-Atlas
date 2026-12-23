"""New Orleans Museum of Art, City Park (Isaac Delgado Museum of Art: Samuel A. Marx for Lebenbaum and Marx, 1911;
additions by August Perez and Associates with Arthur Feitel, 1971, and Eskew Filson with Billes/Manning, 1993).

OpenStreetMap outlines the whole museum well (way 325825515, 2 levels) and maps a 3-level part behind the old building,
but stands everything at 6.4 m. The outline is kept. On it, from an Esri aerial view: the 1911 limestone Delgado
building at the front, facing south-east down Lelong Avenue, with its recessed Ionic portico of six columns
(SAH Archipedia) set forward in the middle and the skylit Great Hall rising behind it; the 1971 Wisner wing on the
left (three levels, Wikipedia); the lower wing on the right with its band of skylights; and the tall 1993 gallery
block behind, along the curve of Collins Diboll Circle. Positions come from the outline and the aerial view. Every
height is an estimate from the levels OpenStreetMap gives and the proportions of the facade: cornice of the Delgado
building 14 m, Great Hall lantern 18 m, 1993 block 17 m, the rest 11 m; the portico columns 9 m on a 2 m podium. The sculpture garden is not drawn.
`along` runs north-east along the front; `out` runs south-east, out of the front towards the roundabout. The front
wall stands at out = 19, the portico reaches out = 27, the rear curves round at out = -35.
"""


# OpenStreetMap way 325825515, [lon, lat].
OUTLINE = [
    [-90.093483, 29.986101], [-90.093461, 29.986086], [-90.093493, 29.986048], [-90.093538, 29.986063],
    [-90.093581, 29.986082], [-90.093625, 29.986113], [-90.093607, 29.986134], [-90.093733, 29.98622],
    [-90.093716, 29.986239], [-90.093767, 29.986273], [-90.093742, 29.986302], [-90.093793, 29.986336],
    [-90.093756, 29.986377], [-90.093809, 29.986413], [-90.093771, 29.986456], [-90.093791, 29.986473],
    [-90.093768, 29.986555], [-90.093744, 29.986607], [-90.093727, 29.986596], [-90.09368, 29.986664],
    [-90.093632, 29.986711], [-90.093598, 29.986737], [-90.09362, 29.986752], [-90.093538, 29.986798],
    [-90.093468, 29.986821], [-90.093449, 29.986807], [-90.093411, 29.986849], [-90.093363, 29.986816],
    [-90.093325, 29.986858], [-90.093272, 29.986822], [-90.093246, 29.986851], [-90.093193, 29.986815],
    [-90.093176, 29.986835], [-90.093108, 29.986789], [-90.093113, 29.986783], [-90.093056, 29.986744],
    [-90.093032, 29.986771], [-90.092983, 29.986732], [-90.092956, 29.986705], [-90.092929, 29.98667],
    [-90.092972, 29.986629], [-90.092994, 29.986644], [-90.093124, 29.986499], [-90.093059, 29.986454],
    [-90.093114, 29.986393], [-90.093121, 29.986397], [-90.093235, 29.98627], [-90.093229, 29.986266],
    [-90.093284, 29.986206], [-90.093349, 29.986252], [-90.093483, 29.986101],
]


def draw(h):
    s = h.site(38, 29.986434, -90.093434)
    part = h.part
    outline = [OUTLINE]
    p = [[outline, 0, 11.0, 0, '', None, 0]]
    # The 1911 Delgado building: its block, the portico set forward in the middle, the Great Hall lantern behind.
    p.append(part(s.box(-24, 37, 2, 19), 0, 14.0))
    # The front: two pavilions, and between them the recessed portico, six Ionic columns under an attic.
    p.append(part(s.box(-11, -2, 19, 26.5), 0, 14.0))
    p.append(part(s.box(15, 24, 19, 26.5), 0, 14.0))
    p.append(part(s.box(-2, 15, 19, 21), 0, 14.0))
    p.append(part(s.box(-2, 15, 21, 26.5), 1.5, 2.0))
    p.append(part(s.box(-2, 15, 21, 26.5), 11.0, 14.0))
    for i in range(6):
        a = -0.6 + i * 2.85
        p.append(part(s.box(a, a + 1.2, 24.6, 25.8), 2.0, 11.0))
    p.append(part(s.box(-6, 19, 6, 18), 14.0, 15.5))
    p.append(part(s.box(-1, 14, 7, 17), 15.5, 18.0, 2.0, 'hipped'))
    # The Wisner wing, 1971, on the left: three levels.
    p.append(part(s.box(-36, -24, -8, 19), 0, 13.0))
    # The lower wing on the right, with its band of skylights.
    p.append(part(s.box(38, 46, -18, 12), 11.0, 12.5, 1.5, 'gabled'))
    # The 1993 gallery block behind (OpenStreetMap's 3-level part).
    p.append(part(s.ring([(-18.1, -27.1), (-18.5, -8.3), (32.4, -8.2), (31.8, -26.7)]), 0, 17.0))
    # Its mark: the attic, six columns between two pavilions, the steps.
    mark = ['...#####...',
            '###########',
            '#.........#',
            '###########',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '##.#.#.#.##',
            '###########',
            '..#######..']
    # Seen from Lelong Avenue, looking north-west at the portico.
    return {'o': outline, 'p': p, 'v': 308, 'g': mark}
