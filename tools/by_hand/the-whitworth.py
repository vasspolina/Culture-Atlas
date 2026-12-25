"""The Whitworth, Oxford Road, Manchester (J. W. Beaumont, about 1895 to 1908; extension MUMA, 2015).

A long red-brick front range on Oxford Road with one slate roof between end gables with corner turrets, a white lantern
on its ridge, two square towers with corner pinnacles and pyramid roofs, and a semicircular columned porch on a
one-storey centre (Historic England list entry 1246569, as given by britishlistedbuildings.co.uk). Behind it: a hall
between two gabled side ranges, then three parallel gabled galleries. In 2015 MUMA added a glazed promenade along the
back and two wings into Whitworth Park, a long low glass one on the south and a brick gallery on the north, with Sarah
Price's art garden between them (Wikipedia; Place North West).

Plan and heights are measured on the Environment Agency's LIDAR Composite, 1 m grid (first- and last-return surface
models and terrain model, environment.data.gov.uk), good to about 1 m in plan. It replaces OpenStreetMap way 79713962
where the two differ: that outline stops the front range 3 to 4 m short at its north end and narrows it there, draws the
porch block 2 to 3 m too narrow, and carries the south wing 4 m too far into the park. The Esri World Imagery aerial
agrees with the laser survey on these.

Heights count from the lawn on Oxford Road (38.8 m above sea level). The ground falls about 2.4 m to the park, so the
rear parts and the 2015 wings stand that much taller above the garden than the figures here.

Photographs on Wikimedia Commons (front, north-east or south-east corner, garden, park) confirm the lantern, the towers'
four pinnacles and pyramid roofs, the turrets at the range's ends, the porch, the three gallery gables, the flat glass
box of the south wing and the brick box of the north one. Estimated: the tips of the lantern, tower roofs, pinnacles and
turrets (a 1 m grid blunts them; set up to about 1 m above its readings) and the thickness of the parapets. Not drawn:
the south wing's overhang at its park end, which lies below the level heights count from.

`along` runs up Oxford Road (bearing 344, north-north-west) from the pin; `out` runs square to it, towards the road
(positive, east-north-east) and back into the park (negative, west-south-west).
The porch columns (four pairs) are placed from the front photograph; their height is judged from it.
"""
import math


