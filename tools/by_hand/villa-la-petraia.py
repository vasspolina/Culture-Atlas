"""Villa La Petraia, Florence: a plain two-storey villa round a glazed courtyard, with an old tower standing up behind.

Plan: Regione Toscana's building survey (walls about 46 by 37 m, courtyard 15 by 17 m, tower 11.4 by 8 m), which agrees
with OpenStreetMap's outline to a metre or two. Heights: the region's 1 m surface model of 2021 and the survey's own
eaves levels, above the garden terrace in front: eaves 13.4 m, ridges 14.4 m (front) to 16.2 m, courtyard glass 18.5 m,
tower 31.4 m to its eaves and 32.7 m at the top. Photographs seen: the garden front and the tower from the south-west
and south (Flickr), and the region's view from above. Estimated from them: where the tower widens on its brackets,
22.5 m, and the little bell gable on its roof. The villa stands well uphill of its garden; the ground is drawn level.
`along` runs east-south-east, to the right for someone facing the garden front; `out` runs south-south-west, to the garden.
"""


def draw(h):
    s = h.site(114, 43.81945, 11.23698)
    part = h.part
    court = s.box(-5.4, 9.6, -6.6, 10.9)
    outline = s.box(-21, 25.2, -18.6, 18.2)
    p = [[[outline, court], 0, 13.2, 0, '', None, 0],
         # the roofs, reaching about 1.7 m past the walls: the two side ranges, then the front and the back
         part(s.box(-22.8, -5.6, -20, 19.8), 13, 15.7, 2.4, 'hipped'),
         part(s.box(9.8, 26.8, -20, 19.8), 13, 16.1, 2.8, 'hipped'),
         part(s.box(-14.5, 18.6, 10.9, 19.8), 13, 14.4, 1.1, 'gabled'),
         part(s.box(-14.5, 18.6, -20, -6.6), 13, 15, 1.7, 'gabled'),
         part(s.box(10.5, 14.8, 9.1, 13), 13, 16.4, .8, 'gabled'),
         # the glass over the courtyard
         part(court, 0, 18.5, 5.2, 'pyramidal'),
         # the tower: shaft, the wider storeys on brackets, its roof and bell gable
         part(s.box(-3.3, 8.1, -15.8, -7.6), 0, 22.5),
         part(s.box(-4, 8.8, -16.5, -6.9), 22.5, 31.2),
         part(s.box(-5.2, 10, -17.7, -5.7), 31.2, 32.7, 1.3, 'hipped'),
         part(s.box(1.8, 3, -7.4, -6.8), 31.2, 34)]
    # chimneys on the front, as the photographs show them
    for a, o in ((-19.5, 12), (-10, 13), (17, 13), (22.5, 10)):
        p.append(part(s.box(a - .5, a + .5, o - .5, o + .5), 13.5, 17))
    mark = ['.....#.....',
            '...#####...',
            '....#.#....',
            '....###....',
            '....###....',
            '###########',
            '.#########.',
            '.#.#.#.#.#.',
            '.#########.',
            '.#.#.#.#.#.',
            '.####.####.']
    # Seen from the garden, looking north-north-east at the front.
    return {'o': [outline], 'p': p, 'v': 24, 'g': mark}
