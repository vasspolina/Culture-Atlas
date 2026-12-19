"""Arktikum, Pohjoisranta 4, Rovaniemi (Birch-Bonderup & Thorup-Waade, opened 6 December 1992; crescent annex by
Claus Bonderup and Janne Lehtipalo, 1997).

From the building's Wikipedia article (a glass corridor 172 m long in all, cut by the 30 m wide Kittilä highway; the
exhibition halls sheltered below ground), Esri World Imagery, OpenStreetMap, and the Wikimedia Commons photographs
"Rovaniemi Arktikum 1.jpg" and "Arktikum Rovaniemi 2022-09-15 01.jpg" (the glass end at the river, the grass-roofed
halls with their stone walls), "Arktikum Rovaniemi from lake.jpg" (the arcade on the river bank, side on), and
"ArtikumOutside.jpg" and "Arktikum Exterior (53072369734).jpg" (the crescent and its gabled entrance round the plaza).

What stands: on the town side, the crescent round a circular plaza, its gabled entrance on the arcade's axis; across
the highway, the glass arcade running north-north-east down to the Ounasjoki, set on a ridge of grass-roofed halls
with two sunken courts, ending in a tall glazed bow on the terrace at the river. The corridor's stretch under the
highway is buried and is not drawn. Positions are OpenStreetMap's (the crescent, way 200188742; the halls, mapped as
underground, way 200188743; the arcade, building part 1486452140), which match the imagery to a few metres.
Published: the 172 m length (the drawn arcade, 110 m, plus the crescent and the stretch under the road make it up).
Estimated from the photographs: the crescent's eaves at 10.5 m, the entrance pavilion's ridge at 14 m, the arcade's
glass 2.5 m above its walls, the glazed bow 12.5 m above the river terrace. The ground falls toward the river while
the arcade's roof stays nearly level, so the arcade and the halls step up toward the bank: heights here are what
stands above the ground beside them: the halls from 2 m at the town end to 5.5 m at the bank, the arcade from
7 m to 10.5 m.

`along` runs down the arcade's axis toward the river (bearing 30.6), from its south-west end at the highway;
`out` runs square to it, to the south-east side.
"""


def draw(h):
    s = h.site(30.64, 66.507998, 25.726738)
    part = h.part
    p = []

    # The crescent (1997) round the plaza, as OpenStreetMap outlines it, without the stub toward the highway.
    crescent = [(-48.2, 2.7), (-49.1, 6.5), (-51.0, 11.2), (-53.7, 15.6), (-57.5, 19.8), (-62.2, 23.4), (-66.7, 25.6),
                (-67.7, 31.0), (-81.1, 28.7), (-80.9, 27.8), (-78.9, 9.7), (-73.9, 9.2), (-70.2, 7.7), (-67.2, 5.7),
                (-64.4, 2.6), (-64.9, 2.5), (-65.2, -4.3), (-64.9, -10.9), (-62.4, -11.1), (-63.6, -14.2), (-65.2, -15.7),
                (-66.9, -17.7), (-69.9, -19.5), (-73.7, -21.6), (-71.5, -38.0), (-57.4, -35.3), (-58.5, -29.0),
                (-54.4, -24.7), (-50.7, -19.7), (-48.4, -14.5), (-47.2, -8.8), (-47.8, -3.5), (-47.7, -2.7)]
    p.append(part(s.ring(crescent), 0, 10.5))
    # Its entrance pavilion on the axis, the gable to the plaza.
    p.append(part(s.box(-66.5, -51.0, -5.5, 5.5), 0, 14.0, 3.0, 'gabled'))
    # The stub where the corridor leaves the crescent for the highway.
    p.append(part(s.box(-48.2, -38.5, -2.7, 2.7), 0, 6.0, 2.0, 'round'))

    # The halls under grass: a block at the town end, a strip between the two sunken courts, and the long block to the
    # bank, stepping up as the ground falls toward the river.
    p.append(part(s.box(12.5, 25.2, -23.1, 32.0), 0, 2.0))
    p.append(part(s.box(25.2, 37.0, -12.6, 12.0), 0, 2.0))
    p.append(part(s.ring([(37.0, -22.7), (55.0, -22.7), (55.0, 30.6), (36.4, 31.8)]), 0, 2.0))
    for a0, a1, top in ((55.0, 70.0, 3.0), (70.0, 84.0, 4.0), (84.0, 97.6, 5.5)):
        w = 31.8 - (a0 - 36.4) * 4.8 / 61.7    # the north-west edge closes in a little toward the bank
        w1 = 31.8 - (a1 - 36.4) * 4.8 / 61.7
        p.append(part(s.ring([(a0, -22.7), (a1, -22.7), (a1, w1), (a0, w)]), 0, top))

    # The glass arcade on the ridge: upright glass, then the faceted vault, stepping with the halls beneath it.
    hw = 3.2
    for a0, a1, wall in ((0.0, 55.0, 4.5), (55.0, 70.0, 5.5), (70.0, 84.0, 6.5), (84.0, 98.0, 8.0)):
        p.append(part(s.box(a0, a1, -hw, hw), 0, wall + 2.5, 2.5, 'round'))
    # The glazed bow standing on the river terrace, its end a half octagon.
    bow = [(98.0, -hw), (106.6, -hw), (109.0, -2.2), (110.3, 0.0), (109.0, 2.2), (106.6, hw), (98.0, hw)]
    p.append(part(s.ring(bow), 0, 12.5, 2.5, 'round'))

    # The ground: the crescent as mapped, the halls with their two courts, and the arcade out to the bow.
    halls = [(13.4, 32.1), (12.1, -23.1), (25.1, -23.2), (25.1, -12.6), (37.0, -12.5), (37.0, -22.7), (97.2, -22.7),
             (98.1, 27.0), (36.4, 31.8), (36.8, 11.6), (25.9, 12.4), (25.4, 31.5)]
    crescent_full = [(-37.5, -2.6), (-40.7, 2.7), (-41.3, 2.8), (-42.8, 2.7)] + crescent
    arcade = [(0.0, -hw), (106.6, -hw), (109.0, -2.2), (110.3, 0.0), (109.0, 2.2), (106.6, hw), (0.0, hw)]
    o = [s.ring(crescent_full), s.ring(halls), s.ring(arcade)]

    # Its mark: the arcade side on, the tall glass bow at the river end and the tube running back over the grass halls.
    mark = ['.##########',
            '#.........#',
            '#..########',
            '#.#########',
            '#.#########',
            '###########']
    # Seen from the north-north-west, across the river bank: the arcade's length and its glass bow at the river.
    return {'o': o, 'p': p, 'v': 160, 'g': mark}
