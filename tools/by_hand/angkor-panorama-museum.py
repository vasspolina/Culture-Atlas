"""Angkor Panorama Museum, Road 60, Siem Reap (built 2012 to 2015 by North Korea's Mansudae Overseas Projects,
designed by Mansudae Art Studio; opened December 2015; OpenStreetMap now marks it closed).

A Khmer-style hall in tiers of orange tiled roofs: a tall pyramidal roof with a spire over the round panorama hall,
a big front gable on it, a ring of lower hipped roofs, two gabled bays and a gabled entrance porch on the front, gabled
side wings at both ends, and a low colonnade with flat grey roofs along the front and in the bays between. Sources: the
building's OpenStreetMap way 472292260 (named for the museum; a 91 by 61 m stepped outline, taken as it is; the pin
stands on it, at its middle), Esri World Imagery for the roof plan (the imagery sits about 2 m west and south of the
OSM outline; the tall roof leans west in it, so the drum is set on the building's axis, given by the matching notches
of the OSM outline at along = +1.9 m), and one photograph of the front taken from Road 60 in June 2015 (Al Jazeera,
Sebastian Strangio) for the tiers. Published: about 35 m high (VOA) and the painting, 123 m round and 13 m high, so a
hall of about 39 m across inside. Estimated from the photograph, scaled by the front's width: the colonnade about
6.5 m, the wings' eaves about 9 m, the middle tier 12 to 17 m, the drum's eave about 18.5 m, the pyramid's apex about
31 m with the spire to 35 m. The plans of the tiers are read off the satellite image and may be a few metres out.
Not the white ticket centre with the same kind of roofs south-west of it (a separate building).
`along` runs east along the front (bearing 90), `out` runs south, towards the front and the car park; the pin is at
along = 0, out = 0.
"""


def draw(h):
    s = h.site(90)
    part = h.part
    a0 = 1.9                     # the building's axis
    p = []
    # The OSM outline as it is: the ground floor, the colonnade and the low flat-roofed bays.
    o = s.ring([(-30.8, -16.8), (-30.8, -18.8), (-31.0, -18.8), (-31.1, -30.2), (-18.7, -30.3), (-18.7, -26.8),
                (-16.0, -26.8), (-16.0, -30.4), (18.3, -30.7), (18.4, -27.0), (22.1, -27.0), (22.0, -30.8),
                (32.4, -30.8), (32.5, -19.3), (45.2, -19.3), (45.3, -4.1), (36.8, -4.1), (36.8, -1.8), (45.4, -1.9),
                (45.5, 14.6), (40.9, 14.6), (41.1, 29.9), (20.5, 30.0), (20.4, 26.6), (9.6, 26.7), (9.6, 30.0),
                (-5.8, 30.1), (-5.8, 26.8), (-17.8, 26.8), (-17.8, 30.0), (-38.3, 30.2), (-38.3, 20.6),
                (-37.8, 20.6), (-37.8, 15.3), (-43.0, 15.3), (-43.1, 1.8), (-45.3, 1.8), (-45.3, -7.0),
                (-43.1, -7.0), (-43.2, -16.7)])
    p.append([[o], 0, 6.5, 0, 'flat', None, 0])
    # The side wings at both ends, gable ends to front and back.
    for sign in (-1, 1):
        x0, x1 = sorted((a0 + sign * 31.0, a0 + sign * 43.5))
        p.append(part(s.box(x0, x1, -18.0, 28.0), 0, 14.0, 5.0, 'gabled'))
    # The back range, behind the hall.
    p.append(part(s.box(a0 - 32.0, a0 + 30.0, -30.0, -16.0), 0, 15.0, 5.0, 'hipped'))
    # The middle tier round the hall: white walls under a ring of hipped roofs.
    p.append(part(s.box(a0 - 25.0, a0 + 25.0, -25.0, 18.0), 0, 17.0, 5.0, 'hipped'))
    # The two gabled bays either side of the porch.
    for sign in (-1, 1):
        x0, x1 = sorted((a0 + sign * 13.5, a0 + sign * 25.5))
        p.append(part(s.box(x0, x1, 5.0, 23.0), 0, 15.0, 5.0, 'gabled'))
    # The panorama hall: an eight-sided drum, a flat face to the front, under the tall pyramidal roof and its spire.
    import math
    octagon = s.ring([(a0 + 20.5 * math.cos(math.radians(22.5 + 45 * i)), -4.0 + 20.5 * math.sin(math.radians(22.5 + 45 * i)))
                      for i in range(8)])
    p.append(part(octagon, 0, 31.0, 12.5, 'pyramidal'))
    p.append(part(s.circle(a0, -4.0, 1.2, 8), 30.0, 35.0, 4.5, 'cone'))
    # The big gable on the front of the tall roof.
    p.append(part(s.box(a0 - 9.0, a0 + 9.0, -4.0, 17.0), 16.0, 28.0, 10.0, 'gabled'))
    # The gabled entrance porch, between the OSM outline's front notches.
    p.append(part(s.box(-5.8, 9.6, 12.0, 30.1), 0, 13.5, 4.5, 'gabled'))
    # Its mark: the spire and tall roof with its front gable, the tiers stepping down to the wings, the colonnade.
    mark = ['.....#.....',
            '.....#.....',
            '....###....',
            '...#####...',
            '..#######..',
            '.#########.',
            '#..#####..#',
            '###########',
            '###########',
            '#.#.#.#.#.#']
    # The front faces south: the camera looks north at it.
    return {'o': [o], 'p': p, 'v': 0, 'g': mark}
