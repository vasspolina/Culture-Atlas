"""Heerup Museum, Roedovre: the museum's own hall beside the old farm Roedovregaard, by the architect Bernd Kjelland, opened on
1 May 2000 and again, after trouble with damp, on 20 January 2001 (heerup.dk; visitdenmark.com for the architect). A long rendered
hall under a steep tiled roof with glass along its ridge, and a low zinc-roofed link that joins it to the farm.

Seen in photographs: the garden side from the east, the street side from the west and south-west (janarnt.dk), a second garden view
(kulturensvenner.dk), the inside of the hall. The larger entrance shown in drawings on janarnt.dk was put off (same page) and is not there.
Measured: the plan, OpenStreetMap's outline, checked on dated Esri pictures. Estimated: heights, scaled on the garden gable by its mapped
width (hall 3.8 m at the eaves, 7.6 at the ridge; link 3.1 and 5.2).
Left out: the farm (a culture house, through which visitors enter), the totem pole, the chimney of the farm; the glass in the hall's roof
lies flush with the tiles and is not drawn.

`along` runs east with the hall, from the street to the garden (bearing 81.4); `out` runs south, to the farm.
"""


def draw(h):
    s = h.site(81.4, 55.68293, 12.466973)
    s0 = h.site(90, 55.68293, 12.466973)          # east, south: how the outline was read
    c = [s.of(s0.at(*q)) for q in ((-17.7, -1.0), (11.7, -5.5), (12.8, 2.1), (-16.7, 6.9))]
    a0, a1 = (c[0][0] + c[3][0]) / 2, (c[1][0] + c[2][0]) / 2
    o0, o1 = (c[0][1] + c[1][1]) / 2, (c[2][1] + c[3][1]) / 2
    k = [s.of(s0.at(*q)) for q in ((-4.0, 4.9), (3.9, 3.7), (4.8, 8.6), (-3.3, 10.3))]
    k0, k1 = (k[0][0] + k[3][0]) / 2, (k[1][0] + k[2][0]) / 2
    k2 = (k[2][1] + k[3][1]) / 2
    p = [h.part(s.box(a0, a1, o0, o1), 0, 7.6, 3.8, 'gabled'),
         # The link: its walls, and its roof run back into the slope of the hall's.
         h.part(s.box(k0, k1, o1 - 2.6, k2), 0, 5.2, 2.1, 'gabled')]
    p[1][5] = 81.4          # its slopes face along the hall, so the ridge runs across to the farm
    o = [s.ring([(a0, o0), (a1, o0), (a1, o1), (k1, o1), (k1, k2), (k0, k2), (k0, o1), (a0, o1)])]
    mark = ['...#.......',
            '..###......',
            '.#####.....',
            '#######....',
            '###########',
            '#.#########',
            '#.####.#.##',
            '###########']
    # From the street, south-west: the hall's gable, the link beside it.
    return {'o': o, 'p': p, 'v': 50, 'g': mark}
