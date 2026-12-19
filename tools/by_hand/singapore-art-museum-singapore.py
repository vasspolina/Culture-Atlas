"""Singapore Art Museum at Tanjong Pagar Distripark, 39 Keppel Road (a port warehouse of the 1980s, now Mapletree's).

SAM's two heritage homes on Bras Basah Road and Queen Street are closed for redevelopment; since January 2022 its main
venue is the ground floor of the western of the two identical warehouse blocks of Tanjong Pagar Distripark, between the
Keppel Viaduct to the north and the old railway yard to the south. The pin, OpenStreetMap's museum node ("SAM at
Tanjong Pagar Distripark") and the SIP at SAM cafe all fall inside this block (OpenStreetMap way 393437829, 5 levels).

Sources: OpenStreetMap's outline (157.8 by 51.6 m, long side on a bearing of 87.6); Esri satellite imagery at zoom 19
(a very low-pitched blue roof with a raised vent band running along it south of the middle, two rooftop plant houses,
one with a small red-tiled roof, and two service towers on the north wall); one photograph of the south side from the
yard road (Wikimedia Commons, "Tanjong Pagar Distripark.jpg": stacked floors under deep canopies). Published: the site's
gross floor area, 80,633 m2 (property listings), which over the two mapped blocks (2 x 8,080 m2) gives five full
storeys. Estimated: the height, 25 m to the eaves (five warehouse floors of about 5 m; OpenStreetMap says 20 m) and a
1.5 m ridge; the towers' and plant houses' sizes and heights, measured off the imagery. The eastern block, a separate
building with storage tenants, is left out.

`along` runs east along the north wall from the block's north-west corner; `out` runs south, into the block (the
south wall at out = 51.6).
"""


def draw(h):
    s = h.site(87.6, 1.2720658, 103.8359391)
    part = h.part
    L, W = 157.8, 51.6
    eave = 25.0
    p = []
    # The warehouse: five storeys under a very low gable that runs the length of the block.
    p.append(part(s.box(0, L, 0, W), 0, eave + 1.5, 1.5, 'gabled'))
    # The raised vent band along the roof, a little south of the middle.
    p.append(part(s.box(12.5, 149.5, 28.0, 33.6), eave + 0.6, eave + 2.6))
    # Two plant houses on the roof near the north wall; the eastern one has a small tiled roof.
    p.append(part(s.box(30.3, 54.8, 3.0, 14.8), eave, eave + 3.5))
    p.append(part(s.box(105.0, 128.0, 0.8, 12.6), eave, eave + 3.0))
    p.append(part(s.box(108.5, 125.5, 2.5, 11.0), eave + 3.0, eave + 5.0, 2.0, 'gabled'))
    # Two service towers (stairs and goods lifts) set against the north wall, rising above the roof.
    for a0, a1 in ((45.0, 57.0), (101.0, 114.0)):
        p.append(part(s.box(a0, a1, -8.5, 4.0), 0, eave + 2.0))
        p.append(part(s.box(a0 + 2.0, a1 - 3.5, -2.0, 4.0), eave + 2.0, eave + 5.5))
    o = s.box(0, L, 0, W)
    # Its mark: the long five-storey block with its two towers standing above the roof.
    mark = ['...........',
            '..##...##..',
            '..##...##..',
            '###########',
            '#.........#',
            '###########',
            '#.........#',
            '###########',
            '#.........#',
            '###########']
    # Seen from Keppel Road, the side with the towers and the address: the camera looks south.
    return {'o': [o], 'p': p, 'v': 178, 'g': mark}
