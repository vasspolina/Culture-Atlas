"""Museo Dolores Olmedo, Hacienda La Noria, Avenida México 5843, Xochimilco, Mexico City (hacienda of the 16th to 18th
centuries with 20th-century additions; bought by Dolores Olmedo in 1962, museum since 17 September 1994, reopened with
renovated rooms in May 2026).

The record stands for the hacienda's house: low colonial ranges of stone and white plaster with flat terrado roofs,
built round courts on a slope above the big lawn, with the Ermita de San Juan Evangelista Tzomolco (late 16th century)
at its south-west end. The gardens, the lawn and the other buildings in the grounds are not drawn. Nor is the white
pavilion with a dome 60 m to the east, which OpenStreetMap leaves outside the museum.

Sources: OpenStreetMap's relation 4307631 "Museo Dolores Olmedo Patiño" (one outline, no heights). Its outline also
covers the garden court and a strip under the trees, so it is not used. Every range is traced from the Esri World
Imagery aerial at zoom 19 (0.28 m a pixel; OpenStreetMap's outline sits on it to about 1 m). Photographs seen,
Wikimedia Commons: "ComplexOlmedo1", "Parte trasera del museo", "Museo Dolores Olmedo 2012",
"Museo Dolores Olmedo Inner Yard", "Museo Dolores Olmedo Patiño (México, D.F.) 01" to "15", "Courtyard2Olmedo",
"Capilla de San Juan Evangelista, Museo Dolores Olmedo, Xochimilco, DF" 1 to 3, "Ermita del museo",
"Ermita del Museo Dolores Olmedo, Ciudad de México", "OldChapelOlmedoMx". Published (Spanish Wikipedia, INAH plaque):
the dates, the flat beamed roofs, the chapel as a registered monument. No dimension is published. Estimated: every
height, from the photographs (one-storey ranges with parapets; a two-storey crenellated block; the chapel's nave and
its bell tower against people) and from the aerial's shadows, which fall north-west. Unsure: where the two-storey
crenellated block of the photographs stands. It is drawn as the square block at the south-west, the only one the
aerial shows standing above its neighbours. The chapel is taken to be the long north-east to south-west wing at the
far end, with its bell tower on the white spot at the wing's south-west corner.

Frame: h.site(0) at the pin (on the house's south range): `along` runs north, `out` runs east, in metres.
"""

# Footprints as (north, east) corners in metres from the pin, traced from the aerial; tops in m.
RANGES = [
    ([(35.2, -25.6), (34.5, -16.8), (22.2, -16.8), (22.2, -26.0)], 6.5),        # north-west block
    ([(34.5, -16.8), (30.0, 11.3), (24.7, 11.2), (26.8, -16.8)], 6.0),          # north range, along the court
    ([(26.8, -16.8), (26.8, -4.9), (0.0, -6.6), (0.4, -20.4), (22.2, -20.0), (22.2, -16.8)], 6.0),   # west range
    ([(0.0, -15.8), (-0.2, 0.8), (-6.0, 0.8), (-6.0, -15.8)], 5.0),             # south range, closing the court
    ([(2.8, -4.5), (2.8, 2.2), (-0.2, 2.2), (-0.2, -4.5)], 3.5),                # low block at the court's south-west corner
    ([(17.3, 19.8), (16.9, 24.7), (-0.3, 24.4), (0.0, 19.5)], 3.8),             # porch along the east hall
    ([(-7.0, -23.5), (-7.4, -18.2), (-13.7, -19.0), (-21.5, -22.8), (-20.4, -27.8), (-15.1, -27.4), (-15.1, -23.5)], 5.5),  # south-west wing
    ([(0.0, -33.0), (-0.3, -23.2), (-15.1, -23.5), (-14.8, -33.4)], 8.5),       # two-storey square block
    ([(-14.8, -33.4), (-15.5, -27.4), (-20.4, -27.8), (-28.9, -36.2), (-28.9, -39.4), (-27.1, -40.8)], 7.5),  # chapel nave
]
EAST_HALL = [(16.9, 24.7), (16.2, 32.8), (-1.1, 32.1), (-0.3, 24.4)]   # separate hall east of the court, tiled roof
ROOF_BOX = (-13.0, -8.5, -29.5, -25.3)          # small box on the square block's roof
TOWER = (-27.5, -36.9)                          # the chapel's bell tower


def draw(h):
    s = h.site(0)
    part = h.part
    p, o = [], []
    for corners, top in RANGES:
        ring = s.ring(corners)
        p.append(part(ring, 0, top))
        o.append(ring)
    ring = s.ring(EAST_HALL)
    p.append(part(ring, 0, 7.0, 2.5, 'hipped'))
    o.append(ring)
    n0, n1, e0, e1 = ROOF_BOX
    p.append(part(s.box(n0, n1, e0, e1), 8.5, 10.0))
    # The bell tower: a square shaft above the nave, an open belfry and a small cupola.
    n, e = TOWER
    p.append(part(s.box(n - 1.5, n + 1.5, e - 1.5, e + 1.5), 0, 10.0))
    p.append(part(s.box(n - 1.2, n + 1.2, e - 1.2, e + 1.2), 10.0, 11.6))
    p.append(part(s.circle(n, e, 1.0, 16), 11.6, 12.6, 1.0, 'dome'))
    # Its mark: the chapel's bell tower beside the hacienda's crenellated wall.
    mark = ['.#.........',
            '###........',
            '#.#........',
            '###........',
            '###.#.#.#.#',
            '###########',
            '###########',
            '##.##.##.##',
            '###########']
    # Seen from the big lawn to the west, looking east-north-east past the chapel to the ranges round the court.
    return {'o': o, 'p': p, 'v': 70, 'g': mark}
