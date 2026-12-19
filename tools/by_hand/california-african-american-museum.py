"""California African American Museum, 600 State Drive, Exposition Park, Los Angeles (Jack Haywood and Vince Proby,
opened for the 1984 Olympic Games).

From OpenStreetMap's footprint (way 407373012, which gives one height of 14.4 m), Esri World Imagery of the roof, and
four photographs on Wikimedia Commons: the entrance front head on ("California African American Museum front
entry.jpg"), the entrance at an angle ("California African American Museum - entrance.JPG", "At USC - panoramio.jpg")
and the pergola front ("California African American Museum exterior.jpg"). The plan is a wedge whose long north-west
front, on the plaza, is a glazed wall on brick steps; behind it the sculpture court, a triangle with its base on that
front (about 54 m) and its tip some 23 m in, under a sloping glass roof that shows dark on the imagery; in the middle
of the front, the round entrance canopy on columns before a stepped brick mass; around the court, flat-roofed galleries
with low plant screens on the roof (to 9.6 m). Published: the architects, the date, the 4,100 m2 building and its 1,300 m2 court.
Estimated from the photographs, scaled by the doors: the glazed front 6 m, the court roof rising to about 9 m at its
tip, the galleries 8.5 m, the stepped mass to 11 m, the canopy's band 4.6 to 6.3 m. The plan positions are
OpenStreetMap's, which sit on the imagery; the court and the plant screens are read from the imagery. Left out: the
open pergola on the west side and the lettered glass scrim by Figueroa Street, which are not enclosed.
`along` runs north-east along the glazed front, from its south-west end (about -25) to the tip on Figueroa Street
(54); `out` runs south-east, into the building, from the front (out = -20.3) to the back on the parking lot (53).
"""
import math


def draw(h):
    s = h.site(45, 34.01595, -118.28351)
    part = h.part
    p = []
    F = -20.3                      # the glazed front
    # The ground, as OpenStreetMap outlines it (without the paved wedge it takes in at the south-west end).
    ground = [(-49.7, 0.5), (-41.9, -7.3), (-46.0, -11.3), (-49.2, -14.6), (-48.6, -15.3), (-48.5, -19.2),
              (-49.5, -20.2), (-34.0, -20.2), (-24.7, -20.2), (-2.9, -20.3), (-1.5, -23.1), (0.8, -26.3),
              (3.5, -27.2), (6.2, -26.6), (8.8, -24.2), (10.7, -20.3), (32.2, -20.5), (54.2, -20.5), (42.4, -8.1),
              (43.4, -7.3), (36.8, -0.6), (37.9, 0.5), (21.8, 16.7), (22.2, 17.1), (18.9, 20.5), (19.3, 20.9),
              (9.3, 31.0), (-1.3, 31.1), (-2.7, 32.5), (-2.8, 39.7), (-16.0, 53.0), (-18.9, 50.1), (-40.1, 28.9),
              (-40.2, 32.3), (-43.9, 32.4), (-44.3, 29.4), (-37.4, 22.2), (-35.7, 23.9), (-31.0, 19.2),
              (-35.1, 15.0)]
    # The court: its base on the front from along -24 to 30.5, its cut-off tip at out = 2.8.
    left = lambda o: -24.0 + (o - F) * 22.6 / 23.1
    right = lambda o: 30.5 - (o - F) * 22.0 / 23.1
    # The galleries: the outline with the court taken out of its front.
    gallery = ground[:8] + [(-24.0, F), (left(2.8), 2.8), (right(2.8), 2.8), (30.5, -20.5)] + ground[17:]
    p.append(part(s.ring(gallery), 0, 8.5))
    # Plant screens on the gallery roof, where the imagery shows them: an L along the court's two inner sides and a
    # block near the back. These run with the compass, so they are drawn in a frame of metres north (along) and east.
    c = h.site(0, 34.01595, -118.28351)
    p.append(part(c.box(-15, -4, -28, 20), 8.5, 9.6))
    p.append(part(c.box(-4, 34, 9, 20), 8.5, 9.6))
    p.append(part(c.box(-38, -24, 4, 16), 8.5, 9.6))
    # The court's glass roof, in bands that rise from the glazed front (6 m) to its tip (about 9 m).
    bands = [(F, -14.5, 6.0), (-14.5, -8.7, 7.0), (-8.7, -2.9, 8.0), (-2.9, 2.8, 9.0)]
    for o0, o1, top in bands:
        p.append(part(s.ring([(left(o0), o0), (right(o0), o0), (right(o1), o1), (left(o1), o1)]), 0, top))
    # The stepped brick mass behind the canopy, stepping up to the middle of the front.
    ca = 3.9                       # the middle of the canopy
    p.append(part(s.box(ca - 9, ca + 9, F, F + 6), 0, 8.5))
    for half, z0, z1 in ((7.0, 8.5, 9.5), (5.2, 9.5, 10.3), (3.4, 10.3, 11.0)):
        p.append(part(s.box(ca - half, ca + half, F + 0.5, F + 5.5), z0, z1))
    # The round canopy: a half-disc with a deep band, out from the front on columns.
    r = 6.8
    half_disc = [(ca + r * math.cos(math.pi * i / 18), F - r * math.sin(math.pi * i / 18)) for i in range(19)]
    p.append(part(s.ring(half_disc), 4.6, 6.3))
    for deg in (20, 65, 115, 160):
        t = math.radians(deg)
        p.append(part(s.circle(ca + 5.9 * math.cos(t), F - 5.9 * math.sin(t), 0.45, 12), 0, 4.6))
    o = s.ring(ground)
    # Its mark: the stepped mass over the round canopy and its columns, between the glazed wings.
    mark = ['....###....',
            '...#####...',
            '##.#####.##',
            '#.#######.#',
            '#.#######.#',
            '#..#...#..#',
            '#..#...#..#',
            '###########']
    # Seen from the plaza to the north-west, looking south-east at the glazed front and the canopy.
    return {'o': [o], 'p': p, 'v': 135, 'g': mark}
