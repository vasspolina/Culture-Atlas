"""Pola Museum of Art, 1285 Sengokuhara, Hakone (Nikken Sekkei, lead architect Koichi Yasuda; completed May 2002,
opened September 2002).

The building sits in a circular pit 74 m across, dug into a forested slope, with two floors below ground and two
above; the museum says it rises no more than 8 m above the ground so as not to top the beeches (museum website,
architecture page). Building area 3,389 m2, floor area 8,098 m2 (BCS Prize data, via Japanese Wikipedia).

Sources: the outline is OpenStreetMap's (way 1534365325, from MLIT PLATEAU), a cross with its corners partly
filled, about 70 m across, which fits the GSI aerial photograph (seamlessphoto, zoom 18) and the published building
area. That photograph shows the cross, a glazed atrium strip running the whole length of its long axis from the
south-west entrance to the north-east, planted roofs in the north corner and a louvred roof in the east corner.
Commons photographs (191103_..._Japan02s3, 161222_..._Japan14s3) show the entrance: a bridge from the bus stop on the
south-west, a glass box over the doors and flat stone roofs just below the bridge.

Heights are what shows above the rim of the pit. PLATEAU gives tops of 24.9 m (main), 21.7, 20.2, 18.5 and 17.2 m
(corner fills) above a pit floor at 738.9 m; with the published 8 m above ground the rim is about 17 m above the
floor, and the drawn heights are those PLATEAU figures less 17 m, rounded up a little for the lowest parts so they
read. The atrium's ridge height and the entrance box are estimated from the photographs.

`along` runs north-east (bearing 50) up the cross's long axis, from the entrance; `out` runs south-east.
"""


def draw(h):
    s = h.site(50)
    part = h.part
    p = []
    # The cross: a central square and four arms, flat stone roofs.
    cross = [(-12, -19), (-12, -36), (17, -37), (17, -19), (36, -21), (37, 7), (19, 8), (21, 27), (5, 28), (-10, 29),
             (-12, 11), (-26, 12), (-28, 0), (-28, -16)]
    p.append(part(s.ring(cross), 0, 6.5))
    # The corner fills between the arms, each lower: west, south, north (planted), east (louvred).
    p.append(part(s.ring([(-12, -19), (-28, -16), (-12, -36)]), 0, 4.7))
    p.append(part(s.ring([(-12, 11), (-10, 29), (-6, 32), (5, 33), (5, 28)]), 0, 3.2))
    p.append(part(s.ring([(17, -19), (36, -21), (17, -37)]), 0, 1.8))
    p.append(part(s.ring([(19, 8), (37, 7), (21, 27)]), 0, 1.2))
    # The glazed atrium strip along the long axis, its glass ridge the highest point.
    p.append(part(s.box(-30, 37, -7.5, -1), 0, 8.0, 1.8, 'gabled'))
    # The entrance on the south-west: the glass box over the doors where the bridge arrives.
    p.append(part(s.box(-35, -26, -11, 1), 0, 7.2))
    o = [[139.021566, 35.256593], [139.021573, 35.256823], [139.021359, 35.257004], [139.02108, 35.257009],
         [139.020857, 35.256832], [139.020852, 35.256603], [139.020893, 35.256568], [139.020836, 35.256535],
         [139.020926, 35.256457], [139.020978, 35.256498], [139.021069, 35.256422], [139.021243, 35.25642],
         [139.021294, 35.256373], [139.021378, 35.256402], [139.021438, 35.25643], [139.021482, 35.256458],
         [139.021442, 35.256495], [139.021566, 35.256593]]
    # Its mark: the cross with the glass strip down its middle, as seen from the air.
    mark = ['....###....',
            '....###....',
            '....###....',
            '###########',
            '#####.#####',
            '###########',
            '....###....',
            '....###....',
            '....###....']
    # From the bridge: the camera looks north-east along the axis, at the entrance and the atrium beyond.
    return {'o': [o], 'p': p, 'v': 50, 'g': mark}
