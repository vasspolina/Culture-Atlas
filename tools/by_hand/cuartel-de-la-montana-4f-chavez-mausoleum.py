"""Cuartel de la Montana 4F, La Planicie, 23 de Enero, Caracas (built 1904 to 1906 under Cipriano Castro, architect not
recorded; the mausoleum works of 2013 by Fruto Vivas).

The old military academy and barracks, later the Museo Historico Militar, where Chavez is buried. OpenStreetMap outlines
it well (way 264581659, tagged with this name) and gives no height. The plan here is read from Esri World Imagery at
zoom 19 laid over that outline: a crenellated two-storey ring of ranges round a large parade court, with raised middle
blocks on the north and south ranges and a projection on the west; and on the east, toward the city and the hillside
'4F' sign, the annex where the tomb lies under a tented canopy ('La Flor de los Cuatro Elementos', 2013), closed by two
low hollow corner pavilions with roof terraces and a taller middle block crowned by turrets and the red letters 4F.
The heights are estimates from one photograph of that east front from below (Wikimedia Commons, '4F Chavez Monument in
Caracas.jpg'), scaled by the pavilions' widths in the aerial view: the middle block about 12 m to its battlements, the
turrets 15 m, the canopy's two peaks about 16 m, the ranges 11 to 12 m, the pavilions 6.5 m. No height is published.
`along` runs north-north-west (bearing 350) up the east front; `out` runs east-north-east, out of the court toward the
front. The pin (0, 0) lies on the east range by the court; the tomb is at about along 15, out 21.
"""


def draw(h):
    s = h.site(350)
    part = h.part
    p = []
    R = 11.5      # the ranges, to the battlements
    # The ring round the parade court: west, north, south and east ranges.
    p.append(part(s.box(-41.5, 56.6, -49.3, -37), 0, R))
    p.append(part(s.box(45, 56.6, -37, 15.3), 0, R))
    p.append(part(s.box(-41.5, -30, -37, 18.7), 0, R))
    p.append(part(s.box(-30, 45, -6, 8), 0, R))
    p.append(part(s.box(27.7, 45, 8, 15.3), 0, R))
    p.append(part(s.box(-30, -18.3, 8, 18.7), 0, R))
    # The raised middle blocks: on the north range, on the south range (both standing out into the court and the street),
    # and the long block on the west projection.
    p.append(part(s.box(40, 61.2, -32, -6), 0, 14.5))
    p.append(part(s.box(-46.5, -24, -32, -5.1), 0, 14.5))
    p.append(part(s.box(-6.7, 21.4, -58.2, -37), 0, 13.5))
    # The round domed turrets at the court's two east corners.
    for a, o in ((28.5, -3.5), (-11.0, -2.0)):
        p.append(part(s.circle(a, o, 2.2, 16), 0, 15.5, 1.6, 'dome'))
    # The annex: the esplanade it stands on, its north and south ranges, and the two low hollow corner pavilions.
    ann = [(-18.3, 18.9), (-19.8, 45.2), (-17.3, 49.5), (13.5, 49.0), (22.5, 48.0), (27.7, 42.6), (27.9, 15.0)]
    p.append(part(s.ring(ann), 0, 1.0))
    p.append(part(s.box(19.5, 27.8, 8, 30), 0, 9.5))
    p.append(part(s.box(-18.3, -9.5, 8, 31), 0, 9.5))
    p.append(part(s.box(17, 29.5, 30, 42.5), 0, 6.5))
    p.append(part(s.box(-15, -2.5, 31, 42.5), 0, 6.5))
    # The middle block of the east front, its four turrets, and the red letters 4F on its crest.
    p.append(part(s.box(-2.5, 17, 31, 42), 0, 12.0))
    for a, o, top in ((-2.0, 41.5, 14.8), (16.5, 41.5, 14.8), (0.0, 32.0, 15.5), (14.5, 32.0, 15.5)):
        p.append(part(s.circle(a, o, 1.2, 12), 9.0, top, 1.0, 'dome'))
    p.append(part(s.box(3.0, 11.5, 36.5, 37.3), 12.0, 16.0))
    # The canopy over the tomb, in the annex court: a tent with two peaks.
    p.append(part(s.box(-9.5, 19.5, 8, 31), 0, 8.0))
    p.append(part(s.box(-6.0, 7.5, 9, 31), 8.0, 16.0, 8.0, 'pyramidal'))
    p.append(part(s.box(7.5, 19.5, 9, 31), 8.0, 16.0, 8.0, 'pyramidal'))
    # The ground the building covers, as OpenStreetMap outlines it.
    outline = [(56.6, -49.2), (21.3, -49.5), (21.4, -58.1), (-6.7, -58.3), (-6.8, -49.2), (-41.5, -49.5), (-41.6, -29.7),
               (-46.4, -29.8), (-46.6, -5.1), (-42.7, -5.1), (-42.9, 18.7), (-18.3, 18.9), (-19.8, 45.2), (-17.3, 49.5),
               (13.5, 49.0), (22.5, 48.0), (27.7, 42.6), (27.9, 15.0), (56.7, 15.3), (56.8, -5.9), (61.1, -5.8),
               (61.3, -27.8), (56.4, -27.8)]
    # Its mark: the east front, the 4F block with its turrets between the low crenellated wings.
    mark = ['....#.#....',
            '..#.#.#.#..',
            '..#######..',
            '.#########.',
            '.##.###.##.',
            '#.#######.#',
            '###########',
            '###.###.###',
            '###########']
    # Seen from the city below, as in the photograph: the camera looks west-south-west at the east front.
    return {'o': [s.ring(outline)], 'p': p, 'v': 260, 'g': mark}
