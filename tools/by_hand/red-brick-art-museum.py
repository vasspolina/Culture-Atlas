"""Red Brick Art Museum (红砖美术馆), Shunbai Road, Hegezhuang, Chaoyang, Beijing (Dong Yugan; trial opening 2012, opened May 2014).

Sources: the OpenStreetMap way 红砖美术馆 (410678516), a 140 by 32 m block on the north side of Shunbai Road; Bing, Esri and
Google aerial views, which show that block as one long building under a low tiled roof with a ridge along its middle,
a raised clerestory strip and a lantern on the roof, and a row of small triangles along both long sides; Wikidata
(Q56272907) puts the museum 35 m north of the pin, on the same block. Photographs (ArchDaily, He Lian / Qingdao Zhiyi-
jianzhu, 2017; Dezeen, 2017): plain red brick walls with corbelled parapets, the parapet folded in plan into a sawtooth
(the triangles of the aerial views), three moon gates at an entrance, the grey tile roof seen from the roof garden.
Published: two storeys over a basement (Dezeen); a site of about 20,000 m2 with nearly 10,000 m2 of galleries (Dezeen,
zh.wikipedia), which fits this 4,000 m2 block on two floors plus the garden behind it. Estimated: every height. The
walls at 11 m and the folded parapet at 12 m from the photographs (a ground floor about 5 m high, the upper galleries
under pitched ceilings, a parapet above), the ridge 2 m above the eaves, the clerestory and lantern 3 m or so above the
roof. The plan is measured on the Bing view: 137 by 29.5 m, with the folds 7.6 m apart. OSM's west end lies 4 m further
west than the roof does; the rest agrees within 2 m. The lower brick buildings north of the block, between it and the
garden, are left out: the aerial views do not show clearly which of them belong to the museum.
`along` runs east along Shunbai Road from the pin; `out` runs south, towards the road.
"""


def draw(h):
    s = h.site(90.0)
    part = h.part
    w, e, south, north, notch = -66.0, 70.8, 11.8, -17.7, 52.5   # north is out = -17.7
    p = []
    # The long block: walls to 11 m; west of the notch a low gabled tiled roof to 13 m, its ridge east to west.
    p.append(part(s.box(w, notch, north, south), 0, 11.0))
    p.append(part(s.box(w, notch, north, south), 11.0, 13.0, 2.0, 'gabled'))
    # East end: set back 3 m from the north front, flat behind its parapet.
    p.append(part(s.box(notch, e, -14.5, south), 0, 12.0))
    # The folded parapet walls: a sawtooth of shallow triangles along both long fronts, 7.6 m apart.
    for i in range(10):                      # north front, facing the garden
        a = -30.8 + 7.6 * i
        p.append(part(s.ring([(a - 3.8, north), (a, north - 2.3), (a + 3.8, north)]), 0, 12.0))
    for i in range(14):                      # south front, on Shunbai Road
        a = -46.8 + 7.6 * i
        p.append(part(s.ring([(a - 3.8, south), (a + 3.8, south), (a, south + 3.0)]), 0, 12.0))
    # On the roof: the long clerestory strip just north of the ridge, and the glazed lantern further east.
    p.append(part(s.box(-32.5, 9.8, -5.8, 0.4), 11.0, 13.8))
    p.append(part(s.box(38.1, 44.0, -9.0, 1.0), 11.0, 14.5, 1.5, 'pyramidal'))
    o = s.ring([(w, south), (e, south), (e, -14.5), (notch, -14.5), (notch, north), (w, north)])
    # Its mark: the brick wall with its corbelled parapet and the three moon gates of the entrance.
    mark = ['#.#.#.#.#.#',
            '###########',
            '###########',
            '###########',
            '#.###.###.#',
            '...#...#...',
            '#.###.###.#',
            '###########']
    # The camera looks north from Shunbai Road at the long street front.
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
