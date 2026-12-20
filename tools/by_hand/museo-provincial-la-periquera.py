"""Museo Provincial La Periquera: the house built 1860 to 1868 for Francisco Rondan, later the Casa Consistorial, on
Calle Frexes on the north side of Parque Calixto Garcia, Holguin, facing the park; provincial history museum since
1976. A two-storey neoclassical block with a flat roof (an azotea) behind a balustraded parapet with finial piers, a
seven-bay front with a columned portal on the ground floor and seven balconied doors above, and a deep plan round a
central arcaded patio.

Sources: the record (EcuRed, the Holguin heritage office); EcuRed's description (two levels, seven doors and seven
upper openings, the portal on columns, the parapet with finials all round, a large rectangle with its short side to
the front, a central patio with arcades on both floors, a stair to the azotea); Wikimedia Commons photographs of the
front ("La Periquera.jpg" frontal by day, "La Periquera - panoramio" frontal by night, "La Periquera, Holguin.JPG"
from the south-west, "Periquera y cine Marti - panoramio" across the park, "Patio interior de La Periquera");
OpenStreetMap way 564849355 (untagged, under the museum nodes "La Periquera" and "Museo de Historia Provincial"), a
29.4 by 53.9 m rectangle; and Bing and Esri aerial imagery, which show the same rectangle as one flat reddish roof
with a patio opening about 13 by 23 m, set west of centre and behind a deep front range.
Published: the two storeys, the seven bays, the portal, the parapet, the patio plan. Measured from the outline and
imagery: the 29.4 m front, the 53.9 m depth, the patio (along 6 to 19, out 22.5 to 45). The OpenStreetMap outline
matches the roof in the Bing image, which leans north: the front wall shows below it as a strip about 4 m deep, so the
whole outline is moved 4 m south-south-east, to where the front stands on the street. Estimated from the frontal
photographs, scaled to the 29.4 m front: the gallery floor at 5.8 m, the cornice at 11.1 m, the parapet to 12.1 m and
the finial piers to 12.7 m; the portal 2.5 m deep; the columns about 0.7 m across. The roof taken as flat everywhere
(no ridges or shaded slopes in either image).
`along` runs west-south-west along the Frexes front (bearing 248.4) and `out` north-north-west into the block, both
from the south-east corner of the front at the foot of the wall. The record's pin (along 43.6, out 71.6) is about
55 m north-west of the building's middle, in the block behind it.
"""


def draw(h):
    s = h.site(248.4, 20.887546, -76.259357)
    part = h.part
    box = s.box
    W, D = 29.4, 53.9          # front, depth
    FL, EAVE, PAR = 5.8, 11.1, 12.1
    p = []
    # The front range: the ground floor behind the portal, the upper floor over it to the column line.
    p.append(part(box(0, W, 2.5, 22.5), 0, FL))
    p.append(part(box(0, W, 0, 22.5), FL, EAVE))
    # The portal: a pier at each end and six columns, one between each of the seven bays.
    p.append(part(box(0, 0.7, 0, 0.7), 0, FL))
    p.append(part(box(W - 0.7, W, 0, 0.7), 0, FL))
    for i in range(1, 7):
        p.append(part(s.circle(W * i / 7, 0.35, 0.35, 12), 0, FL))
    # The ranges round the patio (open along 6 to 19, out 22.5 to 45), two storeys under the same flat roof.
    p.append(part(box(0, 6, 22.5, 45), 0, EAVE))
    p.append(part(box(19, W, 22.5, 45), 0, EAVE))
    p.append(part(box(0, W, 45, D), 0, EAVE))
    # The balustraded parapet all round the outer walls.
    p.append(part(box(0, W, 0, 0.4), EAVE, PAR))
    p.append(part(box(0, W, D - 0.4, D), EAVE, PAR))
    p.append(part(box(0, 0.4, 0.4, D - 0.4), EAVE, PAR))
    p.append(part(box(W - 0.4, W, 0.4, D - 0.4), EAVE, PAR))
    # The finial piers on the front parapet, over the columns and at the corners.
    for i in range(8):
        a = min(max(W * i / 7, 0.35), W - 0.35)
        p.append(part(box(a - 0.35, a + 0.35, 0, 0.7), EAVE, 12.7))
    o = box(0, W, 0, D)
    # Its mark: the front, finial piers on the parapet, seven balconied doors above, the portal columns below.
    mark = ['#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '#.#.#.#.#.#',
            '###########']
    # Seen from the park, looking north-north-west at the front.
    return {'o': [o], 'p': p, 'v': 338, 'g': mark}
