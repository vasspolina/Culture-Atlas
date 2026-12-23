"""The Whitworth, Oxford Road, Manchester (J. W. Beaumont, about 1895 to 1908; extension MUMA, 2015).

The Edwardian gallery is a long red-brick range on Oxford Road in a free Jacobean style: two storeys over basements,
nine bays, a semicircular stone porch with paired Ionic columns at the middle of a projecting ground-floor centre, two
towers with tiered oriels and pyramidal top stages with corner pinnacles, short end wings, green slate roofs with a
small white lantern on the ridge (Historic England list entry 1246569, as given by britishlistedbuildings.co.uk). Behind
it lie the top-lit galleries. In 2015 MUMA added two glass, brick and steel wings reaching west into Whitworth Park from
the back, joined by a glazed promenade, with Sarah Price's art garden between them (Wikipedia; Place North West). The
long, low southern wing runs out into the trees; the northern one is a squarer brick block.

Positions are OpenStreetMap's: way 79713962 ("The Whitworth"), whose outline matches the Esri World Imagery aerial
closely, including the porch's curve, the two towers' projections, the art-garden notch and both 2015 wings. The aerial
also shows the parallel glazed roof lights over the rear galleries and the broad hall roof behind the front range.
No elevation drawings or heights were found and Commons photographs could not be fetched (rate-limited), so every
height is an estimate: front range eaves 12.5 m and ridge 16.5 m, towers 26 m to the pyramid's tip, rear galleries
9 to 12 m, the 2015 wings 6.5 to 9.5 m.

`along` runs up Oxford Road (bearing 344, north-north-west) from the pin; `out` runs square to it, towards the road
(positive, east-north-east) and back into the park (negative, west-south-west). The front wall is at out = 35 to 37.
"""


def draw(h):
    s = h.site(344)
    part = h.part
    p = []
    # The front range on Oxford Road: nine bays between the towers, short end wings, slate hipped roof.
    p.append(part(s.box(-24.4, 21.3, 21.5, 35.6), 0, 16.5, 4.0, 'hipped'))
    p.append(part(s.box(-30.6, -24.3, 22.5, 35.2), 0, 14.5, 3.0, 'hipped'))    # south end bay
    p.append(part(s.box(21.3, 29.7, 21.1, 31.3), 0, 14.5, 3.0, 'hipped'))      # north end, two bays
    p.append(part(s.box(-1.0, 4.0, 26.0, 31.0), 16.5, 19.0, 1.2, 'pyramidal'))  # the white lantern on the ridge
    # The projecting ground-floor centre with its balustraded parapet, and the semicircular porch.
    p.append(part(s.box(-7.9, 11.2, 35.0, 43.8), 0, 7.0))
    p.append(part(s.arc(1.7, 44.3, 0.0, 5.4, -90, 90, 18), 0, 6.5))
    # The two towers: shaft, low upper stage with pinnacles, pyramidal roof.
    for a0, a1, o1 in ((-20.3, -14.9, 40.0), (16.6, 21.3, 39.8)):
        p.append(part(s.box(a0, a1, 31.0, o1), 0, 19.0))
        p.append(part(s.box(a0 + 0.4, a1 - 0.4, 31.4, o1 - 0.4), 19.0, 21.5))
        p.append(part(s.box(a0 + 0.4, a1 - 0.4, 31.4, o1 - 0.4), 21.5, 26.0, 4.5, 'pyramidal'))
    # Behind the front range: the broad hall with its low roof, and the old north range on the Denmark Road side.
    p.append(part(s.box(-24.4, 13.8, -12.0, 21.5), 0, 12.0, 2.0, 'hipped'))
    p.append(part(s.box(13.8, 24.5, -23.5, 21.2), 0, 11.0, 2.5, 'gabled'))
    p.append(part(s.box(20.8, 24.5, -6.9, -2.4), 0, 9.0))
    # The rear galleries: four parallel top-lit ranges running back towards the park.
    for a0 in (-15.4, -8.2, -1.0, 6.2):
        p.append(part(s.box(a0, a0 + 7.2, -29.0, -12.0), 0, 9.5, 2.0, 'gabled'))
    p.append(part(s.box(-24.4, -15.4, -13.6, -2.4), 0, 7.0))
    # 2015: the glazed promenade along the back, joining the two new wings.
    p.append(part(s.box(-14.3, 13.8, -34.7, -29.0), 0, 6.0))
    # 2015: the long southern wing reaching into the park, its far end raised a floor among the trees.
    p.append(part(s.box(-22.6, -14.4, -38.0, -13.6), 0, 6.5))
    p.append(part(s.box(-22.8, -14.3, -60.4, -38.0), 0, 9.5))
    # 2015: the northern brick wing and its link to the old building.
    p.append(part(s.box(13.7, 26.6, -54.9, -34.8), 0, 9.0))
    p.append(part(s.box(22.4, 26.8, -34.8, -23.5), 0, 9.0))
    p.append(part(s.box(13.8, 22.4, -34.8, -23.5), 0, 7.0))
    # The ground the building covers: OpenStreetMap way 79713962, in (along, out).
    outline = [(22.4, -27.7), (26.8, -27.7), (26.6, -54.9), (13.7, -54.8), (13.8, -34.8), (-14.3, -34.6), (-14.4, -60.4),
               (-22.8, -60.4), (-22.6, -13.6), (-15.4, -13.6), (-15.4, -2.5), (-24.4, -2.4), (-24.3, 22.5), (-30.6, 22.6),
               (-30.6, 35.2), (-20.3, 35.2), (-20.3, 40.0), (-14.9, 40.0), (-14.9, 34.7), (-7.9, 34.7), (-7.9, 43.8),
               (-2.8, 43.8), (-2.8, 47.2), (-0.8, 49.5), (2.1, 50.1), (4.8, 48.8), (6.2, 46.1), (6.2, 44.4), (11.2, 44.3),
               (11.2, 37.3), (16.6, 37.2), (16.6, 39.8), (21.3, 39.8), (21.3, 31.4), (29.7, 31.3), (29.6, 21.1),
               (24.6, 21.2), (24.5, -2.4), (20.8, -2.4), (20.8, -6.9), (24.3, -6.9), (24.2, -23.5), (22.5, -23.5)]
    # Its mark: the Oxford Road front, the two pyramid-capped towers either side of the porch.
    mark = ['..#.....#..',
            '.###...###.',
            '.###...###.',
            '.###.#.###.',
            '###########',
            '#.#.#.#.#.#',
            '###########',
            '#.#.###.#.#',
            '####...####']
    # Seen from Oxford Road: the front faces east-north-east, so the camera looks west-south-west.
    return {'o': [s.ring(outline)], 'p': p, 'v': 254, 'g': mark}