def draw(h):
    s = h.site(344)
    part = h.part
    p = []

    def falls(ring, top, roof, bearing):
        """A roof of one slope, falling toward the bearing."""
        return [[ring], 0, top, roof, 'skillion', bearing, 0]

    # The front range on Oxford Road: one slate roof from gable to gable, a turret at each corner.
    p.append(part(s.box(-31.0, 33.3, 22.5, 34.6), 0, 17.7, 4.7, 'gabled'))
    for a in (-30.2, 32.5):
        for o in (23.3, 33.8):
            p.append(part(s.circle(a, o, 0.9, 8), 0, 18.2, 0.9, 'dome'))
    # The white lantern on the ridge.
    p.append(part(s.box(0.0, 2.4, 27.3, 29.7), 16.0, 20.4))
    p.append(part(s.box(0.3, 2.1, 27.6, 29.4), 20.4, 22.4, 2.0, 'pyramidal'))
    # The shallow bow over the porch, the ground-floor centre with its balustrade, and the semicircular porch.
    p.append(part(s.box(-0.9, 3.4, 34.6, 35.4), 0, 13.6))
    p.append(part(s.box(-14.5, 16.5, 34.6, 37.6), 0, 5.6))
    p.append(part(s.box(-10.0, 12.3, 37.6, 44.9), 0, 5.9))
    # The porch is open: four pairs of columns on a step carry its entablature and balustrade.
    p.append(part(s.arc(1.2, 44.9, 0.0, 5.6, 0, 180, 18), 0, 0.4))
    p.append(part(s.arc(1.2, 44.9, 0.0, 5.6, 0, 180, 18), 4.4, 6.0))
    for d in (20, 65, 115, 160):
        for e in (-5, 5):
            t = math.radians(d + e)
            p.append(part(s.circle(1.2 + 5.1 * math.cos(t), 44.9 + 5.1 * math.sin(t), 0.33, 8), 0.4, 4.4))
    # The two towers: shaft, four corner pinnacles, pyramid roof.
    for a0, a1 in ((-20.7, -14.5), (16.4, 22.6)):
        p.append(part(s.box(a0, a1, 32.2, 38.4), 0, 16.8))
        p.append(part(s.box(a0 + 0.5, a1 - 0.5, 32.7, 37.9), 16.8, 20.9, 4.1, 'pyramidal'))
        for a in (a0 + 0.6, a1 - 0.6):
            for o in (32.8, 37.8):
                p.append(part(s.circle(a, o, 0.65, 8), 16.8, 19.8, 0.7, 'dome'))
    # Behind it: a roof of one slope falling to the back, the hall's own roof, and a gabled range on either side.
    p.append(falls(s.box(-13.5, 14.8, 10.5, 22.5), 15.3, 3.2, 254))
    p.append(part(s.box(-13.5, 14.8, -2.0, 10.5), 0, 13.8, 3.8, 'hipped'))
    p.append(part(s.box(-23.5, -13.5, -2.0, 22.5), 0, 12.8, 3.8, 'gabled'))
    p.append(part(s.box(14.8, 26.0, -2.0, 22.5), 0, 12.8, 3.8, 'gabled'))
    # Three gabled galleries running back towards the park, flat roofs on both sides of them.
    for a in (-9.0, 1.0, 11.0):
        p.append(part(s.box(a - 5.0, a + 5.0, -27.5, -2.0), 0, 9.9, 3.5, 'gabled'))
    p.append(part(s.box(-17.3, -14.0, -27.5, -2.0), 0, 5.3))
    p.append(part(s.box(16.0, 21.5, -6.0, -2.0), 0, 8.9))
    p.append(part(s.box(16.0, 25.2, -23.0, -6.0), 0, 8.9))
    p.append(part(s.box(16.0, 23.4, -27.5, -23.0), 0, 10.0))
    # 2015: the glazed promenade along the back.
    p.append(part(s.box(-16.2, 17.0, -33.7, -27.5), 0, 5.5))
    # 2015: the long, flat southern wing of glass over brick.
    p.append(part(s.box(-23.0, -17.3, -27.5, -14.7), 0, 5.3))
    p.append(part(s.box(-23.0, -16.2, -56.4, -27.5), 0, 5.4))
    # 2015: the link and the northern brick wing: a roof behind parapets, and along its outer side a raised slope.
    p.append(part(s.box(17.0, 28.4, -32.5, -27.5), 0, 8.9))
    p.append(part(s.box(15.8, 24.5, -51.6, -33.7), 0, 7.6))
    p.append(part(s.box(17.0, 24.5, -33.7, -32.5), 0, 7.6))
    p.append(part(s.box(15.0, 15.8, -52.7, -33.7), 0, 9.2))
    p.append(part(s.box(15.8, 29.6, -52.7, -51.6), 0, 9.2))
    p.append(part(s.box(24.5, 29.6, -51.6, -50.4), 0, 9.2))
    p.append(falls(s.box(24.5, 29.6, -50.4, -32.5), 12.4, 3.6, 164))
    # The ground the building covers, in (along, out), from the same survey.
    outline = [(-31.0, 34.6), (-20.7, 34.6), (-20.7, 38.4), (-14.5, 38.4), (-14.5, 37.6), (-10.0, 37.6), (-10.0, 44.9),
               (-4.4, 44.9), (-2.8, 48.9), (1.2, 50.5), (5.2, 48.9), (6.8, 44.9), (12.3, 44.9), (12.3, 37.6), (16.4, 37.6),
               (16.4, 38.4), (22.6, 38.4), (22.6, 34.6), (33.3, 34.6), (33.3, 22.5), (26.0, 22.5), (26.0, -2.0), (21.5, -2.0),
               (21.5, -6.0), (25.2, -6.0), (25.2, -23.0), (23.4, -23.0), (23.4, -27.5), (28.4, -27.5), (28.4, -32.5),
               (29.6, -32.5), (29.6, -52.7), (15.0, -52.7), (15.0, -33.7), (-16.2, -33.7), (-16.2, -56.4), (-23.0, -56.4),
               (-23.0, -14.7), (-17.3, -14.7), (-17.3, -2.0), (-23.5, -2.0), (-23.5, 22.5), (-31.0, 22.5)]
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
